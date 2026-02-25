import enum
from decimal import Decimal

from sqlalchemy import String, Text, Enum, Numeric, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin, TimestampMixin


class TaskStatus(str, enum.Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    IN_REVIEW = "in_review"
    DONE = "done"
    BLOCKED = "blocked"


class Task(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "tasks"

    story_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("stories.id", ondelete="CASCADE"), index=True
    )
    title: Mapped[str] = mapped_column(String(500))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[TaskStatus] = mapped_column(
        Enum(TaskStatus), default=TaskStatus.TODO
    )
    assignee_id: Mapped["UUID | None"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    estimated_hours: Mapped[Decimal | None] = mapped_column(
        Numeric(6, 2), nullable=True
    )
    actual_hours: Mapped[Decimal | None] = mapped_column(
        Numeric(6, 2), nullable=True
    )
    blocked_by: Mapped[list | None] = mapped_column(JSONB, nullable=True)
    github_branch: Mapped[str | None] = mapped_column(String(255), nullable=True)

    story = relationship("Story", back_populates="tasks")
    assignee = relationship("User", foreign_keys=[assignee_id])
