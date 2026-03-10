from datetime import datetime

from pydantic import BaseModel


class PuzzleRead(BaseModel):
    id: str
    source_game_id: str
    fen: str
    side_to_move: str
    best_move: str
    theme: str
    difficulty: str
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}

