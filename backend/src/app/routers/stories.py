import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import CurrentUser
from app.core.rbac import require_developer_or_above
from app.schemas.common import PaginatedResponse
from app.schemas.story import StoryCreate, StoryRead, StoryUpdate
from app.services import story_service

nested_router = APIRouter(prefix="/api/epics/{epic_id}/stories", tags=["stories"])
router = APIRouter(prefix="/api/stories", tags=["stories"])


@nested_router.get("", response_model=PaginatedResponse[StoryRead])
async def list_epic_stories(
    epic_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
):
    items, total = await story_service.list_stories(db, epic_id, page, size)
    return PaginatedResponse(items=items, total=total, page=page, size=size)


@nested_router.post("", response_model=StoryRead, dependencies=[require_developer_or_above])
async def create_epic_story(
    epic_id: uuid.UUID,
    body: StoryCreate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    body.epic_id = epic_id
    return await story_service.create_story(db, body)


@router.get("/{story_id}", response_model=StoryRead)
async def get_story(
    story_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await story_service.get_story(db, story_id)


@router.put("/{story_id}", response_model=StoryRead, dependencies=[require_developer_or_above])
async def update_story(
    story_id: uuid.UUID,
    body: StoryUpdate,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    return await story_service.update_story(db, story_id, body)


@router.delete("/{story_id}", status_code=204, dependencies=[require_developer_or_above])
async def delete_story(
    story_id: uuid.UUID,
    current_user: CurrentUser,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    await story_service.delete_story(db, story_id)
