# ALL THINGS

AI-powered project management platform for federal contracting operations. Manages projects across federal agencies with a full work hierarchy: **Project > Initiative > Epic > Story > Task**, plus Sprints as cross-cutting time boxes.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.12+, FastAPI, SQLAlchemy (async), Alembic |
| Database | PostgreSQL 16 |
| CLI | Python (Typer) + Rich |
| Frontend | React 18 + Vite + TailwindCSS |
| Auth | JWT + RBAC (5 roles) |
| Queue | Celery + Redis |

## Quick Start

### Option 1: Docker Compose (recommended)

```bash
cp .env.example .env
docker compose up
```

Services start at:
- **API + Dashboard**: http://localhost:8000
- **Frontend (React)**: http://localhost:3000

### Option 2: Local Development

**Prerequisites**: Python 3.12+, PostgreSQL running locally

```bash
# 1. Set up backend
cd backend
uv venv && source .venv/bin/activate
uv pip install -e ".[dev]"

# 2. Create a .env in backend/ (or project root)
echo 'DATABASE_URL=postgresql+asyncpg://YOUR_USER@localhost:5432/allthings' > .env

# 3. Create the database
createdb allthings

# 4. Run the server
cd src
uvicorn app.main:app --reload

# 5. (Optional) Seed sample data
python -m app.scripts.seed
```

Open http://localhost:8000 to see the dashboard.

## Default Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | `MM` | `password` |
| Chief PM | `chief@example.com` | `password` |
| Developer | `dev@example.com` | `password` |

The admin user `MM` is created automatically on startup. Other users are created by the seed script.

## Dashboard

The built-in web dashboard at `/` provides:
- Login with pre-filled credentials
- Full drill-down navigation: Projects > Initiatives > Epics > Stories > Tasks
- Create and delete items at every level
- Status badges, breadcrumbs, and step indicator

## CLI (`mat`)

```bash
cd cli
pip install -e .

mat auth login                          # Login
mat project list                        # List projects
mat initiative list                     # List initiatives
mat story create --epic <id> --title "New story"
mat task update <id> --status in_progress
```

## API

All endpoints under `/api/`. Requires `Authorization: Bearer <token>` header.

```
POST   /api/auth/login          # Get JWT token
GET    /api/auth/me             # Current user info

GET    /api/projects             # List projects
POST   /api/projects             # Create project
GET    /api/projects/:id         # Get project
DELETE /api/projects/:id         # Delete project

# Nested routes for all entities:
GET    /api/projects/:id/initiatives
POST   /api/projects/:id/initiatives
GET    /api/initiatives/:id/epics
POST   /api/initiatives/:id/epics
GET    /api/epics/:id/stories
POST   /api/epics/:id/stories
GET    /api/stories/:id/tasks
POST   /api/stories/:id/tasks

# Standalone routes:
GET/PUT/DELETE  /api/initiatives/:id
GET/PUT/DELETE  /api/epics/:id
GET/PUT/DELETE  /api/stories/:id
GET/PUT/DELETE  /api/tasks/:id

# Sprints:
GET    /api/projects/:id/sprints
POST   /api/projects/:id/sprints
GET/PUT/DELETE  /api/sprints/:id
```

## Project Structure

```
ALL_THINGS/
  backend/
    src/app/
      main.py              # FastAPI app factory
      config.py            # Pydantic settings (.env)
      core/                # DB, auth, RBAC, exceptions
      models/              # SQLAlchemy models (9 tables)
      schemas/             # Pydantic request/response schemas
      services/            # Business logic (async)
      routers/             # API endpoints
      scripts/seed.py      # Development seed data
      static/index.html    # Built-in dashboard
    migrations/            # Alembic migrations
  cli/
    src/mat/               # Typer CLI commands
  frontend/                # React + Vite + TailwindCSS
  docker-compose.yml
```

## RBAC Roles

| Role | Create Projects | Manage Work Items | View |
|------|:-:|:-:|:-:|
| Admin | Yes | Yes | Yes |
| Chief PM | Yes | Yes | Yes |
| Deputy PM | Yes | Yes | Yes |
| Developer | No | Yes | Yes |
| Federal Stakeholder | No | No | Yes |
