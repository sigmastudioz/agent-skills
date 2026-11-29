# Data handling and local execution

## Application use

The skill gives implementation guidance. It declares no MCP server, hook, credential
field or automatic execution. The Claude manifest's `mcpServers` map is empty. Do not
read credentials from the user's environment, configuration files, browser or keychain,
or send credentials to a critic, package source or other service. No authentication
value is required to stage the bundled runtime.

The user-authorized command is:

```sh
node "<skill-directory>/scripts/stage-runtime.mjs" "<application-directory>"
```

[The staging helper](../scripts/stage-runtime.mjs) follows this complete data path:

| Input or operation | Source and effect |
| --- | --- |
| Application path | The sole command-line argument; resolved to a real directory. The helper checks that `package.json` exists; it does not read its contents. |
| Bundle metadata | Reads the bundled `assets/bundle.json` and requires the expected package and archive names. |
| Runtime bytes | Reads the bundled `assets/ui-foundation.tgz` and verifies its SHA-256 against the metadata. |
| Destination | Creates real `vendor/ui-foundation` directories inside the selected app; refuses symlink or non-directory vendor components. |
| Existing archive | If present, reads that local destination archive only to verify its checksum; refuses conflicting content or a symlink. |
| New archive | Writes the exact bundled bytes exclusively to `vendor/ui-foundation/ui-foundation.tgz`; does not extract or execute them. |
| Output | Prints the package, version, relative destination, checksum and a suggested next step. It does not print file contents or an authentication value. |

The helper has no network import, child process, environment-variable read or credential
store access. It installs nothing and does not change the app manifest or lockfile. Errors
set a failing exit status. Directory creation can precede a conflict error; a conflicting
archive is never overwritten. The helper runs with the host's ordinary file permissions,
not in a security sandbox; use only the application path authorized for the task.

Installing the local archive is a separate, user-authorized package-manager operation.
Peers may need that manager's normal network access and authentication; this skill does
not collect or forward those credentials. App code can intentionally load user-selected
image, model, video, frame or environment-map URLs through library effects. Those asset
requests go to the configured destinations under the app/browser's normal policies;
there is no SigmaStudioz collection endpoint or automatic telemetry. The app owns asset
permissions, CORS, privacy disclosure and any authentication it separately implements.

## Offline archive and review

The unchanged runtime 0.14.3 archive contains built CJS/ESM, declarations, original source
and license notices: 3,106 regular files and 104 public export entries. Its identity is
recorded in [bundle metadata](../assets/bundle.json). Inspect it locally with a tar tool
when needed; do not run bundled source merely to read it. An archive inspector's inability
to read this format is a review limitation, not evidence of a hidden download.

The complete archive remains bundled to preserve offline use. Expanding all its files
would exceed the directory's documented 512-file review threshold and would still contain
real executable code. No claim of directory clearance follows from these local checks;
organization eligibility and the accepted review route are Anthropic decisions.

## Library maintenance is a separate workflow

The build/sync commands in the guide's maintenance section apply only to an explicitly
available ui-foundation library checkout, not a fresh consumer plugin installation.
`UI_FOUNDATION_VISUALIZER_DIR` is an optional, non-secret local path to a Visualizer
source directory for a maintainer's combined distribution build. It is not an API key,
access token, server address or input to the staging helper. The equivalent ignored
`.reuse-skill.local.json` field is `visualizerDirectory`. Neither config is needed for
ordinary staging. Maintainer synchronization to registered agent folders or archive
mirrors requires the owner's authorized build/sync scope; do not discover or change
personal agent folders just by using this skill in an app.
