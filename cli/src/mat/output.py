import json

from rich.console import Console
from rich.table import Table

console = Console()


def render_table(items: list[dict], columns: list[str], title: str | None = None):
    table = Table(title=title, show_lines=False)
    for col in columns:
        table.add_column(col, style="cyan" if col == "id" else None)
    for item in items:
        row = []
        for col in columns:
            val = item.get(col, "")
            if val is None:
                val = ""
            elif isinstance(val, list):
                val = ", ".join(str(v) for v in val)
            row.append(str(val))
        table.add_row(*row)
    console.print(table)


def render_detail(item: dict, title: str | None = None):
    if title:
        console.print(f"\n[bold]{title}[/bold]")
    for key, value in item.items():
        if value is None:
            continue
        if isinstance(value, list):
            value = ", ".join(str(v) for v in value)
        console.print(f"  [dim]{key}:[/dim] {value}")
    console.print()


def render_json(data):
    console.print_json(json.dumps(data, default=str))


def success(msg: str):
    console.print(f"[green]{msg}[/green]")


def error(msg: str):
    console.print(f"[red]{msg}[/red]", style="bold")
