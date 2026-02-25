from typing import Optional

import typer

from mat.client import get_client
from mat.output import render_table, render_detail, success

sprint_app = typer.Typer(help="Sprint management")

COLUMNS = ["id", "name", "status", "start_date", "end_date", "planned_points", "completed_points"]


@sprint_app.command("list")
def list_sprints(project_id: str = typer.Option(..., "--project", "-p"), page: int = 1, size: int = 20):
    """List sprints for a project."""
    data = get_client().get(f"/api/projects/{project_id}/sprints", params={"page": page, "size": size})
    render_table(data["items"], COLUMNS, title=f"Sprints ({data['total']} total)")


@sprint_app.command("show")
def show_sprint(sprint_id: str):
    """Show sprint details."""
    data = get_client().get(f"/api/sprints/{sprint_id}")
    render_detail(data, title="Sprint")


@sprint_app.command("create")
def create_sprint(
    project_id: str = typer.Option(..., "--project", "-p"),
    name: str = typer.Option(..., prompt=True),
    goal: Optional[str] = typer.Option(None),
    start_date: Optional[str] = typer.Option(None),
    end_date: Optional[str] = typer.Option(None),
):
    """Create a sprint."""
    body = {"name": name}
    if goal:
        body["goal"] = goal
    if start_date:
        body["start_date"] = start_date
    if end_date:
        body["end_date"] = end_date
    data = get_client().post(f"/api/projects/{project_id}/sprints", json=body)
    success(f"Created sprint: {data['name']} ({data['id']})")


@sprint_app.command("update")
def update_sprint(
    sprint_id: str,
    name: Optional[str] = typer.Option(None),
    status: Optional[str] = typer.Option(None),
):
    """Update a sprint."""
    body = {}
    if name:
        body["name"] = name
    if status:
        body["status"] = status
    data = get_client().put(f"/api/sprints/{sprint_id}", json=body)
    success(f"Updated sprint: {data['name']}")


@sprint_app.command("delete")
def delete_sprint(sprint_id: str, confirm: bool = typer.Option(False, "--yes", "-y")):
    """Delete a sprint."""
    if not confirm:
        typer.confirm("Are you sure?", abort=True)
    get_client().delete(f"/api/sprints/{sprint_id}")
    success("Sprint deleted")


@sprint_app.command("add-story")
def add_story(
    sprint_id: str = typer.Option(..., "--sprint"),
    story_id: str = typer.Option(..., "--story"),
):
    """Add a story to a sprint."""
    get_client().post(f"/api/sprints/{sprint_id}/stories", json={"story_id": story_id})
    success("Story added to sprint")


@sprint_app.command("remove-story")
def remove_story(
    sprint_id: str = typer.Option(..., "--sprint"),
    story_id: str = typer.Option(..., "--story"),
):
    """Remove a story from a sprint."""
    get_client().delete(f"/api/sprints/{sprint_id}/stories/{story_id}")
    success("Story removed from sprint")
