# [PRODUCT_NAME] — Product Requirements Document

## AI Agentic Project Management Platform

**Version:** 1.0  
**Date:** February 25, 2026  
**Author:** [COMPANY_NAME]  
**Status:** Draft

---

## 1. Executive Summary

[PRODUCT_NAME] is an AI-powered project management platform built for [COMPANY_NAME]'s federal contracting operations. It provides a CLI + web dashboard interface that manages ~15 active projects across multiple federal agencies, integrating with Jira and GitHub to provide AI-assisted project orchestration, automated story generation, risk detection, and federal approval chain management.

The platform is developer-first, reducing the overhead of federal PM processes so engineers can focus on building. AI starts in an assistive role (humans decide) and evolves toward configurable autonomy per project/task type.

---

## 2. Problem Statement

[COMPANY_NAME] manages ~15 concurrent federal projects across multiple agencies, platforms, and teams. The Chief PM ([CHIEF_PM]) must orchestrate work across deputy PMs, developers, and federal stakeholders — each with different tools, processes, and approval requirements. Current challenges:

- **Fragmented tooling:** Projects run on different Jira instances and GitHub orgs with no single pane of glass
- **Manual story decomposition:** Breaking epics into user stories with acceptance criteria, story points, and definition of done is time-consuming and inconsistent
- **Risk visibility gaps:** Sprint velocity drops, blocked tickets, and resource conflicts surface too late
- **Federal approval overhead:** Every directive action resulting in billing requires federal sign-off, but the approval chain is tracked informally
- **Context switching:** Developers lose productivity navigating PM bureaucracy instead of writing code

---

## 3. Users & Roles

| Role | Description | Permissions |
|------|-------------|-------------|
| **Admin** | Platform owners ([ADMIN_1] & [CHIEF_PM]) | Full CRUD, system config, user management, all projects |
| **Chief PM** | [CHIEF_PM] — portfolio-level orchestration | Full CRUD on all projects, approval routing, reporting |
| **Deputy PM** | Per-project or per-agency PM leads | Full CRUD on assigned projects, escalation to Chief PM |
| **Developer** | Engineers working on project tasks | CRUD on assigned stories/tasks, status updates, CLI-first workflow |
| **Federal Stakeholder** | COR/COTR/CO at federal agencies | Read-only views + approval/sign-off on billable actions |

---

## 4. Data Model

### 4.1 Work Hierarchy

```
Initiative
  └── Epic
        └── Story
              └── Task
```

**Initiative** — Highest level. Spans multiple epics. Tied to a contract/task order. Contains KPIs and definition of done at the strategic level.

- Fields: `id`, `title`, `description`, `contract_reference`, `agency`, `status`, `owner`, `kpis[]`, `definition_of_done`, `start_date`, `target_date`, `created_at`, `updated_at`

**Epic** — Collection of end goals and outcomes. Maps to a capability or deliverable.

- Fields: `id`, `initiative_id`, `title`, `description`, `status`, `owner`, `definition_of_done`, `kpis[]`, `acceptance_criteria`, `start_date`, `target_date`, `jira_epic_key`, `created_at`, `updated_at`
- Example: "Establish Identity and Access Management for [PLATFORM_NAME]"

**Story** — User story within an epic. Sized for 2-3 week sprints. This is the primary unit of work.

- Fields: `id`, `epic_id`, `title`, `description`, `acceptance_criteria[]`, `story_points`, `definition_of_done`, `status`, `assignee`, `sprint_id`, `priority`, `jira_issue_key`, `github_pr_urls[]`, `created_at`, `updated_at`

**Task** — Atomic unit of work within a story. Directly actionable by a developer.

- Fields: `id`, `story_id`, `title`, `description`, `status`, `assignee`, `estimated_hours`, `actual_hours`, `blocked_by[]`, `github_branch`, `created_at`, `updated_at`

### 4.2 Supporting Entities

**Project** — Container for initiatives. Maps to a federal contract or task order.

- Fields: `id`, `name`, `agency`, `contract_number`, `contract_type`, `platform` (which Jira/GitHub instance), `chief_pm`, `deputy_pm`, `federal_stakeholders[]`, `status`, `created_at`, `updated_at`

**Sprint** — Time-boxed iteration (2-3 weeks).

- Fields: `id`, `project_id`, `name`, `start_date`, `end_date`, `goal`, `status`, `velocity`, `planned_points`, `completed_points`

**Approval** — Federal sign-off record for billable directive actions.

- Fields: `id`, `entity_type` (initiative/epic/story), `entity_id`, `action_description`, `billing_impact`, `requested_by`, `approval_chain[]`, `status` (pending/approved/rejected), `requested_at`, `resolved_at`, `notes`

**ApprovalChainStep** — Individual step in the approval workflow.

- Fields: `id`, `approval_id`, `approver_role` (COR/COTR/CO), `approver_user_id`, `status`, `decision_at`, `notes`

**User** — Platform user with role and project assignments.

- Fields: `id`, `name`, `email`, `role`, `assigned_projects[]`, `agency` (for federal stakeholders), `created_at`

**RiskAlert** — AI-generated risk detection.

- Fields: `id`, `project_id`, `entity_type`, `entity_id`, `risk_type`, `severity` (low/medium/high/critical), `description`, `recommended_action`, `status` (open/acknowledged/resolved), `created_at`, `resolved_at`

---

## 5. Core Features

### 5.1 Work Hierarchy Management (Full CRUD)

Both CLI and web dashboard support full create, read, update, delete operations on all work items.

**CLI Examples:**

```bash
# Structured commands
mat project list
mat initiative create --project agency-alpha --title "Enterprise Data Management"
mat epic create --initiative EDM-001 --title "Establish IAM for [PLATFORM_NAME]"
mat story list --epic IAM-001 --status in-progress
mat task update TSK-042 --status done --actual-hours 4

# Natural language
mat "show me all blocked stories on the Agency Alpha project"
mat "what's the velocity trend for the last 3 sprints on Agency Beta?"
mat "create an epic for SOC integration under the [PLATFORM_NAME] initiative"
```

**Web Dashboard:**

- Portfolio view: all 15 projects at a glance with health indicators
- Project drill-down: initiative → epic → story → task hierarchy
- Kanban board view per sprint
- Gantt/timeline view per initiative
- Inline editing on all fields
- Drag-and-drop for sprint planning

### 5.2 AI Story Generation

Given an epic description, the AI agent generates user stories with:

- **Story title and description** in proper user story format ("As a [role], I want [goal], so that [benefit]")
- **Acceptance criteria** — specific, testable conditions
- **Story point estimates** — based on complexity patterns from historical data
- **Definition of done** — measurable completion criteria
- **Suggested task breakdown** — atomic tasks within each story

**Workflow:**

1. User creates or selects an epic
2. User invokes: `mat generate stories --epic IAM-001` or clicks "Generate Stories" in dashboard
3. AI analyzes epic description, initiative context, and historical patterns
4. AI generates draft stories (3-8 per epic depending on scope)
5. User reviews, edits, approves, or regenerates
6. Approved stories are created in the platform and optionally synced to Jira

**Example:**

Input epic: "Establish Identity and Access Management for [PLATFORM_NAME]"

Generated stories might include:
- "As a platform admin, I want to configure SSO integration with the enterprise identity provider, so that users can authenticate with their agency credentials"
- "As a SOC analyst, I want IAM audit logs forwarded to the SIEM, so that identity events are monitored in real-time"
- "As a service desk operator, I want a self-service password reset workflow, so that routine IAM requests don't require manual intervention"

Each with full acceptance criteria, story points (e.g., 5, 8, 3), and definition of done.

### 5.3 Risk Detection & Escalation

The AI agent continuously monitors project health and generates alerts for:

| Risk Signal | Detection Logic | Severity |
|-------------|----------------|----------|
| **Sprint velocity drop** | Current sprint pace < 70% of 3-sprint rolling average | Medium → High |
| **Blocked tickets exceeding threshold** | > 20% of sprint stories blocked for > 48 hours | High |
| **Missed deadlines / slipping milestones** | Epic/initiative target date at risk based on current velocity | High → Critical |
| **Resource gaps / over-allocation** | Developer assigned > 1.5x average story points, or unassigned stories in active sprint | Medium |

**Alert routing:**

- Developer-level risks → Deputy PM
- Project-level risks → Chief PM ([CHIEF_PM])
- Portfolio-level risks → Admin ([ADMIN_1] & [CHIEF_PM])
- Billable impact risks → Federal stakeholder (for awareness)

**CLI:**

```bash
mat risks --project agency-alpha
mat risks --severity high --status open
mat "what are the biggest risks across all projects right now?"
```

**Dashboard:**

- Risk panel on portfolio view with severity badges
- Risk timeline showing when risks were detected and resolved
- Drill-down from risk to the specific story/epic/initiative

### 5.4 Federal Approval Chain

Every directive action that results in billing must be signed off by the federal stakeholder. The platform models the full approval workflow.

**Approval triggers:**

- New initiative or epic creation (scope change)
- Sprint commitment exceeding budget threshold
- Resource allocation changes affecting cost
- Any action tagged as "billable directive" by PM

**Approval workflow:**

1. PM creates an approval request, specifying the action, billing impact, and justification
2. Request enters the approval chain (configurable per project, typically COR → COTR → CO)
3. Each approver receives notification (email + dashboard + CLI alert)
4. Approver can: approve, reject (with notes), or request more information
5. Upon full approval, the action is unblocked and logged
6. Rejection triggers notification back to PM with feedback

**CLI:**

```bash
mat approval request --epic IAM-001 --action "Add 2 developers for sprint 7" --cost "$24,000"
mat approval list --status pending
mat approval approve APR-003 --notes "Approved per 2/20 meeting"

# Natural language
mat "what approvals are waiting on the COR?"
```

**Dashboard:**

- Approval queue per federal stakeholder (read-only + approve/reject)
- Approval history and audit trail
- Status badges on epics/initiatives showing approval state

### 5.5 Jira Integration (Bidirectional Sync)

**V1 Scope:** Multi-instance support (different Jira instances per project/agency).

**Sync mapping:**

| [PRODUCT_NAME] | Jira |
|----------------|------|
| Initiative | Label/component grouping |
| Epic | Epic |
| Story | Story/Task |
| Task | Sub-task |
| Sprint | Sprint |

**Capabilities:**

- Pull existing Jira data into the platform on project setup
- Push new stories/tasks created in the platform to Jira
- Bidirectional status sync (configurable sync interval or webhook-based)
- Conflict resolution: platform is source of truth for approvals/KPIs; Jira is source of truth for developer status updates

**Configuration per project:**

```yaml
projects:
  agency-alpha:
    jira:
      instance: https://[company]-[agency].atlassian.net
      project_key: AAPR
      sync_mode: bidirectional
      sync_interval: 5m
    github:
      org: [company-org]
      repos: [agency-alpha-api, agency-alpha-frontend]
```

### 5.6 GitHub/GitLab Integration

- Link PRs/branches to tasks and stories
- Auto-update task status based on PR events (PR opened → in review, PR merged → done)
- Surface commit activity on story/task detail views
- DevSecOps pipeline status visibility per story

---

## 6. Architecture

### 6.1 System Components

```
┌─────────────────────────────────────────────────────┐
│                    Clients                           │
│  ┌─────────┐  ┌──────────────────┐                  │
│  │   CLI   │  │  Web Dashboard   │                  │
│  │ (mat)   │  │  (React/Vite)    │                  │
│  └────┬────┘  └────────┬─────────┘                  │
│       │                │                            │
└───────┼────────────────┼────────────────────────────┘
        │                │
        ▼                ▼
┌─────────────────────────────────────────────────────┐
│              API Layer (FastAPI)                     │
│  ┌──────────┐ ┌──────────┐ ┌──────────────────────┐ │
│  │  REST    │ │ WebSocket│ │  Auth (JWT + RBAC)    │ │
│  │  API     │ │ (alerts) │ │                       │ │
│  └──────────┘ └──────────┘ └──────────────────────┘ │
└────────────────────┬────────────────────────────────┘
                     │
        ┌────────────┼────────────────┐
        ▼            ▼                ▼
┌──────────┐  ┌────────────┐  ┌──────────────┐
│ Postgres │  │ AI Agent   │  │ Integration  │
│   DB     │  │ (Claude    │  │ Layer        │
│          │  │  API)      │  │ (Jira/GitHub)│
└──────────┘  └────────────┘  └──────────────┘
```

### 6.2 Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.12+, FastAPI, SQLAlchemy, Alembic (migrations) |
| **Database** | PostgreSQL 16 |
| **CLI** | Python (Click or Typer) + Rich (terminal UI) |
| **Web Dashboard** | React 18 + Vite + TailwindCSS |
| **AI** | Anthropic Claude API (claude-sonnet-4-5-20250929) |
| **Auth** | JWT tokens, bcrypt password hashing, RBAC middleware |
| **Integrations** | Jira REST API v3, GitHub REST API v3 / Webhooks |
| **Task Queue** | Celery + Redis (for async sync jobs, AI generation) |
| **Deployment** | Docker Compose (dev), AWS ECS/Fargate (prod) |

### 6.3 CLI Design (`mat`)

The CLI binary is called `mat` ([PRODUCT_NAME]).

**Structured commands:**

```
mat <resource> <action> [options]

Resources: project, initiative, epic, story, task, sprint, approval, risk, sync
Actions: list, create, update, delete, show, generate (AI), sync

Global flags:
  --project, -p    Filter by project
  --format, -f     Output format: table (default), json, yaml
  --verbose, -v    Detailed output
```

**Natural language mode:**

```
mat "show me all blocked stories on the Agency Alpha project"
mat "generate stories for the [PLATFORM_NAME] IAM epic"
mat "what approvals are pending from the COR?"
mat "summarize risk status across all projects"
```

Natural language queries are routed to the Claude API with the current context (active project, user role, recent activity) and translated into API calls.

### 6.4 Database Schema (Key Tables)

```sql
-- Core hierarchy
projects (id, name, agency, contract_number, ...)
initiatives (id, project_id, title, kpis, definition_of_done, ...)
epics (id, initiative_id, title, definition_of_done, jira_epic_key, ...)
stories (id, epic_id, title, acceptance_criteria, story_points, jira_issue_key, ...)
tasks (id, story_id, title, status, assignee_id, github_branch, ...)

-- Sprints
sprints (id, project_id, name, start_date, end_date, velocity, ...)
sprint_stories (sprint_id, story_id)

-- Approvals
approvals (id, entity_type, entity_id, action_description, billing_impact, status, ...)
approval_chain_steps (id, approval_id, approver_role, approver_user_id, status, ...)

-- Risk
risk_alerts (id, project_id, entity_type, entity_id, risk_type, severity, ...)

-- Users & Auth
users (id, name, email, password_hash, role, ...)
user_project_assignments (user_id, project_id, role_override)

-- Integration mappings
jira_configs (id, project_id, instance_url, project_key, sync_mode, ...)
github_configs (id, project_id, org, repos, ...)
sync_logs (id, project_id, source, direction, status, items_synced, ...)
```

---

## 7. AI Agent Design

### 7.1 Agent Architecture

The AI agent uses Claude API with structured tool use. The agent has access to:

**Tools available to the agent:**

| Tool | Description |
|------|-------------|
| `query_work_items` | Search/filter initiatives, epics, stories, tasks |
| `create_work_item` | Create a new work item at any level |
| `update_work_item` | Update fields on a work item |
| `get_sprint_metrics` | Retrieve velocity, burndown, capacity data |
| `get_risk_signals` | Pull current risk indicators across projects |
| `query_jira` | Read from connected Jira instances |
| `query_github` | Read PR/commit/pipeline status |
| `create_approval` | Initiate an approval request |
| `send_notification` | Alert users via dashboard/email |

### 7.2 Story Generation Prompt Strategy

The agent receives:

- Epic title and description
- Initiative context (KPIs, definition of done)
- Project context (agency, contract type, platform)
- Historical story patterns (titles, acceptance criteria, story points from past epics)

The agent generates stories in a structured JSON format, which the platform validates and presents for human review.

### 7.3 Risk Detection Engine

Runs on a configurable schedule (default: every 4 hours during business hours).

**Detection pipeline:**

1. Pull current sprint data from DB + Jira sync
2. Calculate velocity trends (3-sprint rolling average)
3. Identify blocked tickets and duration
4. Compare milestone dates against projected completion
5. Analyze resource allocation vs. capacity
6. Generate risk alerts with severity, description, and recommended action
7. Route alerts per escalation policy

### 7.4 Autonomy Levels (Future)

| Level | Behavior | Example |
|-------|----------|---------|
| **1 — Assistive** (V1) | AI suggests, human decides | "I recommend splitting this epic into 5 stories. Review?" |
| **2 — Automated Routine** | AI executes routine tasks, human approves exceptions | Auto-create sub-tasks from stories, flag edge cases |
| **3 — Autonomous with Oversight** | AI acts independently, human reviews after the fact | Auto-assign stories to developers based on skill/capacity |
| **4 — Configurable** | Per-project/task-type autonomy settings | Agency Alpha project: Level 1. Internal R&D: Level 3 |

---

## 8. API Design

### 8.1 REST Endpoints

```
# Auth
POST   /api/auth/login
POST   /api/auth/register (admin only)
GET    /api/auth/me

# Projects
GET    /api/projects
POST   /api/projects
GET    /api/projects/{id}
PUT    /api/projects/{id}
DELETE /api/projects/{id}

# Initiatives
GET    /api/projects/{id}/initiatives
POST   /api/projects/{id}/initiatives
GET    /api/initiatives/{id}
PUT    /api/initiatives/{id}
DELETE /api/initiatives/{id}

# Epics
GET    /api/initiatives/{id}/epics
POST   /api/initiatives/{id}/epics
GET    /api/epics/{id}
PUT    /api/epics/{id}
DELETE /api/epics/{id}

# Stories
GET    /api/epics/{id}/stories
POST   /api/epics/{id}/stories
GET    /api/stories/{id}
PUT    /api/stories/{id}
DELETE /api/stories/{id}

# AI Generation
POST   /api/epics/{id}/generate-stories
GET    /api/epics/{id}/generated-stories (review queue)
POST   /api/epics/{id}/generated-stories/approve

# Tasks
GET    /api/stories/{id}/tasks
POST   /api/stories/{id}/tasks
GET    /api/tasks/{id}
PUT    /api/tasks/{id}
DELETE /api/tasks/{id}

# Sprints
GET    /api/projects/{id}/sprints
POST   /api/projects/{id}/sprints
GET    /api/sprints/{id}
PUT    /api/sprints/{id}
GET    /api/sprints/{id}/metrics

# Approvals
GET    /api/approvals
POST   /api/approvals
GET    /api/approvals/{id}
PUT    /api/approvals/{id}/approve
PUT    /api/approvals/{id}/reject

# Risks
GET    /api/risks
GET    /api/projects/{id}/risks
PUT    /api/risks/{id}/acknowledge
PUT    /api/risks/{id}/resolve

# Sync
POST   /api/projects/{id}/sync/jira
POST   /api/projects/{id}/sync/github
GET    /api/projects/{id}/sync/status

# Portfolio (cross-project views)
GET    /api/portfolio/health
GET    /api/portfolio/risks
GET    /api/portfolio/approvals
```

### 8.2 WebSocket Events

```
wss://<api-host>/ws/notifications

Events:
- risk.new           — new risk alert detected
- risk.escalated     — risk severity increased
- approval.requested — new approval pending
- approval.decided   — approval approved/rejected
- sync.completed     — Jira/GitHub sync finished
- sprint.alert       — sprint health warning
```

---

## 9. Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| **Response time** | API < 200ms (p95), AI generation < 30s |
| **Availability** | 99.5% uptime |
| **Security** | JWT auth, RBAC, encrypted at rest (Postgres), HTTPS only |
| **Audit trail** | All approval actions logged with timestamp, user, and IP |
| **Data retention** | All project data retained for contract duration + 3 years |
| **Scalability** | Support 15-50 concurrent projects, 50-200 users |
| **Backup** | Daily automated DB backups, 30-day retention |

---

## 10. Implementation Phases

### Phase 1 — Foundation (Weeks 1-3)

- [ ] FastAPI project scaffolding with SQLAlchemy + Alembic
- [ ] PostgreSQL schema: projects, initiatives, epics, stories, tasks, sprints, users
- [ ] JWT auth with RBAC middleware
- [ ] Full CRUD REST API for all work item types
- [ ] CLI (`mat`) with structured commands for all CRUD operations
- [ ] Basic web dashboard: project list, hierarchy navigation, inline editing

### Phase 2 — AI Agent (Weeks 4-5)

- [ ] Claude API integration with tool use
- [ ] Story generation from epic descriptions (with acceptance criteria, story points, DoD)
- [ ] Review/approve workflow for generated stories
- [ ] Natural language CLI mode (`mat "show me..."`)
- [ ] Risk detection engine (velocity, blocked tickets, deadlines, resources)
- [ ] Risk alert routing and notification system

### Phase 3 — Integrations (Weeks 6-7)

- [ ] Jira integration: multi-instance config, bidirectional sync, field mapping
- [ ] GitHub integration: PR linking, status updates from webhooks, pipeline visibility
- [ ] Sync status dashboard and conflict resolution UI
- [ ] Celery + Redis for async sync jobs

### Phase 4 — Federal Approval Chain (Week 8)

- [ ] Approval request creation and routing
- [ ] Multi-step approval chain (COR → COTR → CO)
- [ ] Federal stakeholder read-only dashboard with approve/reject actions
- [ ] Approval audit trail and reporting
- [ ] Email notifications for approval requests

### Phase 5 — Portfolio & Polish (Weeks 9-10)

- [ ] Portfolio health dashboard (cross-project view for Chief PM)
- [ ] KPI tracking and reporting per initiative/epic
- [ ] Sprint velocity charts and burndown
- [ ] Risk timeline and trend analysis
- [ ] WebSocket real-time notifications
- [ ] Documentation and onboarding guide

---

## 11. Success Metrics

| Metric | Target |
|--------|--------|
| Time to decompose epic into stories | Reduce from ~2 hours to < 15 minutes |
| Risk detection lead time | Surface risks 3+ days before deadline impact |
| Approval cycle time | Reduce from ~5 days to < 2 days |
| Developer context-switch overhead | Reduce by 40% (self-reported) |
| Portfolio visibility | Chief PM can assess all 15 projects health in < 5 minutes |

---

## 12. Open Questions

1. **Naming convention:** Should the CLI command be `mat` or something else?
2. **Jira field mapping:** Which custom Jira fields (if any) need to be mapped per agency?
3. **Notification channels:** Email only for V1, or also Slack/Teams?
4. **Budget tracking:** Should the platform track actual costs (labor hours × rates) or just flag billing triggers?
5. **Mobile:** Is a mobile-responsive dashboard sufficient, or is a native mobile app on the roadmap?

---

## 13. Glossary

| Term | Definition |
|------|-----------|
| **COR** | Contracting Officer's Representative — federal point of contact for contract execution |
| **COTR** | Contracting Officer's Technical Representative — technical oversight |
| **CO** | Contracting Officer — final authority on contract actions |
| **CLIN** | Contract Line Item Number — billable unit in a federal contract |
| **DevSecOps** | Development, Security, and Operations — integrated SDLC approach |
| **IAM** | Identity and Access Management |
| **SOC** | Security Operations Center |
| **KPI** | Key Performance Indicator |
| **DoD** | Definition of Done (not Department of Defense in this context) |
