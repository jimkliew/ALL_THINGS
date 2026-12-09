import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import CurrentUser
from app.core.rbac import require_pm_or_above
from app.schemas.common import PaginatedResponse
from app.schemas.sprint import (
    SprintCreate,
    SprintRead,
    SprintStoryAdd,
    SprintUpdate,
)
from app.services import sprint_service

nested_router = APIRouter(prefix="/api/projects/{project_id}/sprints", tags=["sprints"])
router = APIRouter(prefix="/api/sprints", tags=["sprints"])


@nested_router.get("", response_model=PaginatedResponse[SprintRead])
async def list_project_sprints(
    project_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
):
    items, total = await sprint_service.list_sprints(db, project_id, page, size)
    return PaginatedResponse(items=items, total=total, page=page, size=size)


@nested_router.post("", response_model=SprintRead, dependencies=[require_pm_or_above])
async def create_project_sprint(
    project_id: uuid.UUID,
    body: SprintCreate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    body.project_id = project_id
    return await sprint_service.create_sprint(db, body)


@router.get("/{sprint_id}", response_model=SprintRead)
async def get_sprint(
    sprint_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await sprint_service.get_sprint(db, sprint_id)


@router.put("/{sprint_id}", response_model=SprintRead, dependencies=[require_pm_or_above])
async def update_sprint(
    sprint_id: uuid.UUID,
    body: SprintUpdate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await sprint_service.update_sprint(db, sprint_id, body)


@router.delete("/{sprint_id}", status_code=204, dependencies=[require_pm_or_above])
async def delete_sprint(
    sprint_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await sprint_service.delete_sprint(db, sprint_id)


@router.post("/{sprint_id}/stories", status_code=201, dependencies=[require_pm_or_above])
async def add_story_to_sprint(
    sprint_id: uuid.UUID,
    body: SprintStoryAdd,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await sprint_service.add_story_to_sprint(db, sprint_id, body.story_id)
    return {"status": "added"}


@router.delete("/{sprint_id}/stories/{story_id}", status_code=204, dependencies=[require_pm_or_above])
async def remove_story_from_sprint(
    sprint_id: uuid.UUID,
    story_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await sprint_service.remove_story_from_sprint(db, sprint_id, story_id)
