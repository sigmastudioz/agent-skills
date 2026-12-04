# Tutor Modes

By **[Lex from SigmaStudioz](https://github.com/sigmastudioz)** · MIT · version 1.0.0.

Nine named teaching styles for learning, review and quizzing on any topic. The skill ships a
versioned JSON table (`references/modes.json`) and tool-agnostic rules for one-shot versus
session modes, quiz scorekeeping, and where mode instructions attach in a host.

Hosts keep their own parsers, exit words, idle clocks, grader prompts and spoken progress lines.
This package does not run code or call the network.

## Changes in 1.0.0

First release: schema v1 table with nine modes and the method page in [SKILL.md](skills/tutor-modes/SKILL.md).

## Install

```sh
npx skills add sigmastudioz/agent-skills --skill tutor-modes
```

For Claude Code, register this repository and select `tutor-modes@sigmastudioz`.
Claude, Cursor and Codex manifests are included. Native marketplace review and activation
are separate; this package has no directory submission or approval implied by its creation.

## What you get

- **Mode table** — ids, titles, trigger names (including speech aliases), kind, shape and voice.
- **Method page** — when each mode fits, how sessions run, quiz protocol, and how to load the JSON safely.

Do not copy `shape` strings into the SKILL body; the JSON file is the single source for that wording.

## Limits

Guidance only: no executable helper, required service or automatic account changes.
See [Privacy](../../PRIVACY.md). Support: [GitHub Issues](https://github.com/sigmastudioz/agent-skills/issues).

[Skill instructions](skills/tutor-modes/SKILL.md) are the operative contract for agents that read the skill.