# Harness Hygiene

By **[Lex from SigmaStudioz](https://github.com/sigmastudioz)** · MIT · version 1.2.0.

Audit installed skills, plugins and MCP servers for the context cost they add on every prompt.
Propose a per-project keep-list and change enablement only with the owner's explicit yes per
item. Prefer project-scoped enablement over global removal; never touch credentials.

## Install

```sh
npx skills add sigmastudioz/agent-skills --skill harness-hygiene
```

For Claude Code, register this repository and select the independent plugin:

```sh
claude plugin marketplace add sigmastudioz/agent-skills
claude plugin install harness-hygiene@sigmastudioz
```

Claude, Cursor and Codex manifests are included. Native marketplace review is separate from
repository availability.

## Skill mining

On request, [skill mining](skills/harness-hygiene/references/skill-mining.md) reads recent local agent
sessions read-only, lists multi-step requests that recur, and proposes each as a small
single-purpose skill. Nothing is created without the owner's yes per item; transcripts and the
candidate list stay on the machine.

## Audit script

`skills/harness-hygiene/scripts/audit_harness.py` is stdlib-only (Python 3.9+). It walks skill
roots, parses front matter, estimates tokens as `ceil(chars/4)`, lists duplicate names and
near-duplicate descriptions, and reports MCP **names and counts** only when settings files exist.

```sh
python3 skills/harness-hygiene/scripts/audit_harness.py --top 15
```

## Limits

- Read-only until the owner approves each change and an undo path is stated.
- Claimed percentages in the evidence note are not re-measured by this package.
- Packaging checks do not establish host efficacy or marketplace approval.

## Tests

Repository coverage: `tests/test_harness_hygiene.py` (temp trees, symlink de-dupe, no secret
leakage from fake MCP settings).
