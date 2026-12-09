from pathlib import Path

from pydantic_settings import BaseSettings

# Find .env: check backend/, then project root, then cwd
_this_dir = Path(__file__).resolve().parent  # src/app/
_backend_dir = _this_dir.parent.parent       # backend/
_project_root = _backend_dir.parent          # ALL_THINGS/

_env_file = None
for candidate in [_backend_dir / ".env", _project_root / ".env", Path(".env")]:
    if candidate.exists():
        _env_file = str(candidate)
        break


class Settings(BaseSettings):
    model_config = {"env_file": _env_file, "extra": "ignore"}

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://localhost:5432/allthings"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # Auth
    SECRET_KEY: str = "change-me-in-production-use-openssl-rand-hex-32"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 480
    ALGORITHM: str = "HS256"

    # API
    API_HOST: str = "127.0.0.1"  # set to 0.0.0.0 via env inside containers
    API_PORT: int = 8000
    DEBUG: bool = True


settings = Settings()
