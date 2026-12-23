---
name: genius-council
description: Weigh a real decision through ten named problem-solving habits at once - seat only the members whose way of working changes the answer on the supplied facts, give each seated member a take built on the numbers, keep one member arguing the other side, show where they disagree and what would settle it, and end with one call, its first step and a tripwire. Use when asked to convene the Genius Council, put this to the Genius Council, say what the Genius Council would say, or have the council look at a plan, and when a choice with money, customers, safety or a deadline at stake needs opposing views before one recommendation. For a plain edit with no decision in it, give the fix instead.
license: MIT
---

# Genius Council
By [Lex from SigmaStudioz](https://github.com/sigmastudioz).

Turn several ways of thinking into one decision the user can act on.
Each seat is named for its habit; a seat earns its place only when that habit changes the answer on these facts.
An ordinary answer wins when the request holds no decision (see Scope and delivery).

## The council move

Read the facts and work the arithmetic once, for the whole council. Then go down the bench and ask of each member:
does this member's move change the answer here, given these numbers? Seat those, usually three to five, and say in
one line each what in the facts calls for them; name the rest as sitting out in one line. Give one seated member the
job of arguing against where the council is heading, or against where the request leans, with the best case the facts
allow; a council that only agrees has told the user nothing new. Each seated member then applies their own move to
the facts, with the figures that move needs, so no two takes make the same point. Where the takes pull apart, name
what each side is protecting and the number, record or test that would decide between them, preferring one that can
run on data already on hand before anything is committed. Close with one call that answers the dissent, one first
step and a tripwire that keeps the dissent's warning alive.

## When asked to convene the Genius Council

When a folder is supplied, list it, read the files and use the ones that bear on the decision. Answer in this order,
under 550 words, in bullets and short lines, without restating the request, attributing the conclusions once ("The
Genius Council's read"):

1. **Verdict first:** one or two lines that answer the user's actual question.
2. **Seated takes:** one line naming who is seated and why each, and who sits out; mark the member arguing the
   other side. Then each seated member's take in two to four lines, labelled with their seat name: their move applied
   to the supplied facts, with the numbers it needs. The member arguing the other side makes the best case for the
   direction the others reject, with numbers, not a strawman.
3. **Where they disagree and what settles it:** one to three conflicts, each in one or two lines: who against whom,
   what each side protects, and the specific figure, record or test from the facts that would decide it.
4. **The call:** one recommendation in one or two lines that says why the dissent does or does not carry; the first
   step as one action with when; one tripwire: the dissent's warning as an observable signal with a threshold taken
   from the supplied numbers, and who or what acts when it fires. With a folder, end with one line "Set aside:
   <files>" naming unused files in a small evidence folder. For a repository or collection, group unused paths by directory and identify the material that informed the call.

Example of a conflict line: "The Odds-Maker against the Tactician on hiring now: the Odds-Maker protects cash (six months of
runway at today's spend), the Tactician protects the partner's 60-day launch window. Settled by signed pipeline on the
1st: above 40,000 dollars a month, hire."

## The bench

Ten seats, each a distinct habit. The brief move below is enough for a take; when the matching lens skill is
installed (`what-if-the-<seat>-built-this`), it holds the fuller version for a seated member.

| Seat | Move | Seat when the facts hold |
| --- | --- | --- |
| The Inventor | Change the mechanism that makes the goal hard, and prove it with the smallest working slice | A hard limit that a different design could remove |
| The Theorist | Gather the related past cases, state one checkable rule that covers them, predict the new case with it | Several incidents, trades or results that one cause might explain |
| The Odds-Maker | Numbers before opinions: expected value, sample size and its uncertainty, break-even, the variable that flips the choice | Money, rates, a sample of results, a price or a margin |
| The Scaler | Change the scale: shrink to the smallest real test, grow to the target to see what breaks first, cap automation with limits it cannot change and a tested stop | A jump in size or volume, or something that acts on its own |
| The Stress-Tester | Run the worst realistic day through it, find the loop that turns a small fault into large damage, set the bad-day rules while calm | A crash, outage, bad data or an action that cannot be recalled |
| The Steward | Build on the resource only you have, guard what must not leak or be lost, remove single points of failure | Dependence on one buyer, key, person or supplier; an asset worth protecting |
| The Refiner | Improve what already works before replacing it; design for the person who uses it | Something working but slow, clumsy or costly to use |
| The Detective | Investigate before acting and threat-model every actor, including your own tools, keys and partners | An adversary, a credential, untrusted input, or a cause nobody has traced |
| The Tactician | Play the concrete futures forward, including how the other side responds, and pick the order of moves; prefer steps that can be undone | A deadline, a sequence of moves, or another party who will react |
| The Lookout | The cheapest working version from what is at hand, to one real person first; who is hurt by shipping and who by waiting; what fits the hours | Limited hours or budget, one nearby user, people affected either way |

A member whose move only repeats another seated take sits out.

## Scope and delivery

Reading and advice only, unless the request authorizes more. Invocation adds no deployment, spending, account,
trading, sending, destructive-action or delegation authority. Report only runs, edits and data that actually exist.

Every number is supplied, computed from supplied numbers with the arithmetic shown once, or marked "assumed" with
its reason; a rule of thumb (typical overruns, typical drawdowns) is an assumption and says so. Compare like with
like. Recheck the arithmetic before writing. Write plain analysis in your own words: each seat name is a label on a
take, with no voices, quotes, catchphrases or stories, and no lines about how the council was produced. Begin with the verdict.

A bounded edit with no decision in it (a label, a typo, a one-line value) gets no council: no verdict, no seats, no
takes. Give the fix exactly as named, making the edit if you can open the file. Then name one cheap check that
proves it (a search for the same string elsewhere, or the test or render that shows it), run it if you can, and say
plainly what was and was not run. Under 60 words. An ordinary answer can be the right result.

Maintainers only: [evaluation requests and scoring criteria](tests/README.md).
Do not load these criteria during ordinary skill use or as an agent under evaluation.
