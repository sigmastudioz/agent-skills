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
- **Record:** held 11 · broke 4 · untested 1 · since 2026-12-24 · form template (check due)

### L02 Ask for the whole chain once
- **Trigger:** work will need several approvals in a row, for example commit, test gate, merge, push, release,
  cleanup.
- **Action:** propose the full conditional chain in one question ("when the suite passes: commit, merge, push").
  Then carry it out to the end and report once. Steps that can't be undone or that face outward are named
  inside that one question.
  Required field in every approval question: **then:** the steps that follow a yes, through to the last one, or
  "nothing".
  When each step needs its own yes, still list them all in that one question, one choice per step.
- **Failure signal:** a run of one-word approvals, or the owner repeating an order that was already given.
- **Evidence:** about 80 single-step yeses and about 10 repeated push or merge orders in one project. In another run of work, a merge and the build that
  followed it were asked for separately, and each got a two-word yes.
  In a third, one fix that touched two repositories took three separate yeses and still waited on two more.
  In a fourth, one order to push and merge was given three times in a row because the first answer covered only half of it.
- **Record:** held 9 · broke 4 · untested 6 · since 2026-12-24 · form template (check due)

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
- **Failure signal:** recaps that end "not tried on <target>", or the owner reminding you of a target.
- **Evidence:** most recaps in one project left a second platform unverified, and the owner corrected "my machine
  is not the baseline" 4 times.
- **Record:** held 0 · broke 5 · untested 8 · since 2026-12-24 · form template

### L04 A fix closes with proof that it can't quietly return
- **Trigger:** closing a bug, especially one reported before.
- **Action:** close it only with two things:
  - a test that fails without the fix;
  - a readback in the real environment.

  When a "fixed" bug comes back, write down its root cause before the next patch.
- **Failure signal:** the same symptom is reported again after it was called fixed.
- **Evidence:** one download bug was "fixed" in four releases before it held.
  In another project a visible "gap" was adjusted with no effect, because its cause was guessed. One enlarged picture showed
  a small step in shadow. Enlarge or isolate a visible fault before the first fix.
  Later, "too dark" had three suspects. Switching each off alone cleared one; pushing another to four times its strength
  showed the edge of the area where it did nothing, which was the bug.
  In another, the report named the wrong run as the culprit. Comparing the damage's times with that run's own times cleared it,
  and the command history named the real one.
- **Record:** held 3 · broke 0 · untested 11 · since 2026-12-24 · form advice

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
- **Record:** held 1 · broke 2 · untested 10 · since 2026-12-24 · form template

### L06 Protect the machine you measure on
- **Trigger:** timing or capacity measurements on a machine that other work also uses.
- **Action:**
  - Take a lock or a quiet window before measuring, and record the load with the result.
  - Don't run parallel heavy work on that machine during the measurement.
  - Prefer a dedicated or rented machine.
  - Required field beside every timing: **load:** the load figure at that moment. Without it, or when it is far above the
    core count, write "not measured" instead of the number.
  - When no quiet window comes, measure a change's cost as a difference: switch it on and off many times inside one run and
    report the median gap with its spread. The absolute figure stays "not measured".
  - Read the load before starting parallel agents. When it is already far above the core count, they edit and run small tests
    only, and every full run goes to the remote runner.
  - A run that newly hits its time limit on a busy machine is not explained by the load until old and new have been timed
    side by side there. After a speed fix, time each part again: a fix can move the cost instead of removing it.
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
- **Record:** held 4 · broke 7 · untested 8 · since 2026-12-24 · form template (check due)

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
- **Failure signal:** rounds past the budget, or a "checks out" round followed by criticals.
- **Evidence:** 5 or more changes in one project ran 4 to 6 rounds. One went from "checks out" in round 4 to 2
  criticals in round 5. In another, all four rounds on one change found something at medium or above, some of it in the
  fixes from the round before.
  In a third, three agreed rounds were followed by two more checks under other names, while the real system had still not been tried once.
  In a fourth, four whole-change rounds followed the agreed ones. Three found faults in one money rule, two of them in the last
  round's fix, until the rule was narrowed. Three long full checks were started before review was over and thrown away.
  In a fifth, the makers had passed every part. One round by a fresh reviewer found nine things worth fixing, and one round was enough.
- **Record:** held 7 · broke 3 · untested 6 · since 2026-12-24 · form template

### L08 Handoffs count only when received
- **Trigger:** passing work or a message to another agent or session.
- **Action:**
  - Give each task one owner.
  - A relay counts only once the receiver acknowledges it.
  - Close the handoff note when the task closes.
  - Prefer doing a small step yourself over relaying it.
  - Say in the handoff which side asks the owner for each approval. The other side reports and doesn't ask.
- **Failure signal:** "has it got the message?", the owner telling sessions to coordinate, handoff notes piling
  up.
- **Evidence:** in one project, about 140 of 175 sessions were started by another session, about 10 relays went
  unconfirmed, and more than 40 handoff notes were left behind.
  In another, the session that did the work and the one that started it both asked about the same merge. Two yeses came ten
  seconds apart, for two different routes, and one route was already done when the other began.
- **Record:** held 5 · broke 1 · untested 7 · since 2026-12-24 · form advice

### L09 A red main line is the first task
- **Trigger:** the main line's checks fail.
- **Action:** fix or quarantine the failure before merging anything else onto it. Never ship past it.
- **Failure signal:** a release blocked by tests that were "already broken on main".
- **Evidence:** at least 5 releases in one project blocked this way.
- **Record:** held 1 · broke 1 · untested 10 · since 2026-12-24 · form advice

### L10 Long jobs survive restarts and teardown
- **Trigger:** any job longer than a few minutes, or one on rented or capped compute.
- **Action:**
  - Run it detached from the session.
  - Checkpoint it, and save results as they arrive.
  - Detect completion from the saved output, not from a log line.
  - Teardown and spend caps act only after results are copied off.
  - When the machine that controls paid compute can itself go off (battery, sleep), make low power pause the paid machine.
  - Before deleting a paid machine, compare checksums of the copies with the originals, not only the file count.
- **Failure signal:** "something went wrong… continue" losing work, or results lost when a cap fired.
- **Evidence:** in one project, 3 crash events lost parallel work, and a spend cap destroyed a machine with 600
  answers on it.
  In another, the controlling laptop fell to 8% battery overnight. A small watcher paused the paid machine, and the job
  resumed an hour later with every finished piece intact.
- **Record:** held 10 · broke 0 · untested 7 · since 2026-12-24 · form advice

### L11 Plan against the owner's goal, in their words
- **Trigger:** proposing a direction, ranking options or giving a verdict.
- **Action:**
  - First restate the owner's goal and constraints in their own words.
  - Rank options by that goal. Constraints the owner set are hard limits.
  - Caution of your own is given as a risk with a number, not as a change of goal.
  - When the owner reports an observation that contradicts your conclusion, check it against the live data
    first and answer with what you found, before arguing.
  - Required field in the plan: **owner asked for:** their words, including who or what must do the work.
- **Failure signal:** the owner correcting the framing ("that's not what I want", "we're not doing X"), asking
  you to check their claim, or saying they no longer trust your verdicts.
- **Evidence:** about 8 direction corrections in one project. In another, two corrections within an hour after a
  verdict on one item contradicted what the owner was seeing in live results.
- **Record:** held 2 · broke 2 · untested 8 · since 2026-12-24 · form template

### L12 Ask decisions as tight choices, and settle them once
- **Trigger:** a decision only the owner can make.
- **Action:**
  - Ask one question with 2 or 3 concrete options, your recommendation first.
  - Record the answer where every later agent reads it, and never ask it again.
  - Ask it in one place. When several sessions share the work, check that no other one is already asking it, and point
    to that one instead.
  - "I don't know" and "I won't chase that" are answers. Record the gap and its risk once, then carry on.
- **Failure signal:** open-ended questions that get no answer, or the same question asked twice.
- **Evidence:** tight either/or questions got one-word answers within minutes, every time, across one project.
  In another, the owner had to say that they would not keep asking a third party for the same missing detail.
  In a third, two sessions each asked for the same merge, and the owner answered in only one of them.
- **Record:** held 10 · broke 1 · untested 5 · since 2026-12-24 · form advice

### L13 Report before you are asked
- **Trigger:** work that runs long or in parallel.
- **Action:** at each milestone, and before any long wait, post these five fields without waiting to be asked:
  - **done:** items finished out of the total;
  - **running:** what is working now, and where;
  - **next:** the step after it;
  - **needed from you:** the one decision, or "nothing";
  - **expected:** a time from measured progress, or "not known yet".

  For parallel work, use one row per item, with its owner and evidence.
  - Speak only when the state changed or something is needed. While you wait, a worker's "still running" is not news: fold it
    into the next real milestone.
- **Failure signal:** status pings minutes apart.
- **Evidence:** bursts of 3 to 6 "where are we?" messages within an hour in one project. Three more during one long
  job in another.
  The opposite fault, in a third: about ten progress notes in a row on one waiting job, most of them "nothing for you to do".
- **Record:** held 3 · broke 3 · untested 7 · since 2026-12-24 · form template

### L14 Track scope as it arrives
- **Trigger:** the owner adds asks while work is under way.
- **Action:** put each new ask in the plan at once, and answer it as in scope, out of scope or a question. Every
  question gets an answer.
- **Failure signal:** a question from the owner that never got an answer, or scope that grew with no list.
- **Evidence:** one feature took 5 new asks in 37 minutes, and one went unanswered. Another took 6 asks in 2 hours;
  the owner's question on why one item never made money had no answer in any later recap.
- **Record:** held 4 · broke 1 · untested 8 · since 2026-12-24 · form advice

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
  - Before preparing anything for a handed-over task, list the running sessions and look for one with the same job. A brief can be
    given out twice; settle the owner first.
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
- **Record:** held 10 · broke 6 · untested 5 · since 2026-12-24 · form template (check due)

### L16 Show a comparison so it reads in one look
- **Trigger:** reporting a before/after, an option against a baseline, or any result that is a difference.
- **Action:**
  - One small table: baseline, new, difference, all in the same unit and over the same period.
  - Spell out sign and direction in words ("a loss of 62 becomes a gain of 20").
  - Give the chart when the owner asks for one, in that same reply.
- **Failure signal:** "I'm not following", or the owner restating your numbers back to check them.
- **Evidence:** in one session, a with/without result given as two bare numbers and a gap had to be explained
  twice, right after the owner asked for a chart.
- **Record:** held 0 · broke 0 · untested 11 · since 2026-12-24 · form advice

### L17 A check must be able to fail, and to pass
- **Trigger:** an automated check or measurement stands in for a judgement a person would make.
- **Action:**
  - Run it first on one example known to be good and one known to be bad.
  - If it gets either wrong, it says nothing about this case. Get the person's judgement instead.
  - Name the exact question the check answers. A yes to a nearby question is not a yes to this one.
  - Read how many cases it ran. A run that checked nothing also ends without an error. When a run is split into parts, the
    part counts must add up to the whole. Give the runner the expected count, so that it fails by itself when fewer ran.
  - An automatic check may not exist in a fresh copy of the project. Look for its own output; success with no output means
    it didn't run, so run it by hand.
  - Drive it through the path a person uses. A check that enters by a side door proves only the side door. When a feature is added,
    show that the scoreboard's own runs switch it on.
  - A warning you can't explain stops the release. It is not outvoted by the checks that passed.
  - State three fields with the result: what was checked, what it was checked against, and what was left out. A check
    against one kind of neighbour says nothing about the others.
  - When a cause is tested by switching it off, read back that it is off. Removing a setting can bring a default back.
  - Before blaming or clearing a change for a failure, repeat the same run on the version without the change.
  - For a fault that comes and goes, first find the unit that is good or bad as a whole: a launch, a machine, a batch. Count
    those units, not the items inside them. Before naming a cause, run the unchanged version as often as the changed one.
  - A stand-in for the real system must first fail about as often as the real one. If it doesn't, match its inputs before
    using it to judge a fix.
  - Let the check stop when a command inside it fails. A count over a command that failed prints 0, which looks like "none left".
    Print the count from before the change beside it: that one must not be 0.
  - Explain every zero, blank or flat stretch in a trial's output before release. A zero can mean "nothing happened" or
    "nothing known", and the two must look different.
  - Samples say nothing about what happens between them. Check motion, timing and sequences on the whole finished result.
    For a change tied to a moment, look at the last instant before it and the first one after it.
  - When the quantity has a direction, check the direction as well as the size.
  - Give a measurement something to lock onto. On a blank or featureless patch it still returns a number, so take several
    patches and look at the picture where one disagrees.
  - A written "this doesn't work here" is a claim too. Re-run it once before building around it, and correct the note.
  - A guard that has to be loaded protects only the runs that load it. Run the dangerous thing once without the loader, and put
    the refusal at the one place every caller passes through.
  - A guard's own test must do no harm if the guard fails, on every platform: ask what would be touched, don't touch it.
  - When a reworded fix fails in exactly the same way, stop rewording. Read the raw output: the step may be working while the
    channel that carries its result drops it.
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
- **Record:** held 23 · broke 11 · untested 1 · since 2026-12-24 · form template

### L18 A correction applies everywhere it is true
- **Trigger:** the owner corrects something, chooses one option over another, or a fault is fixed in one of several parts
  that share the same input, location or wording.
- **Action:**
  - Search for every other place the same thing appears: the rest of this output, its variants, its copies.
  - Fix them all in the same pass, or list the ones left and why.
  - When a shared location or format changes, list everything that reads it, on every open line of work, before calling it done.
- **Failure signal:** "the other one wasn't updated", or "what about the others?"
- **Evidence:** in one project, a correction reached one of two places, and a choice reached one of four versions.
  In another, the owner twice had to ask for the remaining items after settling one.
  In a third, a storage location moved and one tool followed. A later review found others still reading the old place, and
  six more turned up on another line of work after that. A corrected sentence also had a second copy.
- **Record:** held 3 · broke 1 · untested 8 · since 2026-12-24 · form advice

### L19 Settle the uncertain part small, before the expensive step
- **Trigger:** finishing is slow or costly, and the result depends on taste or on knowledge only the owner has.
- **Action:**
  - List what you are guessing, and ask about those facts first.
  - Show the uncertain part alone, as two or three labelled options, not buried in the whole.
  - If a short note could mean two different things, say which one you took, and show that small part first.
  - When tuning by eye, compare several values in one run, on both sides of the current one, with the current one as control.
  - Judge the first draft only beside the current version, from the same view. Alone, a step back can look like progress.
  - Run the expensive step after the answer.
  - When everything rests on a system you don't control, make one real call to it, end to end, before building the whole feature on a stand-in.
  - Required field in the plan: **first real call:** which one, when, and who approves it.
- **Failure signal:** rework after something was called final, on a point that one question would have settled.
- **Evidence:** in one project, 3 rounds of rework followed a final. Labelled samples then turned each point into
  a one-line answer.
  In another, the expected direction of a colour change proved backwards; one run with five values side by side showed it.
  In a third, a large feature with thousands of passing tests was finished on a stand-in, with every call to the real system still unproven.
  In a fourth, a messaging feature passed hundreds of tests over two days and had never sent one real message.
  In a fifth, a first draft of a visual effect looked good alone. Beside the current version it had less of the very quality it was
  meant to add. Three strengths and an off version in one run then settled it, and showed a second fault all three shared.
- **Record:** held 9 · broke 2 · untested 5 · since 2026-12-24 · form template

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
- **Record:** held 6 · broke 0 · untested 6 · since 2026-12-24 · form advice

### L21 Change one part, prove the rest did not move
- **Trigger:** a small change to something already approved.
- **Action:**
  - Rebuild only the changed part.
  - Compare the untouched parts exactly with the approved version (hash, diff, byte compare).
  - Recheck only what changed, and carry the old evidence over for the rest.
- **Failure signal:** a full redo for a small change, or an approved part that changed unnoticed.
- **Evidence:** in one project, 4 changes were made this way with no repeat of the expensive step. Exact
  comparison showed the untouched part was identical each time.
- **Record:** held 10 · broke 0 · untested 6 · since 2026-12-24 · form advice

### L22 Clean up so that it can be undone
- **Trigger:** removing files, data or resources after work finishes.
- **Action:**
  - Sort first: keep results, sources and anything costly to remake. Remove previews, tests and duplicates.
  - Use a recoverable delete, and leave other people's work alone.
  - Check notes and earlier promises that name a removed item. Correct them, and prove that it can be rebuilt.
  - When work lands, remove your own scratch copies in the same step, with a backup. Don't leave them for the owner to find.
- **Failure signal:** a note that points to a missing file, or something wanted back that is gone.
- **Evidence:** in one project, a file the owner had just been told was kept was removed. It could still be
  rebuilt from its sources.
  In another, ten scratch copies stayed for two days after their work had landed, and the owner was stopped by an "unsaved
  edits" warning. A backup and a compare with the finished version cleared them in minutes.
- **Record:** held 2 · broke 1 · untested 9 · since 2026-12-24 · form advice

### L23 Measure the complaint, not the average
- **Trigger:** someone says a result feels wrong (uneven, slow, unclear) while its checks pass.
- **Action:**
  - Take the report as true, and look for a quantity that goes wrong where and when they noticed it. Look at it
    over time, by part or at the worst case, because one overall number hides local faults.
  - Fix that quantity, and keep it as a check from then on.
  - Send back the smallest sample that shows the change. The person who raised it decides when it is fixed.
- **Failure signal:** "it meets the target" given as the answer to a complaint, or the same complaint after a fix.
- **Evidence:** in one project, an output met its overall target and was rejected as uneven. Reading it second by
  second showed the fault, and the corrected version was accepted.
- **Record:** held 0 · broke 0 · untested 9 · since 2026-12-24 · form advice

### L24 Prove a new environment on a small sample
- **Trigger:** moving work to another machine, service, tool or version.
- **Action:**
  - Check that every tool the job needs is there before the paid or long part starts.
  - Run a few of the hardest cases in both places, and compare them against a limit chosen beforehand.
  - Move the whole job only after they match. Do not mix outputs from both places without that proof.
- **Failure signal:** a job that stops on a missing tool, or results that differ depending on where they ran.
- **Evidence:** in one project, a rented machine lacked a basic tool. A sample of 16 hard cases then matched, and
  all 2,400 were finished there with none redone.
  In another, a different rented machine lacked a different library, and the first full run stopped at once because no single
  case had been tried there.
- **Record:** held 4 · broke 1 · untested 8 · since 2026-12-24 · form advice

### L25 Shared state moves while you work
- **Trigger:** changing something others can also change: a branch, a shared file, a generated list, a live record, or a screen
  whose controls move by themselves.
- **Action:**
  - Note the exact version you checked.
  - Instructions are shared state too. Right before a step that can't be undone, re-read the tracker's entry for it,
    even when the approval has just arrived: a condition may have been added elsewhere. If the two disagree, ask.
  - Before a long or paid job, re-read the handoff and compare its inputs with the newest ones. Required field in the
    start report: **inputs:** the exact version, and when it was last checked.
  - Write only if it is still that version. If it moved, combine the changes and check again.
  - On a screen with a control that spends, sends or deletes, look again right before every click and press a named control,
    never a remembered position. Where you can run code in it, block the control itself, allow one press at a time, and see it
    refuse once before relying on it. When the planned work is done, first disarm the page (empty the form), then tidy up, and
    read the balance or outbox after the very last click.
  - Read it back afterwards. If someone has since replaced your change, leave theirs and report it.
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
- **Record:** held 23 · broke 3 · untested 1 · since 2026-12-24 · form template (check due)

### L26 Switched on is not running
- **Trigger:** tuning or judging a result that depends on features turned on in settings.
- **Action:**
  - Before the first adjustment, prove that each feature changes the output: turn it off and compare, or measure its effect.
  - Read the code that decides whether it runs. Many systems skip a feature with a missing part and log nothing.
  - Add an automated check for the missing part, and see it fail once on the broken version.
- **Failure signal:** many rounds of adjustment with little gain, then a feature found never to have run.
- **Evidence:** in one project, a whole finishing stage was configured and tuned but skipped from the first commit for want of
  one reference. Switching it on changed the result more than any earlier round, and everything tuned before needed redoing.
- **Record:** held 0 · broke 1 · untested 8 · since 2026-12-24 · form advice

### L27 A finished part is finished only for its first setting
- **Trigger:** reusing an approved or finished part inside something new: a sound under music, a picture under text, a module in
  another system.
- **Action:**
  - Ask what it was finished *for*. Alone, a part is made as strong as possible; beside others it has to give way.
  - Required field beside each reused part: **checked at:** the size, neighbours and use it was approved in. Where the new
    use differs, look at it again there before building on it.
  - Go back to the version before that finishing step, and set its strength again next to its new neighbours.
  - Before measuring, write which part should lead and by how much. A number without a target gets read as fine.
  - Search the shared tools for one that already does the join, and read its guide, before writing a new one.
- **Failure signal:** the owner says one part is too loud, too big or too busy, and your own check had already printed it.
- **Evidence:** in one project, effects approved on their own were laid under a song at full strength. The check printed that they
  were about 9 dB over the music and it was sent anyway. The owner heard it at once. Starting again from the unprocessed
  version, with the song set to lead, was accepted on the first try.
  The written guide had said effects belong "at the music's level", and a tested mixer already existed while a second one was being
  written. The guide was corrected and the new abilities moved into the existing tool.
  In another, a repaired picture was approved whole and later enlarged about four times. The repair was then plainly visible, and
  three checks by its maker missed it.
  In one project, a fault was called fixed from the preview tool's picture. Close-ups in the real product still showed it, and
  also showed a second fault that every check and preview had missed.
- **Record:** held 0 · broke 3 · untested 6 · since 2026-12-25 · form template

### L28 Guard a limit by listing what lifts it
- **Trigger:** code reads free-form input to decide whether a protection, limit or permission still stands.
- **Action:**
  - Decide first which mistake is cheaper, and make unknown input fall on that side.
  - List what lifts the limit and require all of the input to be understood. Don't list the inputs that keep it.
  - Store a refusal where every later action looks, for the whole person or organisation, not only on the item it answered.
  - Keep each question separate: "does the limit still stand?" and "what is this about?" need their own rules.
  - When a second design that guesses from wording also fails, stop guessing. Act only on what is plain, and ask the person one
    short question for the rest.
- **Failure signal:** each review round finds new wordings that get past the guard.
- **Evidence:** in one project, three review rounds each found more replies that lifted a limit by accident. Requiring every word
  of a yes to be known closed that group. The gaps still open are in patterns that match one phrase and ignore the rest.
  Sharing one rule between two questions also caused the one severe fault in the last round.
  In another, a refusal was recognised by a list of phrases and saved on one record. Plain refusals got past the list, and a
  second address at the same organisation could still be contacted.
  In a third piece of work, seven rounds on a guess about what a person allowed failed both ways: real refusals were missed
  and plain facts were read as refusals.
- **Record:** held 1 · broke 2 · untested 2 · since 2026-12-25 · form advice

- **Trigger:** a claim about which service or model a job uses or costs ("the bigger X user"), taken from a plan or note. **Lesson:** read the live config and stored provenance fields before building on it. A plan's premise can be wrong, and checking it is cheap next to building the wrong test. (Seen once.)

- **Trigger:** several improvements built side by side, each tuned alone, that push the same quality the same way. **Lesson:** plan one retune of the combined result before the final tests, and look for side effects of each fix as well as the fault it fixed. (Seen once: three separate darkening changes were fine alone and too dark together, and the fix for mismatched labels gave three neighbours the same label.)
