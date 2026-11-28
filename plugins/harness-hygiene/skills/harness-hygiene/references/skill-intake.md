# Intake review for a new skill, plugin or pack

Run this before enabling anything downloaded or copied in, and report it to the owner. Read-only.

1. **What it costs every prompt.** Run the audit on the new folder; note the description characters
   and estimated tokens it adds. Prefer packs that load in tiers: a one-line summary always, a longer
   overview on request, the full instructions only when used.
2. **What it needs.** Runtimes, packages, environment variables and API keys. For each key: required
   or optional, and what happens without it. A good skill degrades gracefully and says so.
3. **What it reads and writes.** Files and folders it expects (for example a shared profile or voice
   file that other skills read), and where it writes.
4. **What it does outside.** Network calls, installs, posting, messaging, purchases. Anything here
   must wait for the owner's yes; flag skills that act without asking.
5. **Overlap.** Name installed skills that already cover the same job; propose keep one, not both.
6. **Fit.** Note what to adapt to the owner's way of working (names, folders, tone). Make those
   changes only after the owner agrees, and keep the original's license and credit.

Enable only after the owner's yes, then re-run the audit.
