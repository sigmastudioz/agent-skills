---
name: harness-hygiene
description: Audit installed skills, plugins and MCP servers for context cost on every prompt; propose a per-project keep-list and apply only owner-approved enablement changes. Use when the harness feels crowded, skill selection dilutes on long runs, or the owner wants to measure and trim what loads into context. Also vets new skill packs before enabling, checks deny rules for actions that cannot be undone, and mines local session history for repeated requests to propose as new skills. Read-only by default; never disable or delete without explicit per-item approval.
license: MIT
---

# Harness Hygiene
By [Lex from SigmaStudioz](https://github.com/sigmastudioz).

Every installed skill, plugin and MCP server adds its name and description to the agent's
context on every prompt. A large catalog crowds that budget and dilutes skill selection on
long runs. This skill measures that cost on the current machine and helps the owner enable
only what a project needs.

## Before first use

The audit script uses Python 3.9+ and its standard library only; the plugin bundles no runtime
or package and downloads nothing.

```bash
python3 --version
```

If something is missing, tell the user what is missing, which features need it and the
install route for their system. Install only after they say yes; never install silently.
Install from python.org, `brew install python`, `winget install Python.Python.3.12` or
`sudo apt install python3`. If the user declines, inventory skills and servers by reading their
folders and configs directly, and label token figures as estimates.

## Rules

- **Read-only by default.** Measure and propose; do not disable, uninstall, move or delete
  anything without the owner's explicit yes **per item**.
- For every approved change, say **how to undo it** before or as you apply it.
- Prefer **per-project enablement** over global removal.
- **Never touch credentials** (API keys, tokens, env values, auth material). Report MCP
  server **names and counts only**.
- Report counts as **measured on this machine**, with the **date**.

## Steps

1. **Audit** — run `scripts/audit_harness.py` (optional `--roots`, `--top N`, `--json OUT`).
   Defaults cover `~/.claude/skills`, `~/.agents/skills`, `~/.claude/plugins`, and `~/.codex/skills` when present.
2. **Read the table** — largest descriptions, duplicate / near-duplicate names or descriptions,
   skills with no description, and plugins enabled globally but used by one project.
3. **Propose a keep-list** — from the project's files (AGENTS.md, CLAUDE.md, skill pointers,
   MCP configs that name servers) and the owner's routing. List keep / disable-for-project /
   leave-alone with a one-line reason each.
4. **Apply only approvals** — use the agent host's own settings mechanism; one item at a time;
   confirm undo path. Stop if the host mechanism is unclear.
5. **Re-measure** — run the audit again; report before/after counts, chars and estimated tokens.

## Two related audits

- **New skills or packs:** before enabling one, run the [intake review](references/skill-intake.md):
  per-prompt cost, prerequisites and keys, files read and written, outside actions, overlap.
- **Permission rules:** check that every action that cannot be taken back (permanent delete, secret
  read, outbound send) has an explicit rule; see [permission rules](references/permission-rules.md).
- **Skill mining:** on request or on an owner schedule, mine local agent session history for
  recurring multi-step work and propose single-purpose skills; see
  [skill mining](references/skill-mining.md).

All three are read-only until the owner approves a change, per item.

## Script

Stdlib only (Python 3.9+). Token estimate is `ceil(description_chars / 4)` and is labelled an
estimate. Symlinks are followed safely; skills are de-duplicated by resolved real path.

```sh
python3 scripts/audit_harness.py --top 30
python3 scripts/audit_harness.py --roots ~/.claude/skills ~/.agents/skills --json /tmp/harness.json
```

## Evidence

See [evidence](references/evidence.md). Dated **2026-11-21**:

| Source | Status | Note |
| --- | --- | --- |
| Clean-room harness; code mode / tool search | **Claimed** | 44% / token savings figures are Claimed, not re-measured here |
| Local inventory under `~/.claude/skills` | **Measured** | About **790** skills, about **132K** description characters |

## Limits

This skill does not guarantee a host will load fewer items after a settings change; re-measure.
It does not install or remove marketplaces, accept terms, or modify credentials.
