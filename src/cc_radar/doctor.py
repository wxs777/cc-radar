"""Doctor: health-check the user's local Claude Code data."""
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from .collector import find_sessions


class CheckStatus(Enum):
    OK = "ok"
    WARN = "warn"
    FAIL = "fail"


@dataclass
class Check:
    name: str
    status: CheckStatus
    message: str


def run_doctor(claude_home: Path) -> dict[str, Check]:
    """Run all doctor checks. Return mapping of check name -> Check."""
    report: dict[str, Check] = {}

    sessions = find_sessions(claude_home)
    if (claude_home / "projects").is_dir():
        report["sessions"] = Check(
            name="sessions",
            status=CheckStatus.OK,
            message=f"Found {len(sessions)} session(s) under ~/.claude/projects/",
        )
    else:
        report["sessions"] = Check(
            name="sessions",
            status=CheckStatus.WARN,
            message="~/.claude/projects/ not found; cc-radar has no session history to analyze.",
        )

    return report
