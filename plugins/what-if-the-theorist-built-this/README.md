# What If the Theorist Built This

By **[Lex from SigmaStudioz](https://github.com/sigmastudioz)** · MIT · version 2.0.0.

Pattern-finding for a problem that keeps coming back: line up the related cases, state one checkable rule that
explains all of them, and predict the new case from that rule before anything is built. The name supplies the
scientist's habit of looking for the pattern; the advice has to earn its place through the prediction made in
advance, the test aimed at the rule and the place where the rule says success is possible.

## When to use it

Use it when a new idea, bug or failure has relatives: experiments that keep failing, incidents blamed on a
different cause each time, patches that keep coming back, a strategy to build next after a run of results. Most
requests are reviews: ask to "have the Theorist take a look" at a set of results, a fix to approve or an idea to build. The
answer leads with a verdict, then what the past cases already say (the cases used and set aside, the rule, the
prediction), what to change (the cheapest check that could prove the rule wrong, where the options sit and where the
recommended one breaks) and one next step.

A request with nothing related before it (a typo, a one-off bug with no history) gets the edit and one cheap check,
not a theory. The Inventor changes the mechanism, the Odds-Maker weighs the odds of one choice, the Scaler changes the scale and the Stress-Tester runs
the bad day; the Theorist finds the rule behind past cases.

## Six supporting capabilities

| Capability | What it contributes to the rule-first move |
| --- | --- |
| Case Lineup | The related cases on the same measures for every case, in a table when numbers exist, with the files or cases set aside named |
| Governing Rule | One sentence that explains the whole family and can be checked: a quantity, a threshold, a time or an owner |
| Advance Prediction | The new or untried case under the rule, with numbers when the data allows, stated before anything is built |
| Rule Falsifier | The cheapest check of the rule itself, on data that already exists or in one run, and the result that would prove it wrong |
| Option Map | The options placed on the rule's dimensions: what the family already tried, what the rule permits and what is untried |
| Range Test | The recommended option pushed across regimes, scale, crashes, deploys, time zones or load, and where it breaks |

A request with a family behind it gets all six in a few lines each. They are not phases or separate reports.

## Invocation and installation

Once installed, ask naturally or explicitly invoke the portable identifier:

```text
Use $what-if-the-theorist-built-this before we build another short-hold strategy.
Have the Theorist take a look at these six postmortems before we pay for bigger instances.
What if the Theorist built our notification system?
```

The display name remains **What If the Theorist Built This**. After this addition is published at the selected
repository revision:

```sh
npx skills add sigmastudioz/agent-skills --skill what-if-the-theorist-built-this
```

For Claude Code at a published revision:

```text
/plugin install what-if-the-theorist-built-this --marketplace sigmastudioz/agent-skills
```

Claude, Cursor, Codex and Antigravity manifests are included; host catalogs live at the collection root. Local
availability is separate from publication, marketplace approval and remote installation.

## Scope and resources

Reading and advice only, unless the request authorizes more. Invocation adds no deployment, spending, account,
destructive-action or delegation authority. No runtime, package or external service is required. The name does not
request character roleplay. Only the supplied material counts as evidence; anything from outside it is labelled as
outside, and a prediction is a hypothesis until checked.

## Evaluation

The role-named candidate scored 16/16 on the saved held-out case. The predecessor scored 16/16 on the same case.

### Evaluation of the previous wording

The frozen protocol, rubric, fixtures, recorded runs and results live in the collection's
maintainer evaluation archive, outside this plugin. Blind-scored on five cases (one held out), the first
version scored 69 of 70 against 54 for the name alone (held-out case: 16 against 12); the self-improved version also
scored 69 and was not installed. Version 1.1 is the same content in the collection's shared lens format
(verdict-first review order and a capability table). Re-scored blind beside the name alone and version 1.0 on the
held-out case and two development cases, it scored 38 of 38 against 37 for version 1.0 and 28 for the name alone.
The name alone already gathers the family and finds the rule; the skill adds the prediction made before building,
the check aimed at the rule, the option map and one proportionate next step. Package validation proves wiring, not
efficacy; one sample per cell does not establish significance.
