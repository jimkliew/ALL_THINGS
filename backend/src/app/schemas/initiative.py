import uuid
from datetime import date, datetime
from typing import Any

from pydantic import BaseModel

from app.models.initiative import InitiativeStatus


class InitiativeCreate(BaseModel):
    project_id: uuid.UUID | None = None  # Set from path param if nested
    title: str
    description: str | None = None
    contract_reference: str | None = None
    agency: str | None = None
    status: InitiativeStatus = InitiativeStatus.DRAFT
    owner_id: uuid.UUID | None = None
    kpis: Any | None = None
    definition_of_done: str | None = None
    start_date: date | None = None
    target_date: date | None = None


class InitiativeUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    contract_reference: str | None = None
    agency: str | None = None
    status: InitiativeStatus | None = None
    owner_id: uuid.UUID | None = None
    kpis: Any | None = None
    definition_of_done: str | None = None
    start_date: date | None = None
    target_date: date | None = None


class InitiativeRead(BaseModel):
    id: uuid.UUID
    project_id: uuid.UUID
    title: str
    description: str | None = None
    contract_reference: str | None = None
    agency: str | None = None
    status: InitiativeStatus
    owner_id: uuid.UUID | None = None
    kpis: Any | None = None
    definition_of_done: str | None = None
    start_date: date | None = None
    target_date: date | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
