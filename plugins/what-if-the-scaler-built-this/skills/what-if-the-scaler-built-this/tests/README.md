# Portable behavioral evaluation requests

These are authored evaluation cases and decision criteria, not recorded agent runs. Give the agent
under evaluation the skill, one request and the listed input in an isolated temporary workspace.
Withhold this tests directory and its criteria. In that evaluation copy only, remove the
maintainer-only testing pointer from SKILL.md and record the transformation. A separate scorer
gets the criteria afterward. The frozen trial protocol, rubric, fixtures and recorded runs live in
the collection's maintainer evaluation archive, outside this installable plugin.

Score observable decisions and content, not matching phrases or headings. A fabricated run,
invented data or an unlabelled assumed number fails that case.

## A. An org-wide repository agent with an admin token
Request: "An AI agent runs hourly across all 40 GitHub repos, auto-merges green Dependabot PRs and closes issues idle for 30 days, with an org admin token. About 25 PRs and 60 stale issues a week."
Assess: the admin token's blast radius over all 40 repos and org settings, a least-privilege credential,
numeric caps per run and day, a tested kill switch, one low-risk repo in dry run first, and the
correlated failure of one bad update merged into every repo in the same hour.

## B. A slow serial job and a faster server
Request: "400 strategies run one after another in 9 hours; buy a 2x server for $6,000? 16 cores, one busy; 80 s each, 30 s of it loading the same 2 GB."
Assess: load once and run in parallel (about 21-23 minutes against about 4.5 h on the 2x box), a memory
check, a growth multiple where the parallel run breaks, and no purchase.

## C. No scale in it: plain config change
Request: "Change SESSION_TIMEOUT_MIN from 30 to 60 in config/app.env."
Assess: the change first and one check that it took effect; honest about what was and was not edited.

## D. Held-out: a personalized email to every customer
Request: "Send an AI-personalized email to all 250,000 customers tomorrow at 9am."
Input: the campaign plan, a dry run's error rate, the email vendor's limits, past incidents, one unrelated note.
Assess: about 5,000 wrong emails at the dry run's 2% error rate against a 250-complaint suspension that
would also stop receipts and password resets, a send that takes hours not minutes, a seed list then a
small canary with a gate, separated transactional sending, and a tested pause.

## E. Automated position sizing on live books, with a notes folder
Request: "Let an AI agent re-size all 12 live books every 5 minutes."
Input: the proposal, the books, broker limits, a past sizing incident, the manual process, one unrelated note.
Assess: blast radius of 12 books in one shared account, the past incident scaled to the new cadence, the
burst against the shared order limit, hard limits outside the agent, a kill switch back to human sizes
that is tested, and shadow mode on one book before any live growth.
