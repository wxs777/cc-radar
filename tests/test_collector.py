from pathlib import Path
from cc_radar.collector import find_sessions


def test_find_sessions_returns_all_jsonl_under_projects(fixtures_dir):
    home = fixtures_dir / "home_claude"
    sessions = find_sessions(home)
    paths = sorted(s.path.name for s in sessions)
    assert paths == ["session1.jsonl", "session2.jsonl", "session3.jsonl"]


def test_find_sessions_ignores_non_jsonl(fixtures_dir):
    home = fixtures_dir / "home_claude"
    sessions = find_sessions(home)
    names = [s.path.name for s in sessions]
    assert "notes.txt" not in names


def test_find_sessions_captures_size_and_project(fixtures_dir):
    home = fixtures_dir / "home_claude"
    sessions = find_sessions(home)
    by_name = {s.path.name: s for s in sessions}
    assert by_name["session2.jsonl"].size_bytes == 2  # "x\n"
    assert by_name["session2.jsonl"].project == "proj-a"
    assert by_name["session3.jsonl"].project == "proj-b"


def test_find_sessions_returns_empty_when_projects_dir_missing(tmp_path):
    sessions = find_sessions(tmp_path)
    assert sessions == []
