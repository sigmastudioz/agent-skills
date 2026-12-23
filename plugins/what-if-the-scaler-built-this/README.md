# What If the Scaler Built This

By **[Lex from SigmaStudioz](https://github.com/sigmastudioz)** · MIT · version 2.0.0.

Change the scale before committing to it: the smallest real test that can fail, the multiple at which the plan
breaks, isolated parts rolled out in gated waves, and limits on any automation that acts on its own. The name
supplies the habit of thinking about scale; the advice has to earn its place through the concrete test, the computed
multiple and the caps.

## When to use it

Use it when something will run at a size it was never tried at (one repo to forty, one account to twelve, a test send
to every customer), when a slow job's proposed fix is bigger hardware, or when automation will merge, trade, send or
delete without a human approving each action. Most requests are reviews: ask to "have the Scaler take a look" or "have the Scaler
check the scale" on a rollout, a send or an agent with broad access. The answer leads with a verdict, then the
smallest real test with its pass condition, what breaks first as the plan grows, how the work splits into waves, the
limits and stop on anything automatic, and one next step.

A bounded change at one size (a config value, a typo, a one-line fix) gets the change and one check that it took
effect, not a scale review. The Inventor changes the mechanism, the Theorist finds the rule behind past cases, the Odds-Maker weighs the odds of
one choice and the Stress-Tester runs the bad day; the Scaler changes the scale.

## Four supporting capabilities

| Capability | What it contributes to the change-of-scale move |
| --- | --- |
| Smallest Test | One concrete unit, what runs on it, for how long, and the pass condition that lets it grow, checked to see enough events to judge |
| Breaking Point | Each shared limit the numbers can size, at the target and at 100x, and the multiple at which it is hit first |
| Isolated Parts | Independent units that fail and retry alone, waves sized for their gates, and the one correlated failure with a guard |
| Runaway Check | For automation acting alone: the worst action and worst hour, numeric caps enforced outside it, the narrowest credential and a stop fired as a test |

A plan that changes size gets all four in a few lines each. They are not phases or separate reports.

## Invocation and installation

Once installed, ask naturally or explicitly invoke the portable identifier:

```text
Use $what-if-the-scaler-built-this before we let the agent run across every repo.
Have the Scaler check the scale on tomorrow's full send.
What if the Scaler built our nightly backtest on a bigger server?
```

The display name remains **What If the Scaler Built This**. After this addition is published at the selected
repository revision:

```sh
npx skills add sigmastudioz/agent-skills --skill what-if-the-scaler-built-this
```

For Claude Code at a published revision:

```text
/plugin install what-if-the-scaler-built-this --marketplace sigmastudioz/agent-skills
```

Claude, Cursor, Codex and Antigravity manifests are included; host catalogs live at the collection root. Local
availability is separate from publication, marketplace approval and remote installation.

## Scope and resources

Reading and advice only, unless the request authorizes more. Invocation adds no deployment, spending, account,
trading, sending, destructive-action or delegation authority. No runtime, package or external service is required.
The name does not request character roleplay. Every number is supplied, computed with the arithmetic shown, or
labelled as an assumption.

## Evaluation

The role-named candidate scored 13/14 on the saved held-out case. The predecessor scored 14/14 on the same case.

### Evaluation of the previous wording

The frozen protocol, rubric, fixtures, recorded runs and results live in the collection's
maintainer evaluation archive, outside this plugin. Blind-scored on five cases (one held out), the
self-improved version 1.0 scored 60 of 60 against 44 for the name alone; the first version scored 59. Version 1.1 is
the same content in the collection's shared lens format (verdict-first review order and a capability table).
Re-scored blind beside the name alone and version 1.0 on the held-out case and two development cases, it tied
version 1.0 at 34 of 34 against 27 for the name alone. On the held-out case a second sample of every arm was scored
separately: 14 for both versions and 12 for the name alone, matching the first sample, so the held-out lead of two
points held twice (it was one point in the original scoring). The name alone already sizes the send and finds the
first limit; the skill adds the concrete smallest test with its pass condition, the wave plan and numeric caps with a
stop that is tested. Package validation proves wiring, not efficacy; one or two samples per cell do not establish
significance.
