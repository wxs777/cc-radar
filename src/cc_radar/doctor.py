"""Doctor: health-check the user's local Claude Code data."""
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from .collector import find_sessions
from .parser.jsonl import parse_session, extract_skill_uses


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

    # Check 2: are Skill tool_use events present in any session?
    # This is the fork point: if no Skill events found, downstream diagnostics
    # that rely on skill triggers (Unused, Missed Trigger) must be disabled.
    total_skill_uses = 0
    parsed_sessions = 0
    skipped_sessions = 0
    for sess in sessions:
        try:
            parsed = parse_session(sess.path)
        except Exception:
            skipped_sessions += 1
            continue
        parsed_sessions += 1
        total_skill_uses += len(extract_skill_uses(parsed.records))

    if total_skill_uses > 0:
        report["skill_events"] = Check(
            name="skill_events",
            status=CheckStatus.OK,
            message=f"Found {total_skill_uses} Skill tool_use event(s) across {parsed_sessions} session(s).",
        )
    elif parsed_sessions == 0:
        report["skill_events"] = Check(
            name="skill_events",
            status=CheckStatus.WARN,
            message="No sessions parsed; cannot determine if Skill events are present.",
        )
    else:
        report["skill_events"] = Check(
            name="skill_events",
            status=CheckStatus.FAIL,
            message=(
                f"No Skill events found in {parsed_sessions} session(s). "
                "Skill-based diagnostics (Unused / Missed Trigger) will be unavailable. "
                "Fallback: cc-radar will run only CLAUDE.md violation diagnostics."
            ),
        )

    if skipped_sessions:
        report["session_parse_errors"] = Check(
            name="session_parse_errors",
            status=CheckStatus.WARN,
            message=f"Skipped {skipped_sessions} session(s) due to parse errors.",
        )

    return report
