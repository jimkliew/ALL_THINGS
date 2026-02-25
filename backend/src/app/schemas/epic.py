import uuid
from datetime import date, datetime
from typing import Any

from pydantic import BaseModel

from app.models.epic import EpicStatus


class EpicCreate(BaseModel):
    initiative_id: uuid.UUID | None = None
    title: str
    description: str | None = None
    status: EpicStatus = EpicStatus.DRAFT
    owner_id: uuid.UUID | None = None
    definition_of_done: str | None = None
    kpis: Any | None = None
    acceptance_criteria: list[str] | None = None
    start_date: date | None = None
    target_date: date | None = None
    jira_epic_key: str | None = None


class EpicUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: EpicStatus | None = None
    owner_id: uuid.UUID | None = None
    definition_of_done: str | None = None
    kpis: Any | None = None
    acceptance_criteria: list[str] | None = None
    start_date: date | None = None
    target_date: date | None = None
    jira_epic_key: str | None = None


class EpicRead(BaseModel):
    id: uuid.UUID
    initiative_id: uuid.UUID
    title: str
    description: str | None = None
    status: EpicStatus
    owner_id: uuid.UUID | None = None
    definition_of_done: str | None = None
    kpis: Any | None = None
    acceptance_criteria: list[str] | None = None
    start_date: date | None = None
    target_date: date | None = None
    jira_epic_key: str | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
