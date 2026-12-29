# Release Coordinator
By [Lex from SigmaStudioz](https://github.com/sigmastudioz).

One agent at a time owns every action that changes what users get, on any project and any channel:
deploys, packages, app stores, infrastructure, flags, docs, social posts and newsletters. It works from
fresh reads, makes pull requests mergeable and merges them to trunk when they are green, ships only what
the owner approved in its own chat, reads the result back from the live target, and draws a release board
in the chat. Agents from Claude Code, Codex, Cursor and other tools take part through one coordination
file that every agent can read.

- [SKILL.md](skills/release-coordinator/SKILL.md): the rules, taking the role, getting changes mergeable,
  the release loop, the board, mismatches, handover and the report.
- [references/coordination-file.md](skills/release-coordinator/references/coordination-file.md): the shared
  file's template, who writes which section, and the snippet for each repository's agent instructions.
- [references/release-methods.md](skills/release-coordinator/references/release-methods.md): what ships
  each kind of unit or channel, where to read it back, and how to undo it.
- [references/field-lessons.md](skills/release-coordinator/references/field-lessons.md): rules learned from
  a month of releases run by several concurrent agent sessions.
- `scripts/release_state.py`: a git release line against its trunk, in both directions. Read-only.
- `scripts/board.py`: the coordination file as a markdown board, or as an HTML fragment for an in-chat
  widget. Read-only.
- `scripts/board_mcp.py` and `scripts/board_view.html`: an optional MCP server whose `release_board` tool
  shows the same board as a widget in MCP Apps hosts such as Cursor and the Codex app. Setup in
  [references/board-widget.md](skills/release-coordinator/references/board-widget.md).

All three scripts use the Python standard library only. They never write refs or the coordination file,
and they upload nothing.

## Install

In Claude Code 2.1.275 or later:

```
/plugin install release-coordinator --marketplace sigmastudioz/agent-skills
```

## Using it in each tool

| Tool | What it needs |
| --- | --- |
| Claude Code | Install the plugin, or link the skill folder into `~/.claude/skills/`. The board draws with `mcp__visualize__show_widget` where that tool exists, and as markdown elsewhere |
| Codex | Install the plugin, or copy the skill folder into `~/.codex/skills/`. The board prints as markdown; connect `board_mcp.py` to show it as a widget in the Codex app |
| Cursor | Install the plugin, or keep the skill folder in the project. Connect `board_mcp.py` to show the board as a widget. Cursor agents that do not load skills still follow the release snippet the coordinator adds to the repository's agent rules |
| Any other agent | Reads `RELEASE-COORDINATION.md` and the repository's `AGENTS.md`; no skill loader is needed to take part as a builder |

The coordinator role itself needs an agent that loads this skill. Builders only need the snippet.
