"""Locate Claude Code data on disk."""
from pathlib import Path

import frontmatter

from .models import ClaudeMdFile, SessionFile, SkillInfo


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


def find_skills(claude_home: Path) -> list[SkillInfo]:
    """Return all personal skills under <claude_home>/skills/<name>/SKILL.md."""
    skills_dir = claude_home / "skills"
    if not skills_dir.is_dir():
        return []

    results: list[SkillInfo] = []
    for skill_dir in skills_dir.iterdir():
        if not skill_dir.is_dir():
            continue
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue

        post = frontmatter.load(skill_md)
        results.append(
            SkillInfo(
                name=skill_dir.name,
                path=skill_md,
                description=post.metadata.get("description", ""),
                source="personal",
                disable_model_invocation=bool(
                    post.metadata.get("disable-model-invocation", False)
                ),
            )
        )
    return results


def find_claude_md(claude_home: Path, project_root: Path | None) -> list[ClaudeMdFile]:
    """Find global and (optionally) project CLAUDE.md files.

    Line count = total newline-terminated lines (raw count, no filtering).
    """
    results: list[ClaudeMdFile] = []

    global_md = claude_home / "CLAUDE.md"
    if global_md.is_file():
        text = global_md.read_text()
        results.append(
            ClaudeMdFile(
                path=global_md,
                line_count=text.count("\n"),
                scope="global",
            )
        )

    if project_root is not None:
        project_md = project_root / "CLAUDE.md"
        if project_md.is_file():
            text = project_md.read_text()
            results.append(
                ClaudeMdFile(
                    path=project_md,
                    line_count=text.count("\n"),
                    scope="project",
                )
            )

    return results
