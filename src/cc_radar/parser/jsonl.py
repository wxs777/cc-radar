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
