import uuid

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate


async def list_projects(
    db: AsyncSession, page: int = 1, size: int = 20
) -> tuple[list[Project], int]:
    offset = (page - 1) * size
    total_result = await db.execute(select(func.count(Project.id)))
    total = total_result.scalar_one()
    result = await db.execute(
        select(Project).order_by(Project.created_at.desc()).offset(offset).limit(size)
    )
    return list(result.scalars().all()), total


async def get_project(db: AsyncSession, project_id: uuid.UUID) -> Project:
    result = await db.execute(select(Project).where(Project.id == project_id))
    project = result.scalar_one_or_none()
    if project is None:
        raise NotFoundException("Project not found")
    return project


async def create_project(db: AsyncSession, data: ProjectCreate) -> Project:
    project = Project(**data.model_dump())
    db.add(project)
    await db.flush()
    return project


async def update_project(
    db: AsyncSession, project_id: uuid.UUID, data: ProjectUpdate
) -> Project:
    project = await get_project(db, project_id)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(project, field, value)
    await db.flush()
    return project


async def delete_project(db: AsyncSession, project_id: uuid.UUID) -> None:
    project = await get_project(db, project_id)
    await db.delete(project)
    await db.flush()
