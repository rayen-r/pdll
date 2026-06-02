from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TransactionInput(BaseModel):
    address: Optional[str] = None
    data: dict

class TransactionOutput(BaseModel):
    id: int
    address: Optional[str]
    risk_score: float
    prediction: int
    created_at: datetime

    class Config:
        from_attributes = True

class ProposalOutput(BaseModel):
    id: int
    transaction_id: int
    status: str
    votes_for: int
    votes_against: int
    created_at: datetime
    hedera_topic_id: Optional[str]

    class Config:
        from_attributes = True

class VoteInput(BaseModel):
    proposal_id: int
    analyst: str
    vote: bool