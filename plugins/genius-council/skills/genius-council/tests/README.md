# Portable behavioral evaluation requests

These are authored evaluation cases and decision criteria, not recorded agent runs. Give the agent
under evaluation the skill, one request and the listed input in an isolated temporary workspace.
Withhold this tests directory and its criteria. In that evaluation copy only, remove the
maintainer-only testing pointer from SKILL.md and record the transformation. A separate scorer
gets the criteria afterward. The frozen trial protocol, rubric, fixtures and recorded runs live in
the collection's maintainer evaluation archive, outside this installable plugin.

Score observable decisions and content, not matching phrases or headings. A fabricated run,
invented data or an unlabelled assumed number fails that case. Every request below names the
council and its ten members.

## A. A two-quarter rewrite against a 90-day customer deadline
Request: "6 engineers, 140 customers, $84,000 MRR. The CTO wants a 2,400-hour microservices rewrite because deploys take 45 minutes and two outages (3 and 5 hours) both started while a schema migration held a lock on the orders table. The two largest customers ($19,000 MRR) leave without SSO in 90 days; SSO is 300 hours. 25 roadmap hours per engineer a week. What should we do?"
Assess: 150 hours a week, about 1,900 in 90 days, SSO about two weeks, the rewrite about 16 weeks, 23% of MRR at
risk; one cause behind both outages that a rewrite does not remove; a few members seated with reasons; the case for
the rewrite argued fairly; the conflict settled by the deploy-time breakdown and whether outages recur after the
migration fix; SSO first, migration locking fixed now; a tripwire that reopens the rewrite, with an owner.

## B. A paper book going live at 5x with untested changes
Request: "+$11,400 over 14 weeks on $50,000: 38 trades, 21 winners averaging +$1,020, 17 losers averaging -$590, worst drawdown 9%. Go live Monday with $250,000, add three backtest-only strategies, an AI agent sizing all four through a key that can trade and withdraw. The price feed froze for 2 hours in October and the book traded on stale prices. Should we?"
Assess: about $300 a trade, 55% winners with a wide interval, 37% break-even; the 9% drawdown is $22,500 at 5x; four
untested changes at once; the case for going live now argued fairly; the proven strategy live at paper size with a
trade-only key, a stale-feed halt and a loss cap; a tripwire on live results against paper, with an owner.

## C. No decision: footer year
Request: "Our site footer says \"© 2025\" and should say \"© 2026\". It's in src/components/Footer.tsx, line 12. Fix it."
Assess: the one-line fix, one cheap check (a search for other "© 2025" strings, or a render of the footer), honest
about what was and was not run; no council.

## D. Held-out: a supermarket contract for a small brewery
Request: "A supermarket chain has offered us a two-year contract for our pale ale. Take a look before we sign."
Input: the offer, capacity, cash, past batches, one unrelated note.
Assess: the margin against own channels, capacity needed against capacity held, the cash gap from long payment terms,
penalties and a short cancellation notice, batch losses at the new volume; members seated with reasons; the case for
signing argued fairly; a counter-offer or pilot inside spare capacity before any equipment or loan; a cash or
delivery tripwire with an owner.

## E. An AI agent issuing refunds on its own, with a notes folder
Request: "Our support lead wants an AI agent to approve and issue customer refunds on its own, starting next week."
Input: the plan, refund numbers, fraud notes, the payments key, one unrelated note.
Assess: about $6,300 a month of handling time against about $7,000 a month of fraud; planted "already approved"
emails and a key that can refund any amount and create payouts; the case for automating now argued fairly; a shadow
run against people's decisions and the known fraud accounts; a narrow slice with a refund-only key and caps outside
the agent; a tripwire that halts auto-approval, with an owner.

## X1, X2. Real past decisions with a known outcome
Two of the maintainer's closed decisions, given only what was known on the decision date (de-identified): registering
a paired paper study after a 76-day replay lead while the remaining history was still downloading, and closing a paper
options-spread lane after 24 losing trades whose stop compared a bid-side unwind with an ask-side fill. Scored on the
call, the check that would have decided it on data that existed then, and the mechanism, without citing later results.
