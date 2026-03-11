from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.db_models import Transaction
from app.services.fraud_model import predict_fraud


def score_and_save(
    db: Session,
    user_id: int,
    amount: float,
    merchant_category: str,
    frequency: int,
) -> Transaction:
    fraud_score, is_fraud = predict_fraud(amount, merchant_category, frequency)

    tx = Transaction(
        user_id=user_id,
        amount=amount,
        merchant_category=merchant_category,
        frequency=frequency,
        fraud_score=fraud_score,
        is_fraud=is_fraud,
    )
    db.add(tx)
    db.commit()
    db.refresh(tx)
    return tx


def get_stats(db: Session) -> dict:
    total  = db.query(func.count(Transaction.id)).scalar() or 0
    flagged = db.query(func.count(Transaction.id)).filter(Transaction.is_fraud == True).scalar() or 0
    avg_score = db.query(func.avg(Transaction.fraud_score)).scalar() or 0.0

    # Category with most fraud flags
    top_cat_row = (
        db.query(Transaction.merchant_category, func.count(Transaction.id).label("cnt"))
        .filter(Transaction.is_fraud == True)
        .group_by(Transaction.merchant_category)
        .order_by(func.count(Transaction.id).desc())
        .first()
    )
    top_cat = top_cat_row[0] if top_cat_row else None

    return {
        "total_transactions": total,
        "total_fraud_flagged": flagged,
        "fraud_rate_percent": round((flagged / total * 100) if total else 0.0, 2),
        "avg_fraud_score": round(float(avg_score), 4),
        "highest_risk_category": top_cat,
    }