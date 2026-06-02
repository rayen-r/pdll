from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from database import engine, get_db, Base
from models import Transaction, Proposal, Vote
from schemas import TransactionInput, TransactionOutput, ProposalOutput, VoteInput
from hedera_service import submit_to_hedera
from predict import predict_risk

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SecureDeFiDAO Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "SecureDeFiDAO Backend Running!"}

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