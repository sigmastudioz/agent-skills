# SigmaStudioz Agent Skills

**By [Lex from SigmaStudioz](https://github.com/sigmastudioz). Licensed under [MIT](LICENSE).**

[![Install on skills.sh](https://img.shields.io/badge/skills.sh-install-black)](https://skills.sh/sigmastudioz/agent-skills/domain-driven-design)

A collection of reusable skills by Lex from SigmaStudioz. Each plugin has its own version.

For all publication destinations, recorded review states and update procedures, read the
[marketplace map and publishing guide](PUBLISHING.md#marketplace-map-and-update-workflow).

## Principal Driven Domain Design

Help coding agents organize code by domain, reuse shared behavior, and trace integration gaps
before handing work back. Apply principal-level engineering to the feature or fix at hand.

- **Clear ownership:** domain first, then services, adapters and scoped shared code.
- **Useful reuse:** shared domain packages and cohesive engines when real consumers need them.
- **Connected behavior:** follow callers, dependencies, failure paths and downstream consumers.
- **Complete handoffs:** carry scope, locations, contracts, checks and unresolved findings.

### Quick start

**1. Install.** Use the [Claude directory](https://claude.ai/customize/plugins/id/afb92b63-9b33-4c1a-8a78-f321fa1d1c4b%40anthropic-plugin-directory)
for the published Claude plugin, or install the skill in your project and choose your coding agent:

```sh
npx skills add sigmastudioz/agent-skills --skill domain-driven-design
```

Find the [live skills.sh listing](https://skills.sh/sigmastudioz/agent-skills/domain-driven-design)
or visit [sigmastudioz.com/skills](https://sigmastudioz.com/skills).

**2. Enable automatic use once.** Follow [the host-specific global setup](SETUP.md) for Claude Code,
Cursor or Codex. Point the host's global instructions at your actual installed `SKILL.md`, preserve
existing settings, and start a fresh session. The optional Claude handoff guard is separate.
Installing the skill alone does not configure automatic use across projects or remote hosts.

**3. Give an ordinary coding request.** In a billing project, for example:

> Add refund processing to the API and background job. Keep existing payment behavior working.
> Follow the current public contracts and run the relevant checks.

No skill name or architecture trigger is needed after automatic setup. Check the agent's actual
loading, changes and verification; instruction guidance does not guarantee model compliance.

### Watch the workflow

https://github.com/user-attachments/assets/cec0933f-4803-487a-8f6c-f92c24c257af

[Download the full HD demo](assets/ddd-demo.mp4?raw=true) ·
[Captions](assets/ddd-demo.srt) · [Run the synthetic coding example](assets/README.md) ·
[Editable sources](assets/ddd-demo-source.zip?raw=true)

The illustrated demo follows API and worker consumers into one billing capability, traces a
connection gap, visualizes the authority-boundary repair, and explains handoffs and checks.
The 50-second film combines 60fps paper animation, GPU-baked material lighting and an
original stereo score. Editable sources include a Three.js shader preview.
Authored by **Lex from SigmaStudioz**, it replays recorded evidence through animation. The fresh Claude Code 1.0.5 run passed
16 feature checks and 2 original regressions with one teammate. Versions 1.0.6 and 1.0.7
update branding and packaging; they do not establish a new coding-test baseline.
The included fixture is independently runnable and intentionally uses an in-memory store.

### Native plugin installation

For the full Claude Code plugin:

```sh
claude plugin marketplace add sigmastudioz/agent-skills
claude plugin install domain-driven-design@sigmastudioz --scope user
```

For Codex, register a local collection clone:

```sh
git clone https://github.com/sigmastudioz/agent-skills.git
codex plugin marketplace add ./agent-skills
```

Install the chosen plugin from the SigmaStudioz source. Cursor local loading and native skill
locations are covered in [SETUP.md](SETUP.md). Official directory reviews are separate from
these direct installation methods. Claude currently serves 1.0.6; newer publication requests
await reviewer activation. Cursor, Codex and Antigravity publication is not yet confirmed.

### Available plugins

| Plugin | Purpose | Version |
| --- | --- | --- |
| [Principal Driven Domain Design](plugins/domain-driven-design/README.md) | Domain ownership, reusable engines, gap tracing and agent handoffs | 1.6.0 |
| [Engineering Spikes](plugins/engineering-spikes/README.md) | Timeboxed research, evidence and gap tracing, separate stakeholder and technical documents | 1.0.0 |
| [Does It Make Sense?](plugins/does-it-make-sense/README.md) | Trace an actual build back to its end goal and recommend bounded, evidence-backed refinements | 1.0.3 |
| [Returncraft](plugins/app-retention/README.md) | Fair onboarding, return habits, ranking, upgrade timing and measured retention experiments | 1.2.2 |
| [Senior Digital Skills Class](plugins/senior-digital-skills/README.md) | Plan, fund, run and measure a hands-on phone-skills class for older adults, with learner-safety boundaries | 1.0.0 |
| [Delegating to Agents](plugins/delegating-to-agents/README.md) | Hand work to Codex, Cursor, Pi or other agent CLIs with a full brief, isolation, watchable progress and results reported back | 1.2.3 |
| [Slipstream](plugins/slipstream/README.md) | Cut AI coding token spend by shrinking per-call context, with measured before/after evidence and every skill still reachable | 1.2.0 |
| [Follow-Through](plugins/follow-through/README.md) | Stop agents losing unfinished work: a task tree on disk that survives pivots and compaction, with evidence-gated closing and opt-in hooks | 1.2.0 |
| [Harness Hygiene](plugins/harness-hygiene/README.md) | Audit skill/plugin/MCP context cost; propose a per-project keep-list; vet new skill packs; check deny rules for actions that cannot be undone; mine session history for skill candidates | 1.2.1 |
| [Keep Improving](plugins/keep-improving/README.md) | Retro after finished work: general lessons scored at every retro, plus a before/after scoreboard template | 0.1.3 |
| [Release Coordinator](plugins/release-coordinator/README.md) | One coordinator for every release on any channel and agent tool: typed approvals, mergeable PRs, read-back from the live target, an in-chat board, also as a widget in MCP Apps hosts | 0.2.0 |
| [Tutor Modes](plugins/tutor-modes/README.md) | Nine teaching styles for learning, review and quizzing with a versioned mode table | 1.0.0 |

### Decisions and problem-solving

Genius Council works on its own; each seat is also a separate plugin with a fuller version of its habit.

| Plugin | Purpose | Version |
| --- | --- | --- |
| [Genius Council](plugins/genius-council/README.md) | Put a real decision to ten problem-solving habits and get one call, seating only the members whose habit changes the answer | 2.0.0 |
| [What If the Inventor Built This](plugins/what-if-the-inventor-built-this/README.md) | Engineering invention and a local correctness, timing and allocation comparison runner | 3.0.1 |
| [What If the Theorist Built This](plugins/what-if-the-theorist-built-this/README.md) | Find the rule behind a family of results, predict the next case before building, and pick where success is possible | 2.0.0 |
| [What If the Odds-Maker Built This](plugins/what-if-the-odds-maker-built-this/README.md) | Numbers before opinion: expected value, break-even, what the sample can tell, and the variable that flips the decision | 2.0.2 |
| [What If the Scaler Built This](plugins/what-if-the-scaler-built-this/README.md) | Change the scale before committing: smallest real test, the multiple where it breaks, rollout in waves, runaway checks | 2.0.0 |
| [What If the Stress-Tester Built This](plugins/what-if-the-stress-tester-built-this/README.md) | Run the worst day before trusting a plan: damage in numbers, the loop that grows it, a circuit breaker with a trip point | 2.0.1 |
| [What If the Steward Built This](plugins/what-if-the-steward-built-this/README.md) | Build on what only the team has, guard the core, and make the work outlive any one person, vendor or copy | 2.0.1 |
| [What If the Refiner Built This](plugins/what-if-the-refiner-built-this/README.md) | Make something that already works quicker, clearer and harder to get wrong for the person who uses it | 2.0.0 |
| [What If the Detective Built This](plugins/what-if-the-detective-built-this/README.md) | Find out what actually happened before anyone acts: the evidence chain rebuilt from your own records | 2.0.1 |
| [What If the Tactician Built This](plugins/what-if-the-tactician-built-this/README.md) | Play each real option forward to its end state, including how the other side answers, and find the narrow path that wins | 2.0.1 |
| [What If the Lookout Built This](plugins/what-if-the-lookout-built-this/README.md) | Spot a problem before it reaches a limit and ship a low-cost fix to one person first | 2.0.0 |

Install the council with `npx skills add sigmastudioz/agent-skills --skill genius-council`, or one seat with, for
example, `npx skills add sigmastudioz/agent-skills --skill what-if-the-detective-built-this`. The Inventor
replaces What If Tony Stark Built This, which is retired; earlier releases of it stay downloadable.

### Visual creation and analysis

| Plugin | Purpose | Version |
| --- | --- | --- |
| [SigmaStudioz Visualizer](plugins/visualizer/README.md) | React Three Fiber scenes, interactive visuals, simulations and visualization videos | 1.14.3 |
| [SigmaStudioz Video Analysis](plugins/video-analysis/README.md) | Timestamped visual/audio evidence, adaptive frame inspection and transcript correlation | 1.1.2 |
| [UI Foundation Reuse](plugins/ui-foundation-reuse/README.md) | Bundled React effects, lifecycle and scene helpers with local runtime staging | 1.8.1 |

Install the outcome-review skill with `npx skills add sigmastudioz/agent-skills --skill does-it-make-sense`.

Install Slipstream with `npx skills add sigmastudioz/agent-skills --skill slipstream`; its lean setup is dry-run by default and reversible.

Install Follow-Through with `npx skills add sigmastudioz/agent-skills --skill follow-through`; its hooks are opt-in.

Install UI Foundation Reuse with `npx skills add sigmastudioz/agent-skills --skill ui-foundation-reuse`.

Install the Inventor with `npx skills add sigmastudioz/agent-skills --skill what-if-the-inventor-built-this`
or Returncraft with `npx skills add sigmastudioz/agent-skills --skill app-retention`.
The Inventor's optional comparison runner requires Python 3.10+ and inspected, authorized local code.
Install the Senior Digital Skills Class with `npx skills add sigmastudioz/agent-skills --skill senior-digital-skills`; it is guidance only.
Returncraft is guidance only. Official directory review and activation are separate.

Install either visual skill with `npx skills add sigmastudioz/agent-skills --skill visualizer` or
`npx skills add sigmastudioz/agent-skills --skill video-analysis`. Both are by **Lex from SigmaStudioz**.
See their documentation for requirements and validation limits. Official marketplace review is separate.

The stable package identifier is `domain-driven-design`. Its skill folder includes conditional architecture, record, handoff, tracing and verification
guidance plus helper regressions and portable pressure scenarios. This collection can host future plugins with independent versions.

## Antigravity native packages

Each approved plugin includes a generated `.antigravity-plugin/plugin.json` with its own
name, version, bundled logo and starter prompts. After cloning this repository, validate and
install only the chosen package with the official CLI, for example:

```sh
agy plugin validate --json ./agent-skills/plugins/domain-driven-design
agy plugin install ./agent-skills/plugins/domain-driven-design
```

The loader discovers the existing `skills/` folder and its complete local tools. No hooks,
MCP servers or always-on rules are enabled by these manifests. The expected warning that the
root `plugin.json` is shadowed belongs to this multi-host layout. Official marketplace listing
still requires Google's separate partner review; these files do not claim acceptance.

Claude uses `sigmastudioz-slipstream` for Slipstream's new, not-yet-submitted directory package
to distinguish it from an existing connector. The public skill, repository folder and other
host identifiers remain `slipstream`.

## November 11 maintained-skill update

Prepared versions: DDD 1.4.1, Visualizer 1.4.0, Video Analysis 1.0.1, UI Foundation Reuse 1.2.0 and Does It Make Sense? 1.0.2. Engineering Spikes stays 1.0.0. This release preserves the six existing plugin identities. Native directory review and activation are separate from repository publication.

## Validation and limitations

The November maintained-skill sync publishes DDD 1.4.0, Visualizer 1.3.1, UI Foundation
Reuse 1.1.1 and Does It Make Sense? 1.0.1. DDD splits conditional guidance into references
and extends the optional handoff helper to a supported desktop session tool. Visualizer
adds clear size validation and portable renderer tests while preserving interactive/data/R3F
modes. UI guidance covers the existing 0.7.0 runtime's additional exports. Outcome review
makes quoted stakeholder text distinct from user authorization.

Each updated skill includes synthetic pressure fixtures and summarized historical comparisons.
Those comparisons disclose contaminated baselines and cases where no behavioral difference was
observed. Raw sessions and host-specific configuration are excluded. They do not establish
fresh native-agent efficacy for these releases; current automated gates verify helper and
package behavior. Existing native directory identities and review requests remain separate.

1.3.0 adds the `.principal-ddd/` project-record convention and safe migration guidance.
Existing task trackers retain authority; DDD-owned records use a discoverable hidden index and
ledger, with pinned writers and legacy links preserved during migration. It retains the 1.2.0
tracker-first retention, cadence, verification and handoff safeguards.

1.1.0 added cross-module edge checks, staged snapshot and concurrent-writer review, candidate
disproof, and early versus final gates. Its helper behavior matched the earlier release.

1.0.7 adds display metadata, an original icon, discovery keywords and Cursor schema corrections;
1.0.6 introduced the public branding. Those versions’ engineering instructions and helper behavior match 1.0.5;
only the instruction title, display metadata and documentation changed. Native evidence remains
tied to its recorded 1.0.5 baseline, rather than being relabeled as a new test.

The fresh 1.0.5 Claude Code test used the unchanged ordinary coding request, a clean billing
monorepo fixture and exactly one implementation teammate. The coordinator integrated its work,
ran 20 local tests and repaired an authority-field bug. Independent held-out checks passed 16/16
feature cases and 2/2 original regressions, including compound-identity collisions.

The historical 1.0.5 Claude helper delivered the full baseline before the task brief. Its 21 tests covered
handoff validation, explicit teammate budgets, rejected attempts, parallel pending calls and worker
resumption. It does not infer authorization or guarantee semantic correctness. Historical Claude
failures are retained in the [validation receipt](docs/validation.json), not rewritten as passes.

The earlier Cursor CLI run also passed 16/16 + 2/2; its recorded baseline differs from 1.0.5.
Cursor desktop, cloud runtimes and production concurrency/performance were not exercised.
Instruction guidance and scoped tests do not guarantee every future model follows every rule.

## Adding future skills

Add owned plugin folders under `plugins/`, register them once in `catalog.json`, and generate all
three native catalogs, per-plugin Antigravity manifests and file hashes with `tools/build_catalogs.py`. See
[CONTRIBUTING.md](CONTRIBUTING.md) for independent versions, author attribution and checks.
The public entrypoints are `.claude-plugin/marketplace.json`, `.cursor-plugin/marketplace.json`
and `.agents/plugins/marketplace.json`; generated catalogs are checked for drift.

## Data, support and attribution

This skill has no publisher-hosted backend or telemetry. The optional helper reads native session
history locally. Host-agent data handling follows the user's provider settings. Read
[PRIVACY.md](PRIVACY.md) and use [GitHub Issues](https://github.com/sigmastudioz/agent-skills/issues)
for support; do not post private code, credentials or session logs.

Author bylines and manifests credit **Lex from SigmaStudioz**. Directory publisher labels also
use the platform's verified identity. [MIT](LICENSE) permits reuse, modification and commercial
distribution with the copyright and license notice preserved. Each plugin includes its notice. UI Foundation Reuse also preserves CC BY notices for bundled geometry; see its documentation.
