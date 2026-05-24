"""CLAUDE.md parser (W1 stub: rule counting only)."""
import re

_NUMBERED = re.compile(r"^\s*\d+\.\s+\S")
_EN_IMPERATIVE = re.compile(r"\b(Always|Never|Must|Do not|Don't)\b", re.IGNORECASE)
_CN_IMPERATIVE = re.compile(r"(必须|不要|禁止|应当|始终)")


def count_candidate_rules(text: str) -> int:
    """Count lines that look like a rule (numbered or imperative).

    Each line is counted at most once even if it matches multiple patterns.
    """
    count = 0
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if _NUMBERED.match(line):
            count += 1
            continue  # already counted, skip imperative check
        if _EN_IMPERATIVE.search(line) or _CN_IMPERATIVE.search(line):
            count += 1
    return count
