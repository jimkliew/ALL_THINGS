import uuid

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import BadRequestException, NotFoundException
from app.models.sprint import Sprint
from app.models.sprint_story import SprintStory
from app.schemas.sprint import SprintCreate, SprintUpdate


async def list_sprints(
    db: AsyncSession, project_id: uuid.UUID | None = None, page: int = 1, size: int = 20
) -> tuple[list[Sprint], int]:
    q = select(Sprint)
    count_q = select(func.count(Sprint.id))
    if project_id:
        q = q.where(Sprint.project_id == project_id)
        count_q = count_q.where(Sprint.project_id == project_id)
    total = (await db.execute(count_q)).scalar_one()
    result = await db.execute(
        q.order_by(Sprint.created_at.desc()).offset((page - 1) * size).limit(size)
    )
    return list(result.scalars().all()), total


async def get_sprint(db: AsyncSession, sprint_id: uuid.UUID) -> Sprint:
    result = await db.execute(select(Sprint).where(Sprint.id == sprint_id))
    item = result.scalar_one_or_none()
    if item is None:
        raise NotFoundException("Sprint not found")
    return item


async def create_sprint(db: AsyncSession, data: SprintCreate) -> Sprint:
    item = Sprint(**data.model_dump(exclude_unset=True))
    db.add(item)
    await db.flush()
    return item


async def update_sprint(db: AsyncSession, sprint_id: uuid.UUID, data: SprintUpdate) -> Sprint:
    item = await get_sprint(db, sprint_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    await db.flush()
    return item


async def delete_sprint(db: AsyncSession, sprint_id: uuid.UUID) -> None:
    item = await get_sprint(db, sprint_id)
    await db.delete(item)
    await db.flush()


async def add_story_to_sprint(
    db: AsyncSession, sprint_id: uuid.UUID, story_id: uuid.UUID
) -> SprintStory:
    # Check for existing assignment
    result = await db.execute(
        select(SprintStory).where(
            SprintStory.sprint_id == sprint_id, SprintStory.story_id == story_id
        )
    )
    if result.scalar_one_or_none() is not None:
        raise BadRequestException("Story already in sprint")
    link = SprintStory(sprint_id=sprint_id, story_id=story_id)
    db.add(link)
    await db.flush()
    return link


async def remove_story_from_sprint(
    db: AsyncSession, sprint_id: uuid.UUID, story_id: uuid.UUID
) -> None:
    result = await db.execute(
        select(SprintStory).where(
            SprintStory.sprint_id == sprint_id, SprintStory.story_id == story_id
        )
    )
    link = result.scalar_one_or_none()
    if link is None:
        raise NotFoundException("Story not in sprint")
    await db.delete(link)
    await db.flush()
