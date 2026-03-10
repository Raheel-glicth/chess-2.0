from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.game import Game
from app.models.user import User
from app.schemas.game import GameImportRequest, GameImportResponse, GameRead
from app.services.pgn_service import parse_pgn_bundle

router = APIRouter()


@router.post("/import", response_model=GameImportResponse)
def import_games(payload: GameImportRequest, db: Session = Depends(get_db)) -> GameImportResponse:
    parsed_games = parse_pgn_bundle(payload.pgn_text)
    if not parsed_games:
        raise HTTPException(status_code=400, detail="No valid PGN games found.")

    user = db.get(User, payload.user_id)
    if user is None:
        user = User(id=payload.user_id, display_name=payload.display_name)
        db.add(user)

    created_games: list[Game] = []
    for parsed in parsed_games:
        game = Game(
            user_id=user.id,
            white=parsed.white,
            black=parsed.black,
            result=parsed.result,
            eco=parsed.eco,
            opening=parsed.opening,
            pgn_text=parsed.pgn_text,
        )
        db.add(game)
        created_games.append(game)

    db.commit()
    for game in created_games:
        db.refresh(game)

    return GameImportResponse(imported=len(created_games), games=[GameRead.model_validate(game) for game in created_games])


@router.get("/{user_id}", response_model=list[GameRead])
def list_games(user_id: str, db: Session = Depends(get_db)) -> list[GameRead]:
    stmt = select(Game).where(Game.user_id == user_id).order_by(Game.created_at.desc())
    games = db.execute(stmt).scalars().all()
    return [GameRead.model_validate(game) for game in games]

