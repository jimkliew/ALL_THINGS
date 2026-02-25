import uuid

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


async def list_tasks(
    db: AsyncSession, story_id: uuid.UUID | None = None, page: int = 1, size: int = 20
) -> tuple[list[Task], int]:
    q = select(Task)
    count_q = select(func.count(Task.id))
    if story_id:
        q = q.where(Task.story_id == story_id)
        count_q = count_q.where(Task.story_id == story_id)
    total = (await db.execute(count_q)).scalar_one()
    result = await db.execute(
        q.order_by(Task.created_at.desc()).offset((page - 1) * size).limit(size)
    )
    return list(result.scalars().all()), total


async def get_task(db: AsyncSession, task_id: uuid.UUID) -> Task:
    result = await db.execute(select(Task).where(Task.id == task_id))
    item = result.scalar_one_or_none()
    if item is None:
        raise NotFoundException("Task not found")
    return item


async def create_task(db: AsyncSession, data: TaskCreate) -> Task:
    item = Task(**data.model_dump(exclude_unset=True))
    db.add(item)
    await db.flush()
    return item


async def update_task(db: AsyncSession, task_id: uuid.UUID, data: TaskUpdate) -> Task:
    item = await get_task(db, task_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    await db.flush()
    return item


async def delete_task(db: AsyncSession, task_id: uuid.UUID) -> None:
    item = await get_task(db, task_id)
    await db.delete(item)
    await db.flush()
