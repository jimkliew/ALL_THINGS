import uuid
from datetime import datetime
from typing import Any

from pydantic import BaseModel

from app.models.story import StoryStatus, StoryPriority


class StoryCreate(BaseModel):
    epic_id: uuid.UUID | None = None
    title: str
    description: str | None = None
    acceptance_criteria: list[str] | None = None
    story_points: int | None = None
    definition_of_done: str | None = None
    status: StoryStatus = StoryStatus.BACKLOG
    assignee_id: uuid.UUID | None = None
    priority: StoryPriority = StoryPriority.MEDIUM
    jira_issue_key: str | None = None
    github_pr_urls: list[str] | None = None


class StoryUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    acceptance_criteria: list[str] | None = None
    story_points: int | None = None
    definition_of_done: str | None = None
    status: StoryStatus | None = None
    assignee_id: uuid.UUID | None = None
    priority: StoryPriority | None = None
    jira_issue_key: str | None = None
    github_pr_urls: list[str] | None = None


class StoryRead(BaseModel):
    id: uuid.UUID
    epic_id: uuid.UUID
    title: str
    description: str | None = None
    acceptance_criteria: list[str] | None = None
    story_points: int | None = None
    definition_of_done: str | None = None
    status: StoryStatus
    assignee_id: uuid.UUID | None = None
    priority: StoryPriority
    jira_issue_key: str | None = None
    github_pr_urls: list[str] | None = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
