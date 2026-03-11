from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth.jwt_handler import get_current_user_id
from app.models.schemas import TransactionInput, TransactionResponse
from app.services.transaction_svc import score_and_save

router = APIRouter()


@router.post("/score", response_model=TransactionResponse, status_code=201)
def score_transaction(
    body: TransactionInput,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    tx = score_and_save(
        db=db,
        user_id=user_id,
        amount=body.amount,
        merchant_category=body.merchant_category,
        frequency=body.frequency,
    )
    return tx