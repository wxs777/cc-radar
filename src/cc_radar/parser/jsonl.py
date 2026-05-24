"""Tolerant JSONL parser for Claude Code session files."""
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class ParseResult:
    records: list[dict[str, Any]] = field(default_factory=list)
    skipped: int = 0
    skipped_line_numbers: list[int] = field(default_factory=list)


def extract_skill_uses(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Find Skill tool_use events in parsed session records.

    Returns a list of dicts: {"skill": <skill-name>, "tool_use_id": <id>}.

    Schema reference: .notes/jsonl-format.md §5.
    - Top-level: record.type == "assistant"
    - Path: record.message.content[i] where type == "tool_use" and name == "Skill"
    - Skill name: input.skill (NOT input.name; confirmed by real-data sampling)

    Returns empty list if no Skill events are present (a valid case).
    """
    uses: list[dict[str, Any]] = []
    for rec in records:
        if rec.get("type") != "assistant":
            continue
        message = rec.get("message", {})
        content = message.get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if block.get("type") != "tool_use":
                continue
            if block.get("name") != "Skill":
                continue
            skill_name = block.get("input", {}).get("skill")
            if skill_name:
                uses.append(
                    {
                        "skill": skill_name,
                        "tool_use_id": block.get("id", ""),
                    }
                )
    return uses


def parse_session(path: Path) -> ParseResult:
    """Parse a session jsonl file. Skip malformed lines, report counts."""
    result = ParseResult()
    with path.open("r", encoding="utf-8") as f:
        for line_no, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                result.records.append(json.loads(line))
            except json.JSONDecodeError:
                result.skipped += 1
                result.skipped_line_numbers.append(line_no)
    return result
