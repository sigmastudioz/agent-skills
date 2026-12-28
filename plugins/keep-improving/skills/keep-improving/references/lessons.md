# Lessons

This file is the living part of the skill: general rules learned from retros. Read it before substantial work, and
update it at every retro (see the [skill](../SKILL.md)).

**Edit only through `scripts/lessons_lock.py`.** This file is read-only on purpose, so two retros can't overwrite
each other:
1. Run `python3 scripts/lessons_lock.py base` when you read it, and keep the hash.
2. Write the whole edited file somewhere else.
3. Run `python3 scripts/lessons_lock.py commit --base <hash> --from <file>`.

If the commit is refused because the file changed, read it again, re-apply your edits and commit again.

Each lesson is **trigger → action → failure signal**, with its evidence and a record of how it has held up. There
are no project nouns and no owner data. Keep the file at 30 lessons or fewer.

Record format: `held <n> · broke <n> · untested <n> · since <date> · form <advice|template|check>`.

---

### L01 Lead every report with the state of the work
- **Trigger:** any end-of-turn or end-of-task report on work that changes files or systems.
- **Action:** the first line is one state:
  - **shipped:** released, read back from the release target;
  - **merged:** on the main line;
  - **pushed:** on the remote branch;
  - **committed:** local commit only;
  - **local only:** not committed;
  - **not started.**

  For a file or document, say **draft**, **preview** or **final**, and name the one file to use.

  Add where it was verified, and what is not yet verified.
- **Failure signal:** the owner asks "is it done / merged / pushed / where are we?"
- **Evidence:** about 40 such questions in 126 sessions of one project, with the answer usually "not yet".
  In another, a guide described a fix as present for seven weeks and through several releases, while the code for it sat
  uncommitted in one working copy. Text that says something works ships in the same commit as the thing itself.
- **Record:** held 56 · broke 6 · untested 4 · since 2026-12-24 · form template (check due)

### L02 Ask for the whole chain once
- **Trigger:** work will need several approvals in a row, for example commit, test gate, merge, push, release,
  cleanup.
- **Action:** propose the full conditional chain in one question ("when the suite passes: commit, merge, push").
  Then carry it out to the end and report once. Steps that can't be undone or that face outward are named
  inside that one question.
  Required field in every approval question: **then:** the steps that follow a yes, through to the last one, or
  "nothing".
  When each step needs its own yes, still list them all in that one question, one choice per step.
  When a step waits on someone else's work, first look up what that work waits on. If it waits on the owner too, put it in the
  same question. While waiting, watch the other side's state ("needs an answer"), not only its result.
- **Failure signal:** a run of one-word approvals, or the owner repeating an order that was already given.
- **Evidence:** about 80 single-step yeses and about 10 repeated push or merge orders in one project. In another run of work, a merge and the build that
  followed it were asked for separately, and each got a two-word yes.
  In a third, one fix that touched two repositories took three separate yeses and still waited on two more.
  In a fourth, one order to push and merge was given three times in a row because the first answer covered only half of it.
  In a fifth, an order to merge ended with a second question about merging once the remote checks passed.
  In a sixth, a merge was asked for without naming the release that follows it, so the release needs a second question.
  In a seventh, opening a change request and merging it were asked for as two questions, although the second waited only on the
  checks passing.
  In an eighth, a yes to "finish once the neighbouring fix is in" did not say that the fix itself was waiting for a yes. A three-hour watch
  on the main line saw nothing, and the work landed two days later, after a second question.
  The neighbouring session had asked for its two repositories one at a time, and its second question was the one left waiting.
  In an eighth, a small follow-up was offered without naming the merge and push behind it, so it took a second yes.
  In another, adding a finished piece, saving it and merging it took three yeses, because each question named only its own step.
- **Record:** held 30 · broke 14 · untested 21 · since 2026-12-24 · form template (check due)

### L03 Done means checked on every target it ships to
- **Trigger:** a result that must hold in more than one place: platforms, devices or tiers it runs on, or the
  evaluation sets or periods it is judged on.
- **Action:**
  1. List the targets when the work starts, and read each one's own acceptance rules then. One output often cannot
     serve them all.
  2. Verify on each one before calling it done.
  3. If a target can't be reached, say so in the state line, and arrange a way to reach it that doesn't wait on
     the owner (a CI runner, a remote machine, a tester's build).
  4. Required field in every completion report: **not tried on:** each target left, and how it will be reached.
  5. When your machine forgives a difference that a target does not (capital letters in file names, for example), test that
     difference directly before sending: compare each name used with the exact list of stored names.
- **Failure signal:** recaps that end "not tried on <target>", or the owner reminding you of a target.
- **Evidence:** most recaps in one project left a second platform unverified, and the owner corrected "my machine
  is not the baseline" 4 times.
  In another, a check passed locally and failed on the remote runner, which held only a shortened history and read an old
  branch point as new work. Waiting for the remote result kept a red change off the main line.
  In a third, three reports in a row named the same untried target (output nobody had listened to) and none arranged a way to
  try it.
  In a fourth, a package declared support for two major versions of what it runs on and was tested only on the older one. The
  newer one, which a live user already ran, silently ignored a protection. Test both ends of any range you declare.
  In a fifth, at least four reports in a row said that nobody had played the finished result with sound. The sound was byte for
  byte the version the owner had already approved. Say what an exact comparison has settled, and name only what is left.
  In a sixth, 27,000 checks passed on a machine that ignores capital letters in file names, and the remote runner, which does not,
  stopped on two wrong names. The red result then sat unread for ten hours while the hand-over named only the local pass.
  In another, a finished addition was reported twice as "not live yet" with no way named to make it live. Ten days later the copy that
  people actually used still lacked it, and the owner had to say that everything must move.
- **Record:** held 16 · broke 14 · untested 24 · since 2026-12-24 · form template

### L04 A fix closes with proof that it can't quietly return
- **Trigger:** closing a bug, especially one reported before.
- **Action:** close it only with two things:
  - a test that fails without the fix;
  - a readback in the real environment.

  When a "fixed" bug comes back, write down its root cause before the next patch.
  When a second case of the same kind turns up, don't widen the rule to fit it. Read the raw input as it arrives, before any clean-up
  step: the mark that tells the cases apart may be removed on the way, which leaves every later rule guessing.
- **Failure signal:** the same symptom is reported again after it was called fixed.
- **Evidence:** one download bug was "fixed" in four releases before it held.
  In another project a visible "gap" was adjusted with no effect, because its cause was guessed. One enlarged picture showed
  a small step in shadow. Enlarge or isolate a visible fault before the first fix.
  Later, "too dark" had three suspects. Switching each off alone cleared one; pushing another to four times its strength
  showed the edge of the area where it did nothing, which was the bug.
  In another, the report named the wrong run as the culprit. Comparing the damage's times with that run's own times cleared it,
  and the command history named the real one.
  In another, one thing was counted twice under a second code. Two fixes added patterns for the codes seen on screen, and a third form
  turned up live. The raw feed had marked such codes exactly all along; an early step that capitalised everything erased the mark.
- **Record:** held 15 · broke 1 · untested 41 · since 2026-12-24 · form advice

### L05 Better is a score on one scoreboard
- **Trigger:** work meant to make a product faster, smarter or more reliable.
- **Action:** keep one scoreboard ([scoreboard.md](scoreboard.md)):
  - a frozen test;
  - the best reference scored as 100;
  - speed inside the pass;
  - every target;
  - a noise rule.

  Claim improvement only as a score change bigger than the noise.
  Score per unit of whatever is scarce (money tied up, time, machine), not only per item: a gain per item can be
  nothing more than using more of it.
  A setting tuned on one window is scored on windows it never saw. Report every frozen window in one table,
  including the ones where it loses.
  - Save the raw results of every candidate tried, losers too, and the count of all tries. Whether a winner was only the
    luckiest pick can't be checked from the winner alone.
  - Required field in every "improve it" round: **score:** before and after, on the same fixed examples.
- **Failure signal:** several separate benchmarks with no combined view, "it feels faster", a proxy (training
  loss) reported as progress, the question "which set is the scoreboard?", or a setting picked for hitting the
  best result on the same window it is reported on.
- **Evidence:** in one project, five separately scored test sets with speed outside the pass. A training loss
  halved while the real score stayed flat. In another, a parameter was tuned to reach a recent high and reported
  on that same short window, while the long-history check that had reversed earlier candidates sat in a separate
  note.
  In a third, two finished searches had kept only summaries of the winners, so neither could be tested for overfitting later.
- **Record:** held 1 · broke 2 · untested 51 · since 2026-12-24 · form template

### L06 Protect the machine you measure on
- **Trigger:** timing or capacity measurements on a machine that other work also uses, or tests that start a tool the owner also uses.
- **Action:**
  - Take a lock or a quiet window before measuring, and record the load with the result.
  - Don't run parallel heavy work on that machine during the measurement.
  - Parts that run at the same time must not share a folder that one of them rewrites. Build first, then test, or keep them apart.
    Your own edits count: while a test runs in the background, leave its files alone or give it a fixed copy.
  - Prefer a dedicated or rented machine.
  - Required field beside every timing: **load:** the load figure at that moment. Without it, or when it is far above the
    core count, write "not measured" instead of the number.
  - When no quiet window comes, measure a change's cost as a difference: switch it on and off many times inside one run and
    report the median gap with its spread. The absolute figure stays "not measured".
  - Match the run to the change. For a change to guide text only, run the checks that read that text, and start the full suite only
    after reading the load.
  - Read the load before starting parallel agents. When it is already far above the core count, they edit and run small tests
    only, and every full run goes to the remote runner.
  - When the real run is too slow to wait for, estimate it from earlier measured runs. Test the estimate on cases it has not seen,
    print a range, and compare it with one real run when that ends.
  - A run that newly hits its time limit on a busy machine is not explained by the load until old and new have been timed
    side by side there. After a speed fix, time each part again: a fix can move the cost instead of removing it.
  - Give a waiting time from the load now, not from the last run at another load.
  - A heavy job on an overloaded machine often ends sooner if it starts later. Let it wait for a set load, with a latest start time.
  - When a time limit fails on a busy machine, read the processor time of the same code beside the clock time. Far under the limit
    means that it was only waiting. Then let that check count processor time, so that it stops failing for everyone.
    Prove it both ways with stand-ins: one that only waits must pass, one that does far more work must fail. A check that times
    waiting, order or a timeout on purpose keeps the clock.
  - Give every measurement on a busy machine its own time cap, so that a starved one ends by itself as "not measured".
  - The load figure does not show use of the graphics chip. When the work runs there, check separately that nothing else is using it.
  - Run tests and scripted tools with a throwaway profile or home folder. A "reset to defaults" or "clean start" switch can still write
    to the owner's real one. Read what a reset call touches before it goes into a test that runs many times.
- **Failure signal:** "waiting for a quiet machine", inconclusive timing, re-runs, or a slowdown blamed on the machine.
- **Evidence:** 6 or more sessions blocked on one busy shared machine. In another project, the same code read 159 and 391 on a
  loaded machine. Running old and new side by side showed that the drop was noise.
  In a third, one unchanged scene read 61 and then 30 within a minute, after several such readings had been reported.
  There, switching one addition on and off within a run gave a usable cost while the load was several times the core count.
  In a fourth, three sessions ran full test suites at once. The load passed 400, and a timing test failed that passes alone.
  The same happened again at a load of 500 on ten cores: a 0.1 s limit read 0.22 s, and the file passed when run alone.
  Again near 600: one session started six check groups at once without reading the load, and a timing file failed twice, then passed.
  In a fifth, the load read 830 on ten cores just before a new group of agents was to start. Simple reads already took minutes.
  In a sixth, a full run at that load took over an hour and gave six false failures. One time limit also failed on the version
  without the change, in 3 of 5 tries, which cleared the change.
  In a seventh, time-outs blamed on the load came from a new step that took 230 s; side by side its repaired version took 3 s.
  There, a later speed fix cut the drawn detail but split it into many small pieces, and only timing the parts again showed it.
  In an eighth, a rebuild ran beside a three-part test run that also scanned the build folder. All three parts stopped with an error
  that had nothing to do with the change.
  In a ninth, a timing run was started without reading the load, which was near 500, and held up the work. An estimate from an
  earlier recording took seconds and was under 2% off when the real run ended. A reusable version with four fitted numbers was 7% off
  on unseen cases; one fitted number was 2 to 3% off.
  In a tenth, a load near 950 on a shared machine was read and three renders were still started beside the full test. The test took
  115 seconds, against 5 to 44 earlier the same hour, and ran past the time limit.
  In an eleventh, a full run was announced as about 14 minutes from an earlier run and took 80 at a load that reached 1,000. Its three
  false failures were cleared by running old and new side by side.
  In a twelfth, a full type check was started here at a load of 436. It got about 90 seconds of processor time in 11 minutes, and
  held up a commit the owner had already approved; the remote runner repeats the same check.
  In a thirteenth, one suite took 13 minutes one day and 108 two days later, with the load up to 1,000 and seven false failures. Three
  side-by-side reruns with the unchanged version cleared the change in three minutes.
  In a fourteenth, one 0.25 s limit read 3.1 s and then 0.8 s near a load of 1,000; the code used 0.04 s of processor time. At least
  six earlier records had already explained that same check, and nobody had changed what it counts.
  In a fifteenth, a long render started at a load that reached 800 took about 55 minutes. Its twin waited for the load to fall below 40
  and took two and a half.
  In a further one, the check that six records had explained was changed in five lines and seen both ways with stand-ins. One extra
  reading, held on the slow cores without a time cap, starved for three minutes and gave nothing.
  The remote runner is a shared machine too: with up to three full runs at once, a different one-second limit failed there the same hour.
  In a further one, a queue waited two nights for a load under 8 on a shared machine, and the lowest was 12.5. The same work was done on a
  rented machine in two hours, as pass or fail only, because its speed says nothing about the target.
  In a further one, a full suite was started for a change to guide text without reading the load, which was near 900. It took 45 minutes
  and gave two failures; neither named a changed file, and one passed on a rerun.
  In a further one, tests in several sessions called a tool's "factory settings" reset. It emptied a folder in the owner's real profile,
  although the tool had been started with its "factory start" switch.
  In another, a tool was edited while a five-minute test of it ran in the background. The test reported four faults that neither version had.
- **Record:** held 17 · broke 17 · untested 34 · since 2026-12-24 · form template (check due)

### L07 A review budget is a budget
- **Trigger:** review rounds on a change.
- **Action:**
  - Stop at the agreed budget.
  - If a late round finds a severe issue that earlier rounds missed, improve the reviewer's brief (concrete failure
    scenarios, an adversarial stance, the riskiest paths named) instead of adding rounds.
  - Record what was left open.
  - Point the next round at the previous round's fixes first. Late findings are often in them.
  - Required field in every review record: **budget:** rounds used of rounds agreed. A recheck or a "fresh check" counts as a round.
  - When two rounds in a row find faults in the same section, stop patching it. Cut what it promises to the part that can be proved.
  - Start the long full check only on the version that passed review. Until then, run the small tests that cover each fix.
  - Review can't replace a first real use. When nothing has run against the real system yet, do that before another round.
  - Give one round of the budget to a reviewer who made none of it and gets only the brief and the finished result.
  - When a late round keeps finding faults where two features meet, list every way in and every way out of that meeting point (typed,
    spoken, button, interrupted, save failed, undone later) and test each one before asking for the next round.
- **Failure signal:** rounds past the budget, or a "checks out" round followed by criticals.
- **Evidence:** 5 or more changes in one project ran 4 to 6 rounds. One went from "checks out" in round 4 to 2
  criticals in round 5. In another, all four rounds on one change found something at medium or above, some of it in the
  fixes from the round before.
  In a third, three agreed rounds were followed by two more checks under other names, while the real system had still not been tried once.
  In a fourth, four whole-change rounds followed the agreed ones. Three found faults in one money rule, two of them in the last
  round's fix, until the rule was narrowed. Three long full checks were started before review was over and thrown away.
  In a fifth, the makers had passed every part. One round by a fresh reviewer found nine things worth fixing, and one round was enough.
  In a sixth, a fresh reader saw only the finished text, before any background. One round found three serious faults its author had
  passed: no time or place given, a "her" that meant the wrong person, and innocent people left under suspicion.
  In a seventh, two makers approved their own parts and every automatic check passed. A reviewer who had only the brief and the
  pictures failed one of them at first glance. The fixes that followed were never shown to that reviewer, and the report said so.
  In an eighth, three rounds each found new faults where one new rule met one new feature: 6, then 5, then 4. Each fix covered the reported
  way in only. Two long full checks were started before the last round reported and were thrown away.
- **Record:** held 17 · broke 4 · untested 41 · since 2026-12-24 · form template

### L08 Handoffs count only when received
- **Trigger:** passing work or a message to another agent or session.
- **Action:**
  - Give each task one owner.
  - A relay counts only once the receiver acknowledges it.
  - Close the handoff note when the task closes.
  - Prefer doing a small step yourself over relaying it.
  - Say in the handoff which side asks the owner for each approval. The other side reports and doesn't ask.
  - Required field in every relay: **counts when:** who has to say yes, and where. A yes passed on by another agent may be refused, so
    send the owner to the place that accepts it instead of offering to pass it on.
  - Until the receiver answers, report "sent", never "started".
- **Failure signal:** "has it got the message?", the owner telling sessions to coordinate, handoff notes piling
  up.
- **Evidence:** in one project, about 140 of 175 sessions were started by another session, about 10 relays went
  unconfirmed, and more than 40 handoff notes were left behind.
  In another, the session that did the work and the one that started it both asked about the same merge. Two yeses came ten
  seconds apart, for two different routes, and one route was already done when the other began.
  In a third, the owner was offered the choice to approve through a second session. The one doing the work accepted only a yes given
  to itself, so the owner had to approve twice, after being told that the work had begun.
  In another, a handoff note still said "not merged" ten days after the merge it was waiting for.
- **Record:** held 35 · broke 3 · untested 17 · since 2026-12-24 · form template

### L09 A red main line is the first task
- **Trigger:** the main line's checks fail.
- **Action:** fix or quarantine the failure before merging anything else onto it. Never ship past it.
- **Failure signal:** a release blocked by tests that were "already broken on main".
- **Evidence:** at least 5 releases in one project blocked this way.
- **Record:** held 4 · broke 1 · untested 48 · since 2026-12-24 · form advice

### L10 Long jobs survive restarts and teardown
- **Trigger:** any job longer than a few minutes, or one on rented or capped compute.
- **Action:**
  - Run it detached from the session. The session's own background task is not detached: it ends when the app does.
  - Checkpoint it, and save results as they arrive. A restart skips the finished pieces.
  - Required field when starting it: **survives:** what happens if the app quits or the machine restarts, and the command that
    continues it. "It starts again from nothing" means it isn't ready to start.
  - Detect completion from the saved output, not from a log line.
  - Copy results off while the job runs, in several streams that drop and restart when they stall. Check the speed in the
    first minutes: a finished job behind a crawling copy still costs money.
  - Teardown and spend caps act only after results are copied off.
  - When the machine that controls paid compute can itself go off (battery, sleep), make low power pause the paid machine.
  - Before deleting a paid machine, compare checksums of the copies with the originals, not only the file count.
  - Give the watcher three different answers: finished, working with nothing finished yet, and not answering. An empty log is
    the second one, so ask the machine for a fixed word as well.
  - Early in a paid run, sample how busy the hardware is over several seconds. If it idles between items and memory allows, add
    a second worker that starts from the other end of the list.
  - A watcher that belongs to the session ends with it. On resuming, read the job's output before anything else, and before acting on
    an old yes to pay for a faster route: the free one may have finished.
  - A command that guards, changes or runs for long goes in a script file for one named shell, checked for syntax first. The
    interactive shell may read a pattern, a list or a colon after a variable in its own way and stop before the first real step.
- **Failure signal:** "something went wrong… continue" losing work, results lost when a cap fired, or a finished result nobody was
  told about.
- **Evidence:** in one project, 3 crash events lost parallel work, and a spend cap destroyed a machine with 600
  answers on it.
  In another, the controlling laptop fell to 8% battery overnight. A small watcher paused the paid machine, and the job
  resumed an hour later with every finished piece intact.
  In a third, a job finished in 13 minutes, then one unwatched download crawled for almost 3 hours until the spend cap
  destroyed the machine with 105 results on it. Five restartable streams later moved the same results in 2 minutes.
  In a fourth, the watcher read an empty log as a dead machine and quit; no work was lost. The hardware was idle between items,
  and a second worker per card raised speed from about 12 to 16 items a minute.
  In a fifth, a detached 5-hour job finished, but its watcher had ended with the session. The result sat unreported for 12 days, until
  a yes to rent a machine for the same job arrived. Reading the output first saved the rental.
  In a sixth, two long renders ran one after the other as a background task of the session. The app quit, and the second was lost with
  nothing to continue from. It was started again as its own process that keeps finished pieces.
  In one evening six commands of two sessions failed on such shell differences: a search that skipped its files, a merge check that
  read nothing, a refused push, and a full test run that ended before its first test. As script files a later push and the test run worked
  first time.
- **Record:** held 31 · broke 5 · untested 33 · since 2026-12-24 · form template

### L11 Plan against the owner's goal, in their words
- **Trigger:** proposing a direction, ranking options or giving a verdict.
- **Action:**
  - First restate the owner's goal and constraints in their own words.
  - Rank options by that goal. Constraints the owner set are hard limits.
  - Caution of your own is given as a risk with a number, not as a change of goal.
  - When the owner reports an observation that contradicts your conclusion, check it against the live data
    first and answer with what you found, before arguing.
  - When their word has more than one meaning in the craft, say back in one line the meaning you will act on.
  - Required field in the plan: **owner asked for:** their words, including who or what must do the work.
- **Failure signal:** the owner correcting the framing ("that's not what I want", "we're not doing X"), asking
  you to check their claim, or saying they no longer trust your verdicts.
- **Evidence:** about 8 direction corrections in one project. In another, two corrections within an hour after a
  verdict on one item contradicted what the owner was seeing in live results.
- **Record:** held 6 · broke 5 · untested 45 · since 2026-12-24 · form template

### L12 Ask decisions as tight choices, and settle them once
- **Trigger:** a decision only the owner can make.
- **Action:**
  - Ask one question with 2 or 3 concrete options, your recommendation first.
  - Record the answer where every later agent reads it, and never ask it again.
  - Ask it in one place. When several sessions share the work, check that no other one is already asking it, and point
    to that one instead.
  - Required field in every decision question about something others can take first: **covers:** a rule (kind, price limit,
    total cap) with your first pick named, so that one yes also covers the next one.
  - A question that closed without an answer (a restart, a lost window) is not a no. Check that it still holds, then ask it once more.
  - "I don't know" and "I won't chase that" are answers. Record the gap and its risk once, then carry on.
- **Failure signal:** open-ended questions that get no answer, or the same question asked twice.
- **Evidence:** tight either/or questions got one-word answers within minutes, every time, across one project.
  In another, the owner had to say that they would not keep asking a third party for the same missing detail.
  In a third, two sessions each asked for the same merge, and the owner answered in only one of them.
  In a fourth, two named offers in a row were taken by somebody else before the owner's yes could be used. A rule with a price
  limit was approved in one reply and worked at once.
  In a further one, an app restart closed the question, and the tool reported it as a refusal. Asked again unchanged, it got a yes at once.
- **Record:** held 31 · broke 2 · untested 29 · since 2026-12-24 · form template

### L13 Report before you are asked
- **Trigger:** work that runs long or in parallel.
- **Action:** at each milestone, and before any long wait, post these five fields without waiting to be asked:
  - **done:** items finished out of the total;
  - **running:** what is working now, and where;
  - **next:** the step after it;
  - **needed from you:** the one decision, or "nothing";
  - **expected:** a time from measured progress, or "not known yet".

  For parallel work, use one row per item, with its owner and evidence.
  - When the work moved to another session, its finish is news in the one the owner started from too. Send it there the same hour.
  - Speak only when the state changed or something is needed. While you wait, a worker's "still running" is not news: fold it
    into the next real milestone.
- **Failure signal:** status pings minutes apart.
- **Evidence:** bursts of 3 to 6 "where are we?" messages within an hour in one project. Three more during one long
  job in another.
  The opposite fault, in a third: about ten progress notes in a row on one waiting job, most of them "nothing for you to do".
  The same again in another: several notes on a waiting job and a helper session, most of them with nothing to decide.
  And again while a release sat in a build queue: seven notes, none with a decision. One watch on the result itself, plus one on
  failure, would have needed one note.
  In a further one, a job handed down a chain of sessions finished overnight and was reported only in the last one. The owner asked
  "is this done?" in the first, almost a day later.
- **Record:** held 13 · broke 8 · untested 33 · since 2026-12-24 · form template

### L14 Track scope as it arrives
- **Trigger:** the owner adds asks while work is under way.
- **Action:** put each new ask in the plan at once, and answer it as in scope, out of scope or a question. Every
  question gets an answer.
- **Failure signal:** a question from the owner that never got an answer, or scope that grew with no list.
- **Evidence:** one feature took 5 new asks in 37 minutes, and one went unanswered. Another took 6 asks in 2 hours;
  the owner's question on why one item never made money had no answer in any later recap.
- **Record:** held 16 · broke 1 · untested 38 · since 2026-12-24 · form advice

### L15 Give parallel work exclusive ownership
- **Trigger:** splitting work across agents or sessions.
- **Action:**
  - Check for existing work on each item first. Look past the main line: unmerged branches, other copies of the project, and
    what other tools or agents built. Required field when saying nothing exists: **looked in:** the places searched.
  - Give each agent exclusive files and outcomes.
  - Before running a generator or formatter that covers the whole workspace, check whose unfinished work it would
    pick up. Keep a copy of its output so that it can be put back.
  - Write the shared contract (names, signatures, units, signs) before splitting, and name one owner who merges and tests.
  - Split the work as soon as it is splittable, without waiting to be told.
  - Put each question to the owner in one session only. The session that asks for a yes also acts on it, and tells the others.
    Required field in every approval question: **done by:** the session that will act. If that isn't this one, don't ask;
    point the owner to it.
    A button or card that starts another session on the next step is that same question. Offer the step in one place only.
  - When a yes reaches you through another session, read the owner's own words in that session's record. If they cover this exact work,
    and it is free and can be redone, act on them without asking again. Spending, deleting, publishing and permission checks still
    need the yes where the work is done.
  - Before preparing anything for a handed-over task, list the running sessions and look for one with the same job. A brief can be
    given out twice; settle the owner first.
  - A step written into a brief belongs to the session that got the brief. The one that wrote it leaves that step alone, or says
    that it is taking it back before it starts.
  - Required field in every hand-over that names a working folder: **may write there:** one session, and from which moment. While the
    old one still has a step open in it, the new one only reads.
- **Failure signal:** two agents building the same thing, work found "already done", or the owner asking for it
  to be split.
- **Evidence:** in one project, duplicate builds of one item, and the same "split it" order sent to 5 sessions.
  In another, two sessions offered the owner the same merge. Both got a yes within three minutes, and the second found it done.
  In a third, a coordinating session asked for a yes that a worker session was already waiting for. The worker could not act
  on a relayed answer, so the owner had to give the same yes twice.
  In a fourth, the owner approved a merge in one session and was still being asked for it in another. The second yes came a day
  later, for work already on the main line. Reading the main line first avoided a second merge.
  In a fifth, a feature was reported as new because only the main line was searched. Another tool had built its counterpart days
  earlier in a separate copy, and the two gave different answers to the same question.
  In a sixth, two sessions built and tested the same combined candidate; one run was stopped as a duplicate.
  In a seventh, one measuring job was given to two sessions. The second checked only after 15 minutes of set-up, when both builds
  were already slowing the same machine.
  In an eighth, two sessions asked the owner the same go-ahead and both got a yes. Listing the working copies before writing code
  showed the other build, so only the question was doubled, not the work.
  In a ninth, one report asked for a merge and also offered a card for a new session to do that merge. The owner used both. The
  second session was told in time and stood down, but it had been started for nothing.
  In a tenth, a release was approved in one session and handed to another to carry out. The permission check there refused the
  relayed yes, and finished, tested work waited two days for the owner to type the same yes again.
  In an eleventh, a report asked for a yes and also offered a card whose session was told to ask for that same yes. Both asked. Reading
  the owner's words in the first session let the second one start at once, with no third question.
  In a twelfth, the same again: a report asked for a yes and offered a card for the steps after it. The owner used the card first, so the
  new session showed the same work and asked the same question. The answer came in the first session, which passed it on.
  In a thirteenth, a brief handed over "check the build, ask, then merge", and its author did the same steps at the same time. Both
  found the same fault within minutes, both asked the owner, and one had to stand down.
  In a fourteenth, a hand-over card and a button both offered the same merge, and the owner pressed both. Within an hour both sessions
  found the same fault in one folder and edited the same file within a minute of each other. One took its change back.
- **Record:** held 26 · broke 14 · untested 26 · since 2026-12-24 · form template (check due)

### L16 Show a comparison so it reads in one look
- **Trigger:** reporting a before/after, an option against a baseline, or any result that is a difference.
- **Action:**
  - One small table: baseline, new, difference, all in the same unit and over the same period.
  - Print the number of items behind each side. When the counts differ, compare only the shared items, and list what is on one
    side alone. Take that list from the original source: a list both sides copy can't show what is missing from both.
  - Spell out sign and direction in words ("a loss of 62 becomes a gain of 20").
  - Give the chart when the owner asks for one, in that same reply.
- **Failure signal:** "I'm not following", or the owner restating your numbers back to check them.
- **Evidence:** in one session, a with/without result given as two bare numbers and a gap had to be explained
  twice, right after the owner asked for a chart.
  In another, two linked records looked far apart because one had restarted its count: 27 items against 14. On the 13 they shared,
  the gap was small.
- **Record:** held 5 · broke 1 · untested 47 · since 2026-12-24 · form advice

### L17 A check must be able to fail, and to pass
- **Trigger:** an automated check or measurement stands in for a judgement a person would make.
- **Action:**
  - Run it first on one example known to be good and one known to be bad.
  - If it gets either wrong, it says nothing about this case. Get the person's judgement instead.
  - Name the exact question the check answers. A yes to a nearby question is not a yes to this one.
  - A check that guards against hostile input must feed the class of input, not one example: the escape
    character itself, nested forms, and each construct the reader acts on.
  - A check that searches another tool's output for a word must first strip that output's formatting
    (colour codes), or show on one known failure that the word is found.
  - Before a one-time measurement, run it once showing only coverage: what is included, left out and active, and no outcome.
    A gap found then can be fixed without bias; found after the result, the fix is suspect.
  - Read how many cases it ran. A run that checked nothing also ends without an error. When a run is split into parts, the
    part counts must add up to the whole. Give the runner the expected count, so that it fails by itself when fewer ran.
    Take the list of parts from the exact version under test, never from another branch or a note.
  - An automatic check may not exist in a fresh copy of the project. Look for its own output; success with no output means
    it didn't run, so run it by hand.
  - Drive it through the path a person uses. A check that enters by a side door proves only the side door. When a feature is added,
    show that the scoreboard's own runs switch it on.
  - Test the ends that a guide promises for a setting (none, full), not only its default. Then break the tool on purpose, one part at
    a time: a break that no test notices marks the next test to write.
  - A trap already written in a guide that catches somebody again belongs in the tool that triggers it: make the tool name the
    problem when it runs. A comparison with an approved draft cannot show a fault the draft already had.
  - A warning you can't explain stops the release. It is not outvoted by the checks that passed.
  - State three fields with the result: what was checked, what it was checked against, and what was left out. A check
    against one kind of neighbour says nothing about the others.
  - Something laid over finished work can cover anything beneath it. Before placing it, list every kind of thing that can lie there
    (words, lines, marks, faces) and test each kind, or look at that spot in every part.
  - When a cause is tested by switching it off, read back that it is off. Removing a setting can bring a default back.
  - Before blaming or clearing a change for a failure, repeat the same run on the version without the change.
  - For a fault that comes and goes, first find the unit that is good or bad as a whole: a launch, a machine, a batch. Count
    those units, not the items inside them. Before naming a cause, run the unchanged version as often as the changed one.
  - Take a test's made-up values from the code that writes the real ones. With invented names a fix can pass and do nothing.
  - A stand-in for the real system must first fail about as often as the real one. If it doesn't, match its inputs before
    using it to judge a fix.
  - Before judging an output, confirm it is newer than the last change to its input. An old result can pass or fail for a new version.
  - Right after a restart, ask whether the old version would already have failed by now. A timer that begins at start-up hides
    the fault until it first runs out, so take the reading after that moment.
  - Let the check stop when a command inside it fails. A count over a command that failed prints 0, which looks like "none left".
    Print the count from before the change beside it: that one must not be 0.
    A script told to stop on errors still runs on past "check, then print OK" written as one step. Write what happens when the
    check fails, and see it stop once on bad input. Then read that the proof itself ran the line it was meant to prove.
  - Explain every zero, blank or flat stretch in a trial's output before release. A zero can mean "nothing happened" or
    "nothing known", and the two must look different.
  - Samples say nothing about what happens between them. Check motion, timing and sequences on the whole finished result.
    For a change tied to a moment, look at the last instant before it and the first one after it.
  - When the quantity has a direction, check the direction as well as the size.
  - A check for too much does not see too little. Where a value can go wrong both ways, test both ends.
  - Give a measurement something to lock onto. On a blank or featureless patch it still returns a number, so take several
    patches and look at the picture where one disagrees.
  - A written "this doesn't work here" is a claim too. Re-run it once before building around it, and correct the note.
    So is "can't be checked" or "none found". Before it goes into a permanent record, try once to rebuild the missing data from its
    source, and write what was searched beside it.
  - A guard that has to be loaded protects only the runs that load it. Run the dangerous thing once without the loader, and put
    the refusal at the one place every caller passes through.
  - A guard's own test must do no harm if the guard fails, on every platform: ask what would be touched, don't touch it.
  - An exact match with published results covers only the parts they contain. For each part you added, compare its inputs, period
    by period, with any level recorded elsewhere.
  - When a reworded fix fails in exactly the same way, stop rewording. Read the raw output: the step may be working while the
    channel that carries its result drops it.
  - An automatic search uses up whatever its score leaves out. When it finishes, read every value it chose and ask whether a person
    would choose it, then score or limit the odd ones. Required field: **chosen freely:** the values no rule covers.
  - When a limit can't be met, force it once and write down what the other limits then cost. That shows a real conflict and not
    a search that stopped early.
  - Before calling the rules right, run them once on a full, current batch from the live source. Examples somebody made up hold only
    what their author thought of, and a shortened copy can hide the very words a rule looks for.
  - When a check reads free wording, have somebody who did not write it send as many right replies as wrong ones, and count both
    kinds of mistake. Keep the raw replies, so that a mended check can mark them again. Then read the first full real batch by hand.
    Read the passes too, and one batch per kind of writer: a writer with a new style breaks rules that the others never touched.
    Once scores are seen, change a mark only where the written rule plainly says otherwise, for every writer, and count both directions.
  - Tie the step that saves or ships to the check itself, so that it cannot run when the check fails.
  - Give a runner an explicit list, and stop when the list is empty. A name pattern that matches nothing can make it run everything,
    which looks like a hang.
  - The clock is an input. A check whose subject reads the hour, the date or the time zone gets a fixed time, or runs at several
    hours before it counts. Check its opposite too: that one can pass at the wrong hour for the wrong reason.
  - When choosing which checks a change can touch, search the data files the checks read (recordings, samples), not only their code.
  - A step that repairs its own output must judge itself by what the final test reads, not by a simplified copy. Compare the two item
    by item, on some that should pass and some that should fail, before trusting "nothing left to repair".
  - When a check reports where it failed, look at that exact place before fixing the cause you suspect.
  - A pass that means "nothing bad happened" needs the count of tries beside it. An attempt that was blocked passes too.
  - A wait is a check: before leaving it running, see its condition come true on something that has already ended, and cap its time.
    "Still listed" is not "still running".
  - A fault tied to a fixed order repeats every time and looks like a steady result. Make each case wait until the one before has
    really ended, or change the order.
  - Choose a sample on which each likely fault would show. A plain or uniform one hides loss of colour, detail, precision and order.
  - A check must not throw cases away before it asks its question. If it first keeps only the items on the right side, it can never
    find the ones that crossed. Anything a limit or filter drops has to be printed, and looked at once on a real case.
  - Measure at the point where the person receives the result, not at an ingredient. An ingredient can be right while a later stage hides
    or reverses it. List the stages between the measured value and the person, and check the last one.
  - When one tool reads a file that another writes, test the reader on what the writer really writes. A hand-made sample holds only
    what the author of the reader expected to find.
- **Failure signal:** the owner finds a defect that a check had already flagged, or that a measurement had called
  fine.
- **Evidence:** in one project, a flagged defect was shipped and rejected, and a second one was left in because a
  measurement passed it. In another, two results the owner rejected had passed their checks, and a test file
  started the wrong way ran no tests and reported no failure. In one merge, three failures seen in only one of two
  full runs also appeared without the change, which settled whose they were.
  In another, every automated run used a scripted input path and passed, while one of the manual controls did nothing.
  Later there, a scripted driver was found to be unstable only once the things it had been passing through became solid.
  In one project, a new placement test failed on its first run and found pieces standing on a road that no picture had shown.
  In the same work a fix changed nothing on screen, because the cause had been guessed. Comparing with the working
  sibling code found the real one, which the sibling had too.
  In another, a replay failed 3 times in 10 where the real system failed 9 in 10. Copying the real wording exactly closed
  the gap, and only then did the fix's result mean anything.
  In another, a placement check measured distance to one kind of object only. The owner's question led to a close look, which
  found an overlap with a different kind and a base hanging above sloping ground.
  In one session, two checks of finished work were a shell error that printed zeros or blank matches. Both were caught only
  because the error text was on screen too.
  In another, still samples of a fast sequence looked right, and a check of the whole result found that it strobed.
  In another, two of five "switched off" tests had changed nothing or fallen back to a default, and one had cleared the real
  cause. A comparison picture that looked the same as before gave the first away.
  In another, a split test run ended without an error after 1 of 53 parts. Only the printed part count showed it, minutes before
  a push that depended on it.
  In another, a guard asked whether content had ever existed, when the step needed to know whether it was the current version.
  It let older, deleted and renamed files through.
  In another, movement graded by speed alone passed while going the opposite way, and a guide's "not available in this mode" was
  wrong: one setting had to be made first.
  In one project, protections for the owner's real files sat in a settings file that tests kept elsewhere never loaded, and 46
  passing tests wrote into the real folder. The first test written for the fix would have done the same on a second platform.
  In another, the benchmark a feature was built to pass called the product by a route on which that feature is never switched on.
  In one project, a trial printed a whole month of zeros for one of eight sources. It shipped as a real zero, and only the
  readback on the live system found that the data for that month was unknown. An older test had the same false zero built in.
  In another, a change was accepted in a fresh copy with no output from the automatic checks: the copy never had them. The
  missing output gave it away, and they were run by hand before anything was sent.
  In another, hundreds of rebuilt totals matched exactly while an added rule used a wrong input for three of its years. Only a
  yearly comparison with a noted level showed it.
  In another, 120 clean items cleared the wrong setting, because they came from only 3 launches and each launch was good or bad
  as a whole. Ten short launches per setting found the real cause. Making everything twice and comparing showed several times
  more faults than the scan built for the visible symptom.
  In another, a guard that counted running jobs also counted its own command line, so it waited for itself.
  In one project, a timing fix was reported as done from one sample well before the moment and one after it. The change came
  too early between the two, and only the finished result showed it.
  In another, a wait loop matched its own command line again and would never have ended: match the program's full path, not the
  script's name. A new strict check was seen to fail alone only after two trials in which an older, looser check failed first.
  In another, four patches were measured for movement. Three said none and a nearly blank one said 27 units; the picture showed
  that nothing had moved.
  In another, a rule to show a plan before starting failed 14 of 14 trials under two wordings. The raw record showed the message
  being cut to one line on the way out. Sent by another route, it passed 11 of 11.
  In another, a permanent record said that no case of one kind existed and that one source couldn't be checked. A second look rebuilt
  that source from its inputs the same day and found two cases.
  In another, sorting rules built by several agents passed about 490 tests and a three-way review on made-up items. The first live
  batch showed one company counted twice under a second symbol, in the most visible line. In the same work, one of three faults put
  back on purpose slipped past a new check, because its sample could not contain the fault.
  Once released, the first read of the real page found an untrue sentence that an exact-text test had approved: the test compared the
  words with what the author expected, not with the facts behind them.
  In another, a layout check that looked only for content past the edge passed names squeezed to nothing. Pictures of the smallest
  size showed it; the check then measured readable width, failed on the old version and passed on the fixed one.
  In another, a mutation check searched coloured test output for a failure word; every mutant seemed to survive
  until the colour codes were stripped. In the same work, an escaping test fed one plain tag and passed; a
  backslash written before the tag cancelled the escape, and a later automated review found it.
  In another, reading a finished page on the day's real records found two untrue or empty sentences that 65 rule tests on made-up
  records had approved. Reading it before the change was proposed cost one short run.
  In another, a movement read 130 units where 136.5 was right. The camera was slightly tilted; measured again with a flat view, it
  read 77 against 76.8. Remove what distorts the view before doubting the thing measured.
  In another, fifteen checks were cut to their last line to save space, and every one printed only a closing bracket. It was noticed
  after the rented machine that held the originals was gone. Keep the verdict field and the exit code, not the last line.
  In another, a log search for restarts found none on a day known to have had eight: the marker went to a different log file. The same
  known bad day later showed that a "703 of 703 runs finished" count, already reported as proof, read perfect during the failures too.
  In another, a fixed fault still showed in a picture; the picture was an hour older than the fix. The new one was clean.
  In another, a badge added to a finished result was tested against words only. It sat on thin drawn marks in three places, found only
  by a full look after delivery; both long outputs had to be made again.
  In one project, a search met every scored limit by turning the subject away from its task. Scoring the odd values fixed it. A gap check
  that had covered only one of two contacts, once run on the other, found a fault inherited from the version before.
  In a further one, a file pattern matched nothing, so a quick check of one area ran the whole suite one test at a time for five minutes
  and was first taken for a hang.
  In one fit, every traced point lay within 1 to 4 pixels of the shape while spikes stuck out past the outline: distance had been
  measured one way only. Measure from A to B and from B to A, and look at the picture before quoting the number.
  In another, a fault's cause was written down from its position alone, and two fixes built on it failed. One measurement of the supposed
  cause showed that it hardly moved; the real one was then fixed at the first try.
  In another, a repair step checked a simplified copy of the finished surface. It reported everything clean while faults remained, and
  "repaired" sound places into faulty ones. Matched to the real surface, most of its repairs turned out to be needless.
  In one app, a full run passed in the afternoon and one of its cases failed in the evening, minutes before a push: a bare hour meant
  something else after that hour. Listing which inputs change with the hour took a minute, by using time zones as a clock. The same work's
  focused runs had missed a failure because the affected sentence lay in a recorded data file.
  In another, a merged version was tested in parts named from the branch before the merge. All passed, but only 46 of 73 had run: the
  main line had two more groups. Comparing the counts showed it before the push.
  In a further one, a version made slow on purpose passed the new limit. Measured, it did only 2.3 times the work, so the limit was
  right and the bad example was too mild. Measure how bad the bad example is before blaming the check.
  In the same work, a wait was skipped without a word because its script was not found. It ended in a second and looked finished.
  In a further one, a task passed 9 times in 10 because the item it must not change was unchanged. The record of steps showed that the
  change had been tried in 9 of those 10 runs and was refused 8 times. The first report had called the one failure chance.
  There, a wait for a job to disappear from a list ran into its ten-minute cap: ended jobs stay on that list. The same day a quick count read a field
  that did not exist and showed 0 passes in 64; the zero looked wrong, and the right field gave 27.
  Three tasks that always followed the same three others had failed nearly every time. Once each waited for the one before to end,
  one of them passed 10 of 10.
  In another, a processing recipe was passed on plain grey samples. Grey could not show two faults: the output lost precision, and
  parts meant to stay untouched were degraded. A varied sample showed both in one run, and a third fault while the fix was built.
  In another, a contact check kept only the points already on the correct side and then asked whether any had gone through. It could
  not fail, and was found only when it was rewritten for reuse. Its replacement for pictures passed every small test, and on the first
  real case a size limit had silently dropped the main subject.
  In another, a fix passed its check because the right value was stored in the right place. The finished picture showed that place from its
  other side, where nothing used the value, so the fault had grown. Two cheap samples showed it before the full run was paid for.
  In another, an idea that came from remembering recent years passed nearly every version on those same years. On the 25 years
  before them it showed no gain. Test a remembered pattern first on a period the person was not recalling.
  In another, 20 deliberate breaks were made in two new tools. Three went unnoticed. Writing the missing tests showed a guide that was
  wrong ("0 is none" still left some) and a function that failed without a part it did not need.
  In another, a speed test of three parallel workers printed two results. The third had crashed, the rate was worked out as if all three ran,
  and it was reported to the owner. The next run crashed the same way. Counting the results would have shown it.
  In another, a routine moved to its new home could not run at all: two lines had been lost or overwritten. Its test passed twice, because it
  exercised only the simple stand-in and the refusal message. One real run found both. When a test skips the costly path, say so in its
  output and run that path once after a move.
  In another, a wait was started in the background with a message printed after it. The wait command did not exist, the message still
  gave a clean finish, and the wait was reported as set. Let the real command's exit code be the last word.
  Elsewhere, a retry loop was fixed and a reading twelve minutes after the restart showed no retries. The old version
  would have shown none either: its six-hour timer began at start-up. The reading was moved to after the timer first ran out.
  In another, three checks before a merge printed OK when they passed and let the script run on when they failed. The first proof of
  the repair tested nothing, because its search had matched no line. Reading the proof's own text showed it.
  In another, a fix compared two names for the same thing. Its test used one invented name for both and passed; the real writer used
  two, and the fix did nothing. Reading the writer before finishing showed it.
  In another, a marker for spoken-style answers agreed with two independent solvers on every question. Three fresh readers still broke it in
  three rounds, each time with a wrong first answer followed by right working. Then all 720 real replies were read by hand: 8 wrong marks,
  4 too kind and 4 too strict, none in the first 240 and 7 of them from the one writer with a different style. The same day a commit ran although its own test run had one failure, because the two were only written one after the other.
  In another, an offline calculator passed six tests on hand-made input. On the real producer's output it stopped at once: it wanted a
  settings file that nothing in the chain wrote, and it never compared its display settings with the ones recorded there.
- **Record:** held 74 · broke 30 · untested 5 · since 2026-12-24 · form template (check due)

### L18 A correction applies everywhere it is true
- **Trigger:** the owner corrects something, chooses one option over another, or a fault is fixed in one of several parts
  that share the same input, location or wording.
- **Action:**
  - Search for every other place the same thing appears: the rest of this output, its variants, its copies.
  - Fix them all in the same pass, or list the ones left and why.
  - When a shared location or format changes, list everything that reads it, on every open line of work, before calling it done.
    Search for the location written as plain text too, in tools and build lists, then run the full build.
  - An old verdict still holds. Before reusing something made earlier, search the records for what the owner said about it, and
    show the improved version beside the old one.
  - Before listing a line of work as still missing a fix, check that the faulty part exists there.
  - When a fault is something left behind, compare the whole state before and after, not only the item named in the report, and look
    for the shared step that should have cleaned it up.
- **Failure signal:** "the other one wasn't updated", or "what about the others?"
- **Evidence:** in one project, a correction reached one of two places, and a choice reached one of four versions.
  In another, the owner twice had to ask for the remaining items after settling one.
  In a third, a storage location moved and one tool followed. A later review found others still reading the old place, and
  six more turned up on another line of work after that. A corrected sentence also had a second copy.
  In a fourth, moved files passed every local type check and test, and the shared build failed: four tools named the old
  place as text, and three of them would have failed only later, in use.
  In a fifth, the owner asked for more use of an existing design. A six-week-old note said they disliked how it looked. It was
  redrawn first, shown beside the old one, and accepted in one reply.
  In a sixth, one part was built with the right spelling of a setting and a note saying why. Six older parts kept the wrong
  spelling, and nobody searched for them.
  In a seventh, two sessions recorded a fix as "not on the main line yet, needs a yes". None of the six repaired parts had ever been
  on that line, and the yes would have released a month of other work.
  In an eighth, a report named one value a test left behind. Comparing the whole state before and after found 27 more, and fixing the
  order of the shared clean-up closed the same leak for every test, where an earlier fix had cured only the test that showed it.
- **Record:** held 14 · broke 5 · untested 36 · since 2026-12-24 · form advice

### L19 Settle the uncertain part small, before the expensive step
- **Trigger:** finishing is slow or costly, and the result depends on taste or on knowledge only the owner has.
- **Action:**
  - List what you are guessing, and ask about those facts first.
  - Show the uncertain part alone, as two or three labelled options, not buried in the whole.
  - Offer the overall character (setting, mood, colour, tone) as options before polishing detail inside one of them. Detailed
    feedback on parts does not mean the whole was approved.
  - If a short note could mean two different things, say which one you took, and show that small part first.
  - When tuning by eye, compare several values in one run, on both sides of the current one, with the current one as control.
  - Judge the first draft only beside the current version, from the same view. Alone, a step back can look like progress.
  - Run the expensive step after the answer.
  - When everything rests on a system you don't control, make one real call to it, end to end, before building the whole feature on a stand-in.
  - Required field in the plan: **first real call:** which one, when, and who approves it.
  - Check what goes into a slow step before running it. A fault found in the input afterwards means every slow result is made again.
  - A full test run is a slow step: start it once the code is frozen and its last review and automatic check are back, not while they run.
- **Failure signal:** rework after something was called final, on a point that one question would have settled.
- **Evidence:** in one project, 3 rounds of rework followed a final. Labelled samples then turned each point into
  a one-line answer.
  In another, the expected direction of a colour change proved backwards; one run with five values side by side showed it.
  In a third, a large feature with thousands of passing tests was finished on a stand-in, with every call to the real system still unproven.
  In a fourth, a messaging feature passed hundreds of tests over two days and had never sent one real message.
  In a fifth, a first draft of a visual effect looked good alone. Beside the current version it had less of the very quality it was
  meant to add. Three strengths and an off version in one run then settled it, and showed a second fault all three shared.
  In a sixth, four rounds of surface detail were finished and priced before the owner questioned the whole setting. Three settings
  side by side then got a choice in one reply.
  In a seventh, a slow calculation was run for four cases before its new input had been through its own one-minute check. The check
  then failed, and all four had to be made again.
  In an eighth, three full test runs were started while reviews of the same code were still open. Each review changed the code, so all
  three were stopped partway and the owner asked why it was taking so long.
- **Record:** held 27 · broke 5 · untested 33 · since 2026-12-24 · form template

### L20 Derived work keeps its sources' obligations
- **Trigger:** reusing, converting or building on someone else's material: media, data, code, models.
- **Action:**
  - Record each input's source, licence, credit and consent when it enters the work.
  - Read the rights fields inside the file too. The label on the page that offers it is a claim, and the two can disagree.
  - Before saying that no credit or permission is needed, trace every input of the final result, including the
    intermediate steps.
- **Failure signal:** a credit, licence or consent need found after the work was called clear.
- **Evidence:** in one project, the owner was told that no credit was needed, although two parts were converted
  from credited material.
  In another, a file offered as free of rights carried a copyright notice inside. It was found before use and replaced.
- **Record:** held 18 · broke 0 · untested 36 · since 2026-12-24 · form advice

### L21 Change one part, prove the rest did not move
- **Trigger:** a small change to something already approved.
- **Action:**
  - Rebuild only the changed part.
  - Compare the untouched parts exactly with the approved version (hash, diff, byte compare).
  - Recheck only what changed, and carry the old evidence over for the rest.
  - Changing a shared value for one area changes everything in that area that reads it. Give the area its own value, or look at
    every reader.
  - Making room for something new pushes its neighbours. Rerun the limit checks on the whole group, not only on the new part.
  - Something shipped switched off still adds code that runs. List what runs while it is off, and check that part against the
    real start-up, not a stand-in.
  - When code or its test is moved, compare what each stage receives with the original, bit for bit, before a long run. Moving a
    rounding or an average is a change. A chaotic process (cloth, fluids, training) turns it into a different result.
- **Failure signal:** a full redo for a small change, or an approved part that changed unnoticed.
- **Evidence:** in one project, 4 changes were made this way with no repeat of the expensive step. Exact
  comparison showed the untouched part was identical each time.
  In another, a shared colour was darkened for one page. That fixed the page's text and made the label on a shared button
  there hard to read; pictures of the neighbouring views showed it before release.
  In a third, moving headings to make room for a badge pushed two other lines past a limit that looked fine by eye. The full
  check found both before the final build.
  In a further one, a feature that was off still made a live page look up a new table on every load. The tests used a stand-in
  database that accepts any name, so reading how tables are registered at start-up was the only proof that the page was safe.
  In another, a first build of an edit shifted every picture by a hair, too little to see. Comparing pictures that the edit had not
  touched with the original found it, and a conversion step was the cause.
  In a further one, a test was moved and an average was taken before rounding instead of after. The input shifted by a millionth of a
  metre and four of 282 checks failed after a run of nearly three hours. A one-second comparison of the inputs found it.
- **Record:** held 46 · broke 1 · untested 19 · since 2026-12-24 · form advice

### L22 Clean up so that it can be undone
- **Trigger:** removing files, data or resources after work finishes.
- **Action:**
  - Sort first: keep results, sources and anything costly to remake. Remove previews, tests and duplicates.
  - Use a recoverable delete, and leave other people's work alone.
  - Check notes and earlier promises that name a removed item. Correct them, and prove that it can be rebuilt.
  - When work lands, remove your own scratch copies in the same step, with a backup. Don't leave them for the owner to find.
  - When something needed later turns up in a temporary place, copy it somewhere lasting in that same step. Writing "at risk" in the
    notes saves nothing.
- **Failure signal:** a note that points to a missing file, or something wanted back that is gone.
- **Evidence:** in one project, a file the owner had just been told was kept was removed. It could still be
  rebuilt from its sources.
  In another, ten scratch copies stayed for two days after their work had landed, and the owner was stopped by an "unsaved
  edits" warning. A backup and a compare with the finished version cleared them in minutes.
  In a third, two records said that a source script lived only in a temporary folder. Nobody copied it, and the system cleared the folder.
- **Record:** held 10 · broke 2 · untested 41 · since 2026-12-24 · form advice

### L23 Measure the complaint, not the average
- **Trigger:** someone says a result feels wrong (uneven, slow, unclear) while its checks pass.
- **Action:**
  - Take the report as true, and look for a quantity that goes wrong where and when they noticed it. Look at it
    over time, by part or at the worst case, because one overall number hides local faults.
  - Fix that quantity, and keep it as a check from then on.
  - Send back the smallest sample that shows the change. The person who raised it decides when it is fixed.
  - When things are late at certain moments, compare the delay with how much else is due then, before hunting one culprit. A delay
    that grows step by step with the number due names the crowd. Count a silent stretch as blocked only where something was due.
- **Failure signal:** "it meets the target" given as the answer to a complaint, or the same complaint after a fix.
- **Evidence:** in one project, an output met its overall target and was rejected as uneven. Reading it second by
  second showed the fault, and the corrected version was accepted.
  In another, a start delay was measured up to a log line written before a deliberate wait, so most of the wait was never in
  the figure. Work had also been moved by run time, while the delay came from short freezes, so the move did not help.
  There, one late job looked like a fault of its own start second. Sorted by how many other jobs were due, its delay rose from under
  1 s to about 30 s on three days, so the old logs named the cause and no profiler was needed on the live system.
- **Record:** held 5 · broke 0 · untested 48 · since 2026-12-24 · form advice

### L24 Prove a new environment on a small sample
- **Trigger:** moving work to another machine, service, tool or version.
- **Action:**
  - Check that every tool the job needs is there before the paid or long part starts.
  - Run a few of the hardest cases in both places, and compare them against a limit chosen beforehand.
  - Move the whole job only after they match. Do not mix outputs from both places without that proof.
  - A faster route to the same result is a new tool too. Required field before the full run: **tried on:** the hardest case,
    compared at full size with the old route's result.
  - When the new place is shared, read its waiting time as well as whether it is online. Tell the owner which urgent work
    would join that queue before the move is approved.
  - Being signed in is not being allowed. Read which features the account may use there before promising a result that needs one,
    and look at the result itself: a tool can report success while the service quietly drops the change.
  - Before the first paid start, start the thing from an empty folder that holds only what the package ships, through its real
    start-up path. A stand-in that runs from the whole project cannot show a file that was left out.
  - On a service that bills by time, break it on purpose once and watch: does it stop, or is it started again and again with
    nobody asking? A spending limit in your own program does not see the second.
  - The sample must hold cases that should succeed as well as cases that should fail. A broken place agrees with everything that always
    fails, so count the two apart.
  - A stand-in must answer the way the real service does. Run the read-only half against the live service once, before anything is
    paid for, and copy what you learn into the stand-in.
- **Failure signal:** a job that stops on a missing tool, or results that differ depending on where they ran.
- **Evidence:** in one project, a rented machine lacked a basic tool. A sample of 16 hard cases then matched, and
  all 2,400 were finished there with none redone.
  In another, a different rented machine lacked a different library, and the first full run stopped at once because no single
  case had been tried there.
  In a third, all the new shared machines were online, but one 9-minute job waited about 48 minutes behind another project's.
  In a fourth, a slow tool that had just passed a small trial was swapped for a fast one that had not. The full output passed every
  automatic check, but an enlarged side-by-side showed its fine texture smeared, and the job was run again with the tested tool.
  In a fifth, a six-part check ran in a fresh copy of a project that lacked one build setting, then on samples missing one field.
  All six parts waited out a two-minute limit each time, about 24 minutes in all. One part, run first with a short limit, would have shown both.
  In a sixth, an upload to a new account was reported as successful twice and nothing changed. The account still needed an identity
  check for that feature, which its settings page had said all along; the owner noticed the gap first.
  In another, file checks run after the trade count but before any profit showed one of four price sources missing half its days.
  The fix was written into the plan first, so it could not be chosen to suit the answer.
  In a further one, a server passed every local test and ended at once on the paid service: one data file was not in the package.
  The service then kept starting new machines until someone stopped it. A keeper that stays up and reports the fault, tried
  there with a deliberately broken copy, ended that.
  In a further one, every task ran once on a rented machine and was set against ten runs at home. The stopping rule and its number were
  written down before. All 23 tasks that always passed at home passed there, so the long part went on unattended, was done in under two
  hours and cost about half of the estimate.
  In another, a dry run with a stand-in for the connection passed every step. On the first real machine the start command never returned,
  because the stand-in could not hold a connection open. The job had a time limit and lost only minutes.
  In another, the price check of a rental tool passed on its stand-in. The live service returned an empty list for the same question,
  because it ignores that search field. One free look showed it before any money was involved.
- **Record:** held 14 · broke 6 · untested 41 · since 2026-12-24 · form template

### L25 Shared state moves while you work
- **Trigger:** changing something others can also change: a branch, a shared file, a generated list, a live record, or a screen
  whose controls move by themselves.
- **Action:**
  - Note the exact version you checked.
  - Instructions are shared state too. Right before a step that can't be undone, re-read the tracker's entry for it,
    even when the approval has just arrived: a condition may have been added elsewhere. If the two disagree, ask.
  - Read the written rules for sharing work (saved notes, contributing and publishing guides) before preparing the change, not
    after the yes. They decide which branch it starts from, which generated files it may carry and where it may go.
  - Before a long or paid job, re-read the handoff and compare its inputs with the newest ones. Required field in the
    start report: **inputs:** the exact version, and when it was last checked.
  - Write only if it is still that version. If it moved, combine the changes and check again.
  - In code, a permission read before a wait is old after it. Read it again right before the step that sends, spends or deletes,
    and while waiting. To change settings that belong together, switch the feature off first and on again last.
  - On a screen with a control that spends, sends or deletes, look again right before every click and press a named control,
    never a remembered position. Where you can run code in it, block the control itself, allow one press at a time, and see it
    refuse once before relying on it. When the planned work is done, first disarm the page (empty the form), then tidy up, and
    read the balance or outbox after the very last click.
  - After joining a shared line, compare its whole content with what you tested, not only the version's name. If they differ, find
    what came in and test the combination.
    When both sides had a full run from the same starting point, only the combination is new: run every test that names a file
    either side changed, and say that no full run was made on it.
  - Read it back afterwards. If someone has since replaced your change, leave theirs and report it.
  - Never put a combine step and the step that sends the result out in one unguarded run. Send only after reading back that the target
    now names the new version; a failed step before it must stop the run.
  - Before telling the owner what is live or waiting, or that something can't go out yet, read the target again in that same
    turn. Another session's word, or your own earlier read, is already old.
  - When releases must land in a set order, a note asking for it does not hold it. Keep the later request a draft or blocked until the
    earlier ones are in, and write beside each one the version number it needs if the order changes.
  - Before the first commit of new files, compare their names with everybody's unsaved files in the same place, not only with the
    main line. Rename yours while nothing depends on it.
  - A merge without conflicts can still be wrong. List the rules the other side added since you branched, and check that each new path
    of yours obeys them.
  - A copy made to keep tests away from shared work must be proven separate before anything runs in it. Read its real location:
    copying a shortcut or link copies only the link. Let the runner refuse when the location is not the copy's own.
- **Failure signal:** someone's work overwritten, a combination released that nobody tested, a condition on a step
  found only after the step was done, or a second charge or message nobody ordered.
- **Evidence:** in one project, a shared list was replaced 15 seconds after it was written, and a main line gained
  about 35 changes during one test run. A write that required the checked version lost nothing.
  In another, a merge was approved in one session while the tracker had just gained "only after the release" from a
  second one. The code's version was rechecked, the tracker was not, and the merge went in early.
  In a third project, two long jobs started from inputs that another session had replaced minutes earlier, at the owner's
  request. Both were stopped and restarted.
  In a fourth, a test run was two minutes in when a second session handed over files. Restarting it with them meant the
  combination that shipped was the one tested.
  In a fifth, a toolbar closed by itself and the click meant for it landed on the paid button underneath: a small spend nobody
  had approved, found only because the balance was read again after the last click.
  In the next paid run of the same work, the paid button was locked in code and released once per approved press. Every
  charge matched its quote, with nothing extra after the last click.
  In another, a main line gained the very commits a request was being opened for. The form's own list of changed files, one
  where four were expected, gave it away before anything was sent.
  In a further project, comparing every file of a combined copy with the main folder just before the final test found one that had
  gone stale in between; merging it would have undone a change made an hour earlier.
  In another, the owner was told a fix still needed their approval and that a second change could not ship with it. Both rested
  on a colleague's message; within minutes someone else released the two together, and a read of the servers showed it.
  In a further one, a person withdrew permission to send data while a server was waking. They were told it was withdrawn, and the
  data went out seconds later. The author's own test had only withdrawn it before the start; a fresh reviewer found it.
  In another, a second change joined the main line six seconds before an approved merge, after the last look at it. Comparing the
  full content afterwards showed the difference, and the combination was tested the same hour.
  In a further one, a merge had no code conflict, but the main line had gained "make no outside calls once the person says so" and the
  new feature had its own way out that ignored it. Reading the new rules, not the conflicts, found it before the merge.
  In another, a list of leftover folders was made on one day and used two days later. By then active work had moved into one of them.
  Checking each folder again just before removing it kept that work.
  In another, a main line moved three times around one 90-minute test run. The 35 related test files took 6 minutes and passed, and a
  full run two days later found nothing that they had missed.
  In another, a "fresh copy" was a copied link, so a full test run took place inside the shared folder and was written up as run on a
  copy. A comparison that showed no difference right after an edit gave it away. Only generated files had changed. The runner now
  refuses a link, and was seen to refuse one.
  In another, a merge stopped on a conflict in a notes file, and the push written on the next line still ran and sent out the old
  version. Reading the target back showed it within the same minute; the build it had started was stopped.
  In another, three numbered releases had an agreed order, written in the request and in the report. The last one was opened ready to
  merge, and went in first an hour later. The two lower numbers could no longer be used.
  In another, a stale request conflicted with the main line. Its own handoff note said never to merge it: the main line had since rebuilt the
  same work after a review. Keeping both sides would have brought the fault back. The old tests, run on the main line, showed nothing lost.
  In another, two sessions had each written a different tool under the same name, neither saved to the shared line. Comparing names
  with the unsaved files minutes before the first commit found it, and the one that nothing used yet was renamed.
  There, the main line moved twice during one test run. The merge step read it afresh and tested the combination, but what had come
  in was read only after sending. Print the incoming changes before the send step.
  In another, a change was prepared, fully tested and approved on a branch whose work had already been joined to the main line, with
  a generated list the saved notes said never to include. The owner remembered that rules existed and stopped it; they were
  in two short notes. It was rebuilt from the main line, and the tests ran again.
- **Record:** held 71 · broke 8 · untested 6 · since 2026-12-24 · form template (check due)

### L26 Switched on is not running
- **Trigger:** tuning or judging a result that depends on features turned on in settings.
- **Action:**
  - Before the first adjustment, prove that each feature changes the output: turn it off and compare, or measure its effect.
  - Read the code that decides whether it runs. Many systems skip a feature with a missing part and log nothing.
  - Add an automated check for the missing part, and see it fail once on the broken version.
  - Before tuning an effect that a test cannot see, check that the test's own scene can show it at all.
- **Failure signal:** many rounds of adjustment with little gain, then a feature found never to have run.
- **Evidence:** in one project, a whole finishing stage was configured and tuned but skipped from the first commit for want of
  one reference. Switching it on changed the result more than any earlier round, and everything tuned before needed redoing.
  In another, a commit succeeded with no output from its automatic checks. They had never run in that working copy, nor could they
  in 106 of 114 sister copies. The missing output was the only sign, and the checks were then run by hand.
  In a third, a check on surface depth used light that came equally from every side, which can show no depth however strong the effect.
  Changing the light, not the effect or its limits, made the check mean something.
- **Record:** held 6 · broke 2 · untested 44 · since 2026-12-24 · form advice

### L27 A finished part is finished only for its first setting
- **Trigger:** reusing an approved or finished part inside something new: a sound under music, a picture under text, a module in
  another system.
- **Action:**
  - Ask what it was finished *for*. Alone, a part is made as strong as possible; beside others it has to give way.
  - Required field beside each reused part: **checked at:** the size, neighbours and use it was approved in. Where the new
    use differs, look at it again there before building on it.
  - Go back to the version before that finishing step, and set its strength again next to its new neighbours.
  - For a new part that people handle, name in the first brief every state it must look right in: at rest, while handled, just
    after, and on the smallest screen. Check those before the polished resting view.
  - Before measuring, write which part should lead and by how much. A number without a target gets read as fine.
  - After assembly, run the part's own checks again on the finished whole, with a checker that did not build it.
  - Search the shared tools for one that already does the join, and read its guide, before writing a new one.
  - When a project ends, list the helpers it wrote beside the shared tools and search earlier projects for the same need. The second
    copy is the time to move it into the shared tools, with its fixed names turned into inputs and a test.
    Required field in the closing handoff: **helpers written:** each one, with keep, merge into a named tool, or drop, and why.
    Make that list by comparing the project's script folder with the shared one file by file, never from memory. Then rebuild the
    result from the shared copy in an empty folder and compare it with the original: what cannot be rebuilt has not moved.
    Include code typed straight into a command: it has no file, so no listing shows it. Add a test that fails when a shared
    tool is missing from its guide.
    Do it at the first approved delivery, not at the end. Leave out what was never approved, and say so.
    Look through older versions too: a feature switched off for this delivery may be the one the next brief needs.
  - Before changing a resolution, scale or step size, list every setting given as a share of it and write its absolute value before and
    after. A safety distance can halve without anybody touching it. If faults follow, check that list before adding a clean-up step.
  - A pass measured on a reduced copy (half size, fewer samples, a short extract) is a pass for that copy. Before the paid full run, make one
    real-size sample for each test point and score those. Finer detail changes an average even when the input is the same.
  - A command pasted into a guide is not a reusable part. Reusable means a tool that takes the size, place and strength as inputs, has a
    test, and is named on the entry page.
  - Read what is marked as superseded, one-off or not listed too: a tool that is kept may still depend on it, or it holds the better part.
- **Failure signal:** the owner says one part is too loud, too big or too busy, and your own check had already printed it. Or a later
  project writes its own version of a helper that an earlier one already had.
- **Evidence:** in one project, the main tools had been shared but some thirty helpers had not, and the closing report did not say so.
  The owner had to ask, and wanted all of it moved so nothing would be started over.
  In one project, effects approved on their own were laid under a song at full strength. The check printed that they
  were about 9 dB over the music and it was sent anyway. The owner heard it at once. Starting again from the unprocessed
  version, with the song set to lead, was accepted on the first try.
  The written guide had said effects belong "at the music's level", and a tested mixer already existed while a second one was being
  written. The guide was corrected and the new abilities moved into the existing tool.
  In another, a repaired picture was approved whole and later enlarged about four times. The repair was then plainly visible, and
  three checks by its maker missed it.
  In one project, a fault was called fixed from the preview tool's picture. Close-ups in the real product still showed it, and
  also showed a second fault that every check and preview had missed.
  In a further one, four new visuals looked finished at rest after one review. Six of the eight serious faults found by the
  next two reviews were in the handled or small-screen views, and two came back until the approach was changed.
  In another, a moving assembly had passed every test alone. The step that placed it in the scene silently cut an internal link.
  Only an independent check on the finished file showed it.
  In a further one, detail was doubled and a contact distance tied to it silently halved, so fast parts passed through each other. Several
  clean-up steps were written first; restoring the old distance removed the cause and most of the clean-up.
  In another, four projects had each written their own step for a second output shape, and the shared tools had none. It was
  noticed only when the owner asked whether the last project's scripts could be reused.
  The same question came again after a method test: its handoff listed results and prices, but not the four helper scripts left in a
  notes folder. Two of them held checks that the shared tools lacked.
  It came a third time after two sessions had each typed the same comparison and finished-file check into commands. The tools they had
  built were in the shared folder, but its entry page named none of them.
  It came a fourth time about a recipe kept as a typed command with fixed sizes and positions. It ran, so it had been called reusable;
  turning it into a tool with a saved plan took one sitting and uncovered two faults in the command.
  A third project finished three deliveries before the owner asked the same question. Six general
  helpers had not been moved. They sat in a folder with no backup or version history.
  It came a fifth time after a delivery whose closing report called the main scene "project-only". The owner wanted all of it. Listing the
  folders file by file then found an on-screen readout in an older version that the final one had dropped and nobody remembered.
  In a further one, two scripts were moved into the shared tools and run on the finished project they came from. One gave the shipped result
  exactly. The same run showed a built-in check taking over ten minutes there, which the small tests had passed in seconds.
  In another, a look passed 24 of 24 checks on half-size samples, and the owner was told the full size would be the same picture. The paid full
  run scored 21. The light was equal; finer detail had lowered the averages by about 2 %. A small correction afterwards fixed it, but six
  full-size samples made for a timing test the same evening had never been scored.
  In one move of about thirty helpers, two that were to be kept depended on ones marked as superseded, and seven files that were marked as
  such or not listed at all held reusable parts. Only reading every file showed it.
- **Record:** held 7 · broke 11 · untested 39 · since 2026-12-25 · form template (check due)

### L28 Guard a limit by listing what lifts it
- **Trigger:** code reads free-form input to decide whether a protection, limit or permission still stands.
- **Action:**
  - Decide first which mistake is cheaper, and make unknown input fall on that side.
  - List what lifts the limit and require all of the input to be understood. Don't list the inputs that keep it.
  - Store a refusal where every later action looks, for the whole person or organisation, not only on the item it answered.
  - Keep each question separate: "does the limit still stand?" and "what is this about?" need their own rules.
  - When a second design that guesses from wording also fails, stop guessing. Act only on what is plain, and ask the person one
    short question for the rest.
  - The same holds for code that acts on its own on free-form input, not only for limits: describe the whole inputs it may act on.
  - Required field in the design note of such code: **unknown input goes to:** the slower or safer path, and what that costs.
  - A limit checked inside a loop must also be checked on the turns that fail. An error path that skips ahead skips the limit too.
  - A request that timed out may still be granted. Look again for some minutes, and take the guard away only when the
    provider's own count says nothing is left.
  - A yes to spend covers one figure. Make the tool take the approved figure and refuse any other. The person's words are a record, not the check.
- **Failure signal:** each review round finds new wordings that get past the guard, or a limit holds only while all goes well.
- **Evidence:** in one project, three review rounds each found more replies that lifted a limit by accident. Requiring every word
  of a yes to be known closed that group. The gaps still open are in patterns that match one phrase and ignore the rest.
  Sharing one rule between two questions also caused the one severe fault in the last round.
  In another, a refusal was recognised by a list of phrases and saved on one record. Plain refusals got past the list, and a
  second address at the same organisation could still be contacted.
  In a third piece of work, seven rounds on a guess about what a person allowed failed both ways: real refusals were missed
  and plain facts were read as refusals.
  In a fourth, three review rounds and several automatic checks each found more ways a "please stop" was missed: under a hand-written
  quote, in spam, or in a new message. What closed them was holding for a person whatever was not fully understood.
  In a fifth, a shortcut for plain requests began with a list of words to refuse. Two review rounds each got past it with other words of
  the same kinds. Accepting only whole known sentences closed the group: the third round found nothing severe, and an unknown wording
  costs seconds instead of a wrong record.
  In a sixth, a rented machine that stopped answering skipped both its spending floor and its idle rule, and one granted after its
  request gave up would have been billed with the guard gone. Two earlier review rounds had passed over both, and a reviewer
  given only the money part found them.
  In a seventh, a new rental tool accepted any text as the owner's yes, and did not look again for a machine granted after a failed
  answer. Both were closed before first use, because this lesson was read once more at the end. It should have been read at the start.
- **Record:** held 2 · broke 6 · untested 40 · since 2026-12-25 · form template

### L29 Hiding a weak part is not fixing it
- **Trigger:** one part of the work keeps failing review, and a workaround would make it less noticeable (cropping, blurring,
  moving it back, limiting its use, wording around it).
- **Action:**
  - Say what the part must do in the real world (hold, carry, react, add up), and judge that at full size. Looking plausible in
    a small overview is not a pass.
  - Before choosing a method, check that it can do each of those things at all. If one that defines the part ends up under "known
    limits", the method is wrong: change it before showing the result.
  - Before hand-building a complex part, list the tools and materials already on hand that do it properly.
    Required field: **already available:** what was found, and why it was or wasn't used.
  - When the same part is needed in several places, build it once, properly, and prove it on its hardest use before spreading it.
  - A workaround may ship only when the owner is told in plain words what is being hidden and why.
- **Failure signal:** the owner names the same part again after it was reported as improved.
- **Evidence:** in one project, a part was built from simple shapes separately for each scene. Reviews asked for it to be cropped,
  darkened or blurred, and a last round was called good from small pictures. The owner then found that it did not do its job at
  all. A tool that builds it properly had been installed on the machine the whole time.
  In another, a pattern kept looking wrong through several adjustments of its settings. The method itself always drew closed shapes.
  Replacing the method removed the fault at once, and no setting could have.
  In a third, a hand made of tubes was reshaped over several rounds until the owner said to use the proper hand tool from a
  neighbouring piece of work. Measuring its contact in the scene then showed two placement errors that pictures had not named.
  In a fourth, a new version listed as a limit the one behaviour that everyone knows the real material by. The owner named it in their
  next message, and only a different method could add it.
- **Record:** held 5 · broke 3 · untested 35 · since 2026-12-26 · form template

### L30 Open the source before you offer what rests on it
- **Trigger:** an option, promise or plan rests on a fact you know only second hand: a search summary, an abstract, a note, another
  agent's report, a citation you copied.
- **Action:**
  - Name the one fact the option fails without, and open its source before offering the option. The owner chooses on it.
  - Required field beside each option: **rests on:** that fact, what was opened, and how sure it is. A weak answer stands next to
    the promise, not in a note at the end.
  - For what a system uses or costs, the source is its live settings and stored records, not the plan that describes it.
  - Cite a source only for the claims it really supports. Copies of one source count once.
  - When sources disagree, use what most of them share, or say that they disagree.
- **Failure signal:** something promised has to be changed after it was chosen, or a reviewer opens a citation and doesn't find the claim.
- **Evidence:** in one project, a chosen option's promised ending rested on one weak page and had to be replaced. Two search summaries
  on the same subject were wrong: one denied an event that a newspaper of the time had printed. A fresh reader then found a citation
  that did not contain its claim.
  In another, a plan's premise about which service a job used was wrong. The live settings showed it before the wrong test was built.
  In another, a colleague's advice to read two files before approving was passed to the owner twice. A comparison that took seconds
  showed that the step never touched them.
  In a trial, two agents without this field gave honest warnings at the bottom of the page, away from the promise they weakened.
- **Record:** held 12 · broke 2 · untested 23 · since 2026-12-26 · form template (check due)

- **Trigger:** several improvements built side by side, each tuned alone, that push the same quality the same way. **Lesson:** plan one retune of the combined result before the final tests, and look for side effects of each fix as well as the fault it fixed. (Seen once: three separate darkening changes were fine alone and too dark together, and the fix for mismatched labels gave three neighbours the same label.)

- **Trigger:** a trial of something meant to raise quality works but disappoints, and dropping it looks reasonable. **Lesson:** before recommending that, split the result into its separate contributions, measure each, and test one suspected cause at a time. Remove any compensation added to hide the weakness first: it can be part of the fault. Recommend dropping it only with a named cause that cannot be fixed at a fair price. Signal: the owner has to ask why it was not investigated. (Seen once: two recommendations to drop a feature, then one measured split found a wrong input ratio, and the corrected version was clearly better.)

- **Trigger:** validating or testing a plugin, extension or config with a command-line tool found on PATH while a host app runs its own copy of that tool. **Lesson:** compare the PATH tool's version with the version the host runs, and use the host's own binary when they differ. Signal: the validator refuses something the host's own type declarations list. (Seen once: the PATH copy was 32 builds older and refused a valid event name. Held once since: the host's own binary was used throughout.)

- **Trigger:** a registered entry point (tool, command, hook) whose result the type declarations leave loose. **Lesson:** call every entry point once in the real host before reporting it works; unit tests with stand-in hosts and a clean type-check do not cover the host's load-time and run-time checks; run the host's own loader or test runner on the module as soon as it has one call of each kind. Signal: the first real call fails on the result's shape, or the host refuses to load a module that type-checks. (Seen twice: an object result type-checked and passed tests, and the host refused it on first call; later a state lookup by computed key type-checked, and the host's loader refused the module until each value was named outright. Both were caught by the host's own runner, never by the type-check. Ready to promote: merge into L24 when a slot frees.)

- **Trigger:** a watcher that decides "changed" from file time and size and shows an error state when the file can't be read. **Lesson:** add a cheap direct check of what the error state depends on (a one-byte read) to the change key, and cause each error state live once. Signal: an error state only appears at the slow fallback refresh. (Seen once: a removed read permission left the old view up until the one-minute redraw. Held once since: ported with the one-byte read, and the missing state caused live once.)

- **Trigger:** judging a rule by the total of a system with limited places (slots, queue, budget), when the rule also frees or takes a place. **Lesson:** run a second version in which the freed place stays empty, so the rule's own effect is separate from whatever happened to fill the place. Also remove its events one at a time. Signal: the total moves by more than the rule's own events can add up to. (Seen once: almost all of a rule's apparent cost came from what filled the freed places, and one event made half of it.)

- **Trigger:** looking for a sign, filter or setting that tells good periods from bad ones, on a history whose good results sit mostly in one stretch. **Lesson:** require the sign to work inside each stretch separately before it can be chosen, and compare it with the same sign moved to the wrong dates; otherwise it may only be a label for the good stretch. Report the unswitched result on the unseen period first: a switch cannot rescue something that loses there. Signal: the best-looking sign points the wrong way in the weaker stretch. (Seen once: the four strongest signs were barred this way, and the thing being switched turned out to lose money on the unseen years.)
