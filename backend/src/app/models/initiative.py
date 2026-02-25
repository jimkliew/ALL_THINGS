import enum
from datetime import date

from sqlalchemy import String, Text, Enum, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin, TimestampMixin


class InitiativeStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    ON_HOLD = "on_hold"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Initiative(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "initiatives"

    project_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"), index=True
    )
    title: Mapped[str] = mapped_column(String(500))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    contract_reference: Mapped[str | None] = mapped_column(String(255), nullable=True)
    agency: Mapped[str | None] = mapped_column(String(255), nullable=True)
    status: Mapped[InitiativeStatus] = mapped_column(
        Enum(InitiativeStatus), default=InitiativeStatus.DRAFT
    )
    owner_id: Mapped["UUID | None"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    kpis: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    definition_of_done: Mapped[str | None] = mapped_column(Text, nullable=True)
    start_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    target_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    project = relationship("Project", back_populates="initiatives")
    owner = relationship("User", foreign_keys=[owner_id])
    epics = relationship("Epic", back_populates="initiative", cascade="all, delete-orphan")
