from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDMixin


class SprintStory(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "sprint_stories"

    sprint_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("sprints.id", ondelete="CASCADE"), index=True
    )
    story_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("stories.id", ondelete="CASCADE"), index=True
    )

    sprint = relationship("Sprint", back_populates="story_associations")
    story = relationship("Story", back_populates="sprint_associations")
