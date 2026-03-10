from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base


class Game(Base):
    __tablename__ = "games"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    white: Mapped[str] = mapped_column(String(120), default="Unknown", nullable=False)
    black: Mapped[str] = mapped_column(String(120), default="Unknown", nullable=False)
    result: Mapped[str] = mapped_column(String(16), default="*", nullable=False)
    eco: Mapped[str] = mapped_column(String(24), default="Unknown", nullable=False)
    opening: Mapped[str] = mapped_column(String(200), default="Unknown", nullable=False)
    pgn_text: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="games")
    move_analyses = relationship("MoveAnalysis", back_populates="game", cascade="all, delete-orphan")
    summary = relationship(
        "GameAnalysisSummary",
        back_populates="game",
        uselist=False,
        cascade="all, delete-orphan",
    )
    puzzles = relationship("Puzzle", back_populates="source_game")

