from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.puzzle import Puzzle
from app.schemas.puzzle import PuzzleRead

router = APIRouter()


@router.get("/{user_id}", response_model=list[PuzzleRead])
def list_puzzles(user_id: str, db: Session = Depends(get_db)) -> list[PuzzleRead]:
    puzzles = db.execute(
        select(Puzzle).where(Puzzle.user_id == user_id).order_by(Puzzle.created_at.desc())
    ).scalars().all()
    return [PuzzleRead.model_validate(puzzle) for puzzle in puzzles]

