from pathlib import Path
from cc_radar.parser.jsonl import parse_session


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
