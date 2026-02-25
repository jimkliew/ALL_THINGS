import enum
from datetime import date

from sqlalchemy import String, Text, Enum, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin, TimestampMixin


class EpicStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    ON_HOLD = "on_hold"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Epic(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "epics"

    initiative_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("initiatives.id", ondelete="CASCADE"), index=True
    )
    title: Mapped[str] = mapped_column(String(500))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[EpicStatus] = mapped_column(
        Enum(EpicStatus), default=EpicStatus.DRAFT
    )
    owner_id: Mapped["UUID | None"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    definition_of_done: Mapped[str | None] = mapped_column(Text, nullable=True)
    kpis: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    acceptance_criteria: Mapped[list | None] = mapped_column(JSONB, nullable=True)
    start_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    target_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    jira_epic_key: Mapped[str | None] = mapped_column(String(50), nullable=True)

    initiative = relationship("Initiative", back_populates="epics")
    owner = relationship("User", foreign_keys=[owner_id])
    stories = relationship("Story", back_populates="epic", cascade="all, delete-orphan")
