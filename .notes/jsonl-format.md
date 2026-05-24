# Claude Code Session JSONL Format

Inspected from: `~/.claude/projects/`  
Date: 2026-05-24  
Sample file: moneyweb project, session `8367d68a` (14MB, ~3500 records)  
Also cross-checked against 5 other projects for Skill events.

---

## 1. File Structure

One JSON object per line (JSONL). Each record has a `type` field as the discriminator.

### Record types observed

| type | description |
|------|-------------|
| `user` | User turn (human message or tool result) |
| `assistant` | Assistant turn (text, thinking, tool_use) |
| `system` | Session lifecycle marker (start/end of conversation loop) |
| `permission-mode` | Permission setting snapshot |
| `file-history-snapshot` | File state snapshot |
| `last-prompt` | Tracks leaf uuid of latest prompt |
| `ai-title` | AI-generated session title |
| `custom-title` | User-set session title |
| `agent-name` | Agent name metadata |
| `attachment` | File attachment |
| `queue-operation` | Internal queue event |

---

## 2. Common Envelope Fields

Present on `user` and `assistant` records (and most others):

```json
{
  "type": "user" | "assistant",
  "uuid": "<uuid>",
  "parentUuid": "<uuid>",
  "sessionId": "<uuid>",
  "timestamp": "<ISO-8601>",
  "isSidechain": false,
  "userType": "external",
  "entrypoint": "cli",
  "cwd": "<absolute-path>",
  "version": "<semver>",
  "gitBranch": "<branch-name>"
}
```

---

## 3. User Record

```json
{
  "type": "user",
  "uuid": "<uuid>",
  "parentUuid": "<uuid>",
  "sessionId": "<uuid>",
  "timestamp": "<ISO-8601>",
  "promptId": "<uuid>",
  "permissionMode": "default",
  "userType": "external",
  "entrypoint": "cli",
  "cwd": "<path>",
  "version": "<semver>",
  "gitBranch": "<branch>",
  "imagePasteIds": [],
  "isSidechain": false,
  "message": {
    "role": "user",
    "content": [<content-block>, ...]
  }
}
```

### User content block types

- **text block** (human message):
  ```json
  { "type": "text", "text": "<message text>" }
  ```

- **tool_result block** (tool output returned to model):
  ```json
  {
    "type": "tool_result",
    "tool_use_id": "<toolu_...>",
    "content": "<stdout string>",
    "is_error": false
  }
  ```
  Note: `content` is a **string or list of blocks** — do not assume scalar. Both shapes exist in live data (confirmed by sampling). Guard for both when parsing.

- **image block**:
  ```json
  { "type": "image", "source": { ... } }
  ```

---

## 4. Assistant Record

```json
{
  "type": "assistant",
  "uuid": "<uuid>",
  "parentUuid": "<uuid>",
  "sessionId": "<uuid>",
  "timestamp": "<ISO-8601>",
  "requestId": "<req-id>",
  "userType": "external",
  "entrypoint": "cli",
  "cwd": "<path>",
  "version": "<semver>",
  "gitBranch": "<branch>",
  "isSidechain": false,
  "message": {
    "id": "<msg_...>",
    "type": "message",
    "role": "assistant",
    "model": "claude-opus-4-7",
    "stop_reason": "tool_use" | "end_turn" | null,
    "stop_sequence": null,
    "stop_details": null,
    "content": [<content-block>, ...],
    "usage": { ... }
  }
}
```

### Assistant content block types

- **text block**:
  ```json
  { "type": "text", "text": "<response text>" }
  ```

- **thinking block** (extended thinking):
  ```json
  { "type": "thinking", "thinking": "<thinking text>", "signature": "<sig>" }
  ```

- **tool_use block**:
  ```json
  {
    "type": "tool_use",
    "id": "<toolu_...>",
    "name": "<ToolName>",
    "input": { ... },
    "caller": { "type": "direct" }
  }
  ```

### Usage field (always present on assistant records)

```json
"usage": {
  "input_tokens": 6,
  "cache_creation_input_tokens": 23595,
  "cache_read_input_tokens": 16363,
  "output_tokens": 1114,
  "server_tool_use": {
    "web_search_requests": 0,
    "web_fetch_requests": 0
  },
  "service_tier": "standard",
  "cache_creation": {
    "ephemeral_1h_input_tokens": 23595,
    "ephemeral_5m_input_tokens": 0
  },
  "inference_geo": "",
  "iterations": [
    {
      "input_tokens": 6,
      "output_tokens": 1114,
      "cache_read_input_tokens": 16363,
      "cache_creation_input_tokens": 23595,
      "cache_creation": { ... },
      "type": "message"
    }
  ],
  "speed": "standard"
}
```

---

## 5. Skill Tool_Use Event (CRITICAL)

**Found in real data**: YES — 71 events across 6 files.

### Exact structure

```json
{
  "type": "tool_use",
  "id": "<toolu_...>",
  "name": "Skill",
  "input": {
    "skill": "<skill-name>",
    "args": "<optional string>"
  },
  "caller": { "type": "direct" }
}
```

### Key facts

| field | value |
|-------|-------|
| `name` | always `"Skill"` (capital S) |
| `input.skill` | skill name string, e.g. `"superpowers:brainstorming"`, `"idea-creator"`, `"lark-doc"` |
| `input.args` | optional string; present in some events, absent in others |
| `invocation_trigger` | **NOT present** — neither in the tool_use object nor in `input` |
| `caller.type` | always `"direct"` in observed data |

### Input key combinations observed

- `{"skill": "<name>"}` — most common (no args)
- `{"skill": "<name>", "args": "<string>"}` — when user passes arguments

### Path to skill name

```
record.message.content[i].input.skill
```
where `record.message.content[i].name == "Skill"`

### Sample skills seen in real data

`superpowers:brainstorming`, `superpowers:writing-plans`, `superpowers:subagent-driven-development`, `superpowers:executing-plans`, `idea-creator`, `research-review`, `research-refine`, `novelty-check`, `excalidraw-diagram`, `lark-doc`, `claude-hud:setup`, `claude-hud`

---

## 6. Decisions / Ambiguities for Downstream Parser

1. **`invocation_trigger` does not exist** in any observed Skill event. Task 11 (doctor.check_skill_events) should NOT rely on this field. Detection must use `name == "Skill"` + `input.skill`.

2. **`input.args` is optional**. Parser must handle both `{"skill": "X"}` and `{"skill": "X", "args": "Y"}`.

3. **`usage` is always present** on assistant records, including detailed `cache_creation_input_tokens` and `cache_read_input_tokens`. Token accounting is feasible from assistant records alone.

4. **`tool_result.content` can be a string or list**. Both shapes observed in live data (confirmed by sampling); guard for both when parsing.

5. **`thinking` blocks appear** before `tool_use` blocks in the same content array when extended thinking is active. Content is an ordered list — do not assume text-only.

6. **Multiple content blocks per assistant message** is the norm when tools are used. A single message can contain: `[thinking, tool_use]` or `[text]` or `[thinking, text]`.

7. **Sidechain messages** (`isSidechain: true`) exist — these are sub-agent turns. Parser should track this flag for filtering.

8. **`system` records** with `subtype` field mark conversation boundaries (start/end). Useful for segmenting sessions.

9. **`caller.type`** is always `"direct"` in observed data. Not useful for distinguishing skill types.

10. **Zero Skill events is a valid case.** Skill events WERE found in this user's data (71 events, 6 projects), but a session or project with no Skill events is entirely normal. A downstream parser extracting Skill events must return an empty list — not raise an error — when none are present. Do not treat an empty result as a parse failure.

---

## W1 Smoke Test Result (2026-05-24)

Ran `cc-radar doctor` against real `~/.claude/` (wxq's data):

| Check | Status | Detail |
|---|---|---|
| sessions | ✓ OK | Found 43 session(s) under ~/.claude/projects/ |
| skill_events | ✓ OK | Found 72 Skill tool_use event(s) across 43 session(s) |
| skills | ✓ OK | Found 123 personal skill(s) |
| claude_md | ✓ OK | global: 67 lines, ~15 candidate rules |

**Fork decision: GREEN.**

The jsonl Skill event detection works on real data. W2 plan proceeds as originally designed — no need to fall back to CLAUDE.md-only mode. Downstream diagnostics (Unused / Missed Trigger / CLAUDE.md Violations) can all proceed.
