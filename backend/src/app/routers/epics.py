import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import CurrentUser
from app.core.rbac import require_pm_or_above
from app.schemas.common import PaginatedResponse
from app.schemas.epic import EpicCreate, EpicRead, EpicUpdate
from app.services import epic_service

nested_router = APIRouter(prefix="/api/initiatives/{initiative_id}/epics", tags=["epics"])
router = APIRouter(prefix="/api/epics", tags=["epics"])


@nested_router.get("", response_model=PaginatedResponse[EpicRead])
async def list_initiative_epics(
    initiative_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
):
    items, total = await epic_service.list_epics(db, initiative_id, page, size)
    return PaginatedResponse(items=items, total=total, page=page, size=size)


@nested_router.post("", response_model=EpicRead, dependencies=[require_pm_or_above])
async def create_initiative_epic(
    initiative_id: uuid.UUID,
    body: EpicCreate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    body.initiative_id = initiative_id
    return await epic_service.create_epic(db, body)


@router.get("/{epic_id}", response_model=EpicRead)
async def get_epic(
    epic_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await epic_service.get_epic(db, epic_id)


@router.put("/{epic_id}", response_model=EpicRead, dependencies=[require_pm_or_above])
async def update_epic(
    epic_id: uuid.UUID,
    body: EpicUpdate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await epic_service.update_epic(db, epic_id, body)


@router.delete("/{epic_id}", status_code=204, dependencies=[require_pm_or_above])
async def delete_epic(
    epic_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await epic_service.delete_epic(db, epic_id)
