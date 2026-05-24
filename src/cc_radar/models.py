"""Dataclasses representing discovered files and metadata."""
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

SkillSource = Literal["personal", "project", "plugin", "enterprise"]
ClaudeMdScope = Literal["global", "project"]


@dataclass(frozen=True)
class SessionFile:
    path: Path
    size_bytes: int
    project: str  # parent directory name under ~/.claude/projects/


@dataclass(frozen=True)
class SkillInfo:
    name: str
    path: Path
    description: str
    source: SkillSource
    disable_model_invocation: bool


@dataclass(frozen=True)
class ClaudeMdFile:
    path: Path
    line_count: int
    scope: ClaudeMdScope
