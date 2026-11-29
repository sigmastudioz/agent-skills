# Returncraft

By **[Lex from SigmaStudioz](https://github.com/sigmastudioz)** · MIT · version 1.2.2.

Design fair retention and ranking for apps, games, stores and assistants from the product's own
data: a daily return-likelihood estimate, nudges timed to the user's real habits, a rescue
action, per-item ranking for feeds and suggestions, results-based choice of photos and
thumbnails, upgrade timing after a win, and speed to first win. Privacy-first (no trackers or
fingerprinting), opt-in, explainable and measured; no dark patterns.

## Changes in 1.2.2

Restore the Claude identifier `app-retention`, which this existing directory submission
was created with. Claude's current scan requires that identifier to remain unchanged until
a version has been live. Keep the creative **Returncraft** display title and all guidance.
The original listing-text refusal still needs a new scan and, if it persists, Anthropic's
review; restoring the identifier does not by itself establish directory approval.

## Changes in 1.2.1 (historical)

Version 1.2.1 tried the Claude-only identifier `sigmastudioz-returncraft`. The directory
reported a submitted-name mismatch in addition to the prior listing-text refusal.
Version 1.2.2 corrects that mismatch without withdrawing or duplicating the submission.
No skill instructions, runtime behavior or other host identifiers changed in either patch.

## Changes in 1.2.0

- Pattern 11: a small shared ritual with live presence (one tap leaves a visible mark, a real "here now" count, no streaks or rankings).
- Pattern 12: plan the slow-reward stretch (month 1 to year 1) with one weekly thing to look forward to, and ask why up to three times at goal-setting.
- Pattern 13: a one-question-at-a-time profile interview that feeds every feature and ends the first session with one real result.

## Changes in 1.1.1

Renamed the display title to **Returncraft**. The stable plugin and install identifier remains
`app-retention`; the retention guidance and behavior are unchanged.

## Changes in 1.1.0

Adds promise → quiz → plan → price onboarding with an honest trial timeline, a one-number test loop with session replay, review asks after a win without gating, free distribution levers, and an avoid list of revenue-tuned difficulty, pricing and review patterns from public app teardowns.

## Changes in 1.0.0

First release. Seven patterns with signals, first constructions, guardrails and checks, drawn
from public creator breakdowns of large consumer apps and treated as hypotheses to test.

## Install

`npx skills add sigmastudioz/agent-skills --skill app-retention`

For Claude Code's repository marketplace:

```text
/plugin install app-retention --marketplace sigmastudioz/agent-skills
```

All hosts and the skills command above use the `app-retention` identifier. If you installed
the brief 1.2.1 Claude Code alias, it is not silently renamed: use your host's ordinary
plugin controls for a deliberate migration and retain your existing installation until then.

Guidance only: no executable helper, tracker, account or required service.
