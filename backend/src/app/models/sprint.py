import enum
from datetime import date

from sqlalchemy import Date, Enum, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class SprintStatus(str, enum.Enum):
    PLANNING = "planning"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Sprint(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "sprints"

    project_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"), index=True
    )
    name: Mapped[str] = mapped_column(String(255))
    goal: Mapped[str | None] = mapped_column(Text, nullable=True)
    start_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    end_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    status: Mapped[SprintStatus] = mapped_column(
        Enum(SprintStatus), default=SprintStatus.PLANNING
    )
    velocity: Mapped[int | None] = mapped_column(Integer, nullable=True)
    planned_points: Mapped[int | None] = mapped_column(Integer, nullable=True)
    completed_points: Mapped[int | None] = mapped_column(Integer, nullable=True)

    project = relationship("Project", back_populates="sprints")
    story_associations = relationship(
        "SprintStory", back_populates="sprint", cascade="all, delete-orphan"
    )
