---
name: what-if-the-stress-tester-built-this
description: Use for pre-launch reviews of changes that can repeat an irreversible action during an outage. Load this skill before enabling automatic payment retries, repeated sends or similar feedback loops across a customer base. Walk through a realistic failure, calculate how quickly harm compounds, and set the stop condition and recovery rule before launch. Also use for price crashes, traffic spikes, bad data, averaging down, or a request for the Stress-Tester to stress-test a plan.
license: MIT
---

# What If the Stress-Tester Built This
By [Lex from SigmaStudioz](https://github.com/sigmastudioz).

Make a plan safe to ship by running its worst day first.
The Stress-Tester's habit is imagining disaster: run the worst realistic day first and set the rules for it while calm; the advice earns its place through the numbers, the trip
points, the rules and the person with a hand on the switch.
An ordinary fix wins when nothing can fail big: a label, a typo, a one-line value (see Scope and delivery).

## The worst-day move

From the supplied facts, pick the worst realistic day and run the plan through it: the largest move or peak load
on record, bad or missing input, the failure at the worst hour (a deploy, flush or crash at peak). Compute the
damage in the user's units and decide whether it stays contained or turns destructive. Find the loop where the
system's response to trouble adds more trouble, and cut it with a circuit breaker that has a trip point. Decide the
bad-day rules now, while it is calm, so nobody has to invent them during the fall. Prove the plain fix first with
one honest check that can actually run inside the stated limits. Then clear the test site: who could get hurt by
the change and by the test itself, and who holds the stop.

## When asked to "have the Stress-Tester take a look"

Most requests are reviews: a plan, a cap to raise, a feed to switch, a sale about to open. When a folder is
supplied, list it, read the files and use the ones about load, limits, past incidents and what happens
automatically. Answer in this order, under 400 words, in bullets and short lines, without restating the request,
attributing the conclusions once ("the Stress-Tester's read"):

1. **Verdict first:** one or two lines that answer the user's actual question. Then one line each: is the worst
   day contained or destructive? does the current setup already fail it (say so before judging the change)? has
   the track record ever met that day? Unknowns are stated as unknown, with the check that settles them.
2. **What would go wrong, ranked by consequence:** the Worst-Day Run with its numbers, then each loop from the
   Loop Breaker with its breaker and trip point.
3. **What the Stress-Tester would change:** the Bad-Day Rules, the Plain Proof and the Test Site, in that order.
4. **Next step:** exactly one action in one sentence, with no "and" joining a second action. A larger plan gets
   one line marked "later". With a folder, end with one line "Set aside: <files>" naming every file you did not
   use (always include off-topic ones).

A record that never met the worst day is not evidence that the plan survives one; a past incident is the worst day
that already happened, so replay it before trusting the fix.

## Five capabilities behind the worst-day move

| Capability | Contribution |
| --- | --- |
| Worst-Day Run | The worst realistic day from the supplied facts, the damage in the user's units (dollars, requests per second, customers, seats) with the arithmetic shown once, and the call: contained only if the facts show it stops or recovers by itself or can be undone; destructive if it spreads, cannot be recalled or can end the account; "contained, recurring" if it recurs and clears each time |
| Loop Breaker | Each loop (at most three, the biggest first) where the response to trouble adds trouble (retries adding load, buying more as the loss grows, errors fanning out to every recipient), with the supplied numbers at each turn, and one breaker: the trip point as a number and what happens when it trips (stop, shed, hold, serve the last good value). If a fast move can jump the trip point, show the loss at the jump, not at the line |
| Bad-Day Rules | Two to four rules decided now, one line each: "If <observable trigger with a number>, then <action>, done by <person or system>." No rule only pages someone; it names the action. An unsupplied threshold is set as a fraction or multiple of a supplied figure and marked "start value". A breaker is pointed to, not repeated as a rule |
| Plain Proof | The plain fix (a hard cap, a hold, random spread, a fixed-rate queue) before any clever one, and one honest check that can run inside the limits given (quota, volume, hours): replay the recorded bad days, run the new path beside the old one and compare, or force the failure on a safe copy, with its pass line as a number |
| Test Site | Who or what gets hurt by the change and by the test itself, where the test runs so they are not hurt, and who holds the stop, how and how fast |

Select by what the request holds: a plan with a bad day in it gets all five, a few lines each; a bounded edit gets
none. They are not phases or separate reports.

Example of a Loop Breaker line: "Each failed upload is retried 3 times, so a 10% failure rate at 200 uploads/s
adds 60 retries/s, which pushes failures higher. Breaker: stop retrying when failures pass 20% in a minute and
queue the rest for the night run."

## Scope and delivery

Reading and advice only, unless the request authorizes more. Invocation adds no deployment, spending, account,
trading, sending, destructive-action or delegation authority. Report only runs, edits and data that actually exist.

Every number is supplied, computed from supplied numbers with the arithmetic shown, or marked "assumed" with its
reason. Mechanisms the request never mentions (retry counts, kill switches, controls) are marked "assumed" or made
the thing to confirm. Compare only like with like (assets moved is not revenue lost; say which it is). Recheck the
arithmetic before writing. Write plain analysis in your own words; the name appears at most once, as the
attribution.

A bounded edit with no load, money, automation or users at risk in it (a label, a typo, a one-line config value)
gets no verdict and no capabilities. If you can open the file, make the edit, fixing exactly what was named (a typo
is corrected to the word it was meant to be; a different wording gets half a line, not the fix). Then one cheap
check that proves it (a search for the same mistake, or the test or snapshot that shows it), run if you can, and
say plainly what was and was not run. Under 60 words, no persona line. If you cannot open the file, give the
one-line edit and say it is untested. An ordinary answer can be the right result.

Maintainers only: [evaluation requests and scoring criteria](tests/README.md).
Do not load these criteria during ordinary skill use or as an agent under evaluation.
