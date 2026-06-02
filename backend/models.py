from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.sql import func
from database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    address = Column(String, index=True)
    risk_score = Column(Float)
    prediction = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Proposal(Base):
    __tablename__ = "proposals"

    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(Integer)
    status = Column(String, default="pending")
    votes_for = Column(Integer, default=0)
    votes_against = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    hedera_topic_id = Column(String, nullable=True)

class Vote(Base):
    __tablename__ = "votes"

    id = Column(Integer, primary_key=True, index=True)
    proposal_id = Column(Integer)
    analyst = Column(String)
    vote = Column(Boolean)
    created_at = Column(DateTime(timezone=True), server_default=func.now())