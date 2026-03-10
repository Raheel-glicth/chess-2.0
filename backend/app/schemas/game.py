from datetime import datetime

from pydantic import BaseModel, Field


class GameImportRequest(BaseModel):
    user_id: str = Field(..., description="Stable user identifier from auth system")
    display_name: str = Field(default="Grandmaster")
    pgn_text: str = Field(..., min_length=20)


class GameRead(BaseModel):
    id: str
    user_id: str
    white: str
    black: str
    result: str
    eco: str
    opening: str
    created_at: datetime

    model_config = {"from_attributes": True}


class GameImportResponse(BaseModel):
    imported: int
    games: list[GameRead]

