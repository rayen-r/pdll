from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import sys
import os
import numpy as np
import pandas as pd
import math

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from database import engine, get_db, Base
from models import Transaction, Proposal, Vote
from schemas import TransactionInput, TransactionOutput, ProposalOutput, VoteInput
from hedera_service import submit_to_hedera
from predict import predict_risk, load_pipeline_assets

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SecureDeFiDAO Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:5175",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
        "http://127.0.0.1:5175",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "SecureDeFiDAO Backend Running!"}

@app.get("/model-info")
def model_info():
    model, encoders, feature_names = load_pipeline_assets()
    importances = model.feature_importances_
    indices = np.argsort(importances)[::-1]
    top_features = []
    for i in range(min(20, len(feature_names))):
        idx = indices[i]
        top_features.append({
            "rank": i + 1,
            "feature": feature_names[idx],
            "importance": float(importances[idx])
        })
    return {"status": "success", "top_features": top_features}

@app.get("/sample-data")
def sample_data():
    df = pd.read_csv(r"C:\Users\Idris\pdll\archive\transaction_dataset.csv")
    
    def clean_dict(d):
        return {k: (None if (isinstance(v, float) and (math.isnan(v) or math.isinf(v))) else v)
                for k, v in d.items()}
    
    legit = clean_dict(df[df['FLAG'] == 0].iloc[0].to_dict())
    fraud = clean_dict(df[df['FLAG'] == 1].iloc[0].to_dict())
    return {"status": "success", "samples": {"legitimate": legit, "fraudulent": fraud}}

@app.post("/predict")
def predict(transaction: TransactionInput, db: Session = Depends(get_db)):
    result = predict_risk(transaction.data)
    db_transaction = Transaction(
        address=transaction.address,
        risk_score=result["risk_score"],
        prediction=result["prediction"]
    )
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    if result["prediction"] == 1:
        proposal = Proposal(transaction_id=db_transaction.id)
        db.add(proposal)
        db.commit()
    return {
        "transaction_id": db_transaction.id,
        "prediction": result["prediction"],
        "risk_score": result["risk_score"]
    }

@app.get("/dao/proposals")
def get_proposals(db: Session = Depends(get_db)):
    proposals = db.query(Proposal).all()
    return proposals

@app.post("/dao/vote")
def vote(vote_input: VoteInput, db: Session = Depends(get_db)):
    proposal = db.query(Proposal).filter(Proposal.id == vote_input.proposal_id).first()
    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")
    db_vote = Vote(
        proposal_id=vote_input.proposal_id,
        analyst=vote_input.analyst,
        vote=vote_input.vote
    )
    db.add(db_vote)
    if vote_input.vote:
        proposal.votes_for += 1
    else:
        proposal.votes_against += 1
    total_votes = proposal.votes_for + proposal.votes_against
    if total_votes >= 3:
        if proposal.votes_for > proposal.votes_against:
            proposal.status = "confirmed_fraud"
        else:
            proposal.status = "rejected"
        topic_id = submit_to_hedera(
            proposal.id,
            proposal.status,
            proposal.votes_for,
            proposal.votes_against
        )
        proposal.hedera_topic_id = topic_id
    db.commit()
    return {"message": "Vote recorded", "proposal_status": proposal.status}

@app.get("/dao/proposals/{proposal_id}")
def get_proposal(proposal_id: int, db: Session = Depends(get_db)):
    proposal = db.query(Proposal).filter(Proposal.id == proposal_id).first()
    if not proposal:
        raise HTTPException(status_code=404, detail="Proposal not found")
    return proposal