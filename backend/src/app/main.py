from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from app.core.database import async_session, engine
from app.models import Base
from app.routers import auth, projects, initiatives, epics, stories, tasks, sprints


@asynccontextmanager
async def lifespan(application: FastAPI):
    # Create tables and default user on startup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with async_session() as session:
        from app.services.auth_service import ensure_default_user
        await ensure_default_user(session)
        await session.commit()
    yield


def create_app() -> FastAPI:
    application = FastAPI(
        title="ALL THINGS",
        description="AI-powered federal project management platform",
        version="0.1.0",
        lifespan=lifespan,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(auth.router)
    application.include_router(projects.router)
    application.include_router(initiatives.nested_router)
    application.include_router(initiatives.router)
    application.include_router(epics.nested_router)
    application.include_router(epics.router)
    application.include_router(stories.nested_router)
    application.include_router(stories.router)
    application.include_router(tasks.nested_router)
    application.include_router(tasks.router)
    application.include_router(sprints.nested_router)
    application.include_router(sprints.router)

    @application.get("/health")
    async def health_check():
        return {"status": "ok"}

    _static = Path(__file__).parent / "static"

    @application.get("/")
    async def index():
        return FileResponse(_static / "index.html")

    return application


app = create_app()
