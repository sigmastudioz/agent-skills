# Watching a worker without its help

Use when a worker has no progress file, or you need to know whether it is working, failing or
waiting before its report arrives. Read only. Never write to a host's log, and print only titles,
folders and states: these logs hold everything typed and every tool output.

## 1. Best: make the log yourself at launch

You launch the worker, so make its event stream the log. Redirect it to a file outside the
workspace, then watch that file with the host's monitor facility (`tail -F`).

| Worker | Launch with an event stream (print/headless mode) | One line is |
| --- | --- | --- |
| Claude Code | `claude --print --output-format stream-json --verbose "…" > worker.jsonl` | one JSON event |
| Codex CLI | `codex exec --json "…" > worker.jsonl` | one JSON event |
| Cursor agent CLI | `cursor-agent -p --output-format stream-json "…" > worker.jsonl` | one JSON event |

Flags checked against each CLI's `--help` on 2026-11-28; recheck when a CLI updates. Interactive
(TUI) runs have no stream: give them a progress file in the brief instead.

## 2. Fallback: the host's own session log

For a worker you did not start, or a TUI run. Locations seen on one macOS machine, 2026-11-28:

| Host | Where | What it can tell you |
| --- | --- | --- |
| Claude Code | `~/.claude/projects/<folder>/<session>.jsonl`; subagents in `<session>/subagents/` | Full events: tool calls and results (with errors), turn ends, session title, working folder |
| Codex CLI | `~/.codex/sessions/<yyyy>/<mm>/<dd>/rollout-*.jsonl` (older ones compressed) | Full events: function calls and outputs, task started and task complete |
| Cursor agent CLI | `~/.cursor/chats/<hash>/<chat>/meta.json` and `store.db`; terminal output under `~/.cursor/projects/<folder>/terminals/` | Only the working folder and last-activity time (`updatedAtMs`); the chat store is not readable as events |

Find the right file by working folder and modification time, not by title text: titles also appear
quoted inside other sessions' logs.

## 3. Reading the state

From the last events:
- **Working:** a tool call is open, or a prompt or tool result is waiting for the model's reply.
- **Failing:** two or more consecutive tool results are errors.
- **Waiting on you:** the turn ended with a question, or a permission request is pending.
- **Finished:** a turn-end or task-complete event, with nothing open.
- **Stale:** no new event for a long time *and* no open tool call *and* no registered background
  task. A quiet log alone is not stale: long or background commands write nothing until they end.
  Where only an activity time exists (Cursor's chat store), report "quiet since <time>", not "stale".

The formats are internal to each host and change without notice. Report "unknown" for any shape you
do not recognise rather than guessing, and prefer the launch-time stream whenever you can choose.
