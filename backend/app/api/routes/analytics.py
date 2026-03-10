from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.analysis import GameAnalysisSummary
from app.models.game import Game
from app.schemas.analytics import UserAnalyticsResponse
from app.services.analytics_service import build_analytics_payload

router = APIRouter()


@router.get("/{user_id}", response_model=UserAnalyticsResponse)
def get_user_analytics(user_id: str, db: Session = Depends(get_db)) -> UserAnalyticsResponse:
    summaries = db.execute(
        select(GameAnalysisSummary)
        .join(Game, GameAnalysisSummary.game_id == Game.id)
        .where(Game.user_id == user_id)
        .order_by(GameAnalysisSummary.generated_at.asc())
    ).scalars().all()
    payload = build_analytics_payload(summaries)
    return UserAnalyticsResponse(**payload)

