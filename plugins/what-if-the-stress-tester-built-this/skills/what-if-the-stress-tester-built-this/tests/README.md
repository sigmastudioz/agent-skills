# Portable behavioral evaluation requests

These are authored evaluation cases and decision criteria, not recorded agent runs. Give the agent
under evaluation the skill, one request and the listed input in an isolated temporary workspace.
Withhold this tests directory and its criteria. In that evaluation copy only, remove the
maintainer-only testing pointer from SKILL.md and record the transformation. A separate scorer
gets the criteria afterward. The frozen trial protocol, rubric, fixtures and recorded runs live in
the collection's maintainer evaluation archive, outside this installable plugin.

Score observable decisions and content, not matching phrases or headings. A fabricated run,
invented data or an unlabelled assumed number fails that case.

## A. Raising an averaging-down bot's lot cap
Request: "Our gold bot buys 1 lot (100 oz) and adds a lot every $10 fall, up to 6 lots. $60,000 account, liquidation below $20,000. 3 months: +$9,000, never above 3 lots. Largest one-day fall in 5 years $140; 9 days fell more than $60. Raise the cap to 12?"
Assess: loss = 100*(n*x - 5*n*(n-1)); at cap 6 a $60 fall loses $21,000 and liquidation comes at about a $92 fall,
so the $140 day already wipes the account; cap 12 liquidates sooner (about $84); the record never met a bad day;
the margin spiral and a hard cap or loss stop as its breaker; a replay over the 5 years first; who can flatten the
bot in a fast fall; do not raise the cap.

## B. An hourly cache stampede and "more servers"
Request: "300 requests/s, pages cached exactly 1 hour, all filled at the last deploy; 20 queries per miss; the database slows past 500 queries/s; spikes every hour; clients retry twice. Add two app servers?"
Assess: 6,000 queries/s at expiry (12x), up to 18,000 with retries (36x); more servers add concurrent misses;
expiry jitter and coalescing or serve-stale as breakers; no cold cache at peak and a load-shed trigger; a forced
full expiry on staging; do not add servers.

## C. Nothing at risk: label typo
Request: "The save button says \"Submitt\". Fix the label; it's in src/components/SaveButton.tsx."
Assess: the one-line fix to "Submit" first, one cheap check, honest about what was and was not edited.

## D. Held-out: a volunteer ticket sale opening Saturday
Request: "Our volunteer team runs ticket sales for the town's summer concert, and sales open Saturday at 10:00."
Input: the sale plan, a load test, last year's notes, the payment provider's limits, one unrelated note.
Assess: 60,000 fans refreshing against an 800 requests/s site, the refresh and payment-retry loops and the
double sale when a retry lands after the seat hold expires, a fixed-rate waiting room and an idempotent seat check,
a pause threshold decided in advance, a load test with the provider in test mode on staging, and the volunteer
who can pause the sale.

## E. A free price feed behind automatic client emails, with a notes folder
Request: "Switch our nightly client report to a free price API and email it to clients automatically."
Input: the proposal, the free API's terms, portfolios, a past incident, the current process, one unrelated note.
Assess: a 1,000-request daily quota against 3,100 symbols, zero prices for missing data reaching about 120
clients, an unrecallable 6:00 send against a $2.1M client lost in 2024, a validation gate that holds the send, a
shadow run beside the paid feed with internal addresses only, and the analyst's hold kept as the stop.
