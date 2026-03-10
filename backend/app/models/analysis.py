from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base


class MoveAnalysis(Base):
    __tablename__ = "move_analyses"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    game_id: Mapped[str] = mapped_column(String(36), ForeignKey("games.id"), nullable=False, index=True)
    ply: Mapped[int] = mapped_column(Integer, nullable=False)
    san: Mapped[str] = mapped_column(String(32), nullable=False)
    fen: Mapped[str] = mapped_column(Text, nullable=False)
    eval_before: Mapped[float] = mapped_column(Float, nullable=False)
    eval_after: Mapped[float] = mapped_column(Float, nullable=False)
    cp_loss: Mapped[float] = mapped_column(Float, nullable=False)
    classification: Mapped[str] = mapped_column(String(24), nullable=False)
    phase: Mapped[str] = mapped_column(String(24), nullable=False)

    game = relationship("Game", back_populates="move_analyses")


class GameAnalysisSummary(Base):
    __tablename__ = "game_analysis_summaries"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    game_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("games.id"), nullable=False, unique=True, index=True
    )
    accuracy: Mapped[float] = mapped_column(Float, nullable=False)
    blunders: Mapped[int] = mapped_column(Integer, nullable=False)
    mistakes: Mapped[int] = mapped_column(Integer, nullable=False)
    inaccuracies: Mapped[int] = mapped_column(Integer, nullable=False)
    opening_score: Mapped[float] = mapped_column(Float, nullable=False)
    middlegame_score: Mapped[float] = mapped_column(Float, nullable=False)
    endgame_score: Mapped[float] = mapped_column(Float, nullable=False)
    weakness_profile: Mapped[str] = mapped_column(Text, nullable=False)
    generated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    game = relationship("Game", back_populates="summary")


class CoachingInsight(Base):
    __tablename__ = "coaching_insights"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    summary: Mapped[str] = mapped_column(Text, nullable=False)
    training_plan: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="insights")

