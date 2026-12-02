# Skill mining from session history

Find multi-step requests the owner keeps doing by hand, and propose each as a small single-purpose skill.

**When:** On request, or on a schedule the owner set up. Never on its own initiative.

1. **Read recent sessions.** Read the last N days (default 30) of local agent session transcripts,
   read-only. Say which folders were read and how many sessions. Use the host's own local
   transcript or history location; do not hard-code one product.
2. **List recurring requests.** Same multi-step shape at least 3 times (threshold is a default the
   owner can change). For each: a short name, how many times, dates, and the steps that repeated.
3. **Drop overlaps.** If an installed skill already covers a candidate, name that skill and suggest
   a small edit to it instead of a new skill. Use the overlap check in
   [skill-intake.md](skill-intake.md).
4. **Propose candidates.** Each remaining item is one small single-purpose skill: one-line
   description, trigger, steps, inputs, and what it must never do. Proposals only.
5. **Owner approval.** The owner approves each one separately; create nothing without that yes. A
   created skill then goes through the intake review.

**Privacy:** Transcripts stay on this machine; the output (the candidate list) stays local. Do not
quote secrets, credentials, personal data, or third-party messages in the list; summarise requests
in your own words.

*Seen in a reviewed post as a one-line prompt; untested here. Counts and savings in the post are claims.*

Check: every candidate cites how many sessions it came from; none duplicates an installed skill;
nothing was created or enabled without a per-item yes.
