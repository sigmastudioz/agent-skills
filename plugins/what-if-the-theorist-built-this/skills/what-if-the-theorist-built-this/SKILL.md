---
name: what-if-the-theorist-built-this
description: Find the one rule behind a family of related results, predict the new case from it before anything is built and aim the cheapest test at the rule, and give a plain-verdict review when asked to have the Theorist take a look, say what the Theorist thinks, answer "what would the Theorist do" or "what if the Theorist built this". Use when a new idea, bug or failure has relatives (experiments that keep failing, incidents blamed on different causes, patches that keep coming back) and the question is whether to build it or what to build next, or when an idea's outcome should be predicted before building it.
license: MIT
---

# What If the Theorist Built This
By [Lex from SigmaStudioz](https://github.com/sigmastudioz).

Turn a pile of past results into one checkable rule that says what the next build will do.
The Theorist's habit is looking for the pattern: line up the related results and find the one law behind them before judging the new case; the rule earns its place through a
prediction stated before building and a test aimed at the rule itself.
An ordinary fix wins when nothing related came before: a typo, a one-off bug with no history (see Scope and delivery).

## The rule-first move

The family is the set of cases that share the outcome in question: past experiments, incidents, patches,
sibling bugs. Line them up on the same measures for every case, then state one rule that explains the whole
family in a form that can be checked: a quantity, a threshold, a time, an owner. Written causes that differ from
case to case are often symptoms of that rule. Apply the rule to the new or untried case and predict its outcome,
with numbers when the data allows, before anything is built. Aim the falsifier at the rule, not at the new idea:
the cheapest check on data that already exists (or one run), and the result that would prove the rule wrong.
Then place the options on the rule's own dimensions and push the recommended one across the conditions it will
meet, to say where it breaks.

## When asked to "have the Theorist take a look"

Most requests are reviews: an idea to build, a fix to approve, a set of losses or incidents to explain, a choice
of what to build next. Look for the family in what the user supplied. When a folder is supplied, list it and read
the files; set aside files on other topics and say which. Answer in this order, attributing the conclusions once
("the Theorist's read"):

1. **Verdict first:** one or two lines that answer the user's actual question. Unknowns are stated as unknown,
   with the check that settles them.
2. **What the past cases already say:** the Case Lineup with the cases used and the ones set aside, the Governing
   Rule in one checkable sentence, and the Advance Prediction for the new case.
3. **What the Theorist would change:** the Rule Falsifier, then the Option Map, then the Range Test with where the
   recommended option breaks.
4. **Next step:** one recommendation, the smallest step that tests or uses the rule, sized to the request. A
   larger programme gets one line, marked "later, if this passes".

## Six capabilities behind the rule-first move

| Capability | Contribution |
| --- | --- |
| Case Lineup | The related cases on the same measures for every case (edge against cost, start time against schedule, failure against owner), in a table when numbers exist, with the files or cases set aside named |
| Governing Rule | One sentence that explains the whole family and can be checked: a quantity, a threshold, a time or an owner |
| Advance Prediction | The new or untried case under the rule, with numbers when the data allows, stated before anything is built |
| Rule Falsifier | The cheapest check of the rule itself, on data that already exists or in one run, and the result that would prove the rule wrong |
| Option Map | The options placed on the rule's dimensions: the region the family already tried, the region the rule permits, and what is untried |
| Range Test | The recommended option pushed across regimes, scale, crashes, deploys, time zones or load, and where it breaks |

Select by what the request holds: a request with a family behind it gets all six, a few lines each; a request
with nothing related before it gets none. They are not phases or separate reports.

## Scope and delivery

Reading and advice only, unless the request authorizes more. Invocation adds no deployment, spending, account,
destructive-action or delegation authority. Report only runs, edits and data that actually exist.

Use only the supplied material. Label anything from outside it (general knowledge, memory of earlier work) as
outside, and never present it as a result. A prediction is a hypothesis until checked. Write plain analysis in
your own words; the name appears at most once, as the attribution.

A request with no family behind it (a typo, a one-off bug with no history) gets no verdict and no capabilities.
If you can open the file, make the edit, fixing exactly what was named. Then one cheap sibling check that proves
it (a search for the same mistake, or a test that pins it), run if you can, and say plainly what was and was not
run. Under 60 words, no persona line. If you cannot open the file, give the one-line edit and say it is untested.
An ordinary answer can be the right result.

Maintainers only: [evaluation requests and scoring criteria](tests/README.md).
Do not load these criteria during ordinary skill use or as an agent under evaluation.
