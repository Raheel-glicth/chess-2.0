from pydantic import BaseModel


class WeeklyPoint(BaseModel):
    week: str
    accuracy: float


class UserAnalyticsResponse(BaseModel):
    games_analyzed: int
    average_accuracy: float
    average_blunders: float
    weakest_phase: str
    trend: list[WeeklyPoint]

