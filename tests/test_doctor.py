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
