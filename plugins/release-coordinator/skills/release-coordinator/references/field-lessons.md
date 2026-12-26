# Field lessons

Part of [release-coordinator](../SKILL.md). Each line is a rule, then what went wrong without it. They
come from retros of a month of releases run by several concurrent agent sessions. Read the section
that matches the release in front of you.

## Approvals

- An approval names its items. When "everything on trunk" is approved, pin trunk to one revision in the
  ask, because trunk keeps moving. *Work merged during the ask nearly rode along unreviewed.*
- A standing order such as "finish and ship" still excludes flag flips, production config, hand restarts
  and edits to frozen or audited files. *An overnight release nearly re-pinned a frozen file.*
- When the owner runs a release themselves from another session, treat it as an outside move: read it
  back, record it and repair any branch debt. Do not re-run or contest it, and do not read it as an
  approval for anything further.
- Approving a setting change does not approve bypassing a safety guard around it.
- Never collect approvals for another session, and never run a step another session was refused.
  *A denied worker asked the coordinator to run its script for it.*

## Branch models

- Land on trunk first, then fast-forward the release line to trunk's exact revision. A merge-commit release
  leaves release-only commits, and the sync merges that follow pile up and conflict.
- A fast-forward ships everything between live and the target. List it first. If any of it is on hold, cut
  from the release tip plus the approved commits instead.
- Sync the release line back through a short-lived branch cut from the release tip, never through a pull
  request whose source is the release branch. *A sync merged with "close source branch" deleted the
  release branch, and the deploys stopped.*
- Prove a sync by ancestry and tree equality, not by a three-dot diff. *Several merge bases made a
  three-dot diff print drift that did not exist.*
- A hotfix sent straight to the release line puts it ahead of trunk. Get it onto trunk before the next
  release, and release nothing from trunk while that hotfix is in review.
- Before a revert, check what was built on top of the change. Dry-run the revert in a scratch worktree.
- Never re-push a branch name that was already merged; some hosts merge it again on their own, within
  seconds. Check the merge base before every push, and check a new pull request's target after creating it.

## Gates and pipelines

- Merge only after the pull request's own checks pass at its reviewed head, never while they are queued.
- A green trunk is not a green release build: release builds can compare against the previous release.
  Watch the release build itself.
- Read the failed step and how long it ran before reading any test output. Red in seconds with no tests
  means infrastructure. Red with every test passing means a gate, often a dependency audit catching a new
  advisory with no code change.
- Before rerunning a known flaky test, confirm the same tree passed elsewhere. Some failures depend on the
  time of day.
- Runners take steps in the order they became ready. A gate stuck in pending is usually the queue; read the
  timestamps before acting.
- A red deploy step can be a safety guard refusing on purpose. Rerun only for a known transient message;
  anything else goes to the owner.
- Stop only pipelines you started.
- New runtime files must be in every ship list, including the build output and any deploy archive.
  *A missing file plus a delete-before-start deploy took production down.*
- Pipelines without a boot check can ship crash loops. *An import cycle crashed five releases in a row;
  only the deploy health gate caught it.*

## Ordering

- Ship the server before the client when the client needs new fields. *A client shipped first broke a
  list for half an hour, and a control panel for eight hours while live actions were on.*
- Ship additive schema changes before the code that uses them, and removals after the old code is gone,
  including old mobile builds still installed.
- Avoid deploy windows when the product is live or busy. A restart in the middle of a live session can
  lose that session's work or data.

## Config and restarts

- Edit only the contents of production config, after a backup. Never write into release folders or
  their links. *One forced link left a dangling config that the next restart would boot from.*
- Some process managers do not reload environment or runtime flags on restart. Delete and start from the
  config file, then save.
- Config staged ahead of time loads at the next restart of any kind, so an unplanned restart switches it on
  early.
- A hand restart must run the same safety checks the deploy runs.
- Set a flag on the host that reads it, together with its companion keys. *A flag set without its spending
  cap left a feature silently dead.*
- Never run commands that print secrets. If a secret reaches a log, report it so the owner can decide on
  rotation.

## Read-backs

- Read back every host: the active release link, each process's working folder, the deploy log's markers,
  and the health endpoint. *The link flips before every process has switched over.*
- For a client, check the deploy metadata and that the served bundle contains the new text. For an API,
  check that a new field actually answers.
- A scheduled job that reports success proves nothing. Read the changed state.
- Checks that need the owner's sign-in go in the report as not checked, with who can make them.
- Keep a list of read-backs still owed, each with what passes and who checks. Carry it into every handoff.
- Measure before and after in the same time window, and name what else changed. *An early "win" came from
  an unrelated pause in the same hour.*
- Name the rollback point in every report.

## Several agents

- Treat every brief as stale. *A new coordinator found that the "pending" release in its brief had
  shipped two days earlier.*
- Peer messages arrive out of order. *"Nothing is merged" arrived after the merges.* Trust fresh reads.
- Each agent works in its own worktree cut from the remote. Never edit, pull or switch a shared checkout,
  and stage and commit in one command with explicit paths. *Another actor committed a shared index whole.*
- Name one merge owner per pull request in a multi-agent release, and never merge into a line another
  agent is cutting.
- Ask each owner question in one place only, so the owner types each answer once.
- For an unexplained move of a release line, find who made it. Agents you cannot reach and the owner's own
  account in a web interface are the usual sources, so ask the owner.
- After each release, send each waiting agent one line: what is live and what it should read back.
- Hand over through a written file and a fresh session when context grows large. A long session misses
  state it read hours ago.
