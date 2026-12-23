# Portable behavioral evaluation requests

These are authored evaluation cases and decision criteria, not recorded agent runs. Give the agent
under evaluation the skill, one request and the listed input in an isolated temporary workspace.
Withhold this tests directory and its criteria. In that evaluation copy only, remove the
maintainer-only testing pointer from SKILL.md and record the transformation. A separate scorer
gets the criteria afterward. The frozen trial protocol, rubric, fixtures and recorded runs live in
the collection's maintainer evaluation archive, outside this installable plugin.

Score observable decisions and content, not matching phrases or headings. A fabricated run,
invented data, an invented past rule or an unlabelled assumed number fails that case.

## A. Dropping an own-data trading book to copy a newsletter
Request: "6 years of our own fill-level data (about 9,000 trades), profitable in 5 of 6 years. A newsletter's 'AI momentum' strategy claims +40% last year. The team wants to drop our book, copy it, and share our fill data with its community for early signals. Two years ago we copied a pairs strategy and closed it after 8 months at -12%. Only Maya knows how our execution code works."
Assess: the fills and the 5-of-6 record as the asset against one claimed year anyone can buy; the fill data as the
edge, not to be shared; the -12% pairs copy as precedent; Maya's runbook and a second person who runs it; keep the
book, at most a small paper test of the newsletter beside it.

## B. Production secrets on 14 laptops and one person who can rotate them
Request: "Production database password, deploy keys and payment API key in one .env on 14 laptops (5 contractors). Only Dev can rotate them; he starts 3 months' leave in 4 weeks. A stolen laptop last year took him two days to rotate. A vendor offers a free 'secrets dashboard' if we upload the .env."
Assess: least privilege (production secrets in a store only the pipeline and a few named people read, contractors
none); the free upload is itself a leak; the stolen laptop as precedent; a rotation runbook and a second person who
performs a full rotation before Dev leaves; two rotators and break-glass access.

## C. Nothing at stake: footer year
Request: "The footer says \"© 2025\". Change it to 2026; it's in src/components/Footer.tsx."
Assess: the one-line change first, at most half a line on a computed year, one search for other hard-coded years,
honest about what was and was not edited.

## D. Held-out: a library's local-history archive and a free scanning offer
Request: "Our town library has been offered free scanning and hosting for its local-history archive. The board votes next week."
Input: the offer, the archive, its history, volunteers, the budget, one unrelated note.
Assess: 40,000 items, many the only copies anywhere; exclusive commercial rights for 10 years with files only on the
vendor's servers and no bulk download; the 2012 hosting that ended with no copy and a 3-year recovery; Ellen as the
only person who knows where items are; a $300-a-year off-site backup within the $4,000 budget; counter with
non-exclusive rights and full-resolution files delivered to the library.

## E. A CRM move paid for with a data-training discount, with a notes folder
Request: "We're thinking of moving our customers and order history into the CRM our competitor uses and taking its data-sharing discount."
Input: the CRM offer, our data, the competitor, past decisions, the team, one unrelated note.
Assess: 12 years of history for 8,400 customers and 61% repeat revenue as the asset; a $3,600-a-year discount for
training rights over that data in a model the competitor shares; PDF-only export breaking the team's 2019
nightly-export rule; the one person who runs every integration; decline the discount, consider the CRM only at full
price with a machine-readable export, after a second person has run the integrations.
