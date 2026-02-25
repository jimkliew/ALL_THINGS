from typing import Optional

import typer

from mat.client import get_client
from mat.output import render_table, render_detail, success

task_app = typer.Typer(help="Task management")

COLUMNS = ["id", "title", "status", "assignee_id", "estimated_hours", "actual_hours"]


@task_app.command("list")
def list_tasks(story_id: str = typer.Option(..., "--story", "-s"), page: int = 1, size: int = 20):
    """List tasks for a story."""
    data = get_client().get(f"/api/stories/{story_id}/tasks", params={"page": page, "size": size})
    render_table(data["items"], COLUMNS, title=f"Tasks ({data['total']} total)")


@task_app.command("show")
def show_task(task_id: str):
    """Show task details."""
    data = get_client().get(f"/api/tasks/{task_id}")
    render_detail(data, title="Task")


@task_app.command("create")
def create_task(
    story_id: str = typer.Option(..., "--story", "-s"),
    title: str = typer.Option(..., prompt=True),
    description: Optional[str] = typer.Option(None),
    estimated_hours: Optional[float] = typer.Option(None, "--hours"),
):
    """Create a task."""
    body = {"title": title}
    if description:
        body["description"] = description
    if estimated_hours is not None:
        body["estimated_hours"] = estimated_hours
    data = get_client().post(f"/api/stories/{story_id}/tasks", json=body)
    success(f"Created task: {data['title']} ({data['id']})")


@task_app.command("update")
def update_task(
    task_id: str,
    title: Optional[str] = typer.Option(None),
    status: Optional[str] = typer.Option(None),
    actual_hours: Optional[float] = typer.Option(None, "--actual-hours"),
):
    """Update a task."""
    body = {}
    if title:
        body["title"] = title
    if status:
        body["status"] = status
    if actual_hours is not None:
        body["actual_hours"] = actual_hours
    data = get_client().put(f"/api/tasks/{task_id}", json=body)
    success(f"Updated task: {data['title']}")


@task_app.command("delete")
def delete_task(task_id: str, confirm: bool = typer.Option(False, "--yes", "-y")):
    """Delete a task."""
    if not confirm:
        typer.confirm("Are you sure?", abort=True)
    get_client().delete(f"/api/tasks/{task_id}")
    success("Task deleted")
