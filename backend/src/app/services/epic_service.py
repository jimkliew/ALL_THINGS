import uuid

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.epic import Epic
from app.schemas.epic import EpicCreate, EpicUpdate


async def list_epics(
    db: AsyncSession, initiative_id: uuid.UUID | None = None, page: int = 1, size: int = 20
) -> tuple[list[Epic], int]:
    q = select(Epic)
    count_q = select(func.count(Epic.id))
    if initiative_id:
        q = q.where(Epic.initiative_id == initiative_id)
        count_q = count_q.where(Epic.initiative_id == initiative_id)
    total = (await db.execute(count_q)).scalar_one()
    result = await db.execute(
        q.order_by(Epic.created_at.desc()).offset((page - 1) * size).limit(size)
    )
    return list(result.scalars().all()), total


async def get_epic(db: AsyncSession, epic_id: uuid.UUID) -> Epic:
    result = await db.execute(select(Epic).where(Epic.id == epic_id))
    item = result.scalar_one_or_none()
    if item is None:
        raise NotFoundException("Epic not found")
    return item


async def create_epic(db: AsyncSession, data: EpicCreate) -> Epic:
    item = Epic(**data.model_dump(exclude_unset=True))
    db.add(item)
    await db.flush()
    return item


async def update_epic(db: AsyncSession, epic_id: uuid.UUID, data: EpicUpdate) -> Epic:
    item = await get_epic(db, epic_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    await db.flush()
    return item


async def delete_epic(db: AsyncSession, epic_id: uuid.UUID) -> None:
    item = await get_epic(db, epic_id)
    await db.delete(item)
    await db.flush()
