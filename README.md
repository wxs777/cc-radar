# cc-radar

> **Find Claude Code config that silently does nothing.**

You installed 100 skills. You wrote a careful CLAUDE.md. But how many of those skills ever fire? Which rules does Claude actually follow? Static linters and best-practice guides can't tell you — only your real session history can.

`cc-radar` audits your local Claude Code data and reports configuration items that produce **no observable effect** in your actual sessions: skills that never trigger, CLAUDE.md rules that get ignored, and conflicts you didn't know existed.

**Status**: 🚧 alpha. v0.1 is in active development. W1 (`doctor`) is the first usable command.

---

## What's shipped (v0.1 W1)

```
$ cc-radar doctor

┏━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Check        ┃ Status ┃ Detail                                           ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ sessions     │ ✓ OK   │ Found 43 session(s) under ~/.claude/projects/    │
│ skill_events │ ✓ OK   │ Found 72 Skill tool_use event(s)                 │
│ skills       │ ✓ OK   │ Found 123 personal skill(s)                      │
│ claude_md    │ ✓ OK   │ global: 67 lines, ~15 candidate rules            │
└──────────────┴────────┴──────────────────────────────────────────────────┘
```

`cc-radar doctor` is the foundation: it verifies your local Claude Code data is in the expected format, counts what's there, and flags whether downstream diagnostics will work. Run this first.

## Try it

```bash
git clone https://github.com/wxs777/cc-radar
cd cc-radar
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

cc-radar doctor
```

Requires Python 3.11+.

## Roadmap

Each weekly milestone is a usable release.

| Version | What ships | Status |
|---|---|---|
| **v0.1 W1** | `cc-radar doctor` — health check + parse foundation | ✅ done |
| **v0.1 W2** | `cc-radar audit` — find unused / low-evidence skills | ⏳ next |
| **v0.1 W3** | Missed-trigger diagnostic + LLM Judge calibration (with public golden set) | planned |
| **v0.1 W4** | CLAUDE.md rule-violation diagnostic | planned |
| **v0.1 W5** | HTML report + `fix --plan` (Markdown patch plans, never auto-apply) | planned |

## Why this exists

The Claude Code ecosystem grew fast in 2026, and most of us now run dozens or hundreds of skills, MCPs, and CLAUDE.md rules. Existing tools fall into two camps:

- **Static linters** (`cclint`, `agnix`, `AgentLinter`) check whether your config matches best practices on paper.
- **`/insights`** gives you a 30-day workflow summary.

Neither answers the actual question: *of all this config you wrote, what part is doing anything?*

`cc-radar` reads your real session jsonl logs and ties every finding back to specific configuration items — with evidence you can click into. No statistics fabricated, no generic suggestions.

## Design principles

- **Evidence over rules.** Every finding cites the session turn that produced it.
- **Evidence tiers**, not percentages. `confirmed` / `likely` / `weak` / `unknown` — we don't show numbers we can't justify.
- **Local-first.** Default mode (`--no-llm`, planned for W2) needs zero API keys and uploads zero data. LLM-based checks (W3+) are opt-in via `--llm`, use your own Anthropic key, and never round-trip session content without redaction.
- **Plans, not auto-fixes.** v0.1 `fix --plan` outputs a Markdown change proposal. Auto-apply is deferred until LLM judges have calibrated precision.

## Privacy

Everything runs locally. The W1 `doctor` command performs zero network I/O. Future LLM-based checks (W3+) are opt-in and use your own Anthropic API key.

## Tech

Python 3.11+ · `typer` · `rich` · `python-frontmatter` · `pytest`. Tolerant jsonl parser (skips malformed lines without crashing). Frozen dataclasses for parsed entities. Strict TDD — 38 tests cover every public function.

## Status & contributing

Pre-release, single-maintainer pace. Issues and feature requests welcome. PRs welcome after v0.1 W5 ships (interface may shift before then).

## License

MIT
