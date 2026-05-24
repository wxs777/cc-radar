from pathlib import Path
from cc_radar.parser.jsonl import parse_session, extract_skill_uses


def test_parse_session_returns_records_and_skipped(fixtures_dir):
    result = parse_session(fixtures_dir / "sessions" / "good.jsonl")
    assert len(result.records) == 3
    assert result.skipped == 0
    assert result.records[0]["type"] == "user"


def test_parse_session_skips_malformed_lines(fixtures_dir):
    result = parse_session(fixtures_dir / "sessions" / "malformed.jsonl")
    # 4 valid records: line 1, 3, 5. Line 2 is malformed. Line 4 is empty (skipped silently).
    assert len(result.records) == 3
    assert result.skipped == 1  # only the malformed line counts


def test_parse_session_handles_empty_file(fixtures_dir):
    result = parse_session(fixtures_dir / "sessions" / "empty.jsonl")
    assert result.records == []
    assert result.skipped == 0


def test_parse_session_returns_skipped_line_numbers(fixtures_dir):
    result = parse_session(fixtures_dir / "sessions" / "malformed.jsonl")
    assert result.skipped_line_numbers == [2]  # 1-indexed; "not json" is line 2


def test_extract_skill_uses_returns_skill_names(fixtures_dir):
    result = parse_session(fixtures_dir / "sessions" / "with_skill_events.jsonl")
    uses = extract_skill_uses(result.records)
    names = [u["skill"] for u in uses]
    assert names == ["code-review", "debug"]


def test_extract_skill_uses_returns_empty_for_no_skill_records(fixtures_dir):
    result = parse_session(fixtures_dir / "sessions" / "good.jsonl")
    uses = extract_skill_uses(result.records)
    assert uses == []


def test_extract_skill_uses_captures_tool_use_id(fixtures_dir):
    result = parse_session(fixtures_dir / "sessions" / "with_skill_events.jsonl")
    uses = extract_skill_uses(result.records)
    ids = [u["tool_use_id"] for u in uses]
    assert ids == ["t1", "t2"]
