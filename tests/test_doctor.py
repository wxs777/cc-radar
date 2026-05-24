from cc_radar.doctor import run_doctor, CheckStatus


def test_doctor_reports_session_count(fixtures_dir):
    home = fixtures_dir / "home_claude"
    report = run_doctor(home)
    sess_check = report.get("sessions")
    assert sess_check is not None
    assert sess_check.status == CheckStatus.OK
    assert "3" in sess_check.message  # 3 sessions in the fixture (proj-a: 2, proj-b: 1)


def test_doctor_warns_when_sessions_dir_missing(tmp_path):
    report = run_doctor(tmp_path)
    sess_check = report.get("sessions")
    assert sess_check is not None
    assert sess_check.status == CheckStatus.WARN
    assert "projects" in sess_check.message.lower()


def test_doctor_detects_skill_events_present(fixtures_dir):
    home = fixtures_dir / "home_claude_with_skill_events"
    report = run_doctor(home)
    check = report.get("skill_events")
    assert check is not None
    assert check.status == CheckStatus.OK
    assert "2" in check.message  # 2 skill_use events in the with_skill_events fixture


def test_doctor_fails_skill_events_when_none_found(fixtures_dir):
    home = fixtures_dir / "home_claude_no_skill_events"
    report = run_doctor(home)
    check = report.get("skill_events")
    assert check is not None
    assert check.status == CheckStatus.FAIL
    assert "no skill" in check.message.lower()


def test_doctor_warns_skill_events_when_no_sessions(tmp_path):
    # No projects/ directory at all
    report = run_doctor(tmp_path)
    check = report.get("skill_events")
    assert check is not None
    assert check.status == CheckStatus.WARN
    assert "no sessions" in check.message.lower() or "cannot determine" in check.message.lower()


def test_doctor_reports_skill_count(fixtures_dir):
    home = fixtures_dir / "home_claude"
    report = run_doctor(home)
    check = report["skills"]
    assert check.status == CheckStatus.OK
    assert "2" in check.message  # skill-a and skill-b


def test_doctor_warns_when_no_skills(tmp_path):
    report = run_doctor(tmp_path)
    check = report["skills"]
    assert check.status == CheckStatus.WARN


def test_doctor_reports_claude_md_global(fixtures_dir):
    home = fixtures_dir / "home_claude"
    report = run_doctor(home)
    check = report["claude_md"]
    assert check.status == CheckStatus.OK
    assert "global" in check.message.lower()


def test_doctor_warns_when_no_claude_md(tmp_path):
    report = run_doctor(tmp_path)
    check = report["claude_md"]
    assert check.status == CheckStatus.WARN
