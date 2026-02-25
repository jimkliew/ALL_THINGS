from typing import Optional

import typer

from mat.client import get_client
from mat.output import render_table, render_detail, success

initiative_app = typer.Typer(help="Initiative management")

COLUMNS = ["id", "title", "status", "agency", "start_date", "target_date"]


@initiative_app.command("list")
def list_initiatives(project_id: str = typer.Option(..., "--project", "-p"), page: int = 1, size: int = 20):
    """List initiatives for a project."""
    data = get_client().get(f"/api/projects/{project_id}/initiatives", params={"page": page, "size": size})
    render_table(data["items"], COLUMNS, title=f"Initiatives ({data['total']} total)")


@initiative_app.command("show")
def show_initiative(initiative_id: str):
    """Show initiative details."""
    data = get_client().get(f"/api/initiatives/{initiative_id}")
    render_detail(data, title="Initiative")


@initiative_app.command("create")
def create_initiative(
    project_id: str = typer.Option(..., "--project", "-p"),
    title: str = typer.Option(..., prompt=True),
    description: Optional[str] = typer.Option(None),
):
    """Create an initiative."""
    body = {"title": title}
    if description:
        body["description"] = description
    data = get_client().post(f"/api/projects/{project_id}/initiatives", json=body)
    success(f"Created initiative: {data['title']} ({data['id']})")


@initiative_app.command("update")
def update_initiative(
    initiative_id: str,
    title: Optional[str] = typer.Option(None),
    status: Optional[str] = typer.Option(None),
):
    """Update an initiative."""
    body = {}
    if title:
        body["title"] = title
    if status:
        body["status"] = status
    data = get_client().put(f"/api/initiatives/{initiative_id}", json=body)
    success(f"Updated initiative: {data['title']}")


@initiative_app.command("delete")
def delete_initiative(initiative_id: str, confirm: bool = typer.Option(False, "--yes", "-y")):
    """Delete an initiative."""
    if not confirm:
        typer.confirm("Are you sure?", abort=True)
    get_client().delete(f"/api/initiatives/{initiative_id}")
    success("Initiative deleted")
