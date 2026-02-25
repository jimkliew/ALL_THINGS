from sqlalchemy import ForeignKey, String, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin, TimestampMixin
from app.models.user import UserRole


class UserProjectAssignment(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "user_project_assignments"

    user_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True
    )
    project_id: Mapped["UUID"] = mapped_column(
        UUID(as_uuid=True), ForeignKey("projects.id", ondelete="CASCADE"), index=True
    )
    role_override: Mapped[UserRole | None] = mapped_column(
        Enum(UserRole), nullable=True
    )

    user = relationship("User", back_populates="project_assignments")
    project = relationship("Project", back_populates="user_assignments")
