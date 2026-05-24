"""Locate Claude Code data on disk."""
from pathlib import Path
from .models import SessionFile


def find_sessions(claude_home: Path) -> list[SessionFile]:
    """Return all .jsonl session files under <claude_home>/projects/."""
    projects_dir = claude_home / "projects"
    if not projects_dir.is_dir():
        return []

    results: list[SessionFile] = []
    for project_dir in projects_dir.iterdir():
        if not project_dir.is_dir():
            continue
        for jsonl in project_dir.glob("*.jsonl"):
            results.append(
                SessionFile(
                    path=jsonl,
                    size_bytes=jsonl.stat().st_size,
                    project=project_dir.name,
                )
            )
    return results
