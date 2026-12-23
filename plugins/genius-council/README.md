# Genius Council

By **[Lex from SigmaStudioz](https://github.com/sigmastudioz)** · MIT · version 2.0.0.

One decision, weighed through ten named problem-solving habits at once: seat only the members whose habit changes
the answer on the supplied facts, keep one member arguing the other side, show where they disagree and what would
settle it, and end with one call. Each role names a habit. Seat it when its reasoning changes the decision.

## When to use it

Use it when a choice with money, customers, safety or a deadline at stake needs opposing views before one
recommendation: a rewrite against a customer deadline, a paper strategy about to go live at five times the size, an
AI agent that would move money on its own, a contract bigger than the business that would sign it. Ask to "convene
the Genius Council", "put this to the Genius Council" or "have the council look at" a plan. The answer leads with a
verdict, names who is seated and why (and who sits out), gives each seated member a take on the numbers, maps the
disagreements to the figure or test that settles each one, and closes with one call, its first step and a tripwire.

A bounded edit with no decision in it (a label, a typo, a one-line value) gets the fix and one cheap check, not a
council.

## Five supporting capabilities

| Capability | What it contributes to the council's call |
| --- | --- |
| Seating | Only the members whose habit changes the answer on these facts, usually three to five, each with the line in the facts that calls for them; the rest named as sitting out |
| Takes on the numbers | Each seated member's own move applied to the supplied figures, so no two takes make the same point |
| One dissent | One member makes the best case for the direction the others reject, with numbers, not a strawman |
| Where they disagree | Who against whom, what each side protects, and the record, figure or test that would decide it, preferring data already on hand |
| One call | A recommendation that answers the dissent, one first step with when, and a tripwire with a threshold from the facts and who acts on it |

The ten seats: the Inventor, the Theorist, the Odds-Maker, the Scaler, the Stress-Tester, the Steward, the Refiner, the Detective, the Tactician and the Lookout. Each has a one-line move in the skill; when the matching `what-if-the-<seat>-built-this` lens
skill is installed, a seated member can draw on its fuller version.

## Invocation and installation

Once installed, ask naturally or explicitly invoke the portable identifier:

```text
Use $genius-council on whether we rewrite the platform or ship SSO first.
Put this to the Genius Council: go live Monday at five times the size?
Have the council look at this supply contract before I sign it.
```

The display name remains **Genius Council**. After this addition is published at the selected repository revision:

```sh
npx skills add sigmastudioz/agent-skills --skill genius-council
```

For Claude Code at a published revision:

```text
/plugin install genius-council --marketplace sigmastudioz/agent-skills
```

Claude, Cursor, Codex and Antigravity manifests are included; host catalogs live at the collection root. Local
availability is separate from publication, marketplace approval and remote installation.

## Scope and resources

Reading and advice only, unless the request authorizes more. Invocation adds no deployment, spending, account,
trading, sending, destructive-action or delegation authority. No runtime, package or external service is required;
the lens skills are optional. The names do not request character roleplay: each is a label on a take, with no voices
or claims about what the real people think. Every number is supplied, computed with the arithmetic shown, or marked
as assumed.

## Evaluation

In the saved role-name comparison, v3 scored 68/70 on five cases and 11/12 on two further cases. Draft v4 scored 66/70 and 11/12. This package uses the v3 roster and permits grouped file references for repository reviews. The scores apply to the frozen text in the study.
