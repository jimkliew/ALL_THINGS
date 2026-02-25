import uuid
from datetime import datetime

from pydantic import BaseModel

from app.models.project import ProjectStatus


class ProjectCreate(BaseModel):
    name: str
    agency: str | None = None
    contract_number: str | None = None
    contract_type: str | None = None
    platform: str | None = None
    status: ProjectStatus = ProjectStatus.ACTIVE


class ProjectUpdate(BaseModel):
    name: str | None = None
    agency: str | None = None
    contract_number: str | None = None
    contract_type: str | None = None
    platform: str | None = None
    status: ProjectStatus | None = None


class ProjectRead(BaseModel):
    id: uuid.UUID
    name: str
    agency: str | None = None
    contract_number: str | None = None
    contract_type: str | None = None
    platform: str | None = None
    status: ProjectStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
