from pathlib import Path
from cc_radar.models import SessionFile, SkillInfo, ClaudeMdFile


def test_session_file_holds_path_and_metadata():
    sf = SessionFile(path=Path("/x/abc.jsonl"), size_bytes=1024, project="proj")
    assert sf.path == Path("/x/abc.jsonl")
    assert sf.size_bytes == 1024
    assert sf.project == "proj"


def test_skill_info_holds_name_and_source():
    si = SkillInfo(
        name="my-skill",
        path=Path("/x/SKILL.md"),
        description="does X",
        source="personal",
        disable_model_invocation=False,
    )
    assert si.name == "my-skill"
    assert si.source == "personal"
    assert si.disable_model_invocation is False


def test_claude_md_file_holds_path_and_line_count():
    cmf = ClaudeMdFile(path=Path("/x/CLAUDE.md"), line_count=120, scope="global")
    assert cmf.line_count == 120
    assert cmf.scope == "global"
