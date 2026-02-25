import uuid
from datetime import date, datetime

from pydantic import BaseModel

from app.models.sprint import SprintStatus


class SprintCreate(BaseModel):
    project_id: uuid.UUID | None = None
    name: str
    goal: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: SprintStatus = SprintStatus.PLANNING
    planned_points: int | None = None


class SprintUpdate(BaseModel):
    name: str | None = None
    goal: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: SprintStatus | None = None
    velocity: int | None = None
    planned_points: int | None = None
    completed_points: int | None = None


class SprintRead(BaseModel):
    id: uuid.UUID
    project_id: uuid.UUID
    name: str
    goal: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: SprintStatus
    velocity: int | None = None
    planned_points: int | None = None
    completed_points: int | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class SprintStoryAdd(BaseModel):
    story_id: uuid.UUID


class SprintStoryRemove(BaseModel):
    story_id: uuid.UUID
