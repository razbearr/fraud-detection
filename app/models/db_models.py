from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id            = Column(Integer, primary_key=True, index=True)
    email         = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    created_at    = Column(DateTime, default=datetime.utcnow)

    transactions  = relationship("Transaction", back_populates="owner")


class Transaction(Base):
    __tablename__ = "transactions"

    id               = Column(Integer, primary_key=True, index=True)
    user_id          = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount           = Column(Float, nullable=False)
    merchant_category = Column(String(100), nullable=False)
    frequency        = Column(Integer, nullable=False)   # txns by this user in last 24h
    fraud_score      = Column(Float, nullable=False)     # model output probability
    is_fraud         = Column(Boolean, nullable=False)   # threshold: score >= 0.5
    created_at       = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="transactions")