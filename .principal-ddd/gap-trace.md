# Board print commands for a pane beside the chat

SKILL-BOARD-01 (required feature gap, follow-through 1.2.0 and slipstream 1.2.0): a Claude desktop
pane draws each skill's own markdown as it is, so each skill needs a read-only command that prints
its view escaped once. Added `follow_through.py where` (tree file, then the shared sessions.json; it
creates nothing) and `follow_through.py board [--session ID]` (counts, one next step, unfinished trees
whole with closed children, closed trees counted, 100-line cap). Added `slip_meter.py --board
TRANSCRIPT` (re-sent tokens per call, trend since the last compaction, when the hand-off comes); the
hook's figure was split into calls() and compactions() so the board reuses it, and measure() returns
the same four values on 60 real transcripts (compared against the previous file).
Trace: pane adapter -> where / board / --board -> load() + render order / calls() + GROWTH, STEP ->
markdown on stdout; exit 2 with "cannot read <path>: <reason>" when the file is missing or unreadable.
Verification: 8 new follow-through tests and 7 new slipstream tests, each seen failing first; all
follow-through and slipstream tests pass.
Unverified paths: the commands under Windows `py -3`; a tree with a hand-edited cycle in `board`
(the walk is guarded by a seen set, as in render()).
Open (finding): in a folder where several sessions run at once, a task's session is the one that sent
the last prompt in the project, often another session; `board` shows the recorded value as it is.

---

# Release coordinator skill

RELEASE-COORD-01 (new skill, release-coordinator 0.1.0, PR #91): one coordinator per product
ships only what the owner typed in its chat, at an exact revision, across code, packages,
stores, infrastructure, flags, docs, posts and newsletters. It shows a board in the chat.
Trace: SKILL.md -> references (coordination file, release methods, field lessons) ->
scripts/board.py (coordination file -> markdown or widget HTML, read-only) and
scripts/release_state.py (git -> both-direction counts, what a fast-forward ships) ->
four manifests -> catalog.json -> generated marketplaces and release.json.
Verification: 18 unit tests (each new one failed first; mutants caught); pressure scenarios
A-I on fresh agents, 4 of 8 failing without the skill, all 9 passing on the final text;
catalog check, metadata check and native validate pass. A security review of the first
commit found three escaping/parsing issues; fixed test-first in the second commit.
Unverified paths: Codex and Cursor loading (linked under their skill folders, not run);
the widget board outside the Claude desktop app; any real, non-paper release.

Open: a bot that merges on its own run; partial deploys left by a crash; who reviews
agent-written pull requests. The local verify_release copy reports slipstream only because
it does not read claudeName (see MARKET-NATIVE-03); that is not a repository failure.
Retro 2026-12-26: lessons L17 refined (hostile-input checks feed the class; strip colour codes
before searching test output); L03 and L13 marked broke.

---

# Slipstream PNG comparison graphics

SLIPSTREAM-ASSET-01 (directory integration gap): the Claude source validator blocked
assets/before-after.svg under its Verified-organization file policy. Both non-icon
SVG graphics are exported to 2x-resolution PNGs; original editable SVGs are retained
under docs/assets/slipstream outside the submitted plugin folder. README image and
its existing accessible alt text remain connected. The declared icon stays unchanged.
Trace: README image -> contained PNG -> generated release inventory -> full ZIP ->
existing browser-local Claude source form. Skill, tools, hooks and references are
byte-identical to the base revision; this is an asset-format patch, version 1.1.1.
Verification: both PNGs visually inspected at 2x resolution; 20 catalog tests, catalog
staleness check and local native validator pass. All24 skill/tool/hook/reference files
are byte-identical; other12 plugin inventories and both retained SVG originals match base.
The policy may separately block real scripts, and
credential findings require their own evidence; no native clearance is assumed.

---

# Returncraft submitted identifier correction

CLAUDE-NAME-01 reopened by direct provider evidence: the 1.2.1 namespace candidate
introduced Name isn’t the one you submitted. Before the first live version, Claude locks
the submitted identifier even though it reads displayName from each candidate. Restore
app-retention in the native manifest/catalog and keep Returncraft as the display title.
Returncraft 1.2.2 preserves repository/folder identity and all skill/reference bytes.
No withdrawal, duplicate intake, agreement or appeal is needed for this correction.
The older generic listing-text refusal is a distinct remote finding; do not call it cleared
until the actual new scan does so. Earlier namespace hypothesis below is disproved.

Trace: same catalog adapter -> native manifest/marketplace -> existing directory identity;
root/host versions -> release inventory -> complete ZIP -> existing-record latest check.
No new runtime module/public API; all other plugin inventories remain identical to 3c17340.
All 270 collection tests pass with no skips (109.007s); native validator, catalog drift,
version and unchanged-skill-byte checks pass. Verification/result identities are recorded
in the private current publication receipt.
Rollback reverts this metadata-only correction; never alter old 1.2.1 release assets.

---

# Returncraft identity and UI data-handling disclosure

CLAUDE-NAME-01 (integration gap, candidate correction): Returncraft's creative title
was present, but its Claude-native identifier remained the generic app-retention.
The directory naming contract asks for a distinctive owned product identifier.
Reuse the existing claudeName adapter to select sigmastudioz-returncraft; preserve
Returncraft displayName, repository/folder, skill invocation and all other host identifiers.
This changes the Claude Code install identifier; existing installs are not migrated silently.
Returncraft 1.2.1 changes metadata/docs only. The directory's exact conflicting field was not
identified by its report, so clearing the naming refusal remains a remote verification gap.

CLAUDE-UI-01 (disclosure gap, candidate correction): UI's guide combined application use
with maintainer build/synchronization, including a non-secret local source path variable.
UI 1.6.3 links a complete source-derived data-flow explanation and labels that variable's
purpose/scope explicitly. The critic's no-secrets rule, all operative guidance, the real
stager, runtime 0.14.3 archive, 104 exports, source/types/licenses remain unchanged.
The helper checks app package.json existence rather than reading its contents; README
now states that operation accurately. No credential or server input is introduced.
Archive inspection and organization restrictions cannot be cleared by this disclosure.
No reachable credential-forwarding defect was found; remote classification remains unverified.

Trace: registry claudeName -> existing catalog adapter -> native manifest/marketplace;
portable manifest versions -> all host adapters -> release inventories -> plugin consumers.
UI SKILL/README -> linked data-handling -> unchanged stage-runtime.mjs -> metadata/archive
checksum -> app vendor archive; conflict/symlink refusal and app manifest preservation remain.
Only two plugin inventories change; every other plugin inventory is preserved from cd191b1.
No runtime module or library public API changes; no new native identity or credential access.
Checks: all 270 collection tests pass with no skips (47.258s), including the real staging
success/conflict/symlink paths; 20 catalog and 5 UI runtime checks passed separately.
The version-consistency gate failed on two stale README table labels before correction.
The first restricted run also hit the previously observed unchanged Slipstream temporary-file
failure; the full rerun with ordinary temporary-file access passed. Native marketplace and
both plugin CLI validations pass; all local links and generated inventories resolve.
The runtime hash remains 69415ab195aece68b8c44390a0439777a8d34c82c3edcd53ae3e2fb2a1676d58.
Final source identity and remote review evidence belong in the private publication receipt.
Rollback reverts this scoped metadata/docs patch and regenerates inventories. Existing
publication requests, source refs and historical assets must not be changed as a side effect.

---

# Marketplace native compatibility — November 28

MARKET-NATIVE-01 (integration gap): current Antigravity requires its own presentation manifest.
The existing builder now adapts catalog/root metadata into twelve contained native manifests,
reusing the same icons, skills and local programs. Registry starter prompts are the only new
presentation content. No MCP server, hook or always-on rule is activated. Generated metadata
is included in release inventories; prior release assets are retained unchanged.

MARKET-NATIVE-02 (loading bug): the official1.5.19 loader reported UI's31,501-byte body would
be truncated at24,000 bytes. The complete capability map moved to a directly linked reference;
its content is identical except rebasing its effect-API link and trimming a terminal blank line. Entrypoint is now21,806 bytes.
UI1.6.2 preserves the runtime archive/stager and all other guidance. The builder rejects a body
beyond the actual loader limit before writing any output. Its new regression failed before the
fix. The real loader accepted all twelve native packages with exactly one skill and only the
expected shadowed root-manifest warning. Invalid version type was rejected by the real loader.

MARKET-NATIVE-03 (listing collision): Claude's initial Slipstream validation reports an existing
connector owns that bare name. Explicit `claudeName` metadata selects `sigmastudioz-slipstream`
for this new, never-submitted Claude identity. Catalog and native manifest agree; all other host
identifiers and the skill folder remain unchanged. Cross-host alias and duplicate-name rejection
checks cover this boundary. All12 Claude manifests also expose the existing public privacy,
usage-terms and support URLs; licenses and terms content do not change.

Trace: catalog + portable/native source -> owned build_catalogs adapter -> Antigravity loader
or Claude native catalog -> real unchanged skill/reference/runtime consumers. Read-only drift,
contained logo, duplicate identity, oversized body and native-version failures are checked before
output writes. Existing runtime bytes are compared with base9c4d910; external publisher approval,
current Claude security findings and installed-agent efficacy remain separate/unverified.
All267 collection tests pass with no skips (69.980s);20 catalog tests and3 link/version checks pass.
Claude catalog validation and generated-file drift checks pass. The restricted-runner stdout
failure was reproduced in unchanged Slipstream and cleared with normal temporary-file access.
No new runtime dependency, permission, telemetry or account configuration is added to packages.
Rollback reverts this metadata/reference-layout patch and regenerates inventories; retain old
public archives and all sent-once provider receipts. Never undo newer unrelated edits.

---

# All approved OpenAI listing metadata — November 28

OPENAI-META-02 (integration gaps): checking all twelve public-catalog plugins against the
current OpenAI field reference found nine subtitles over the 30-character public-submission
limit, three additional AI-platform references, Returncraft's Codex fallback copied from
Does It Make Sense?, and Delegating's outdated fallback contract description. Correct only
listing text/category metadata; Engineering Spikes uses neutral knowledge-base wording too.
Every plugin retains its identity, version, paths, runtime/guidance bytes and license notices.

The existing builder now rejects missing/oversized core listing text and core fallback drift.
Seven limit/missing-value and two copy-drift mutations failed before their respective guards;
all sixteen catalog tests pass afterward. The final collection suite passes all 263 tests
with no skips; catalog/release and diff checks pass. The real oversized Visualizer subtitle failed the
new gate before correction. All twelve plugins pass required text/lengths, four HTTPS links,
contained square SVG icons (at least 48px, under 5MiB), starter limits and fallback parity.
Public GitHub API confirms repository visibility, issues enabled, PRIVACY.md and LICENSE;
provider scan/classification beyond the one existing DDD draft remains unverified.

Trace remains catalog → portable/native metadata → release inventories → complete upload
ZIPs → existing draft readback. Core validation runs before output writes via the builder and
pre-push entrypoint. Skill bodies and helper logic are outside this metadata change; no new
native identities, held-back content, legal declarations or review requests are authorized.
Rollback is reverting this metadata/validation commit and regenerating inventories, retaining
all historical archives. Remote skills-only eligibility remains a separate external blocker.

---

# DDD OpenAI listing description — November 28

OPENAI-DESC-01 (listing warning): the existing DDD draft reported a non-blocking reference
to another assistant/model/platform. Its listing description named Claude Code in historical
version 1.0.5 evidence. Replace that label with "Historical version 1.0.5 evidence" in the
root OpenAI and Codex fallback interfaces only; retain the original figures and caveats.
Skill instructions, references, compatibility claims, version and nineteen other plugin files
remain unchanged; all eleven other plugin inventories are identical to public 2bb8bfb.
The Terms of Service link is retained. Same registry-to-release-to-ZIP path as OPENAI-TERMS-01;
semantic manifest comparison verifies the single-field difference in each of two files.
All 260 collection tests pass with no skips; catalog/release and diff checks pass.
Only actual existing-draft readback can prove removal of the warning. No new identity or
review submission, and the separate skills-only intake restriction is not resolved here.

---

# OpenAI terms metadata — November 28

OPENAI-TERMS-01 (integration gap, fixed locally): all twelve public plugin manifests
omitted the Terms of Service URL consumed by the OpenAI listing. DDD's existing draft
proved that adding `termsOfServiceURL` clears the missing-link finding; the skills-only
intake restriction is a separate provider decision.

Trace: `catalog.json` → each root OpenAI interface and Codex fallback →
`tools/build_catalogs.py` → release inventories → complete plugin ZIP → OpenAI listing.
All twelve plugins now link their existing MIT usage terms at the public repository LICENSE.
No new legal terms, versions, licenses, notices, runtime code or guidance are introduced.
The builder validates both interfaces before writing outputs, rejecting absent/non-HTTPS
links, URL credentials and fallback drift. Existing contributor and publishing instructions
point to the required field. Its CLI and pre-push hook are the real consuming entrypoints.

Regression evidence: new catalog tests failed before the guard (eleven rejected-input
subcases were accepted); all thirteen catalog tests pass after it. The guard then failed on
the real missing DDD URL before the manifest fix and passes on all twelve corrected plugins.
The required collection suite passes all 260 tests with no skips; catalog/release and diff
checks pass. Every source inventory retains its version and paths, with only the two metadata file hashes
changed. Ten matching prior upload ZIPs differ only in those same two manifests; current
Slipstream 1.1.0 and Follow-Through 1.0.0 ZIPs match their complete release inventories.

The historical Tony catalog experiment must remain frozen while the live builder evolves.
Its source bytes, original copy and SHA-256 are unchanged. SOURCE.json now pins the actual
historical commit 0760f5d, and its provenance test compares that commit instead of requiring
the current production builder to remain byte-identical forever. Both provenance tests pass.
Consumer/contract/rejection, fallback, inventory and runtime-byte preservation are verified;
remote approval and other uploaded drafts remain external. No lifecycle, permission, cadence
or application mount changed. Rollback: revert this metadata/guard commit, regenerate release
inventories, and retain existing published archives and submission receipts.

---

# Remaining Claude package findings — November 13

CLAUDE-REST-01 (integration gap): Tony's installed plugin included75 maintainer evaluation
files, including a synthetic lookup experiment the provider could not inspect. None is a
consumer dependency of the user-facing comparison runner. Move the coherent suite to
`tools/tony-evaluation/evaluation/`; retain frozen fixture bytes, dates, hashes and results.

| Cluster | Connected path and failure cases | Closure / boundary |
| --- | --- | --- |
| Runtime package | Existing catalog/manifests → SKILL.md → compare_designs.py + variant_worker.py → contained example sources/manifest → correctness/timing/report | Runtime scripts, examples and operative guidance unchanged; run example from a private installed-plugin copy without collection tools. Missing fixture suite must not affect this path. |
| Maintainer evaluation | Collection test loaders → moved trial profiles → shared run_pilot.PLUGIN_ROOT → current public skill inputs → isolated preparation/hidden checks | Adapter changes only; provenance remains relative to the plugin root, fixture/checker containment unchanged. Existing offline regression suite covers preparation, permissions, grading and failure paths; no live models dispatched. |
| Published evidence | Plugin README/maintainer test pointer → public moved protocols/results; local suite links → same semantic targets | Relative-link and frozen fixture hash checks; no historical evaluation claim renewed. |
| Other packages | Eight existing identities and manifests → unchanged runtime inventories | Byte equality against publicf44641f, including UI archive and Visualizer1.4.7. No global skill or app change. |

CLAUDE-REST-02 (external blocker): UI/Visualizer/Video/Tony need Anthropic's Verified
organization allowance for real bundled programs. The human prefers preserving package
capability. No code stripping, hidden fetch or new identity is a resolution. Fresh UI and
Visualizer checks requested once in this human task; only actual remote evidence establishes
warning clearance. Current Visualizer1.4.7/f44641f is detected, policy fails and security scan
is pending. No credential-clearance claim. Source path is immutable for existing submissions;
Edit permits only branch/tag, currently locked during review. Do not create duplicate intake.

Rollback is the inverse suite move plus adapter/test/documentation/version restoration; preserve
newer edits and historical releases. No scheduler, application mount, persistence schema or
permissions changed. Consumer, registration, provenance, snapshot and concurrent-writer edges
are in scope; live model efficacy and provider approval remain outside local proof.

Checks on the prepared snapshot:201 collection tests passed in41.021seconds, no skips;
46 focused evaluation/runner tests passed; isolated installed-plugin example passed.
Native manifest validation and all four generated catalog/release checks pass. All51
frozen fixture files and all operative runtime/example files are byte-identical; eight
other plugin inventories equal publicf44641f. No live model, install or credential flow run.

---

# Collection catalog trace

## RELEASE-COORD-03 (release-coordinator 0.2.0): the board as a widget in MCP Apps hosts. Chosen over a
Cursor canvas (one host, React only) and a Codex thread panel (the same view plus one key, later).
Trace: SKILL.md "Show the board" -> scripts/board_mcp.py (stdio MCP, one read-only tool
release_board, imports board.py unchanged) -> text = markdown board, structuredContent.html =
board.py HTML byte-for-byte -> ui://release-coordinator/board = scripts/board_view.html
(ui/initialize, initialized, tool-result, innerHTML, size-changed; no controls, no network) ->
references/board-widget.md (setup per host, what each host was seen doing).
Verification: 13 new tests (all failed first; 7 mutants caught: double escape, missing
_meta.ui, textContent, no source check, any variable, a button, early initialized); 324 repo tests, catalog check and
claude validate pass. Cursor CLI 2026.12.23 sent the UI extension capability, listed the
view and returned the markdown board through tools/call. Codex CLI 0.180.0 returned it too,
as a text-only host (no UI capability; server/discover probe answered -32601, then initialize).
Unverified paths: the view rendering in the Cursor editor, the Codex app and Claude desktop;
plugin manifests do not register the server (owner's publishing call); agy validate (not
installed here).

## RELEASE-COORD-02 - release-coordinator 0.1.1: check tools before first use

- Bug: 0.1.0 shipped without the collection's required "Before first use" section, so `tests/test_prerequisites.py` failed on main (a0f77ea). The 0.1.0 checks ran single test files, not the full `unittest discover`, and missed it.
- Fix: SKILL.md now checks `python3`, `git` and `gh`/`glab` with `--version`/`command -v`, asks before any install and never installs silently, and says how to work without Python.
- Evidence: the test failed on a0f77ea; the full suite passes on this branch.

## DDD guidance-only marketplace package — November 13

DDD-PKG-01 (integration gap): the existing DDD plugin includes an optional Python
handoff guard and its executable regressions, although the current directory accepts
only guidance/listing files from an unverified publisher. The human supplied the exact
current file-type refusal after authenticated browser control became unavailable.
This is a package-boundary issue, not a guard algorithm failure or human rejection.

Move the real guard and its regressions to tools/handoff-guard, outside every plugin.
The guard implementation remains byte-identical to public378be95, SHA-256
0e3ef2edb9ad8a492aac35899f886d707b75ca413c9338097d8d5b35d883c023. It still trusts only
SKILL.md beside the installed scripts directory; source execution from the tools folder
is deliberately unsupported. Tests now construct private installed layouts instead of
depending on the public plugin carrying executable code. SETUP.md retains the same
user-installed hook path and documents the explicit opt-in copy. No installer, auto-fetch,
MCP server or hook is added to the marketplace package. Existing global files are untouched.

| Cluster | Entry, effects and trace | Closure evidence / boundary |
| --- | --- | --- |
| Guidance discovery | existing catalog → four manifests → skills/domain-driven-design/SKILL.md → local handoffs/architecture/verification references | Guidance/JSON handoff contract remains usable without code; no script link or runtime download. Package allowlist, UTF-8/NUL/shebang and registration regressions. |
| Optional guard | user-authorized setup → separately reviewed tools/handoff-guard source → copy into installed skill/scripts → existing PreToolUse hook → baseline identity/budgets/isolated brief → accepted/rejected invocation | Same runtime bytes and hook path; temporary installed-layout subprocess regressions exercise all existing behavior. No agent/provider efficacy or actual global installation claimed. |
| Collection consumers | tests/test_handoff_guard.py → moved regressions → isolated full skill copy + guard | Repository test discovery and documented standalone command use the same guard suite; historical evidence remains historical. |
| Release | public378be95 → DDD1.4.6 and19-file package → regenerated release hashes → complete plugin ZIP | Eight other plugin inventories, including concurrent Visualizer1.4.5, must remain byte-identical. No new catalog identity or held-back additions. |

Rollback: inverse move of the two Python sources, reverting setup/test-loader links and
guard-free guidance/version metadata; preserve newer source edits before rollback.
Historical DDD1.4.5 release and installed helper paths remain available unchanged. The
marketplace plugin legitimately ships no program; code is neither renamed as text nor
fetched/executed indirectly. Remote policy/scan outcome and DDD native activation remain
unverified until the existing submission detects this patch. No new identity/declarations.
No schema, app mount, scheduler or permission change; those edges are not applicable.

Final runtime/content checks: standalone moved guard suite58 passed in9.538s; collection
`python3 -B -m unittest discover -s tests` passed200 in53.115s, no skips. Metadata validator
and targeted native validator pass; only the existing README install-line advice remains.
All eight other release inventories match378be95, and the moved guard bytes match the
original SHA-256 above. These prove local boundary/compatibility, not a remote policy pass.

Concurrent public PR30/8d2beee updated Visualizer to1.4.6 and its root demo assets after the
initial gate. Merged that public base without conflicts; DDD package and guard bytes are
unchanged. The final release preserves all eight other inventories against8d2beee, including
Visualizer1.4.6. Recheck the final merged tree before publication; no other skill is republished
by this task. The initial378be95/Visualizer1.4.5 comparison above remains historical evidence.

## Credential boundaries — November 13

CRED-01 (bug, fixed-and-verified): the storyboard and media-in-3D CLIs passed
the full caller environment to FFmpeg/ffprobe. No credential transmission was observed,
but child tools unnecessarily received host keys, proxy/authentication settings and
Python/loader/report overrides. Existing sound children used an allowlist; its remaining
OS/temp/locale reads were not credential reads, but the provider labels sound_design.py
as MCP_FORWARDS_CREDENTIAL_ENV. All three now reuse scripts/tool_runtime.py. It constructs
an environment from selected tool directories, OS defaults, fixed locale and no-user-site
settings; sound adds fixed offline flags. No caller environment values are copied.

| Cluster | Connected path and failure boundary | Evidence / remaining scope |
| --- | --- | --- |
| Media child environment | documented render.py / media_in_3d.py CLI → selected local FFmpeg/ffprobe → shared tool environment → encode/probe result or existing process failure | Real child sentinel tests and storyboard encode cover credential exclusion and preserved output; media composition rendering retains existing behavior tests. Fresh full media-in-3D export is not claimed. |
| Sound runtime | documented config/doctor/generate/mix → pinned local tool validation → shared environment + fixed offline flags → subprocess → result/provenance | Existing revision/rights/output/decoder/proxy tests plus real child tests; no fresh live Openverse, Earshot or Real SFX operation. |
| UI native configuration | marketplace entry → .claude-plugin/plugin.json → empty inline MCP server map → no registered server, env, hook or secret input | CRED-02 below; native validator and regression assertions. UI staging helper reads only local metadata/archive/app manifest and has no network/process/env API. Existing archive/staging checks reused only if runtime bytes match. |
| Distribution | nine existing identities → two version bumps → four host manifests each → release.json → self-contained ZIPs | Other seven inventories must remain byte-identical; helper must ship beside all three callers. No installed/global/development checkout change. |

CRED-02 (unverified provider finding): UI1.2.2/583d79b and Visualizer1.4.3/e9ce3d0
both name .claude-plugin/plugin.json for MCP_FORWARDS_CREDENTIAL_ENV. Those exact JSON
manifests contain only listing metadata: no server, env, hook, interpolation or credential.
The former has one warning; the latter also names the sound script. Inspected UI archive
has no process.env or token/API-key lookup; explicit browser image CORS options are app
configuration, not native host credential forwarding. No confirmed manifest credential
defect exists. Empty mcpServers maps make absence explicit without inventing a credential
request or service. Only a new provider scan/reviewer can establish warning removal.

Consumer/registration, default, rejection, snapshot and package edges require the final
checks below. No app mount, persistence/schema, recurring cadence, webhook or legal change.
Windows system-directory lookup uses the native OS API; Windows runtime is unavailable
and remains unverified. Keep real scripts/runtime archive and cross-host manifests.

Verification on the final runtime/manifest content: `python3 -B -m unittest discover -s tests`
passed 198 tests in 44.357s, no skips. Both targeted `claude plugin validate` commands passed,
with only the existing README install-line advice. Real baseline children launched by the
old sound default runner and media runner inherited a synthetic credential; patched real
children do not. The storyboard CLI's actual FFmpeg wrapper records no sentinel credential,
proxy, Python-path or FFREPORT settings while producing the expected frames/audio/captions.
The existing sound configured-child, anonymous downloader, decoder/rights/output rejection
tests pass. UI archive SHA-256 stays a433d9eea8e91681cf8c1e7af86d520f0979840b900887a71b82942772b02d1a;
all seven other plugin inventories match public b661947 exactly. Caller/registration/default
and rejection edges pass; Windows and remote directory scan remain unverified, not green.

## Delegating to Agents local contract — November 13

DEL-01 (integration gap): the 1.0.0 skill's operative handoff links fetched mutable remote
instructions. The public skills.sh Snyk audit reports W012/medium for that dependency.
Entrypoint -> local references/handoff-contract.md -> authorized brief/isolation/reporting;
README and the two section links now resolve inside the installed package. The bundled
versioned adaptation derives from unchanged DDD1.4.5; its source identity/hash is recorded
in the reference. No guard, executable, account or service is added. Host authorization,
budgets and existing engineering baselines remain controlling. The other eight public
plugin inventories and upstream MIT attribution/licenses remain unchanged. Existing1.0.0
release and the single AgenticSkills intake remain historical/complete, never overwritten
or resubmitted. Provider warning clearance and native activation require fresh observations.


## Directory package boundaries — November 13

Scope: existing Claude feedback for DDD, UI Foundation Reuse, Does It Make Sense?,
Visualizer and Video Analysis. Base bb410682f70c9621e480eba6ff8588ddafccf73d includes
nine public identities; preserve the concurrent Delegating to Agents publication.

DIR-01 (integration gap): DDD/UI/Sense installed skill folders included synthetic
application fixtures, so their application package.json scripts/dependencies and source
files were also scanned as plugin runtime. Move all 61 fixture files, without byte changes,
to collection-owned tests/fixtures/<skill>. Historical scenario summaries stay packaged;
their current links reach the collection fixtures and their original paths/dates/hashes
remain explicitly historical. No collection runner imports those old fixture paths.

Trace: plugin manifests -> catalog builder -> release inventory and full-plugin ZIP ->
marketplace install boundary. Separate scenario path: packaged tests/README -> public
collection fixture -> isolated authorized evaluation workspace. Preserve the DDD handoff
guard, UI staging helper/runtime archive/source/licenses and all runtime instructions.
No new feature, model evaluation, global installation or application change is included.

DIR-02 (external policy): real DDD/UI/Visualizer/Video code and the UI archive still require
Anthropic's Verified-organization allowance. The portal says Anthropic chooses those
organizations and has no application route yet. Do not remove or disguise runtime files.
The existing verification inquiry remains sent once. Current UI/Visualizer manifests have
no MCP/env/hook declarations; Visualizer's real subprocess callers already use an explicit
allowlisted environment and its downloader is anonymous. No new reachable credential
forwarding defect was established; conditional provider warnings require provider review.

Validation: 193 collection tests pass, no skips (42.070s); the three skill metadata checks,
native nine-plugin validator and catalog/hash checks pass. All 61 moved files match the
base byte for byte; all six untargeted plugin inventories and actual runtime files are unchanged.
No new causal efficacy, visual rendering or provider approval claim is made.

Verification and publication identities are recorded in the owning human-task receipt;
remote approval, warning clearance and native activation require fresh provider evidence.


## Maintained skill releases — November 1

Scope: synchronize four maintained skills from the existing six-plugin collection at
571947f. Release DDD 1.4.0, Visualizer 1.3.1, UI Foundation Reuse 1.1.1 and Does It Make
Sense? 1.0.1. Engineering Spikes and Video Analysis retain exact prior inventories.
No new catalog identity, native submission, source check, legal acceptance or support message.

| Cluster | Trace, review and verification | Remaining boundary |
| --- | --- | --- |
| DDD guidance and guard | Entrypoint -> focused architecture/handoff/tracing/verification references -> documented PreToolUse matcher -> coding request/session offer/proposal/start -> cumulative budget and validated brief -> reminder. Corrected setup matcher to register the added desktop tool. All packaged guard regressions run through the collection gate. | Only the named host tool is supported; permissions, real isolation and natural-language intent remain host/coordinator responsibilities. No global hook settings changed. |
| Visualizer | Stable interactive/data/R3F entrypoints retained; local video guidance rebased into video.md -> sound/storyboard/dependency references -> size parser/layout -> encoder/captions/poster. Corrected two relative script links and isolated test imports to preserve root discovery. Real encode/full decode and existing sound namespace protections pass. | No new rich-scene, subjective listening, external sound service or model-efficacy claim. |
| UI reuse | Expanded guide -> all 85 existing runtime export entries -> unchanged 0.7.0 archive/source/types/notices -> app-local staging helper. All guide entries present in the bundled package; integrity, contained targets, conflict/idempotency/symlink checks pass. | Runtime was not rebuilt because its bytes/API are unchanged; consuming apps remain pinned. Native rendering not rerun. |
| Outcome review | Request authority -> existing goal -> terminal consumer -> bounded recommendation. Recorded refund scenario exposed quoted-ticket ambiguity; clarified that quoted stakeholder text does not grant user authorization. Existing implicit discovery made explicit in metadata. | The narrow clarification was reviewed but not retested with a fresh model; historical scenarios retain their original tested hashes. |
| Portable scenarios | Eight synthetic tasks/fixture folders and summarized historical comparisons included. Raw sessions, host paths/configuration and the duplicated host-only generator excluded. Historical baseline contamination and no-difference cases retained. | These are repeatable inputs and limited historical evidence, not fresh causal efficacy scores. No agents spawned. |
| Distribution | Four native/portable manifests per changed plugin -> unchanged six-entry registry -> generated release inventory -> four complete ZIPs. Unchanged plugins and existing media compared by hash. | Native directory activation and skills.sh backing snapshots remain separate provider observations. No installs/telemetry or marketplace requests repeated. |

Validation: 119 collection tests passed, no skips; 29 distributed renderer/sound tests passed,
no skips. Four skill validators passed; 88 relative skill links resolve inside the repository.
Claude native validation passed with the existing 12 nonblocking icon/documentationUrl warnings.
JSON, Python syntax, runtime integrity/exports, unique identities and excluded-skill checks pass.
The first suite attempt exposed imported test-directory shadowing; the test loader path is now
restored after importing the renderer, and the full suite then passed. No unrelated applications,
private source media, model installations or operational records were changed.


## Visualizer 1.3.0 release review — 2026-10-29

Human authorized review, push to the main collection, a Visualizer release and one
skills.sh refresh while preserving existing marketplace identities. Review found a
blocking output collision: a fresh MP4 name could overwrite an approved same-basename
WAV/report through upstream FFmpeg `-y`. `sound_design.mix_output` now rejects existing
stem/report/work namespaces before launching the mixer. Sixteen guard tests include
seven existing-sidecar cases and a non-MP4 rejection. The installed-skill reproduction
was rerun after this fix and retained −16.0 LUFS / −3.6dBTP with speech-keyed ducking.

Release trace: Visualizer1.3.0 portable + three native manifests -> unchanged six-entry
registry -> generated hashes -> self-contained versioned ZIP -> main/release/index
verification. Only Visualizer's plugin inventory changes; the other five inventories
remain byte-identical. Root privacy documentation now describes optional Openverse
requests/downloads and project-local sound records. No source media, model/runtime
payloads, private config, new directory intake or legal reacceptance is included.
Official provider approval/activation remains separate from this release.


## 2026-10-29 installed sound runtime and end-to-end test (local, unreleased)

The subsequent human request explicitly authorized installing and integrating all
three tools and testing a short film. This supersedes the earlier documentation-only
scope below; it does not change any published version or marketplace receipt.

| Module/consumer | Connected trace and checks | Status / boundary |
| --- | --- | --- |
| scripts/sound_design.py | Skill -> sound-runtime.md -> CLI doctor/search/fetch/generate/mix -> pinned isolated runtime -> final playable export | SOUND-01 fixed-and-verified on this host; identical standalone and Visualizer adapters, 14 guard tests |
| Openverse adapter | HTTPS query/filter -> saved result ID -> reviewed original CC0 item -> bounded download -> ffprobe/hash/provenance -> cue | SOUND-02 supported filtered-browse/download route verified live; keyword searches time out externally and remain an explicit limitation, never silently relabeled as matches |
| Earshot adapter | Revision/dirty-tree check -> offline model-free bank render -> recipe/seed/audited WAV -> provenance -> mixer | SOUND-03 verified 0.4.0 / 591fa3e028032e6dce56620a20e932e35667e8d8; original whoosh clean, no optional analysis models fetched |
| Real SFX adapter | Validated picture/cue/asset snapshot -> project-local config and explicit files -> plan -> speech-keyed mix/stems -> AAC -> decoded export | SOUND-04 verified edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e; no automatic cue snapping, destructive stem extraction or tonal fitting. Origin metadata distinguishes generated files from upstream generic “library” labels |
| Revision/rights/failure contracts | Reject stale picture, changed assets, missing clearance/origin, duplicate IDs, nonfinite time, ambiguous audio preservation, double base/stems and existing output; bounded download/retry | SOUND-05 verified by 14 guard tests and actual short-video invocation; unsupported optional drawtext/rubberband paths remain reported |
| 12-second test film | Openverse CC0 pop + Earshot whoosh + local narration -> authored cues -> Real SFX -> 360 H.264 frames/AAC -> final metrics/ASR/visual frames | SOUND-06 technical pass: cue peaks +6.94ms/+8.31ms, voice-keyed SFX attenuation 5.96dB, −16.0 LUFS / −3.6dBTP. All narration words recovered; exact final AAC payload matches analyzed draft. Listening/taste approval remains unclaimed |
| Installed/distribution consumers | Standalone skill -> Codex/Claude aliases and separate Cursor copy; Visualizer video mode -> same self-contained refs/script -> catalog hashes | SOUND-07 13-file installed copies and ZIP byte-verified, 20/34 local links valid, schemas pass, 8 catalog tests, native catalog validation passes with existing metadata warnings; installed-skill reproduction also passes |

Local task artifacts live outside this public repository in the owning task's
`outputs/visualization-sound-e2e/`: verified-demo.mp4, editable storyboard/plan,
rights/provenance, separate effects/stems, reproduce.py and e2e-verification.json.
The final video SHA-256 is
`a17e45830c7063eaaf3c926babbe73635d51d8fea275932e6db9a8bb51e5a4bb`.
The audio ends at 11.908s, leaving 92ms within the intentional silent picture tail.
No private/runtime paths or third-party tool repositories are bundled in the skill.
Openverse is a remote API client, not a locally hosted service. Native agent skill
selection on other hosts, optional model analysis and subjective listening are not
established by these checks. No release, push or duplicate submission was performed.

## 2026-10-29 sound-design guidance update (local, unreleased)

Scope: human-authorized visualization-videos sound pass and verified optional tools;
no renderer changes, tool installation, release or marketplace action. The installed
standalone skill, shared archive and Visualizer video consumer carry the same sound
references. Existing publication receipts still describe their published revisions.

| Path/consumer | Trace and check | Result/limit |
| --- | --- | --- |
| visualization-videos SKILL.md / Visualizer references/video.md | Audio route -> sound-design.md -> sound-tools.md -> original timeline/assets/mixer -> encoded export | Connected local reference links: 15 standalone, 29 Visualizer; no broken targets |
| sound-design.md | Cues with intent/quiet decisions -> cleared assets or recipes -> processed audible anchors -> speech-safe mix -> mux -> measured/listening review | Manual scenario review: silent brief, 2.000 s cue minus .320 s peak, missing tools/rights, no clean stems, narration masking and unjustified score-driven density; no rendered efficacy test claimed |
| sound-tools.md | Openverse official API/terms; Clipwing source edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e; Earshot source 591fa3e028032e6dce56620a20e932e35667e8d8 / 0.4.0 | Docs/source verified; API query timed out; external tools not installed/executed. Asset rights, provisioned environment and final listening remain task-specific |
| Installed copies / standalone archive | Canonical skill -> existing Codex/Claude symlinks; separate Cursor copy refreshed; ZIP -> byte comparison with source | 10 installed files hash-verified across two existing folders; 11-file ZIP round-trip verified, no caches |
| Collection integration | Video reference -> self-contained sound references -> release.json hashes | Both skill schemas pass; 8 catalog tests pass; generated catalogs/hashes pass --check. No new version/release/native activation claim |

The optional tools complement existing project mechanics. Real SFX voice-safe and
music-led duck flags have different directions; arbitrary combined tracks cannot be
assumed cleanly separable. Earshot metering/model evidence is not taste, speech
transcription or licensing clearance. These limits are carried into the instructions.

Scope: adding future independently versioned plugins to the SigmaStudioz collection. Reviewed
2026-10-18. This record covers catalog tooling, not universal skill efficacy or an official listing.

| Module/path | Entry/consumers | Dependencies/effects | Evidence | Finding/status |
| --- | --- | --- | --- | --- |
| catalog.json | Maintainer -> build_catalogs.render | Plugin names, contained paths, owner and display label | Actual registry plus two-plugin test | COLL-01 fixed-and-verified: one inventory serves three hosts |
| tools/build_catalogs.py | CLI -> build -> render | Registry and four manifests per plugin -> three host catalogs and per-plugin release hashes | Six tests; actual --check and native Claude catalog validation | COLL-02 fixed-and-verified: preserve independent versions; reject duplicate names, traversal and native drift |
| Three generated catalogs | Claude / Cursor / Codex discovery | Contained ./plugins paths -> native/portable package -> skills | Registry equality checks and source containment; native Claude validation | COLL-03 verified file/schema integration; live store installation is a separate boundary |
| release.json | Maintainer verification | Each plugin version plus hashes of its files | Two-plugin test verifies versions 1.0.0 and 2.3.4 coexist | COLL-04 fixed-and-verified: avoid a forced shared release version |
| tests/test_catalogs.py | Standard-library unittest | Temporary independent plugin fixtures; read-only stale check | 6 tests pass, including no output on duplicate rejection | verified |
| README / CONTRIBUTING / SETUP | New user / maintainer | Select plugins, add entries, opt into native global instructions | Source/path review; no placeholder skill folders created | static-only user instructions; each new plugin needs its own efficacy checks |
| Repository publication | GitHub creation form -> public repository | Selected organization, name, visibility and license -> remote creation/upload | Public snapshot 6451d807f6c7f77e36ecf105af0237d5acf125f2; 26 files match reviewed bundle; native catalog validation and 6 tests pass in fresh clone | COLL-05 fixed-and-verified: MIT root/plugin notices, clean direct-install collection published; see ../publication.json |
| Initial DDD skill | Installed/native agent -> module changes | Global baseline, optional Claude hook, handoffs and checks | Cursor fresh coding 16/16 + 2/2; fresh Claude 1.0.5: 16/16 + 2/2 with one teammate; 21 guard tests | fixed-and-verified for the scoped native test; desktop/cloud/performance remain outside coverage |

Inventory: 8 review units, 8 accounted for. File/catalog checks and generated output are runtime
verified locally; user setup, official-store publication and every possible future plugin are not.
A maintainer adding a plugin must rerun catalog checks and verify that plugin's actual behavior.
Cycles are absent in the scoped flow: registry -> manifests -> catalogs/receipt; no reverse imports.

COLL-05 closure completed on 2026-10-18: MIT confirmed; public destination created; the clean
bundle and all native catalog source paths verified in a fresh public clone. The 26-file verified
snapshot is recorded in [the publication receipt](../docs/publication.json); this receipt and trace
closure are later documentation additions. No private session logs, global settings, credentials
or publisher machine paths were uploaded. Official store submissions remain a separate boundary.

Catalog-tool content revision: 2504ae7b2e3175effa18a4f21c08a091cb81b2525e97ac4cf8bb06592b86dea0 . Reopen evidence after relevant changes.

## 1.0.5 repair trace

| Module/path | Entry and effects | Evidence | Status |
| --- | --- | --- | --- |
| SKILL.md | Global routing -> original contract -> proposed brief -> worker and parent review | Core SHA in ../validation.json; full-body native child delivery before HANDOFF_JSON | fixed-and-verified: explicit injective identity and user budget precedence |
| guard_handoff.py | Native PreToolUse -> non-meta user budget -> pending/non-rejected dispatches -> handoff validation -> updated input | 21 subprocess tests; one real accepted teammate, one rejected incomplete attempt | fixed-and-verified; English explicit Use N syntax and available transcript boundary documented |
| Native consumer | Isolated worker -> parent copy/integration -> API/worker billing facade -> store/read/retry/error outcomes | 20 parent tests; 16 external feature checks; 2 original regressions | fixed-and-verified in the dependency-free fixture |
| Installed package docs | Plugin cache README -> hosted setup/privacy/validation links | Absolute repository links replace paths outside a cached plugin folder | fixed-and-verified static link/path inspection; publisher portal scans remain separate |

These additions close the observed identity-collision and excess-teammate findings for this native
run. Budget wording that cannot be recognized and unavailable native history remain coordinator
responsibilities. No transcript data is sent to a publisher service by the helper.

## 1.0.6 branding trace

The human requested Principal Driven Domain Design as the public name. Keep the package and
skill ID `domain-driven-design` for compatibility. Trace: reviewed title/UI metadata -> builder ->
portable/native manifests -> generated catalogs/release hashes -> installed aliases and local
plugin -> repository docs and directory scan. Instruction body after the H1 and optional helper
are unchanged from the tested 1.0.5 baseline. Preserve original native evidence and hashes.
Verify the 597-line folder limit, full baseline delivery before handoff, native manifest validation,
catalog drift and every published file. Directory approval and platform-derived labels remain
external; do not claim that a metadata update establishes a live listing.

## 1.1.0 user-installed instruction update

The instruction body now adds cross-module edge checks, staged-snapshot and concurrent-writer
review, candidate disproof, and early orientation versus final acceptance gates.

| Cluster | Edges checked | Evidence and limits |
| --- | --- | --- |
| Instruction delivery | Consumer, contract, registration | Stable skill ID and path; updated SKILL.md exactly matches user-installed source; full-body guard delivery unchanged; existing 21 guard tests pass |
| Distribution | Contract, back-compat, snapshot | Four manifests agree on 1.1.0; registry and three catalogs retain stable IDs; release inventory and ZIP byte hashes match; other plugins unchanged |
| Documentation | Contract, headroom | README reports 567 instruction lines / 666 skill-folder lines; earlier 597-line and native efficacy receipts remain historical, not relabeled |

No new production module, periodic task, UI component, discriminator, storage writer or persisted
key was introduced, so cadence, mount and data-migration edges have no changed runtime path.
The helper and UI metadata remain byte-identical. No fresh native-agent efficacy run was made
for 1.1.0; packaging checks do not establish instruction adherence. Reviewer activation and
blocked uploader eligibility remain external boundaries, not confirmed publication.

## Engineering Spikes 1.0.0 addition

Scope: one new, independent instruction/template plugin; no production runtime helper or global
configuration change. The 13 design gaps and scenario boundaries are recorded in
[Engineering Spikes validation](../docs/engineering-spikes-validation.md).

| Cluster | Forward / backward edges | Candidate findings and closure |
| --- | --- | --- |
| Instruction consumption | Relevant spike request -> modes -> evidence/decision -> two audience templates -> delivery reference | SP-01–12 covered; negative/blocked outcomes and recommendation versus approval explicit |
| Format delivery | Templates -> HTML artifacts -> rendered copy -> target editor | Six-column identity table replaced; Mermaid native-rendering assumption rejected; actual Confluence paste remains unverified |
| Distribution | catalog.json -> portable/native manifests -> three host catalogs -> skill/resources -> release hashes -> ZIP | SP-13; stable independent ID/version and contained paths; exact inventory checked at release preparation |
| Discovery and documentation | README install ID -> registry name -> plugin skill path -> UI metadata | No alwaysApply global rule, executable helper or forced activation; existing plugin versions/inventories preserved |

Four clusters inventoried and accounted for. No runtime storage writer, recurring process, API or
UI mount was introduced; cadence, migration and production rollback edges have no changed code.
Research access, actual agent adherence, editor paste and native directory activation remain
external/unverified boundaries. Authored scenarios and package checks do not close those claims.

## 1.2.0 final local update

Scope: publish the user-approved five-file skill snapshot, four compatible plugin manifests,
and matching setup/release documentation. No delegation, global-settings change or new runtime
service is authorized by this release task. Existing privacy, icons, demos and other plugins stay
outside the changed capability.

| Cluster | Connected paths and edge evidence | Outcome and limits |
| --- | --- | --- |
| Instruction/reference delivery | Stable skill ID -> SKILL.md routing -> references/architecture.md sections; complete reference included in release inventory | Exact local-source bytes retained; linked files/anchors checked. Tracker/evidence retention, cadence and verification guidance updated. No fresh native-agent adherence run. |
| Optional guard | Documented SETUP PreToolUse command -> guard input -> coding workspace -> native user history and cumulative budget -> handoff/isolation/baseline validation -> compact idempotent updated prompt | 51 packaged subprocess regressions pass, including malformed input/history, repeated caps, quoted/negated examples, pending/rejected/resumed calls and different-workspace declarations. Caller permissions, real isolation authority, unsupported natural language and host resume identity validation remain external responsibilities. |
| Regression ownership | tests/test_handoff_guard.py loads the packaged test class; packaged tests launch the adjacent guard with isolated fixtures | One maintained 51-test contract replaces obsolete full-baseline/reset-on-repeated-cap expectations. Repository discovery runs 70 tests successfully without launching agents or project jobs. |
| Distribution | Portable/native version1.2.0 manifests -> existing catalog generator -> three host catalogs and release.json -> ZIP inventory | Stable package/skill IDs, UI metadata and other plugin bytes preserved. Source/copy/release hashes and staged snapshot checked; independent marketplace activation remains outside local package proof. |
| Setup/documentation | README and SETUP consumers -> compact reminder, cumulative limits and explicit isolation object | Present-tense instructions describe1.2.0. Historical1.0.5 full-body guard and coding efficacy remain identified as historical; no new efficacy or universal-host guarantee. |

Consumer, contract, registration, default/back-compat, snapshot, concurrent-writer and relevant
headroom edges are covered by the named source, link, manifest, fixture and artifact checks.
Cadence changes are instruction guidance only; no scheduler runs in this plugin. Mount,
discriminator and persisted-data migration edges have no changed production implementation.
The user confirmed the local pass complete; the source is copied into an isolated release branch
and rechecked by content hashes before committing. No live writer is swept into the release.
The source entrypoint is405lines; its complete five-file folder is1348lines, including313lines of
conditional architecture guidance and406lines of guard regressions. Earlier size caps/receipts
are historical and do not describe this explicitly requested source snapshot.

Candidate disproof: the guard's smaller output and cumulative repeated cap are intended new
contracts, not regressions to repair back to old behavior. The existing root tests that required
full-body injection or reset-on-every-cap were superseded by the shipped contract tests. Multiple
semantic decision sites and legitimate runtime loops are no longer automatically classified as
bugs. No confirmed in-scope package defect remains after the listed checks. Actual provider review,
remote/cloud loading, model adherence and production runtime behavior remain unverified boundaries.

Final pre-publication revision also adds repository ownership and operational-artifact guidance in
SKILL.md and its architecture reference. Existing reference/anchor and package inventory checks
cover this prose change; guard source/configuration/tests are byte-identical to the51-test pass.

## 1.3.0 project-record convention and migration

Scope: `.principal-ddd/` discovery, one owning source of task truth, and authorized record
migrations. No application source, production configuration, scheduler, agent hook or runtime
behavior changed. The optional guard, its51tests and UI metadata remain byte-identical to1.2.0.

| Cluster | Connected paths and checked edges | Evidence / limits |
| --- | --- | --- |
| Instruction discovery | Global baseline -> owning root -> `.principal-ddd/index.md` -> existing tracker or DDD ledger; SKILL routes conditional migration detail | New project-record reference is packaged; existing trackers keep authority; no empty scaffolds, duplicate status or implicit cross-project sweep. Static behavioral scenarios checked; native model adherence not rerun. |
| Data migration | Named original ledger -> rebased relative links -> new canonical ledger -> legacy forwarding path/anchors; owning index -> migration receipt | Exact original bytes reconstruct from reversible link edits; source/destination hashes, heading preservation and unchanged target identities checked. Conflict fixture refuses an occupied destination. Pinned mode preserves original bytes. |
| Active consumers | Existing audit/evidence writer paths -> original authority; new index -> that same record | Pinned records are explicitly linked rather than relocated. Existing evidence/operational tools stay in place; no jobs or deployments triggered. |
| Distribution | Four1.3.0manifests -> current catalog generator -> three host catalogs/release inventory -> complete ZIP | Other plugin bytes, guard, tests and UI unchanged. Catalog, skill/link, native validation and package integrity checks apply to this revision; directory activation remains provider-owned. |

Candidate disproof: hiding a folder does not establish access control or build exclusion; globally
ignoring it would lose durable findings. Moving an established tracker would fork task authority.
An old-path forwarding document is insufficient for a parser/appender, so uncertain writers stay
pinned. Paths without DDD data get no directory. Historical evidence keeps its original identity.

Migration receipt `.principal-ddd/migration.json` records the exact pre-append move identity;
this section is newer canonical work, so hash-gated rollback must reconcile it rather than
overwriting it. Public product/architecture docs remain in their normal documentation locations.
No fresh agent efficacy, marketplace publication, production or universal host guarantee is implied.

## UI Foundation Reuse 1.0.0 and Visualizer 1.2.0

Scope: add one independently versioned UI Foundation Reuse plugin; update the existing
Visualizer identity with the current local visualization-videos workflow. Existing interactive,
data and R3F entry points, icons and demonstration media remain present.

| Cluster | Connected paths and checked edges | Evidence / limits |
| --- | --- | --- |
| UI reuse | Skill -> setup -> checksum manifest -> staging helper -> contained runtime archive -> public exports/types | Runtime0.5.0, 74 public export targets; exact installed-source comparison, safe archive inventory, repeated staging, conflict preservation and symlink escape tests. Source/license and CC BY geometry notices retained. |
| Visualizer video | Existing SKILL -> video routing -> art direction/storyboard/motion/shaders -> renderer -> captions/poster/FFmpeg export | Latest local helper and four references preserved; existing manual R3F frame/export guidance linked. Nine renderer regressions include real encoding, audio and full decode. Explicit scene clock is required; scene helpers do not imply arbitrary frame export. |
| Distribution | Unique catalog entry -> four plugin manifests -> three generated host catalogs -> release inventory -> separate ZIPs | Catalog duplicate/path/version tests and Claude native validation pass. Cursor schemas and contained Markdown references checked. Other plugin bytes and existing media are unchanged. |

83 repository tests passed using the bundled Python with Pillow. Skill metadata validation passes
for both packaged skills. These checks prove package and helper behavior; no fresh native-agent
efficacy or provider marketplace approval is inferred. Publication receipts remain in the owning
release tracker, separate from provider decisions.

User-requested upgrade film: existing Visualizer demo -> additional Light takes form
player -> downloadable MP4/VTT/poster -> complete editable source -> public runtime
imports -> app-owned timeline/capture adapter. Original film retained. Supplied archive
is safe and checksum-consistent; full decode/metadata and six distributed frames checked.
The original production-run claims remain identified as historical source documentation.

## Outcome review 1.0.0 and maintained skill synchronization

Scope: add Does It Make Sense?1.0.0; refresh UI Foundation Reuse to1.1.0 with the
maintained0.7.0 runtime; update Visualizer to1.2.1 with current feedback/learning guidance.
Base collection:4d691cf. DDD1.3.0, Engineering Spikes1.0.0 and Video Analysis1.0.0
release inventories remain byte-identical to that base. No application code, demos,
external marketplace submissions or publisher agreements are changed by this branch.

| Cluster | Trace and candidate disproof | Evidence / limits |
| --- | --- | --- |
| Outcome assessment | Original problem -> actual build/entry point -> state/consumer -> terminal result -> evidence -> bounded refinement. Backward component-purpose trace; defects, required gaps, optional refinements and missing proof separated. | Packaged instructions and metadata exactly match the installed source. Authored scenario review covers satisfied goals/no change, incomplete criteria, asynchronous completion, unavailable runtime proof and goal expansion requiring a decision. No fresh independent-agent efficacy claim. |
| Outcome discovery | One registry identity -> four plugin manifests -> three generated catalogs -> complete contained skill, UI metadata, original SVG and MIT notice. | Skill validation, JSON/SVG parse and contained Markdown links pass. No executable helper or hard dependency added. Repository distribution does not establish official native approval. |
| Reuse payload | Maintained installed skill -> public copy preserving author byline -> checksum metadata -> runtime archive -> public export targets -> app-local staging helper. | SHA-256 d08c4e0b447bade19f7ea77d5bf138b7e0976cd7da3d947385dc78fda96bfe2c; runtime0.7.0,2431 regular contained files,85 export entries. Existing archive/export, repeated staging, conflict preservation and symlink escape tests pass. Consumer applications remain pinned; native/visual rendering is not newly verified. |
| Visual feedback | Existing visualizer entry -> video reference -> conditional learning reference -> project feedback -> bounded supported reusable lesson. | Local video entry adapted only for its reference location; manual R3F export guidance retained. Existing interactive/data/R3F routes, renderer and demos preserved. Current request overrides past preferences; saved notes do not train a model. |
| Snapshot and distribution | Four independently versioned manifests -> catalog generator -> release hashes -> Git branch snapshot. | Catalog --check and complete repository suite83tests pass. A first run encountered three10-second subprocess timeouts in unchanged DDD tests; the focused guard suite51tests and subsequent complete83-test run both passed. Claude native validation passes with12 nonblocking icon/documentationUrl compatibility-field warnings. |

All five clusters are accounted for. Consumer, contract, registration, snapshot and
source-copy freshness are checked; no scheduler, persistence schema or production handler
changed, so cadence/migration/mount checks have no changed runtime path. A local video-only
skill is not a replacement for the broader published Visualizer: preserve its stable identity
and add only its current video guidance. Local shared discovery paths are not public package
content. Official provider activation, live user effectiveness and model adherence remain
unverified and require their own evidence. This branch does not close pending review cases.


## Published-identity update — November 11

Scope: isolate the latest five maintained updates on the November 1 public base
35e9eeadc8197347cf80f825d45e5febde0f67cd; preserve exactly six catalog identities and
Engineering Spikes' inventory. New plugin additions and their commit history are excluded.

| Cluster | Connected-path trace | Evidence / limit |
| --- | --- | --- |
| Discovery and packages | Six registry entries → portable and host manifests → generated catalogs/release hashes → complete plugin ZIPs | Catalog generation/check and native CLI validation pass; package and repository link/version tests pass. Native provider review remains separate. |
| DDD and outcome review | Existing entrypoints → handoff evidence references / requester authorization → unchanged guard and outcome consumers | Included in 139 collection tests, no skips. No fresh agent-efficacy claim. |
| Visualizer | Existing root routes → timed spec, motion/renderer references → media-in-3D CLI and its optional dependencies → export/review | Distributed adapter, renderer and sound regressions included in collection gate. Optional external model/render providers not exercised. |
| UI Foundation | Skill → bundle metadata/checksum → staging helper → bundled 0.11.0 exports/source/types and notices | Archive integrity, every public export target, idempotent staging and conflicting archive/symlink rejection verified. No agent install performed. |
| Snapshot boundary | Frozen selected plugin folders → generated per-file inventories → staged commit → release artifacts | All six folders exactly match the selected local source snapshot; Engineering Spikes exactly matches the public base. Each ZIP is re-read against release.json. |

Checks: `python3 -B -m unittest discover -s tests` — 139 passed in 14.446s, no skips;
`python3 tools/build_catalogs.py --check` — four generated files verified;
`claude plugin validate .` — passed, four nonblocking install-line suggestions;
`git diff --check` — passed. Cadence, database persistence and app mounts are not changed.
No tests or implementation for held-back plugins are included. Provider update outcomes belong
to the existing marketplace receipt, with their actual observation times preserved.

## Follow-up to the November 11 existing-skill release (local)

On top of aa78e30: ui-foundation-reuse 1.2.1 (critique loop in the skill; bundle rebuilt from ui-foundation 2530792),
video-analysis README "Python 3.10+", docs/visual-skills-validation.md spacing, catalog builder skips tool folders
(.venv, caches) with a test, .venv ignored, tools/hooks/pre-push with its PUBLISHING note. New plugins stay on the
local `new-plugins` branch. Checks: unittest discover OK; build_catalogs --check passes.

## Tony Stark and maintained-skill release — November 12

Authorized scope: six existing public plugin identities plus what-if-tony-stark-built-this.
Start from public 9593865; freeze selected development folders, preserve newer public UI
1.2.1, and integrate the earlier isolated Visualizer sound-runtime fixes as 1.4.3.
The original development checkout and other local skills are not modified or published.

| Cluster | Entry, consumers and effects | Verification and limits |
| --- | --- | --- |
| Discovery and package | catalog.json → seven portable/Claude/Cursor/Codex manifests → generated catalogs/release.json → complete plugin ZIPs | Validate identity/version/author/link/hash contracts; native review and index activation remain external. |
| Tony Stark guidance | host discovery → SKILL.md → invention-methods and optional scoped references → proposal or authorized working slice | Runtime guidance has no required service, hook or telemetry. Optional evaluation CLIs remain outside skills/; deterministic harness tests exercise matched inputs, isolation, graders and fixture failure paths. Fresh model trials are not run or claimed. |
| DDD guidance | SKILL.md → handoffs → observed batch coordination cases → actor/scope/revision checks | Preserve guard implementation and caller contract. New prose has static link/consistency coverage, not universal host adherence proof. |
| Visualizer sound | sound_design.py runtime/get/fetch/probe/mix → explicitly provisioned local tools → bounded audio and provenance | Regression tests cover child-secret isolation, anonymous proxy boundary, invalid output/code/playlist refusal and valid WAV provenance. Live providers and fresh full Earshot mixes remain outside this release check. |
| Unchanged/public reuse | public UI1.2.1 bundle → staging helper and export checks; Video/Sense/Engineering existing entrypoints | Preserve public UI inventory and earlier release identities; no global skill installation or application changes. |

Consumer, contract, registration and snapshot edges are checked by the selected tests and
release inventory verification. No app mount, schema migration or scheduled task changes;
mount/back-compat/cadence edges are not applicable. Final gate and exact revision results
are recorded below after execution. Release artifacts belong to this release checkout.

Collection gate: `python3 -B -m unittest discover -s tests` — 162 passed in 25.028s,
no skips. Native `claude plugin validate .` passed with four advisory install-line
suggestions. Initial diff check found a trailing blank line in the new Visualizer
README section; normalized before final catalog/package hashing. No live model
evaluation, provider credential flow, native publication or installation was run.

Release scope checks: exactly seven registry entries/folders, no held-back plugin files or
history; UI1.2.1, Video1.0.1, Sense1.0.2 and Engineering1.0.0 inventories match public
9593865 exactly. Four complete ZIPs are re-read against release.json, including each
file hash. Extracted Visualizer ZIP: 23 sound tests pass in 0.288s, no skips.
Tony Stark ships reusable protocols, fixtures and summarized results; raw local
evaluation-session archives are excluded. The source development folder is untouched.

## Tony Stark 2.1.0 and App Retention 1.1.0 release — November 13

Scope: start from public e9ce3d0, freeze only these two development plugins and
their Tony harness tests. Preserve the six established public plugin inventories.
Exactly eight registry identities; all other development plugins and history remain private.

| Cluster | Connected path | Evidence and boundary |
| --- | --- | --- |
| Discovery | catalog.json → portable and three host manifests → generated catalogs and release hashes → plugin ZIPs | Identity/version/author, contained paths, links, licenses and exact inventory checks. Official directory approval remains external. |
| Tony comparison | SKILL.md → comparison-runner reference and example manifest → compare_designs CLI → contained source validation and identities → worker subprocess → exact JSON correctness, separate timing/allocation trials → conservative decision → exclusive report publication | Tests cover incorrect variants, nonfinite/bool values, escapes, timeouts/crashes, memory caps, input changes, sibling imports, process cleanup, concurrent report writer and ties. Executes inspected authorized local code; process separation is not a security sandbox. No model/API trial rerun or efficacy claim. |
| Optional evaluation | README → frozen protocols/results → matched trial preparation, private evaluator checks and synthetic fixtures | The sequencing fixture retains its source hash and reference copy; its source plugin is deliberately absent. The public test now verifies frozen provenance and exclusion instead of requiring a held-back plugin. Catalog fixture still matches the included maintained tool. No raw sessions/archives ship. |
| App Retention | host discovery → SKILL.md → patterns/distribution references → product-specific implementation handoff | Guidance only, no runtime service/helper. Frontmatter, reference resolution, manifest consistency and package inventory checked; no product efficacy or native activation inferred. |

Consumer, contract, registration, default, snapshot and concurrent-writer edges are
covered by runtime/contract tests and release inventory review. No application mount,
schema migration or recurring task cadence changes. The original development tree is
read-only for this task; release edits and evidence belong to this isolated checkout.

Final behavior gate: 193 collection tests passed in 37.161s, no skips. Extracted
Tony ZIP: all 25 comparison-runner tests passed in 11.342s, no skips. Both skill
metadata validators passed with isolated PyYAML 6.0.3; native validator passed
with five advisory README installation suggestions. Final diff review normalized
one App Retention trailing blank line before regenerating its inventory and ZIP.

### Requested creative title: Returncraft

App Retention 1.1.0 was already published when the user requested a creative name.
Rename display metadata, README and skill title to Returncraft in 1.1.1, retaining
`app-retention` as the stable plugin/skill identifier. No runtime behavior changes,
new identity, or edits to the other seven plugins; historical 1.1.0 assets remain.
Trace: catalog → four native/portable display fields → skill UI metadata/title →
README and existing installation identifier. Rebuild release hashes and verify
frontmatter, independent versions, native catalogs and artifact inventory.

### Visualizer 1.4.5: data-city and explainer-control recipes

Two recipes held for the owner's approval, added to existing references (no new files): a data
city in `references/data.md` and explainer controls (cutaway, camera-shot hotkeys, rewind to a
beat, pinned notes) in `references/interactive.md`. Each was built first as a small React Three
Fiber demo outside the repository and checked in headless Chromium (React 18, Three.js 0.160,
R3F 8): three browser tests covering height/value proportion, rejected and no-data records,
picking by stable id, plan view, beat jumps, the rewind grace rule, seek determinism, cutaway,
shot keys with and without reduced motion, a note following a moving part, and the typing guard.
Two defects found in the demos shaped the text: a note anchored to a fixed point drifted off a
moving part, and notes pointed at parts hidden by the casing. Demo sources and screenshots are
not distributed with the skill. Trace: SKILL.md routing rows → data.md / interactive.md (unchanged
links) → React Three Fiber reference for capture of DOM notes. Checks on this branch:
`build_catalogs.py --check` verified, unittest discover 193 OK, `claude plugin validate` passed
for the plugin and the marketplace. Unverified: other React/Three/R3F versions, real GPUs, touch
input, screen readers, and whether an agent applies the recipes unprompted.
First prepared as 1.4.4; renumbered to 1.4.5 and re-applied on top of main after main published
its own 1.4.4 (credential-free tool environments) while this work was in progress.

### Visualizer 1.4.6: both demo films re-cut

The owner asked for the repository's Visualizer videos to show the latest work, and chose to re-cut
both films. No skill instructions change; the version moves because the plugin README does.
`assets/visualizer-r3f-demo.*` (React Three Fiber, 36 s) now shows the data-city recipe and the
explainer controls. `assets/visualizer-demo.*` (Three.js, 32 s) now shows picture on a beat grid
measured from the final mix, motion asked for by name and a four-beat looping asset. Each was
built from its existing source ZIP with the existing manual-frame export, and its poster, SRT,
VTT, validation and source ZIP were regenerated. `visual-skills-demo-source.zip` changes because
it holds the Three.js film's source; every Video Analysis file inside it is byte-identical
(`exports/video-analysis.mp4` 63ef965d…, `audio/video-analysis.wav` 078b3826…). The UI Foundation
film is untouched.

Trace per film: timeline (scenes, events, cues) → pure models → scene and in-picture type → frame
export at explicit times → encoder → MP4 → verifier (frame count, full decode, loudness, distinct
neighbouring frames; for the Three.js film also loop closure and the beat-map hash). One
independent critic, given frames and a brief only, found five material defects (a note pointing at
a hidden part, an install command drawn with one dash, list highlighting that lagged the action, a
follow-through that happened before its scene, pulsing rings too thin to see) and about two dozen
minor ones; all five and most minor ones were fixed and both films re-exported. The check after the
fixes was the author's own on decoded frames, not a second independent round. Effects were
measured against the music stem and key-press clicks raised about 10 dB.

Results: R3F 36.0 s, 2,160 frames, 10.26 MB → 6.94 MB, −15.36 LUFS, −1.63 dBTP. Three.js 32.0 s,
1,920 frames, 5.39 MB → 5.05 MB, −16.22 LUFS, −1.46 dBTP; frames one loop apart differ by 0.28
luma levels against 4.77 a quarter-loop apart; fitted 99.997 BPM, mean beat offset −6.1 ms, largest
26 ms. Both sampled with the video-analysis sampler (23 frames each at decoded timestamps); a
local transcription returned only a stock phrase on the music, consistent with no speech.
One R3F export was discarded because the canvas was resized mid-export; the exporter now holds
the export size.

Open: the README players are GitHub upload URLs, so the plugin README still plays the first R3F
cut until the owner uploads the new MP4 and replaces the URL. Unverified: listening review,
browsers other than headless Chromium on Apple M1 Max, word-level speech timing (there is no
narration), and whether either film changes how an agent uses the skill.

### Visualizer 1.4.7: baked-lighting reference and Mirror ink look

Gap: no visualizer reference covered lightmaps, baked reflections or cheap light shafts (a search
for those terms found only unrelated uses of "bake"). Added `references/baked-lighting.md`, linked
from the SKILL.md routing table and from the React Three Fiber reference, and one row in the
art-direction look presets. The source was a creator's video about browser 3D demos; his cost
figures are his claims and his prompts were not used. No Blender bake steps exist in a published
companion skill to link, so the reference carries its own.

Built first as a demo outside the repository: a Blender 5.2.3 script that builds a small room, bakes
a 1024 px lighting-only lightmap to a second UV set, exports GLB, an equirectangular reflection
source and a Cycles reference frame; and a React Three Fiber page (Three.js 0.186, R3F 9, Drei 10)
with baked, real-time and accumulative-shadow modes, measured in headless Chromium on an Apple M1
Max. Three defects found on the way are now rules in the reference: a scene-wide environment map
lit the room a second time; the bake image must be non-colour data or the saved file is
display-encoded (the page read 30-130 % too bright while Blender's own preview looked right); and
an EXR's rows ran the other way up from a Radiance HDR's. Result: the baked page differs from the
Cycles reference by a mean of 3.6 of 255 per channel (regions within 3-9 % in linear light at
lightMapIntensity pi) against 21.0 for two shadow-casting point lights; 7 draw calls and about
0.7 ms a frame against 57 and 2-3 ms. Mirror ink: three seeds or times rendered with zero
left-right difference, under 1 % mid-tones and a white border.

Not verified: Drei's AccumulativeShadows in a suitable open scene (two configurations in the
enclosed room rendered the floor dark, and the reference says so); other Blender, Three.js or GPU
combinations; a lightmap seen up close or from outside the baked camera range; phones.
Version note: rebased onto main after the 1.4.6 demo-film re-cut merged; checks re-run on the
rebased content.

### Visualizer 1.4.9: script hardening from a code review

Source: a read-only review of the three scripts (2026-11-14). Gaps and fixes:

- `sound_design.get()` enforced HTTPS and no credentials on the first URL only; Python's default
  redirect handler follows to `http://` (checked directly against the handler). A redirect handler
  now applies the same rule to every hop.
- `sound_design.runtime()` compared `HEAD` and tracked changes, so an untracked module in a pinned
  checkout passed. It now requires an empty `git status --porcelain --untracked-files=all` and
  names up to five offending paths. The installed Earshot and Real SFX checkouts on this host
  report zero entries, so the stricter check does not break the working setup here.
- `media_in_3d.py` passed `--source`, `--matte` and `--audio` to FFmpeg without a protocol
  whitelist, unlike `sound_design.py`, and had no top-level error handling. Inputs now use
  `-protocol_whitelist file,pipe` and failures print one line.
- `render.captions()` wrote caption text verbatim; a blank line or `-->` inside it broke the cue.

Checks: 48 script tests (8 new); a real `media_in_3d.py` run (2 s test source, 6 s film at
720x1280) completed and passed its own decode and frame-count checks; an ffconcat playlist
pointing at an HTTPS URL and a missing input each exit 1 with one line. Two suspected slow paths
were measured and left alone: `render.score()` (1.08 s for 20 s of audio with 10 scenes) and the
point renderer (0.55 s a frame at 1080x1920).
After the first commit an automated security check asked for the remaining gap to be closed: a
local playlist could still name other local files. Inputs now also carry a container allowlist
(`mov,matroska,webm,avi,mpegts,mpeg,gif,wav`), so the concat and HLS demuxers cannot be chosen.
A local ffconcat file naming a local video is refused; MP4, MKV and WebM sources still probe.
Not verified: Windows, a live redirect from a real server, and containers outside the allowlist
(they are refused with a one-line error).

### Visualizer 1.5.0: render comparison tool and verified accumulative shadows

Gap: the baked-lighting reference told agents to compare a page with the offline render, but the
comparison had been done by hand, and its lighter path (`AccumulativeShadows`) was marked
unverified. Added `scripts/compare_render.py` (NumPy and Pillow, no network) with 10 tests. It
refuses resized or transparent pictures, compares mean luminance per region in linear light,
judges near-black regions by screen difference, and exits 0, 1 (a region is off) or 2 (bad input).

Evidence: run on the earlier demo's own pictures it reproduces the hand figures (baked 3.62 of 255,
pass, regions 0.93 to 0.97; two point lights 20.97, fail; `lightMapIntensity` 1 59.48, fail).
Accumulative shadows were rebuilt on open ground (three objects, React Three Fiber 9, Drei 10,
Three.js 0.186, headless Chromium on Apple M1 Max) and measured with the tool against the same
frame without shadows: `RandomizedLight` at intensity 1 left open floor at 0.58; at pi, 1.00 in
three open regions, with the shadow beside the box at 0.48 (`alphaTest` 0.55), 0.30 (0.85) or 0.08
(`ambient` 0). So the earlier dark floor had two causes: the enclosed room and the light unit.
Not verified: other library versions or GPUs, phones, `temporal` accumulation, and the tool on
HDR or wide-gamut pictures (it reads 8-bit sRGB).

### UI Foundation Reuse 1.3.0: bundled runtime 0.13.0

The plugin copy still carried the 0.11.0 runtime and the skill guide from that release; the
library has since merged 0.12.0 and 0.13.0. `SKILL.md`, `assets/bundle.json` and
`assets/ui-foundation.tgz` are copied unchanged from ui-foundation main (91f059e, built there
with `npm run build` and verified with `check:skill`): 0.13.0, 103 export entries,
2,986 files. `references/`, `scripts/` and `LICENSE` were already identical; the
plugin-only `agents/` and `tests/` are untouched. Before this, the plugin's guide was
byte-identical to the library's at 2530792, which confirms the copy is a straight sync.
Not verified here: that 0.13.0 has been published to the private registry (this host cannot
read it, and no `v0.13.0` tag had appeared on the remote when this was prepared). The bundle
is self-contained and does not depend on the registry.

### UI Foundation Reuse 1.4.0: bundled runtime 0.13.2

The plugin carried 0.13.0; the library has since published 0.13.2 with the 3D product
configurator. `SKILL.md`, `assets/bundle.json` and `assets/ui-foundation.tgz` come from
ui-foundation at tag `v0.13.2` (6258d1e): 0.13.2, 104 export entries, 3,011 files.
`references/`, `scripts/` and `LICENSE` are identical there; plugin-only `agents/` and `tests/`
are untouched.

Version note: ui-foundation's committed `package.json` and bundle metadata at that tag still
read 0.13.0, because its pipeline sets the release version only at publish time. The bundle
here was therefore built from the tagged commit with the version set to 0.13.2, the same way
the pipeline does (`npm run build`, verified with `check:skill`). It was not downloaded from
the registry, so byte-identity with the published 0.13.2 package was not checked; the source
is the tagged commit's. The 0.13.1 note rests on the tag history: `v0.13.1` points at the
gesture-and-graphics merge.

### Visualizer 1.6.0: live floor-plan map recipe

Gap: no visualizer reference or ui-foundation export covered a 2D map synced with a walkable 3D
view (a search for minimap, floor plan and 2D/3D sync found none). Added the recipe to
`references/interactive.md`, reusing ui-foundation `/three` `Scene` as the host.

Evidence: a reference demo (React 19.3, Three.js 0.186, React Three Fiber 9.8, ui-foundation 0.13.2,
headless Chromium) passes 11 model tests and 40 browser checks at 1280x720, 900x700, 390x844 and
667x375, with reduced motion, the view offscreen and WebGL blocked. A read-only review found that
the plan was driven by the 3D frame loop and froze offscreen, blanked without WebGL, let keys stick
under Cmd, and accepted invalid layouts. The fixes are checked: run against the first demo, the
new checks fail. Two fresh agents, each given only the recipe, built versions for different
layouts; an independent checker passed 25 of 25 and 31 of 32 (the miss was a missing favicon).
The second retest also found walking driven by `useFrame`, which stopped the walk buttons offscreen;
that is fixed and checked. Also corrected the R3F Canvas `fallback` claim and stale 1.4.3 README
wording.

Not verified: real touch devices, real macOS key events (simulated), Safari and Firefox, and loss
and restore of a WebGL context mid-session.

Follow-up gap, released as 1.7.0 (PR #39 had merged at 58c61ad first): nothing covered a live, browser-only interior look; the recipe gave
grey boxes and baked lighting covers only the Blender path. Added `references/interior-finish.md`
(windows, surfaces, fitted furniture, light, post-processing, architectural plan, frame-time
measurement), linked from SKILL.md, the floor-plan recipe, baked lighting and verification. Evidence:
the finished demo passes 14 model tests and 41 browser checks; frame time 6.5 ms median at
1440x810 2x, 2.6 ms at 390x844, about 450 draw calls (headless Chromium, Apple M1 Max, vsync off;
9.9 ms before dropping transmission glass). A fresh agent given only the two recipes built a
working finished walkthrough of a new four-room layout; an independent hook-only checker passed it
34/34 (after two checker assumptions were corrected: the marker group held the view cone, and the
reduced-motion walk faced a table). Its 14 reported gaps were checked and fixed in the recipes:
removed soft shadows in three 0.186, rounded click coordinates, furniture inside wall faces, window
rules, one sun for opposite windows, one-axis fill light, splashback under windows, corner overlap,
unknown kinds, default facing, transmission cost, yaw drag rate. Also added tracing a plan image
and a luxury finish, checked on four real apartment plans (one level each; mezzanines unsupported).
Real furniture: 15 Poly Haven CC0 models (17 MB, user approved) loaded through ui-foundation `Model`
and fitted to footprints; 8 kept by look, 7 rejected as traditional. Found and fixed a fitting bug
(world-axis bounds) and a load-timeout bug in the demo; recorded both in the recipe. Live sun
shadows cost 92 ms/frame at 2x on the luxury plan; static shadows brought it to 13–16 ms (noisy,
busy machine). Released as 1.8.0 (PR #40 merged at 02c7213 first): two storeys (user-reported: "stairs are not working or going to the top floors"): the
model had one floor, so the lofts' stairs led nowhere. Added an upper level, walkable stairs and a
per-floor map; 13/13 model tests and a browser climb up and down in both lofts. Frame time for the
lofts was not measured reliably (machine load average 36–78 during the run). Gap for ui-foundation: `Model` has no fit-to-box, rotation or per-axis scale, so
every consumer writes the same wrapper; candidate export, not added here.
ui-foundation 0.13.2 has no environment, AO, tone-mapping or material exports, so the recipe uses
Drei and @react-three/postprocessing; those library gaps are recorded for ui-foundation, not fixed
here. Not verified: real phones, Safari, Firefox, long-session texture memory.

### UI Foundation Reuse 1.5.0: bundled runtime 0.14.0

The plugin carried 0.13.2; the library published 0.14.0 (tag `v0.14.0`, ade271a). `SKILL.md`,
`assets/bundle.json` and `assets/ui-foundation.tgz` are copied unchanged from that tag and
verified there with `check:skill`: 0.14.0, 104 export entries, 3,056 files. `references/`,
`scripts/` and `LICENSE` are identical; plugin-only `agents/` and `tests/` are untouched. This
time the tagged commit's `package.json` and bundle metadata already read 0.14.0, so no version
was set by hand. The registry lists 0.14.0 as `latest` (checked from a consuming project).
Byte-identity with the published package was not checked.

### Visualizer 1.9.0: interior finish on ui-foundation 0.14.0

Gap closed: ui-foundation 0.13.2 had no environment, tone curve or AO, so the recipe used Drei and
@react-three/postprocessing. 0.14.0 adds `Environment`, `Finish` and `PostEffects`; the reference
demo and the recipe now use them (Drei kept for `Sky` and `RoundedBox`). Evidence: same views
measured before and after (frame brightness and colourfulness within about 5% after tuning),
41/41 browser checks, 14 model and 13 two-storey tests. Found and recorded: the studio environment
needs intensity about 0.2 in interiors, GTAO halos at radius 0.5 / intensity 2, bloom haze at
strength 0.5. Remaining ui-foundation gaps: no anti-aliasing or vignette in `PostEffects`; `Model`
still has no fit-to-box or rotation. Frame time not re-measured reliably (load average 75–145).

Also in 1.9.0 (user-reported: "can't fit between a couch and the stairs"): wall collision padded
door jambs, so every doorway lost a wall thickness (0.7 m door -> 0.55 m clear for a 0.5 m walker);
and nothing checked on-foot reachability, so furniture sealed five rooms in three traced
apartments. Fixed the collision rule and the layouts, added a 5 cm grid flood-fill check; demo
tests now 19/19 two-storey and route tests, 14/14 model, 41/41 browser, and a keyboard walk through
the reported gap.
User-reported ("the stairs is inside the wall"): loft B's stair was traced 5 mm into the bedroom wall,
its glass side drew on the wall face, and automatic art was hung on the wall the stair runs along
(it ignored stairs). Fixed the trace, added a stair-clear-of-walls validation (tested), excluded
stair walls from art, and drew a wall-mounted rail on wall sides. 20/20 two-storey and route tests,
41/41 browser checks.

Independent critique loop (verification.md), run on request for the first time on this 3D work: 3
rounds, a fresh critic each, 19 frames per round across four traced apartments. Round 1: 22
defects; round 2: 21; round 3: 21. Confirmed and fixed: blank view on load, panelling floating over
the mezzanine (decoration ran to the room height on walls that stop at the mezzanine), dashed
mouldings (no anti-aliasing at DPR 1), door moulding z-fighting, stair fascia and glass, contact
shadows, kitchen sparkles, marble, art, furniture spacing, start views, labels, controls. Not
solved within the budget and recorded in the recipe: the stair head still reads as passing
through the mezzanine edge, mirrors reflect nothing (capture taken before the room loaded), loft
B toilet/vanity clearance, furniture spacing in loft B and three-bed, panelling edge light leaks,
rug border aliasing, the exterior. Linked the critique loop from interactive.md and
interior-finish.md. Browser checks 41/41, two-storey and route tests 20/20 after the fixes.

## DDD 1.5.0 — lessons from project records — November 19

Status: PR sigmastudioz/agent-skills#45 open from `ddd/project-lessons-1.5.0` (worktree `agent-skills-ddd-lessons`, base bf07b2f); installed locally, not merged.
Source: read-only review of .principal-ddd ledgers and session feedback notes in galaxytv, rehobe, ai-agent-assistant, agent-skills, ui-foundation, lizkela and smaller repos (agents skimmed the large ledgers; key claims spot-checked).
Changes: readback/gate/mode/transport edges and three traps (gap-tracing); claim→authoritative-target table, failing-gate and test-isolation rules (verification); unknown-as-state, reason codes, retry/hold/monitor-store rules, perf and security patterns (architecture §5, §7–9); new references/operations.md; records budget section (project-records); optional read-only `tools/records-budget/` checker with 7 tests; version 1.5.0.
Checks: `python3 -B -m unittest discover -s tests` 221 OK; `build_catalogs.py --check` 4 verified; `claude plugin validate .` passed. Guidance text sha256(SKILL+references) prefix 683e1df03e49. Skill folder text grew 963 → 1152 lines.
Checker survey (read-only, default budgets): quantum-watch-api 262.6 MiB over (56 files >1 MiB, ledger over); ui-foundation 269.4 MiB over (28 files); galaxy-tv-hub and ai-agent-assistant ledgers over 3,000 lines.
Install: `~/.agents/skills/domain-driven-design` (also linked from `~/.claude/skills`) re-pointed from the `agent-skills` checkout's skill folder to this worktree's; the unchanged handoff guard copied into its `scripts/` (kept untracked via info/exclude). Readback: installed guidance equals commit fc6ff8b; guard rejects an unbriefed coding delegation (exit 2) the same way the old path does. Rollback: point the link back to `agent-skills/plugins/domain-driven-design/skills/domain-driven-design`. `~/.cursor/plugins/local/domain-driven-design` is still 1.0.6 and was not touched.
Unverified: no fresh with/without-skill behavior trial. While the guard sits in the worktree, `tests/test_ddd_distribution.py` run there will flag `scripts/guard_handoff.py`.
Next: after #45 merges, point the link at a durable checkout of main (with the guard in `scripts/`) before removing this worktree.

## DDD 1.5.1 — announced follow-ups tracked — November 24

Status: branch `ddd/commitment-check-1.5.1` (worktree `agent-skills-ddd-1.5.1`, from 020a4e6 on origin/main 4a61117).
Finding (integration gap): follow-ups announced mid-task went missing from final reports; the 020a4e6 end-of-task audit alone could not see promises lost to context summaries or made by workers.
Change: record each announced follow-up in the plan or tracker when announced (SKILL.md); completion checklist reports each as done, dropped with its reason, or open, and requested work not done as not done (verification.md); workers report unfinished follow-ups (handoffs.md); observed case tests/observed-follow-up-commitments.md; version 1.5.1.
Unverified: the ddd-scope pressure scenario (with and without skill) has not been run.
Not included: the 600-line module rule edits left uncommitted in `agent-skills-main` (another session's work, Nov 22).

## UI Foundation Reuse 1.6.0 — bundled runtime 0.14.3 — November 24

Status: branch `ui-foundation-reuse-1.6.0` (worktree `agent-skills-uifr-1.6.0`, from origin/main 251a530).
Finding (integration gap): this copy was never in ui-foundation's sync list, so it stayed at 0.14.0
while the library shipped 0.14.1–0.14.2, and its SKILL.md never named WalkControls, useDeviceTilt,
ScrollPath or lensToFov. Tony's review also found the guide too long (821 lines, effect API inline)
with two sections after "Keep this guide current".
Change: SKILL.md, `references/effect-api.md`, bundle.json, ui-foundation.tgz and LICENSE copied
from ui-foundation `fix/release-0.14.3` commit 3c365ef (SKILL.md 258 lines); plugin 1.6.0 in all
four manifests and both READMEs; release.json regenerated. Before copying, this SKILL.md was byte
-identical to ui-foundation 4f45217's, so no copy-only edits were lost.
Checks: archive sha256 matches bundle.json (0.14.3, 3,106 files); `tools/build_catalogs.py --check`;
`tests/test_catalogs.py` (10 passed); `claude plugin validate .` passed.
Unverified: this bundle matches 0.14.3 as built from the library branch; if that PR changes before
merge, re-copy. Not published until the library PR merges and the owner agrees.

## ui-foundation-reuse 1.7.0: bundled runtime 0.15.0 (2026-12-03)

- Source: ui-foundation main 37b1bdc (PR #12 merge of 4b212ec), `skills/ui-foundation-reuse/`.
- Merged, not copied: this plugin's SKILL.md keeps its own prerequisite and data-handling sections and
  `references/capability-map.md` split (1.6.1–1.6.3). Brought over: map rows for `/core` cover colour
  and `/aura`; style rows hero-object dashboard, scroll product film, brand-system bento (library PR #10,
  never synced); `references/effect-api.md` (library is a superset); bundle.json + ui-foundation.tgz.
- Checks: `tools/build_catalogs.py` and `--check` (17 files), `tests/test_catalogs.py` (20 OK),
  `claude plugin validate .` passed (pre-existing follow-through README install-line warning).
- Unverified: plugin install from the marketplace after merge.

## ui-foundation-reuse 1.8.0: bundled runtime 0.16.0 (2026-12-03)

- Source: ui-foundation PR #11 head e7eced7 (merge of main 37b1bdc + 0.16.0 bump), `skills/ui-foundation-reuse/`.
  main is an ancestor, so the PR merge commit has the same tree.
- Merged into this plugin's layout: capability-map gains the `/glyph-skeleton` row and the `/particle-form`
  mask/pointer text; `references/effect-api.md`, bundle.json and ui-foundation.tgz copied (plugin copies
  were byte-identical to library 0.15.0 before the copy, so nothing plugin-only was overwritten).
- Unverified: plugin install from the marketplace after merge.
- Found while checking 1.8.0: `tests/test_ui_foundation_bundle.py` (README must state "N public export
  entries, M files" for the bundled version) was failing on main since 1.7.0, whose sync ran only the
  catalog tests. Fixed for 1.8.0 (106 exports, 3,176 files). Run the whole `tests/` set, not only
  test_catalogs, on future syncs.

## DDD 1.6.0: show the flow before the first edit (2026-12-25)

- Status: branch `skills/ddd-flow-first` from main 6bde814, not merged. The same rule is in the maintainer's installed copy.
- Finding: agents started editing without showing how the change connects. 0 of 6 baseline runs showed a flow.
- Change: SKILL.md section 1 gains the rule; it is shown through a tool call because long text written between tool
  calls reached the output as a one-line summary (0 of 14 runs under two wordings, then 11 of 11).
- Evidence: `plugins/domain-driven-design/skills/domain-driven-design/tests/flow-before-edit.md`.
- Unverified: Codex, Cursor, a large real project, planning-only work and delegated agents.

## Keep Improving 0.1.0: first publication (2026-12-25)

- Status: same branch as DDD 1.6.0. Until now the plugin existed only as untracked files on one machine.
- Gap fixed: the read-only setting on `lessons.md` is lost in a Git checkout, so `lessons_lock.py base` now restores it.
- Installing a newer version replaces `lessons.md`; users who have added lessons should back it up first.
- Unverified: marketplace install, Windows, and hosts other than Claude Code for `session_digest.py`.

## Keep Improving 0.1.1: private session digest (2026-12-25)

- Finding (automated security review, medium): `session_digest.py` wrote owner messages with default file permissions.
- Fix: every output is owner-only, common credential shapes are redacted, and SKILL.md uses a private temporary folder that is deleted afterwards.
- Limit: redaction is best effort; Windows permissions were not tested.

## Keep Improving 0.1.2: digest hardening (2026-12-25)

- Findings (automated security review, 2 medium): 0.1.1 followed a planted link or reused an already open file, and missed suffixed, JSON-quoted and password-only URL credentials.
- Fix: a new exclusive file is swapped into place; the credential patterns cover those shapes, with tests for each.
- Limit: redaction is still best effort; Windows was not tested.

## Keep Improving 0.1.3: lessons from later retros (2026-12-28)

- Change: `lessons.md` only. Two lessons added (L29, L30), the others extended with evidence and updated records; scripts and skill text unchanged.
- Base: the shared working copy still carried 0.1.0 manifests, so only its lessons were taken; the 0.1.1 and 0.1.2 fixes stay.
- Privacy: every new line was read, and the file scanned for names, paths, links, accounts and keys before publishing.
