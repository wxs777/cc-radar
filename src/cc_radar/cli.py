"""cc-radar command-line entry point."""
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from .doctor import CheckStatus, run_doctor

app = typer.Typer(
    name="cc-radar",
    help="Find Claude Code config that silently does nothing.",
    no_args_is_help=True,
)

console = Console()

_STATUS_GLYPH = {
    CheckStatus.OK: "[green]✓ OK[/green]",
    CheckStatus.WARN: "[yellow]⚠ WARN[/yellow]",
    CheckStatus.FAIL: "[red]✗ FAIL[/red]",
}


@app.command()
def doctor(
    claude_home: Path = typer.Option(
        Path.home() / ".claude",
        "--claude-home",
        help="Override default ~/.claude/ location.",
        envvar="CLAUDE_CONFIG_DIR",
    ),
) -> None:
    """Health-check your local Claude Code data."""
    console.print(f"[bold]cc-radar doctor[/bold]  (claude_home={claude_home})")
    console.print()

    report = run_doctor(claude_home)

    table = Table(show_header=True, header_style="bold")
    table.add_column("Check")
    table.add_column("Status")
    table.add_column("Detail")

    for check in report.values():
        table.add_row(check.name, _STATUS_GLYPH[check.status], check.message)

    console.print(table)

    # Fork message:
    skill_events = report.get("skill_events")
    if skill_events and skill_events.status == CheckStatus.FAIL:
        console.print()
        console.print(
            "[yellow]→ Fallback mode: downstream diagnostics will skip skill-based checks.[/yellow]"
        )


@app.command(hidden=True)
def version() -> None:
    """Print the cc-radar version."""
    import importlib.metadata
    typer.echo(importlib.metadata.version("cc-radar"))


if __name__ == "__main__":
    app()
