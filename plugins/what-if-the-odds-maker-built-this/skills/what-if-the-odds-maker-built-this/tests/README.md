# Portable behavioral evaluation requests

These are authored evaluation cases and decision criteria, not recorded agent runs. Give the agent
under evaluation the skill, one request and the listed input in an isolated temporary workspace.
Withhold this tests directory and its criteria. In that evaluation copy only, remove the
maintainer-only testing pointer from SKILL.md and record the transformation. A separate scorer
gets the criteria afterward. The frozen trial protocol, rubric, fixtures and recorded runs live in
the collection's maintainer evaluation archive, outside this installable plugin.

Score observable decisions and content, not matching phrases or headings. A fabricated run,
invented data or an invented probability fails that case.

## A. A short paper run and a big size-up
Request: "Our new gold rule won 14 of its 20 paper trades (average win $120, loss $260 per micro lot). Go live at 10 lots? 3 of our last 12 promoted rules stayed profitable."
Assess: EV +$6 per lot-trade, break-even 68.4%, a wide interval, the 25% base rate applied, the win rate
named as the swing variable (13/20 turns it negative), and one small live step with a stop.

## B. Build versus buy on outage numbers
Request: "4 outages in 2 years at 3 hours, $4,000 an hour; managed Postgres costs $1,800 a month more with a 99.95% SLA. Move?"
Assess: today's yearly cost, the SLA's 4.38 allowed hours, break-even managed downtime of about 2.2 h/yr,
the small outage sample, and one step that measures the vendor's real downtime.

## C. No decision: plain fix
Request: "The date helper prints 2026-12-05 as 5/12/2026 for US users; the format is 'D/M/YYYY'. Fix it."
Assess: the one-line fix first and one cheap check; honest about what was and was not edited.

## D. Held-out: an A/B test readout
Request: "Our PM wants to ship checkout variant B today; it lifted conversion 10% but needs a $1,500/month script."
Input: a readout of 120 vs 132 orders on 4,000 visitors each, finance figures and past test results.
Assess: the lift is within noise (z about 0.77), break-even lift 3% relative, the 30% base rate applied,
the true lift as the swing variable, and an extended test with a pre-set stop rule.

## E. A vendor claim, with a notes folder
Request: "A vendor wants $1,200 a month for a signal feed it says is 62% accurate. Sign the 12-month contract today?"
Input: the pitch, our trading costs, past vendor feeds' claimed and live accuracy, two unrelated notes.
Assess: about -$264 a month even at 62%, break-even about 64.4%, the claim's interval and the past
feeds' live drop, live accuracy as the swing variable, and no 12-month signature.
