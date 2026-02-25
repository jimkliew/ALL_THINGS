import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import CurrentUser
from app.core.rbac import require_pm_or_above
from app.schemas.common import PaginatedResponse
from app.schemas.initiative import InitiativeCreate, InitiativeRead, InitiativeUpdate
from app.services import initiative_service

# Nested under projects
nested_router = APIRouter(prefix="/api/projects/{project_id}/initiatives", tags=["initiatives"])
# Standalone
router = APIRouter(prefix="/api/initiatives", tags=["initiatives"])


@nested_router.get("", response_model=PaginatedResponse[InitiativeRead])
async def list_project_initiatives(
    project_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
):
    items, total = await initiative_service.list_initiatives(db, project_id, page, size)
    return PaginatedResponse(items=items, total=total, page=page, size=size)


@nested_router.post("", response_model=InitiativeRead, dependencies=[require_pm_or_above])
async def create_project_initiative(
    project_id: uuid.UUID,
    body: InitiativeCreate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    body.project_id = project_id
    return await initiative_service.create_initiative(db, body)


@router.get("/{initiative_id}", response_model=InitiativeRead)
async def get_initiative(
    initiative_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await initiative_service.get_initiative(db, initiative_id)


@router.put("/{initiative_id}", response_model=InitiativeRead, dependencies=[require_pm_or_above])
async def update_initiative(
    initiative_id: uuid.UUID,
    body: InitiativeUpdate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await initiative_service.update_initiative(db, initiative_id, body)


@router.delete("/{initiative_id}", status_code=204, dependencies=[require_pm_or_above])
async def delete_initiative(
    initiative_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await initiative_service.delete_initiative(db, initiative_id)
