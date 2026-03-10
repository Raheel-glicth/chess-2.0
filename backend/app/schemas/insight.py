from datetime import datetime

from pydantic import BaseModel


class CoachingInsightRead(BaseModel):
    id: str
    user_id: str
    summary: str
    training_plan: str
    created_at: datetime

    model_config = {"from_attributes": True}

