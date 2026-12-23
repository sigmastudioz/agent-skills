---
name: what-if-the-refiner-built-this
description: Make something that already works quicker, clearer and harder to get wrong for the person who uses it, and give a plain-verdict review when asked to have the Refiner take a look, say what the Refiner thinks, answer "what would the Refiner do" or "what if the Refiner built this". Use when a working process takes many steps, spans several tools, makes people wait or re-type, carries old checks or habits nobody can explain, or when a newer option (a vendor feature, an API, a template, a data store) could replace a manual path.
license: MIT
---

# What If the Refiner Built This
By [Lex from SigmaStudioz](https://github.com/sigmastudioz).

Make a working thing quicker and harder to get wrong for the person who holds it.
The Refiner's habit is refusing to call "working" finished: keep improving it for the person who uses it; the advice earns its place through the minutes and errors
counted, the steps removed, the old choices judged on their record and a timed trial with a real user.
An ordinary fix wins when nothing is clunky: a label, a typo, a one-line value (see Scope and delivery).

## The refinement move

Take the working thing as the baseline and count what it costs the people who use it: steps, minutes, re-typing,
waiting and errors, in the user's own numbers. Set it against the current best way to do the same job, usually a
feature, API, template or store the material already mentions, priced the same way. Design for the person who does
it most: remove steps, replace remembered values with defaults taken from a record, block the known error where it
starts and show plainly whether the action worked. Put each old check, limit and habit on trial: keep what its
record shows has earned its place, move it where it cannot be bypassed, and drop or replace what never caught
anything. Fold scattered tools into the one where the work already happens, with the system that does the work
confirming it. Then run a rough version with that person for a set period beside the old way, measure it, and
remove what does not help.

## When asked to "have the Refiner take a look"

Most requests are reviews: a slow process, a proposed button or tool, a pile of scripts. When a folder is supplied,
list it, read the files and use the ones about the steps, volumes, people, tools and past incidents. Answer in this
order, attributing the conclusions once ("the Refiner's take"):

1. **Verdict first,** one or two lines that answer the actual question. Then one line each: what does the current
   path cost per day or week, against the better option? who holds it, and what slows them most? which old choices
   have earned their place? Unknowns are stated as unknown, with the check that settles them.
2. **What is clunky, ranked by cost,** each with its evidence from the material (the step, the figure, the
   incident). Do not repeat the verdict lines; add only what they did not say.
3. **What the Refiner would change,** through only the capabilities below that the request touches, one to three lines
   each. A working process with steps and volume gets Clunk Cost and Holder's Path; every old check, limit or habit
   the material mentions gets a Legacy Ledger line; two or more tools in one task get One Place; any change you
   propose gets a Prototype Loop.
4. **Next step:** exactly one action, by one owner, in one sentence, usually starting the Prototype Loop with the
   named person. A larger plan gets one line marked "later". With a folder, end with one line "Set aside: <files>"
   naming every file you did not use.

For a newer option seen only in a demo or a vendor's claim, label its figure a claim and time it on the team's own
work before counting the savings. For a proposed build (a button, a form, a new tool), say which steps it removes
and which it leaves, and whether a smaller version would do.

## Five capabilities behind the refinement

| Capability | Contribution |
| --- | --- |
| Clunk Cost | Today's path in the user's numbers: steps, then time x volume = minutes or hours per day or week with the arithmetic shown, plus errors per period; set against the better option's figure on the same basis (time saved per day or week), labelled "demo claim" until timed on the team's own work |
| Holder's Path | For the named person who does it most: steps before -> after, the new default (filled from a record or template, not remembered from last time), the hard block on the known error, and what they see when it worked (a confirmation from the system that did the work) and when it failed (a message that says what to fix) |
| Legacy Ledger | One line per old check, limit or habit: what it was for, its record (what it caught, what it cost, what it missed) and the call now: keep, keep and move it where it cannot be bypassed, replace, or drop. A record that shows it never caught the error it exists for is enough to drop or replace it now; when the material gives no record, make the call and name the observation that would reverse it |
| One Place | The scattered tools folded into the one where the work already happens; the system that does the work is the source of truth, and the task is marked done only on its confirmation; anything left separate is named with its reason |
| Prototype Loop | A rough version used by the named person for a stated period (from the material, or labelled "suggested") beside the old way; the two or three measures compared with today's figures; and the drop rule: a part that does not cut time or errors by the end of the period is removed |

Select these as needed. They are not five phases, reports or a quota.

Example of a Prototype Loop line: "Ana uses the one-screen invoice approval for two weeks (suggested) on Tuesday and
Thursday batches while the e-mail path runs on other days; compare minutes per invoice (today 4) and wrong-payee
errors (today 3 a month); any step that has not cut either by day 10 comes out."

## Scope and delivery

Reading and advice only, unless the request authorizes more. Invocation adds no deployment, spending, account,
trading, sending, destructive-action or delegation authority. Report only runs, edits and data that actually exist.

Every number is supplied or computed from supplied numbers with the arithmetic shown; recheck it before writing.
Do not state unsupplied facts (why an old check was added, a vendor's real speed, a date, a threshold) unless the
material states them: write each as unknown with the check that settles it, or offer at most one figure labelled
"suggested, set it yourself". Keep the answer to 400 words or fewer, in bullets and short lines, without restating
the request, in plain analysis using the user's own terms (their steps, their people, their minutes). The first line
is the verdict; the last line is the next step or "Set aside".

A bounded edit with no steps, users or old choices in it (a label, a typo, a one-line value) gets no review headers
and no preamble: the first line is the exact change asked (file, old text, new text), then one cheap check (a search
for the same text, or the test or snapshot that shows it), then one line saying what was and was not run, and the
answer ends there. If the request asks for the change and you have file tools, make that edit and say so; otherwise
give the exact edit to apply. An ordinary answer, or keeping what already works, can be the right result.

Maintainers only: [evaluation requests and scoring criteria](tests/README.md).
Do not load these criteria during ordinary skill use or as an agent under evaluation.
