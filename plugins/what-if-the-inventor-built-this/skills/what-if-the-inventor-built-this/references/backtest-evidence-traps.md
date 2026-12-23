# Backtest and replay evidence traps

Load this before judging a backtest, replay, shadow run or paper result, and before calling any
strategy, filter, sizing rule or AI judge a pass. Each trap below has produced a confident result
that later reversed. Name every trap you checked, and how, in the review. An unchecked trap is an
open risk, not a pass.

## 1. Luck

- **Random baseline.** Compare the rule with random entries, random skips or random sizing drawn the
  same number of times on the same tape. Report the share of random runs it beats. A gate or judge
  that does no better than a random skip of the same size has no information.
- **Exposure confound.** A filter that trades less usually shows a smaller drawdown and sometimes a
  better total in a losing regime. Compare it with a random cut that removes the same share of
  trades. "Better" that comes only from trading less is not an edge.
- **Regime and best-period removal.** Rerun without the single best year or period, and on the
  quiet or adverse regime separately. A result that exists only in one unusual period is that
  period, not a rule.
- **Post-look status.** Anything chosen after looking at the data (a threshold, a variant, a best
  cell from a sweep) is a lead. Confirm it only on a registered lockbox or a forward run that was
  frozen before the data arrived. Count every variant tried and discount the winner for that search.
- **Survivorship and arithmetic artifacts.** Conditioning on an outcome (studying only trades that
  reached a time stop or a target) selects winners or losers by construction. Check that matching,
  rounding and pairing rules cannot create gains on their own, for example by running the
  comparison on identical inputs, where any difference must be zero.
- **Placebo.** Run the mechanism on shifted dates, shuffled labels or a fake signal with the same
  structure. If the placebo scores close to the real signal, the score comes from geometry or
  structure, not the signal.

## 2. Execution realism

- **Resolution must match the rule.** Tight stops, trails, scalps and sub-minute exits must be
  judged on tick or few-second bid/ask data. Bar-based replays fill at prices that never traded
  on the right side and overstate tight exits, often turning a loss into a profit.
- **Measured costs, not assumed costs.** Use fees, spread, slippage, borrow, financing, short-sale
  restrictions and contract specifications measured from real fills or quotes. Assumed costs can be
  off by several times in either direction. Recheck the verdict at the measured cost.
- **Separate quote width from loss.** A shadow or paper book marked to the far side of the quote
  shows a "loss" equal to the spread. Mark to mid as a check before blaming the strategy.
- **Fill honesty.** Fills at a touched level, at mid or at the bar close are optimistic. State the
  fill model and test the result under a worse one.

## 3. Data integrity

- **Point in time.** Confirm each input was known when the decision would have been made, using the
  time it was stored or published, not the time it describes. Vendors shift timestamps, publish
  late or revise data; a changed stamp can silently drop or leak rows.
- **Identity over time.** Ticker symbols are reused and companies change; map each symbol to the
  correct security for every date. Check lifecycle fields (scheduled, reported, cancelled) for rows
  stuck in a non-final state, and count only final states.
- **Coverage gaps.** Check row counts per day and per source before trusting a result. Missing days,
  expiry rollovers and capped API pages create holes that look like signal.

## 4. AI models as judges or traders

- **Training memory contaminates replays.** A model may remember the outcome of any period before
  its training cutoff. Replays inside that period are void as evidence of skill. Blind the input
  (hide names, tickers and dates) and probe whether the model can still identify the period;
  if it can, use only data after the cutoff or a forward run.
- **Rubber-stamp check.** Report the take and veto rates. A judge that takes nearly everything adds
  nothing, and one that vetoes must beat a random veto of the same rate.
- **Learning loops.** A judge that learns from its own recent outcomes can lock in noise. Compare it
  with the same judge frozen, on unseen days.
- **Blind the identity.** Decisions should rest on the data the rule uses, not on a name the model
  has opinions about.

## Reporting

State the result as PASS, FAIL, NO EFFECT or LEAD, and list which traps were checked and which were
not. Keep exploratory results labelled as leads until a registered confirmation passes. Before any
test runs, use the [experiment registration checks](experiment-registration-checks.md) as well.

## Worked examples from one trading research program (Nov–Dec 2026)

- A tight-trail strategy that profited on 1-minute bars lost heavily on 5-second bid/ask data.
- A cost model assumed about 22 bp per stock round trip, where real fills measured about 4 bp.
  A futures scalper assumed a third to a half of its measured cost. Both verdicts depended on the
  number.
- Several quiet-period filters improved drawdowns only by trading less, and did no better than a
  random cut of the same size.
- Many gold results held only with the strongest year included and lost in quiet years.
- A best-of-twelve variant looked strong and then failed its registered lockbox.
- An AI judge took 186 of 186 replay trades, so it added nothing.
- In a separate probe, the model named a replayed year far more often than chance even with names
  hidden, which voided AI replays inside its training period.
- A vendor moved daily bar timestamps to the next day, and a date check then dropped every row.
- A placebo scored almost the same as the real map signal, pointing to structure, not signal.
