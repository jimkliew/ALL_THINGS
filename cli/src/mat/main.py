import typer

from mat.auth import auth_app

app = typer.Typer(
    name="mat",
    help="ALL THINGS — AI-powered federal project management CLI",
    no_args_is_help=True,
)

app.add_typer(auth_app, name="auth")


def register_commands():
    from mat.commands.epic import epic_app
    from mat.commands.initiative import initiative_app
    from mat.commands.project import project_app
    from mat.commands.sprint import sprint_app
    from mat.commands.story import story_app
    from mat.commands.task import task_app

    app.add_typer(project_app, name="project")
    app.add_typer(initiative_app, name="initiative")
    app.add_typer(epic_app, name="epic")
    app.add_typer(story_app, name="story")
    app.add_typer(task_app, name="task")
    app.add_typer(sprint_app, name="sprint")


register_commands()

if __name__ == "__main__":
    app()
