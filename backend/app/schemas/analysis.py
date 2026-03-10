from datetime import datetime

from pydantic import BaseModel


class MoveAnalysisRead(BaseModel):
    ply: int
    san: str
    fen: str
    eval_before: float
    eval_after: float
    cp_loss: float
    classification: str
    phase: str

    model_config = {"from_attributes": True}


class GameSummaryRead(BaseModel):
    game_id: str
    accuracy: float
    blunders: int
    mistakes: int
    inaccuracies: int
    opening_score: float
    middlegame_score: float
    endgame_score: float
    weakness_profile: str
    generated_at: datetime

    model_config = {"from_attributes": True}


class AnalysisResponse(BaseModel):
    summary: GameSummaryRead
    moves: list[MoveAnalysisRead]

