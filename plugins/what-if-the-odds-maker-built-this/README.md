# What If the Odds-Maker Built This

By **[Lex from SigmaStudioz](https://github.com/sigmastudioz)** · MIT · version 2.0.2.

Numbers before opinions for a go/no-go, sizing or build-versus-buy call: the expected value and the break-even from
the numbers already in hand, how much the sample can really tell, and the one variable whose value flips the
decision. The name supplies the habit of running the numbers first; the advice has to earn its place through
arithmetic you can check and a flip point you can measure.

## When to use it

Use it when a decision rests on figures the user already has: a short paper run, an A/B readout, a vendor's
accuracy claim, outage hours against a managed service's price, a pilot's first weeks. Most requests are reviews:
ask to "have the Odds-Maker take a look" or "have the Odds-Maker run the numbers" on a result to act on or a cost to approve. The answer
leads with a verdict, then what the numbers say (value per unit and break-even, arithmetic shown), how sure the
sample lets you be and what would flip it, and one next step with the result that would change the call.

A plain fix with no decision in it (a format string, a typo, a one-line bug) gets the edit and one cheap check, not
an analysis. The Inventor changes the mechanism, the Theorist finds the rule behind past cases, the Scaler changes the scale and the Stress-Tester
runs the bad day; the Odds-Maker weighs the odds of one choice.

## Four supporting capabilities

| Capability | What it contributes to the numbers-first move |
| --- | --- |
| Unit Value | The expected value per unit (per trade, month, year or visitor) from the supplied inputs, with the arithmetic shown |
| Break-Even | The value of the key variable at which the expected value is zero, solved from the same inputs |
| Sample Read | An interval on the estimate from its count, the sample needed to tell it apart from break-even, and any supplied base rate applied |
| Swing Variable | The one variable whose plausible range crosses break-even, its flip point and a concrete value on each side |

A decision with numbers in it gets all four in a few lines each. They are not phases or separate reports.

## Invocation and installation

Once installed, ask naturally or explicitly invoke the portable identifier:

```text
Use $what-if-the-odds-maker-built-this to tell us whether this paper result justifies going live.
Have the Odds-Maker run the numbers on the managed-database quote before we sign.
What if the Odds-Maker built this checkout test readout?
```

The display name remains **What If the Odds-Maker Built This**. After this addition is published at the selected
repository revision:

```sh
npx skills add sigmastudioz/agent-skills --skill what-if-the-odds-maker-built-this
```

For Claude Code at a published revision:

```text
/plugin install what-if-the-odds-maker-built-this --marketplace sigmastudioz/agent-skills
```

Claude, Cursor, Codex and Antigravity manifests are included; host catalogs live at the collection root. Local
availability is separate from publication, marketplace approval and remote installation.

## Scope and resources

Reading and advice only, unless the request authorizes more. Invocation adds no deployment, spending, account,
trading, destructive-action or delegation authority. No runtime, package or external service is required. The name
does not request character roleplay. Every number is supplied, computed with the arithmetic shown, or labelled as an
assumption; every probability comes from a supplied count, a supplied base rate or an interval computed from a
count. It is analysis, not financial advice.

## Evaluation

The role-named candidate scored 15/16 on the saved held-out case. The predecessor scored 16/16 on the same case.

### Evaluation of the previous wording

The frozen protocol, rubric, fixtures, recorded runs and results live in the collection's
maintainer evaluation archive, outside this plugin. Blind-scored on five cases (one held out), the first
version scored 69 of 70 against 59 for the name alone; the self-improved version scored 68 and was not installed.
Version 1.1 is the same content in the collection's shared lens format (verdict-first review order and a capability
table). Re-scored blind beside the name alone and version 1.0 on the held-out case and two development cases, it
scored 38 of 38 against 37 for version 1.0 and 30 for the name alone. On the held-out case a second sample of every
arm was scored separately: 16 for version 1.1, 15 for version 1.0 and 10 for the name alone (first sample 16, 15 and
14), so the skill's held-out lead held in both samples while the name alone varied by four points. The name alone
already runs expected value, break-even and an interval; the skill adds the named swing variable with its flip
point and one next step. Package validation proves wiring, not efficacy; one or two samples per cell do not
establish significance.
