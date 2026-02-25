import uuid

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.initiative import Initiative
from app.schemas.initiative import InitiativeCreate, InitiativeUpdate


async def list_initiatives(
    db: AsyncSession, project_id: uuid.UUID | None = None, page: int = 1, size: int = 20
) -> tuple[list[Initiative], int]:
    q = select(Initiative)
    count_q = select(func.count(Initiative.id))
    if project_id:
        q = q.where(Initiative.project_id == project_id)
        count_q = count_q.where(Initiative.project_id == project_id)
    total = (await db.execute(count_q)).scalar_one()
    result = await db.execute(
        q.order_by(Initiative.created_at.desc()).offset((page - 1) * size).limit(size)
    )
    return list(result.scalars().all()), total


async def get_initiative(db: AsyncSession, initiative_id: uuid.UUID) -> Initiative:
    result = await db.execute(select(Initiative).where(Initiative.id == initiative_id))
    item = result.scalar_one_or_none()
    if item is None:
        raise NotFoundException("Initiative not found")
    return item


async def create_initiative(db: AsyncSession, data: InitiativeCreate) -> Initiative:
    item = Initiative(**data.model_dump(exclude_unset=True))
    db.add(item)
    await db.flush()
    return item


async def update_initiative(
    db: AsyncSession, initiative_id: uuid.UUID, data: InitiativeUpdate
) -> Initiative:
    item = await get_initiative(db, initiative_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    await db.flush()
    return item


async def delete_initiative(db: AsyncSession, initiative_id: uuid.UUID) -> None:
    item = await get_initiative(db, initiative_id)
    await db.delete(item)
    await db.flush()
