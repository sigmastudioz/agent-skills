# Permission rules: what gets a hard block

Read-only audit first; change rules only with the owner's yes per rule, and say how to undo each one.

## The one question

For each kind of action the agent can take, ask: **can I take it back?**

| Answer | Examples | Treatment |
| --- | --- | --- |
| Yes, from version control or a backup | editing code or docs, creating files in the project | Leave it to the model and the normal review |
| No: it deletes for good | force reset, recursive delete outside the project, dropping a database, emptying trash | Explicit deny rule |
| No: it exposes a secret | reading `.env` files, SSH keys, cloud credential files, keychain exports | Explicit deny rule |
| No: it leaves the machine | pushing, publishing, sending mail or messages, uploading, paying | Deny, or always ask |

## Why explicit rules, not only an automatic mode

- Deny rules are checked before any automatic classifier or "auto" mode; the classifier never sees a
  denied call, so a clever command cannot argue its way past it.
- An operating-system sandbox applies the same limits to child processes (a test runner, a package
  script, a dependency's install hook), which tool-level rules alone do not reach.
- Some things run outside the sandbox: the agent's own file read and edit tools, MCP servers and
  hooks. Give those their own rules; do not assume the sandbox covers them.

## Audit steps

1. List the host's current allow, ask and deny rules at user and project level (names only; never
   print secret values).
2. For each irreversible class in the table, mark whether a rule covers it. Note gaps.
3. Propose the smallest set of deny rules for the gaps, written in the host's own rule syntax, with
   the undo for each (the line to remove).
4. Apply only the approved ones, then re-read the settings file to confirm what is actually there.

Keep rules about what is irreversible. Do not deny ordinary reversible work to feel safe; that pushes
people to bypass modes, which removes every check at once.
