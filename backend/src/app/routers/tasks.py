import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import CurrentUser
from app.core.rbac import require_developer_or_above
from app.schemas.common import PaginatedResponse
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.services import task_service

nested_router = APIRouter(prefix="/api/stories/{story_id}/tasks", tags=["tasks"])
router = APIRouter(prefix="/api/tasks", tags=["tasks"])


@nested_router.get("", response_model=PaginatedResponse[TaskRead])
async def list_story_tasks(
    story_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
):
    items, total = await task_service.list_tasks(db, story_id, page, size)
    return PaginatedResponse(items=items, total=total, page=page, size=size)


@nested_router.post("", response_model=TaskRead, dependencies=[require_developer_or_above])
async def create_story_task(
    story_id: uuid.UUID,
    body: TaskCreate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    body.story_id = story_id
    return await task_service.create_task(db, body)


@router.get("/{task_id}", response_model=TaskRead)
async def get_task(
    task_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await task_service.get_task(db, task_id)


@router.put("/{task_id}", response_model=TaskRead, dependencies=[require_developer_or_above])
async def update_task(
    task_id: uuid.UUID,
    body: TaskUpdate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await task_service.update_task(db, task_id, body)


@router.delete("/{task_id}", status_code=204, dependencies=[require_developer_or_above])
async def delete_task(
    task_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await task_service.delete_task(db, task_id)
