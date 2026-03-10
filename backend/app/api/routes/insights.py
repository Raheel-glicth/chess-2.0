from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.analysis import CoachingInsight, GameAnalysisSummary
from app.models.game import Game
from app.models.user import User
from app.schemas.insight import CoachingInsightRead
from app.services.analytics_service import build_analytics_payload
from app.services.coaching_service import build_coaching_insight

router = APIRouter()


@router.get("/{user_id}", response_model=list[CoachingInsightRead])
def list_insights(user_id: str, db: Session = Depends(get_db)) -> list[CoachingInsightRead]:
    rows = db.execute(
        select(CoachingInsight).where(CoachingInsight.user_id == user_id).order_by(CoachingInsight.created_at.desc())
    ).scalars().all()
    return [CoachingInsightRead.model_validate(row) for row in rows]


@router.post("/{user_id}/refresh", response_model=CoachingInsightRead)
def refresh_insight(user_id: str, db: Session = Depends(get_db)) -> CoachingInsightRead:
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found.")

    summaries = db.execute(
        select(GameAnalysisSummary)
        .join(Game, GameAnalysisSummary.game_id == Game.id)
        .where(Game.user_id == user_id)
        .order_by(GameAnalysisSummary.generated_at.desc())
    ).scalars().all()

    if not summaries:
        raise HTTPException(status_code=400, detail="Run at least one analysis first.")

    latest_profile = summaries[0].weakness_profile
    analytics = build_analytics_payload(summaries)
    summary_text, training_plan = build_coaching_insight(
        display_name=user.display_name,
        weakness_profile_json=latest_profile,
        analytics_snapshot=analytics,
    )

    insight = CoachingInsight(
        user_id=user_id,
        summary=summary_text,
        training_plan=training_plan,
    )
    db.add(insight)
    db.commit()
    db.refresh(insight)

    return CoachingInsightRead.model_validate(insight)

