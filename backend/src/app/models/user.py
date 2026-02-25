import enum

from sqlalchemy import String, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, UUIDMixin, TimestampMixin


class UserRole(str, enum.Enum):
    ADMIN = "admin"
    CHIEF_PM = "chief_pm"
    DEPUTY_PM = "deputy_pm"
    DEVELOPER = "developer"
    FEDERAL_STAKEHOLDER = "federal_stakeholder"


class User(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "users"

    name: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.DEVELOPER)
    agency: Mapped[str | None] = mapped_column(String(255), nullable=True)

    project_assignments = relationship(
        "UserProjectAssignment", back_populates="user", cascade="all, delete-orphan"
    )
