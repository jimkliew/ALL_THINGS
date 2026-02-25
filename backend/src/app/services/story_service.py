import uuid

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.story import Story
from app.schemas.story import StoryCreate, StoryUpdate


async def list_stories(
    db: AsyncSession, epic_id: uuid.UUID | None = None, page: int = 1, size: int = 20
) -> tuple[list[Story], int]:
    q = select(Story)
    count_q = select(func.count(Story.id))
    if epic_id:
        q = q.where(Story.epic_id == epic_id)
        count_q = count_q.where(Story.epic_id == epic_id)
    total = (await db.execute(count_q)).scalar_one()
    result = await db.execute(
        q.order_by(Story.created_at.desc()).offset((page - 1) * size).limit(size)
    )
    return list(result.scalars().all()), total


async def get_story(db: AsyncSession, story_id: uuid.UUID) -> Story:
    result = await db.execute(select(Story).where(Story.id == story_id))
    item = result.scalar_one_or_none()
    if item is None:
        raise NotFoundException("Story not found")
    return item


async def create_story(db: AsyncSession, data: StoryCreate) -> Story:
    item = Story(**data.model_dump(exclude_unset=True))
    db.add(item)
    await db.flush()
    return item


async def update_story(db: AsyncSession, story_id: uuid.UUID, data: StoryUpdate) -> Story:
    item = await get_story(db, story_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    await db.flush()
    return item


async def delete_story(db: AsyncSession, story_id: uuid.UUID) -> None:
    item = await get_story(db, story_id)
    await db.delete(item)
    await db.flush()
