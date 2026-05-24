from cc_radar.parser.claude_md import count_candidate_rules


def test_count_candidate_rules_english(fixtures_dir):
    text = (fixtures_dir / "claude_md" / "simple.md").read_text()
    # Expect 3: "1. Use TDD.", "2. Commit often.", "Always run linter..."
    assert count_candidate_rules(text) == 3


def test_count_candidate_rules_chinese_and_english(fixtures_dir):
    text = (fixtures_dir / "claude_md" / "mixed_cn_en.md").read_text()
    # Expect 4: "1. 必须...", "2. Never...", "不要...", "Always..."
    assert count_candidate_rules(text) == 4


def test_count_candidate_rules_empty():
    assert count_candidate_rules("") == 0


def test_count_candidate_rules_ignores_prose():
    text = "This is just prose.\nNo rules here.\n"
    assert count_candidate_rules(text) == 0


def test_count_candidate_rules_does_not_double_count():
    # A numbered line that ALSO matches imperative shouldn't be counted twice.
    text = "1. Always use TDD.\n"
    assert count_candidate_rules(text) == 1
