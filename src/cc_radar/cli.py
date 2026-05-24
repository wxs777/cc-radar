"""cc-radar command-line entry point."""
import typer

app = typer.Typer(
    name="cc-radar",
    help="Find Claude Code config that silently does nothing.",
    no_args_is_help=True,
)


@app.command()
def doctor() -> None:
    """Health-check your local Claude Code data."""
    raise NotImplementedError("doctor not implemented yet")


if __name__ == "__main__":
    app()
