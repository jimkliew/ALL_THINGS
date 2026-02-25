from typing import Optional

import typer

from mat.client import get_client
from mat.output import render_table, render_detail, success

project_app = typer.Typer(help="Project management")

COLUMNS = ["id", "name", "agency", "contract_number", "status"]


@project_app.command("list")
def list_projects(page: int = 1, size: int = 20):
    """List all projects."""
    data = get_client().get("/api/projects", params={"page": page, "size": size})
    render_table(data["items"], COLUMNS, title=f"Projects ({data['total']} total)")


@project_app.command("show")
def show_project(project_id: str):
    """Show project details."""
    data = get_client().get(f"/api/projects/{project_id}")
    render_detail(data, title="Project")


@project_app.command("create")
def create_project(
    name: str = typer.Option(..., prompt=True),
    agency: Optional[str] = typer.Option(None),
    contract_number: Optional[str] = typer.Option(None),
):
    """Create a new project."""
    body = {"name": name}
    if agency:
        body["agency"] = agency
    if contract_number:
        body["contract_number"] = contract_number
    data = get_client().post("/api/projects", json=body)
    success(f"Created project: {data['name']} ({data['id']})")


@project_app.command("update")
def update_project(
    project_id: str,
    name: Optional[str] = typer.Option(None),
    status: Optional[str] = typer.Option(None),
):
    """Update a project."""
    body = {}
    if name:
        body["name"] = name
    if status:
        body["status"] = status
    data = get_client().put(f"/api/projects/{project_id}", json=body)
    success(f"Updated project: {data['name']}")


@project_app.command("delete")
def delete_project(project_id: str, confirm: bool = typer.Option(False, "--yes", "-y")):
    """Delete a project."""
    if not confirm:
        typer.confirm("Are you sure?", abort=True)
    get_client().delete(f"/api/projects/{project_id}")
    success("Project deleted")
