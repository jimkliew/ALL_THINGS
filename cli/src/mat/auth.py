import typer

from mat.client import get_client
from mat.config import save_token, clear_token
from mat.output import success, console

auth_app = typer.Typer(help="Authentication commands")


@auth_app.command("login")
def login(
    username: str = typer.Option("MM", prompt=True),
    password: str = typer.Option(..., prompt=True, hide_input=True),
):
    """Login to the API and store token."""
    client = get_client()
    data = client.post("/api/auth/login", json={"username": username, "password": password})
    if data:
        save_token(data["access_token"])
        success(f"Logged in as {username}")


@auth_app.command("logout")
def logout():
    """Clear stored credentials."""
    clear_token()
    success("Logged out")


@auth_app.command("me")
def me():
    """Show current user info."""
    client = get_client()
    data = client.get("/api/auth/me")
    if data:
        console.print(f"[bold]{data['name']}[/bold] ({data['email']})")
        console.print(f"  Role: {data['role']}")
