# Scoreboard: keep a product's quality rising toward the best reference

Use this when the work improves how well a product performs. That can be a model, an assistant, a search, a
renderer or a pipeline. "Better" must be a number on a fixed test, never an impression. The scoreboard lives in
the project's records. This file only gives its shape.

## Set up once

1. **Name the reference.** Use the best result anyone can reach on the same tasks: a frontier model, a
   competitor's demo, an expert person or the previous best release. Score it on the same test and call it
   100.
2. **Freeze a hard test.**
   - Make it hard enough that today's product fails a real share of it.
   - Score it by fixed checks of the end state, never by the product's own description of what it did.
   - Pin it by hash.
   - It never feeds training or tuning. Mistakes are mined from a separate practice set of the same kinds.
     A fresh test, written later and never seen, confirms a high score is real.
3. **Make speed part of a pass.** A task passes only when its end state is right **and** it lands inside its
   time budget. Report p50 and p90 time.
4. **Cover every target.** Score each place the product runs (each platform, device size or tier) and report the
   spread. One machine is not the baseline.
5. **Measure the noise.** Repeat the run on an unchanged build. A change counts only when it moves the score by
   more than that noise.

## One row per round

| Date | Version | Target | Hard test % of reference | Pass in budget % | p50 / p90 | What changed | Run by |
| --- | --- | --- | --- | --- | --- | --- | --- |

- **Run by** names the agent or model that did the round. A change of driver is a confound to record, not to
  hide.
- Record load or contention on the machine with each timing row. A busy machine invalidates the timing, not the
  pass count.

## Loop

1. Score the round.
2. Group the failures from the **practice** set by category.
3. Pick the lever with the best expected gain per cost: data, tools, prompt, architecture or a better base.
   Score a better base untrained before training on it.
4. Change one lever, then score the next round.
5. **Stop or switch levers** when two rounds in a row gain less than the noise. Also stop or switch when practice
   gains outrun fresh-test gains, because that is memorisation.

A proxy such as training loss, review count or lines changed is never the score.
