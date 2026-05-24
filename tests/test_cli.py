from typer.testing import CliRunner
from cc_radar.cli import app


def test_cli_doctor_runs_against_fixture(fixtures_dir):
    home = fixtures_dir / "home_claude"
    runner = CliRunner()
    result = runner.invoke(app, ["doctor", "--claude-home", str(home)])
    assert result.exit_code == 0
    # Smoke-check that some expected text appears:
    out = result.stdout.lower()
    assert "session" in out
    assert "skill" in out
    assert "claude.md" in out or "claude_md" in out


def test_cli_doctor_shows_fail_when_no_skill_events(fixtures_dir):
    home = fixtures_dir / "home_claude_no_skill_events"
    runner = CliRunner()
    result = runner.invoke(app, ["doctor", "--claude-home", str(home)])
    # FAIL on skill_events is informational, not an error — exit 0:
    assert result.exit_code == 0
    out = result.stdout.lower()
    # Should clearly show FAIL or ✗ for skill_events check:
    assert "fail" in out or "✗" in out
    # Should print the fallback hint:
    assert "fallback" in out


def test_cli_doctor_exits_zero_with_no_claude_home(tmp_path):
    runner = CliRunner()
    result = runner.invoke(app, ["doctor", "--claude-home", str(tmp_path)])
    # All checks WARN, but exit cleanly:
    assert result.exit_code == 0
