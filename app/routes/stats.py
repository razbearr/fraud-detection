from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth.jwt_handler import get_current_user_id
from app.models.schemas import StatsResponse
from app.services.transaction_svc import get_stats

router = APIRouter()


@router.get("", response_model=StatsResponse)
def stats_dashboard(
    _: int = Depends(get_current_user_id),  # auth check
    db: Session = Depends(get_db),
):
    return get_stats(db)