# Release methods: what ships, and where to read it back

Part of [release-coordinator](../SKILL.md). Use it while filling the release map: find each unit's method
below, then confirm it against the project's own CI files, deploy scripts and release docs. A project
can use several methods at once (an API on a deploy branch, a web app that deploys from trunk, a
mobile app through a store). Each unit gets its own row in the map.

## Every action that ships

Treat each of these as a release action, under the same approval rules:

- moving a branch that deploys (a deploy branch, or a trunk that auto-deploys)
- merging a pull request into a branch that deploys
- pushing a tag that triggers a deploy or a publish
- running or resuming a deploy job, a manual pipeline step or a deploy command
- publishing to a package registry, a release page or an update feed
- submitting a build for store review, releasing it, or changing a phased rollout
- applying infrastructure (plan-and-apply tools, cluster manifests, GitOps repo changes)
- flipping a production feature flag or kill switch
- changing production config, secrets or environment, and restarting a service to pick them up
- running a production data migration or backfill
- publishing, scheduling or boosting a social post, blog post, newsletter, email campaign, press release,
  community post or store listing text

"Merging only touches the trunk, it deploys nothing" holds only when the map says the trunk
deploys nothing. Check the deploy triggers before you merge.

## Methods

| Method | What ships it | Read back from | Undo |
| --- | --- | --- | --- |
| Deploy branch (`production`, `release/*`, `live`) | Moving the branch | The build or commit id each host runs (version endpoint, release folder, platform dashboard), not the CI badge | Redeploy the previous build, or ship a revert forward. Never force-push the branch |
| Trunk auto-deploy (static hosts, PaaS, preview platforms) | Every merge to trunk | The platform's production deployment and its commit id; previews are not production | Promote the previous deployment, or revert forward |
| Tag release | Pushing a version tag | The deployed version, or the registry entry the tag produced | A new tag. Never move or delete a published tag |
| Package registry (npm, PyPI, crates, Maven, NuGet, gems, containers) | Publish. A patch on an older line publishes under that line's tag or channel, so it does not move `latest` | The registry itself: version, source commit, checksum, and which tag or channel points at it. Then a clean install of that exact version | Deprecate or yank, then ship a new patch. A version number can never be reused |
| Mobile app stores | Adding a build to an external test group, submitting for review, releasing, or changing a phased rollout. An upload only internal testers can install is a build step | The store console's build and version status per track; device-reported versions for a canary group | Halt the phased rollout and ship a new build. A released binary cannot be recalled |
| Desktop and CLI binaries (release pages, package managers, auto-update feeds) | Publishing the release or the feed entry | Release assets and their checksums, the update feed, the package manager's formula version | Pull the feed entry and publish a fixed version |
| Infrastructure as code | Apply | A fresh plan showing no changes, plus the resources' live state | Apply the previous revision; some changes (deletes, data) cannot be undone |
| Clusters and GitOps | Manifest change or sync | Sync status plus the running image digest on each workload, and rollout status | Revert the manifest and sync |
| Static sites and docs | Build and upload, then cache purge | The served page fetched past the cache, and its build id | Re-upload the previous build and purge again |
| Database migrations | Usually run inside another unit's deploy | The schema version table and the migration log | Often none. Ship additive changes before the code that needs them, and removals after |
| Feature flags | Flipping the flag in production | The flag service's live value for the production environment | Flip it back, which is also a release action |
| Models and data pipelines | Promotion in a model registry, or a pipeline deploy | The serving endpoint's reported model version, and the next run's output | Promote the previous version |
| Firmware and over-the-air updates | Staged rollout to device groups | Versions reported by devices in the first group | Halt the rollout. Assume a bad build can disable devices |
| Browser extensions and plugin stores | Submission and store review | The store listing's live version | A new submission |

## Content and announcement channels

Posts and messages are releases too, and usually the least reversible ones: a delete does not recall
notifications, emails already sent, screenshots or search caches.

| Channel | What ships it | Read back from | Undo |
| --- | --- | --- | --- |
| Social media posts and threads | Posting, or the moment a scheduled post fires | The public post URL, opened signed out: text, media, links and the right account | Delete or correct with a follow-up. Treat it as permanent |
| Blog, changelog, release notes, docs pages | Publishing, or the site build that includes them | The public page fetched past the cache | Unpublish or edit; feeds and email digests may already have sent it |
| Newsletters and email campaigns | Send, or the scheduled send time | The platform's sent status and recipient count, plus a seed inbox | None. Send a correction |
| Store listing text, screenshots, pricing | Submitting the listing change, then review | The live store page | A new submission |
| Press releases, partner or community announcements | Sending to the outlet or posting | The outlet's live page or the sent message | None |

For every content item, record the account or list it goes to, the final text and media (frozen at the
ask), the publish time with its time zone, any embargo, and the product release it depends on. Post about
a change only after that change is read back live. Content approval covers the exact text that was
approved; edits after the ask need a new one.

## Questions the map must answer for each unit

1. What exactly ships it (the trigger above), and who or what can perform that action today.
2. Which checks must pass, on which exact revision.
3. Where the live version is read from, and the command or page that shows it.
4. Whether the release line has to be merged back into trunk afterwards, and how to confirm both match.
5. How to undo it, and which parts cannot be undone.
6. What it depends on: units that must ship first (provider before consumer, schema before code,
   product before announcement) and config that must exist before boot.
7. Who approves, and where that approval has to be typed.

When an answer is not written down anywhere, record it as unknown in the map. Ask the owner only for
the ones that block the next release.
