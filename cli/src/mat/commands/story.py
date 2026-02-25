from typing import Optional

import typer

from mat.client import get_client
from mat.output import render_table, render_detail, success

story_app = typer.Typer(help="Story management")

COLUMNS = ["id", "title", "status", "priority", "story_points", "assignee_id"]


@story_app.command("list")
def list_stories(epic_id: str = typer.Option(..., "--epic", "-e"), page: int = 1, size: int = 20):
    """List stories for an epic."""
    data = get_client().get(f"/api/epics/{epic_id}/stories", params={"page": page, "size": size})
    render_table(data["items"], COLUMNS, title=f"Stories ({data['total']} total)")


@story_app.command("show")
def show_story(story_id: str):
    """Show story details."""
    data = get_client().get(f"/api/stories/{story_id}")
    render_detail(data, title="Story")


@story_app.command("create")
def create_story(
    epic_id: str = typer.Option(..., "--epic", "-e"),
    title: str = typer.Option(..., prompt=True),
    description: Optional[str] = typer.Option(None),
    story_points: Optional[int] = typer.Option(None, "--points"),
    priority: str = typer.Option("medium"),
):
    """Create a story."""
    body = {"title": title, "priority": priority}
    if description:
        body["description"] = description
    if story_points is not None:
        body["story_points"] = story_points
    data = get_client().post(f"/api/epics/{epic_id}/stories", json=body)
    success(f"Created story: {data['title']} ({data['id']})")


@story_app.command("update")
def update_story(
    story_id: str,
    title: Optional[str] = typer.Option(None),
    status: Optional[str] = typer.Option(None),
    priority: Optional[str] = typer.Option(None),
    story_points: Optional[int] = typer.Option(None, "--points"),
):
    """Update a story."""
    body = {}
    if title:
        body["title"] = title
    if status:
        body["status"] = status
    if priority:
        body["priority"] = priority
    if story_points is not None:
        body["story_points"] = story_points
    data = get_client().put(f"/api/stories/{story_id}", json=body)
    success(f"Updated story: {data['title']}")


@story_app.command("delete")
def delete_story(story_id: str, confirm: bool = typer.Option(False, "--yes", "-y")):
    """Delete a story."""
    if not confirm:
        typer.confirm("Are you sure?", abort=True)
    get_client().delete(f"/api/stories/{story_id}")
    success("Story deleted")
