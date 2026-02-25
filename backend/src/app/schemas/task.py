import uuid
from datetime import datetime
from decimal import Decimal
from typing import Any

from pydantic import BaseModel

from app.models.task import TaskStatus


class TaskCreate(BaseModel):
    story_id: uuid.UUID | None = None
    title: str
    description: str | None = None
    status: TaskStatus = TaskStatus.TODO
    assignee_id: uuid.UUID | None = None
    estimated_hours: Decimal | None = None
    actual_hours: Decimal | None = None
    blocked_by: list[str] | None = None
    github_branch: str | None = None


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TaskStatus | None = None
    assignee_id: uuid.UUID | None = None
    estimated_hours: Decimal | None = None
    actual_hours: Decimal | None = None
    blocked_by: list[str] | None = None
    github_branch: str | None = None


class TaskRead(BaseModel):
    id: uuid.UUID
    story_id: uuid.UUID
    title: str
    description: str | None = None
    status: TaskStatus
    assignee_id: uuid.UUID | None = None
    estimated_hours: Decimal | None = None
    actual_hours: Decimal | None = None
    blocked_by: list[str] | None = None
    github_branch: str | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
