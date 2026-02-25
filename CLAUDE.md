# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AI-powered project management platform for federal contracting operations. CLI (`mat`) + web dashboard managing ~15 projects across federal agencies, integrating with Jira and GitHub. See `PRD.md` for full requirements.

## Tech Stack

- **Backend**: Python 3.12+, FastAPI, SQLAlchemy (async with asyncpg), Alembic
- **Database**: PostgreSQL 16
- **CLI**: Python (Typer) + Rich
- **Frontend**: React 18 + Vite + TailwindCSS
- **AI**: Anthropic Claude API with tool use
- **Auth**: JWT (python-jose) + RBAC
- **Task Queue**: Celery + Redis
- **Dev Environment**: Docker Compose

## Architecture

Three-layer monorepo: backend API, CLI tool, and web frontend — all sharing the same REST API.

**Data hierarchy**: Project → Initiative → Epic → Story → Task (with Sprints as cross-cutting time boxes)

**Backend pattern**: Routers → Services → SQLAlchemy models. Async throughout.

**CLI binary**: `mat` — structured commands (`mat <resource> <action> [options]`) and natural language mode (`mat "show me blocked stories"`).

**Roles/RBAC**: Admin, Chief PM, Deputy PM, Developer, Federal Stakeholder — permissions scoped by role and project assignment.

## Development Commands

### Full stack (Docker)
```bash
docker compose up              # Start all services (postgres, redis, api, frontend)
docker compose up -d           # Detached mode
docker compose down            # Stop all services
docker compose logs -f api     # Follow API logs
```

### Backend (local dev)
```bash
cd backend
uv pip install -e ".[dev]"            # Install dependencies
uvicorn app.main:app --reload         # Run API server
python -m app.scripts.seed            # Seed dev data
alembic revision --autogenerate -m "desc"  # Create migration
alembic upgrade head                  # Apply migrations
```

### CLI
```bash
cd cli
pip install -e .                      # Install mat CLI
mat auth login                        # Login (default: MM / password)
mat project list                      # List projects
mat story create --epic <id> --title "..." # Create story
```

### Frontend
```bash
cd frontend
npm install                           # Install dependencies
npm run dev                           # Dev server on :3000
npm run build                         # Production build
```

## Default Credentials

- **Admin**: username `MM`, password `password`
- **Chief PM**: username `chief@example.com`, password `password`
- **Developer**: username `dev@example.com`, password `password`

## Key Patterns

- **DB sessions**: `get_db` dependency commits on success, rollbacks on error. Services call `flush()`, not `commit()`.
- **Primary keys**: UUID v4 throughout.
- **RBAC**: `RoleChecker` dependency on write endpoints. Project-scoped access via `user_project_assignments`.
- **Frontend state**: TanStack Query for server state, React Context for auth only.
- **API routes**: Dual mount — nested (`/api/projects/{id}/initiatives`) + standalone (`/api/initiatives/{id}`).
- **Auth**: Simple in-memory password store (dev only). Default user `MM` / `password` created on startup.
- **Static dashboard**: Single-page HTML dashboard served at `/` with full CRUD for all entities.
