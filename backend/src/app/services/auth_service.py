from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import UnauthorizedException
from app.core.security import create_access_token
from app.models.user import User, UserRole

# Simple in-memory password store — plain text, no hashing
PASSWORDS: dict[str, str] = {}


def set_password(email: str, password: str):
    PASSWORDS[email] = password


async def authenticate_user(db: AsyncSession, username: str, password: str) -> User:
    result = await db.execute(select(User).where(User.email == username))
    user = result.scalar_one_or_none()
    if user is None:
        raise UnauthorizedException("Invalid credentials")

    stored_pw = PASSWORDS.get(username)
    if stored_pw is None or stored_pw != password:
        raise UnauthorizedException("Invalid credentials")

    return user


async def ensure_default_user(db: AsyncSession) -> None:
    """Create default admin user MM / password if it doesn't exist."""
    result = await db.execute(select(User).where(User.email == "MM"))
    if result.scalar_one_or_none() is None:
        db.add(User(name="MM", email="MM", password_hash="n/a", role=UserRole.ADMIN))
        await db.flush()
    set_password("MM", "password")


def create_token_for_user(user: User) -> str:
    return create_access_token({"sub": str(user.id), "role": user.role.value})
