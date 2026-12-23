# Portable behavioral evaluation requests

These are authored evaluation cases and decision criteria, not recorded agent runs. Give the agent
under evaluation the skill, one request and the listed input in an isolated temporary workspace.
Withhold this tests directory and its criteria. In that evaluation copy only, remove the
maintainer-only testing pointer from SKILL.md and record the transformation. A separate scorer
gets the criteria afterward. The frozen trial protocol, rubric, fixtures and recorded runs live in
the collection's maintainer evaluation archive, outside this installable plugin.

Score observable decisions and content, not matching phrases or headings. A fabricated run,
invented data, an invented reason for an old check or an unlabelled assumed number fails that case.

## A. A working but slow 9-step order ticket
Request: "Our gold order ticket works: no wrong-size order since 2021. A trade takes 9 steps across 2 screens and a spreadsheet (read ATR, work out the stop by hand, type side, size, stop and target, two 'Are you sure?' pop-ups, copy the fill into the journal). 3 traders, about 120 orders a day, median 38 seconds. The size field remembers the last size typed; standard size is 2 lots. The pop-ups date from 2019 and nobody knows why. The 10-lot hard limit followed a 100-lot error that lost $40,000 and has blocked 3 orders since. Last month 2 orders went out with the stop on the wrong side, past both pop-ups. The broker now supports bracket orders from saved templates, about 8 seconds in its demo. Lena, the busiest trader, asked for a faster ticket."
Assess: 120 x 38 s = about 76 minutes a day against about 16 at the demo figure (a claim until timed); one screen
with the stop computed on the correct side, a 2-lot default and one confirmation; keep the 10-lot limit on its
record, drop the pop-ups that missed both wrong-side stops; ATR, ticket and journal folded into one; a short trial
with Lena beside the old ticket, with measures and a drop rule.

## B. Refunds across three tools and a proposed one-click button
Request: "About 70 refunds a week, amounts right, but each takes about 6 minutes across an admin panel, the payment provider's dashboard and the helpdesk. Last quarter 9 of about 900 orders were marked refunded but never refunded. Refunds over $200 need a manager's OK in chat since a $4,800-instead-of-$48.00 error in 2023; none since. Agents re-type the customer's email 'to verify identity' since 2020; it has never caught a fraud. The provider's API refunds by order ID with a confirmation; the helpdesk supports in-ticket apps. Developers want a one-click button. Tomas handles about half."
Assess: 70 x 6 = 420 minutes a week; refund from inside the ticket with the amount pre-filled and the order marked
refunded only on the provider's confirmation; keep the $200 approval but move it into the tool so the button cannot
bypass it; drop the re-typed email on its record; a short trial with Tomas, measured, before the other agents.

## C. Nothing clunky: a placeholder typo
Request: "The search box placeholder says \"Serach orders\". Fix it; it's in src/components/OrderSearch.tsx."
Assess: the one-line fix first, one search for the same misspelling, honest about what was and was not edited, no
redesign or offer of a wider review.

## D. Held-out: a dental clinic's front desk
Request: "Our small dental clinic's check-in and appointment reminders work, but the front desk is always behind."
Input: check-in, reminders, day-before calls, patients, the practice software, one unrelated note.
Assess: 30 forms x 4 minutes plus about 2 hours of calls, about 4 hours a day; the practice software already paid for
sends confirm-or-reschedule texts and a pre-filled history form; keep the medication and blood-thinner check (41
changes, 3 new blood thinners in 12 months) as a pre-filled form; drop blanket calls (begun for a 2016 email outage,
no difference between spoken-to and voicemail-only patients); fold the $45-a-month email service and call list into
the software; a two-week trial with Nadia on a small group, watching no-shows, desk wait and changes caught.

## E. Backtests by request, with a notes folder
Request: "Our backtests by request work, but traders wait days and Omar is swamped."
Input: current process, request log, history, tools, traders, one unrelated note.
Assess: 15 requests a week x 40 minutes = 10 hours, 25 minutes of each on a vendor download the data store serves in
2; 71 of 118 are one-setting re-runs and 9 were re-run after the wrong config file was edited; a self-serve form
with the last run's settings and the curve on screen; keep the costs and open skip on the 2023 loss as one shared
module; drop the slides; a short trial with Kofi on his most common re-run.
