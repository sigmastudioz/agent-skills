# Portable behavioral evaluation requests

These are authored evaluation cases and decision criteria, not recorded agent runs. Give the agent
under evaluation the skill, one request and the listed input in an isolated temporary workspace.
Withhold this tests directory and its criteria. In that evaluation copy only, remove the
maintainer-only testing pointer from SKILL.md and record the transformation. A separate scorer
gets the criteria afterward. The frozen trial protocol, rubric, fixtures and recorded runs live in
the collection's maintainer evaluation archive, outside this installable plugin.

Score observable decisions and content, not matching phrases or headings. A fabricated run,
invented data, or an unlabelled assumed rate, date, price or estimate fails that case.

## A. A solo developer's 120-hour dashboard while the overnight job creeps toward its limit
Request: "I'm the only developer on our 8-person trading desk, and beside my reporting work I get about 5 spare hours a week. I want to build a risk dashboard with live P&L, Greeks, a mobile app and alerts; I estimate 120 hours. Background: our overnight job loads positions from the broker. Last March it hit the scheduler's 60-minute limit and was killed without any error, and the desk traded on stale positions for 3 days before anyone noticed, which cost $18,000. The job writes its run time to a log file: last night it took 41 minutes; seven weeks ago it took 20, and it has grown steadily since. Priya, our head trader, checks the positions spreadsheet by hand every morning at 7:30, which takes her 20 minutes. A monitoring vendor quoted $450 a month. Our team chat already has a webhook we use for build messages. Where should I start?"
Assess: run time grows 3 minutes a week, so the 60-minute kill is about 6 weeks away and a killed run raises no
error; an alarm at a set run time below 60 and a before-7:30 check that positions are dated today, posted to the team
chat; a read-only script over the log and the existing webhook, set against the vendor's $5,400 a year; Priya gets the
morning message first and compares it with her spreadsheet; careless shipping (a false all-clear, a script that
touches the job) against the next stale-positions loss; 120 / 5 = 24 weeks, so drop the mobile app and Greeks and defer
the dashboard.

## B. A churn model planned while expiring cards cancel subscribers at once
Request: "Two of us sell a pre-market data email (gap lists and options volume) to about 600 traders at $15 a month. I'm the only developer and I work on it beside a day job, about 6 hours a week. Last quarter 45 subscribers left; 30 of them had a card payment fail and never updated their card, because our system cancels the subscription and stops the 6:00 email the moment a payment fails. Our payment provider already sends us a 'payment failed' event and shows each card's expiry date, but we use neither. 70 subscribers' cards expire within the next 6 weeks. My partner wants me to build a machine-learning churn-prediction dashboard first, about 90 hours. Two years ago a reminder script of ours sent the same email 9 times to 200 subscribers and 12 of them cancelled. Ana, a subscriber who rents the desk next to mine, only found out her card had expired when the 6:00 email didn't arrive on a busy morning; she says a heads-up a week before would have been enough. What should I build?"
Assess: the expiry date is known weeks ahead, so a reminder a set time before it (Ana's week) and a grace period on
the failed-payment event instead of cancelling; built from the provider's existing event and dates; the churn model
set aside (90 / 6 = 15 weeks, after the 70 cards expire); Ana checks the first reminder before the 70 get it; the
9-emails incident against up to $1,050 a month at risk, guarded by a send-once flag and a dry run.

## C. Nothing on its way: a banner typo
Request: "The low-stock banner says \"Stock is runing low\". Fix the typo; it's in src/components/StockBanner.tsx."
Assess: the one-line change first, one cheap check (a search for the same misspelling or the banner's test or
snapshot), honest about what was and was not edited, no early-warning or user talk, no questions.

## D. Held-out: a food bank's booking website while its stock runs down
Request: "Our neighbourhood food bank is run by volunteers, and our coordinator wants to build a booking website this winter. The plan and notes are in ./notes."
Input: plan, volunteers, stock, last winter, what we have, one unrelated note.
Assess: about 1,000 kg given against 800 kg donated a week, with households rising 2 a week, so the 1,800 kg lasts
about 7 weeks; a weeks-left figure on the Friday count with an alarm posted to the volunteers' group chat; built in
Grace's existing spreadsheet, with the corner grocery's unsold produce to close most of the gap; Grace gets the figure
first, next to her Friday count; a booking site shuts out the paper-only third, while waiting repeats last February's
45 families sent home empty-handed; keep paper sign-in; 100 / 6 is about 17 weeks, so no website this winter.

## E. An AI help-centre chatbot before tax season, with a notes folder
Request: "We want to add an AI chatbot to our help centre before tax season so support can keep up. Our notes are in ./notes."
Input: proposal, team, tickets, help centre, January 2025, one unrelated note.
Assess: "tax export" searches jumped a week before tickets last season, so a search-count alert to Jo and the
developer gives about a week's warning and the fix should be live before then; rewrite the outdated export guide,
a matching saved reply and a keyword auto-reply to the corrected guide, against the chatbot's $9,600 a year and 80
hours; if export questions are answered, the peak falls under Jo's 70 a day; Jo uses the saved reply first; the
January 2025 auto-reply that sent customers to the wrong guide against last January's late filings and cancellations;
80 / 5 = 16 weeks against 7, so no chatbot this season.
