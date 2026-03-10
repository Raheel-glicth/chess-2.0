from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    display_name: Mapped[str] = mapped_column(String(120), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    games = relationship("Game", back_populates="user", cascade="all, delete-orphan")
    puzzles = relationship("Puzzle", back_populates="user", cascade="all, delete-orphan")
    insights = relationship("CoachingInsight", back_populates="user", cascade="all, delete-orphan")

