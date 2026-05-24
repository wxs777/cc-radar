# cc-radar

> Find Claude Code config that silently does nothing.

cc-radar audits your local Claude Code data and reports which skills and CLAUDE.md rules are quietly broken — based on evidence from your real session history, not static rules.

**Status**: alpha (v0.1 in active development; W1 = `doctor` command shipped, full audit coming).

## Try it

```bash
# Clone and install in editable mode (no PyPI release yet):
git clone https://github.com/wxs777/cc-radar
cd cc-radar
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

# Health-check your local Claude Code data:
cc-radar doctor
```

## Roadmap

- v0.1 W1 (now) — `cc-radar doctor` health check
- v0.1 W2 — `cc-radar audit` Unused skills report
- v0.1 W3 — Missed Trigger diagnostic + Judge calibration
- v0.1 W4 — CLAUDE.md violations diagnostic
- v0.1 W5 — HTML report + `fix --plan` + GitHub release

## Privacy

Everything runs locally. Future LLM-based checks (W3+) are opt-in via `--llm`; you bring your own Anthropic API key.

## License

MIT
