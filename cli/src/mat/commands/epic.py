from typing import Optional

import typer

from mat.client import get_client
from mat.output import render_table, render_detail, success

epic_app = typer.Typer(help="Epic management")

COLUMNS = ["id", "title", "status", "start_date", "target_date", "jira_epic_key"]


@epic_app.command("list")
def list_epics(initiative_id: str = typer.Option(..., "--initiative", "-i"), page: int = 1, size: int = 20):
    """List epics for an initiative."""
    data = get_client().get(f"/api/initiatives/{initiative_id}/epics", params={"page": page, "size": size})
    render_table(data["items"], COLUMNS, title=f"Epics ({data['total']} total)")


@epic_app.command("show")
def show_epic(epic_id: str):
    """Show epic details."""
    data = get_client().get(f"/api/epics/{epic_id}")
    render_detail(data, title="Epic")


@epic_app.command("create")
def create_epic(
    initiative_id: str = typer.Option(..., "--initiative", "-i"),
    title: str = typer.Option(..., prompt=True),
    description: Optional[str] = typer.Option(None),
):
    """Create an epic."""
    body = {"title": title}
    if description:
        body["description"] = description
    data = get_client().post(f"/api/initiatives/{initiative_id}/epics", json=body)
    success(f"Created epic: {data['title']} ({data['id']})")


@epic_app.command("update")
def update_epic(
    epic_id: str,
    title: Optional[str] = typer.Option(None),
    status: Optional[str] = typer.Option(None),
):
    """Update an epic."""
    body = {}
    if title:
        body["title"] = title
    if status:
        body["status"] = status
    data = get_client().put(f"/api/epics/{epic_id}", json=body)
    success(f"Updated epic: {data['title']}")


@epic_app.command("delete")
def delete_epic(epic_id: str, confirm: bool = typer.Option(False, "--yes", "-y")):
    """Delete an epic."""
    if not confirm:
        typer.confirm("Are you sure?", abort=True)
    get_client().delete(f"/api/epics/{epic_id}")
    success("Epic deleted")
