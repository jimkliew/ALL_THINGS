import enum

from sqlalchemy import String, Text, Enum, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin, TimestampMixin


class StoryStatus(str, enum.Enum):
    BACKLOG = "backlog"
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    IN_REVIEW = "in_review"
    DONE = "done"


class StoryPriority(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Story(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "stories"

    epic_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("epics.id", ondelete="CASCADE"), index=True
    )
    title: Mapped[str] = mapped_column(String(500))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    acceptance_criteria: Mapped[list | None] = mapped_column(JSONB, nullable=True)
    story_points: Mapped[int | None] = mapped_column(Integer, nullable=True)
    definition_of_done: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[StoryStatus] = mapped_column(
        Enum(StoryStatus), default=StoryStatus.BACKLOG
    )
    assignee_id: Mapped["UUID | None"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    priority: Mapped[StoryPriority] = mapped_column(
        Enum(StoryPriority), default=StoryPriority.MEDIUM
    )
    jira_issue_key: Mapped[str | None] = mapped_column(String(50), nullable=True)
    github_pr_urls: Mapped[list | None] = mapped_column(JSONB, nullable=True)

    epic = relationship("Epic", back_populates="stories")
    assignee = relationship("User", foreign_keys=[assignee_id])
    tasks = relationship("Task", back_populates="story", cascade="all, delete-orphan")
    sprint_associations = relationship(
        "SprintStory", back_populates="story", cascade="all, delete-orphan"
    )
