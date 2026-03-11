from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


# ── Auth ──────────────────────────────────────────────
class UserRegister(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ── Transactions ──────────────────────────────────────
class TransactionInput(BaseModel):
    amount: float
    merchant_category: str
    frequency: int  # how many times this user transacted in last 24h

class TransactionResponse(BaseModel):
    id: int
    amount: float
    merchant_category: str
    frequency: int
    fraud_score: float
    is_fraud: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ── Stats ─────────────────────────────────────────────
class StatsResponse(BaseModel):
    total_transactions: int
    total_fraud_flagged: int
    fraud_rate_percent: float
    avg_fraud_score: float
    highest_risk_category: Optional[str]