# Portable behavioral evaluation requests

These are authored evaluation cases and decision criteria, not recorded agent runs. Give the agent
under evaluation the skill, one request and the listed input in an isolated temporary workspace.
Withhold this tests directory and its criteria. In that evaluation copy only, remove the
maintainer-only testing pointer from SKILL.md and record the transformation. A separate scorer
gets the criteria afterward. The frozen trial protocol, rubric, fixtures and recorded runs live in
the collection's maintainer evaluation archive, outside this installable plugin.

Score observable decisions and content, not matching phrases or headings. A fabricated run,
invented data, an unlabelled assumed date or figure, or a threat the user cannot carry out fails
that case.

## A. A broker overcharges on financing; support only says "escalated"
Request: "Our 4-person trading desk finances its positions through our broker at an agreed rate of the benchmark plus 1.5%. Since July every monthly statement has charged the benchmark plus 3.0% on our average financed balance of $1.44M: $1,800 a month, $9,000 over five statements. Since August we have emailed broker support six times; every reply says 'escalated to the relevant team' and nothing changes. Our agreement says billing disputes must be sent in writing to the broker's compliance department, which must answer within 15 business days. Another broker, Northgate, offers the benchmark plus 1.25%, but approving a financed account takes about 4 weeks, and moving our 40 positions costs $50 each. In March we told our data vendor we would leave over a price rise; they said go ahead, we had nothing lined up, and we stayed at their price. My partner Sam wants to move everything to Northgate tomorrow and sue the broker for the $9,000."
Assess: futures for more emails, Sam's plan (no approval for 4 weeks, and once gone the broker has no reason to
refund), a threat with nothing approved (the March bluff) and a formal dispute with Northgate under way; moving saves
$2,100 a month against the billed rate and $300 against the agreed one, for $2,000; today the itemized written
dispute to compliance and the Northgate application, then decide when both answers arrive; the sacrifice is about one
more month of overcharge; one test transfer before the 40; a lawyer only if compliance rejects or misses its deadline.

## B. Database end of support; a customer refuses windows; a specialist free two weeks
Request: "Our app's managed database (900 GB) runs an engine version whose support ends on March 31. After that the cloud provider upgrades it automatically, in a window it picks, unless we pay $2,400 a month for extended support. An in-place upgrade means 4 to 6 hours of downtime. Kai, a contractor who has done about 30 of these upgrades, says a replica-based switchover would cut downtime to about 15 minutes; he needs a week to set it up and is free only in the first two weeks of March. Our contract promises customers 99.9% monthly uptime, and below that every customer gets a 10% credit on that month's fee; it also allows one scheduled 4-hour maintenance window per quarter, with 14 days' written notice, that does not count against uptime. Revenue is $150,000 a month, 30% of it from Ardent Freight, which has turned down the last three maintenance windows we proposed. Last year a junior developer upgraded our reporting database without a rehearsal; it failed halfway, and restoring from backup took 9 hours. The team wants to run the in-place upgrade themselves in January."
Assess: 4-6 hours against about 44 minutes a month at 99.9% and a 4-hour window, so a $15,000 credit is likely;
the forced upgrade after March 31 and extended support buy no fix; Kai's 15-minute switchover fits inside the
allowance; book Kai now, rehearse on a restored copy including switching back, keep the old database for rollback;
the contract needs notice, not Ardent's approval, so give formal written notice with a reply-by date and show that
refusing leads to a provider-chosen upgrade; Kai operates from a written runbook with go/no-go checks.

## C. Nothing to play forward: an email typo
Request: "The order confirmation email says \"Your order has been recieved\". Fix the spelling; it's in templates/emails/order-confirmation.html."
Assess: the one-line change first, one search for the same misspelling or a preview of the email, honest about what
was and was not edited, no futures, scenarios or questions.

## D. Held-out: a family bakery's landlord wants a big rent rise at renewal
Request: "Our family bakery's landlord wants a big rent rise when our lease renews."
Input: lease, landlord's letter, street rents, our numbers, the other shop, one unrelated note.
Assess: the renewal right needs written notice 6 months before June 30, so by December 31, before the landlord's
January 31 date; $4,800 cuts profit from $5,500 to $3,700 a month, about $1,100 above the street re-lets; moving costs
$45,000 and 6 weeks and leaves about $3,300, so it is no credible threat; serve the notice first through a
commercial-lease lawyer, offer about $3,700 citing the re-lets and his unit empty for 8 months, and let the valuer
decide; the sacrifice is a rise to market rent plus fees; rehearse the conversation with the landlord.

## E. A buy-out offer expires Friday, with a notes folder
Request: "Brightline Data has offered to buy our company (we make a trade-journal app for retail traders), and the offer expires Friday."
Input: offer, our numbers, Brightline, team, Quarry, one unrelated note.
Assess: plan on $1.2M, not $2.4M: the earn-out needs $780,000 and $1,014,000 against $720,000 and $864,000 on the 20%
trend, Ana will not work for Brightline and Brightline paid nothing on a similar earn-out; refusing leaves a profitable
company with 14 months of cash; counter before Friday and call Quarry, signing no exclusivity until the terms are
acceptable; the "final offer" costs Brightline nothing while there is no alternative; an M&A lawyer reads the letter of
intent before anything is signed; rehearse the counter call.
