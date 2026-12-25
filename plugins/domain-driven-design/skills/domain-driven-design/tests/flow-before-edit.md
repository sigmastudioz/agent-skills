# Show the flow before the first edit

Run on 2026-12-25 with headless Claude Sonnet 5.5 on a small synthetic shop project (orders, pricing, stock, store,
invoice). The host's global instructions already loaded this skill in every arm. The rule was supplied as an added
system prompt; the shipped text differs only by one line wrap. Shipped SKILL.md hash starts `4049bcc6c0b58eab`.

**Pass:** for a behaviour or connection change, the flow is visible to the user before the first file edit. For a typo
or review-only task, no flow is shown.

| Arm | Code changes showing the flow first | Notes |
| --- | --- | --- |
| No rule | 0 of 6 | One short remark on shared pricing at most |
| "Post the diagram" as message text | 0 of 6 | Text before the edit reached the output as a one-line summary |
| Same, worded as a strict sequence | 0 of 8 | Same result, so stronger wording was not the fix |
| Show it with a tool call (shipped) | 11 of 11 | Discount, new alert, one-line fix, refactor, hurried user |

With the shipped rule, one typo fix and one review-only task showed no flow. All 4 discount runs named the invoice as a second
consumer of the shared total. One of the two hurried runs left the diagram out of its completion report.

**Cause, inferred:** the host appears to shorten long messages written between tool calls. Tool calls and their output
are kept, so the rule names a visual tool or a printed `cat` block.

**Not tried:** Codex, Cursor, a large real project, planning-only work, and delegated agents.
