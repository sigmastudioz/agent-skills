# The board as a widget in any MCP Apps host

`scripts/board_mcp.py` is a small MCP server for tools that show MCP Apps, the open format for
interactive views returned by MCP tools. Cursor, the Codex app and Claude each document support for it.
It has one read-only tool, `release_board`, and one view, `ui://release-coordinator/board`. Each call
reads the coordination file again and draws the board with `board.py`, which is used unchanged. The
result carries the board twice:

- **Text:** the markdown board. The model reads it, and hosts that cannot show the view show it instead.
- **View:** `board.py --format html`, exactly as printed, in `scripts/board_view.html`. That page already
  escapes every piece of file text, so the view inserts it as it is and never escapes it again.

The view has no buttons, inputs or links, calls no tools, sends no chat messages and makes no network
requests. Approvals are still typed by the owner in the coordinator's chat. Like the markdown board, it is
a snapshot that shows its draw time and the file's revision. To redraw it, call the tool again.

The server uses the Python standard library only. It never writes the coordination file. Hosts that do
not support MCP Apps ignore the view and show the text. With no server at all, `board.py` still prints
the board as markdown.

## Connect it

Use the skill folder's absolute path, for example `~/.agents/skills/release-coordinator`, wherever this
page says `<skill>`. Pass the coordination file to the tool as an absolute path: the server reads a
relative path from its own working directory, which each host chooses.

| Tool | Add the server | Then |
| --- | --- | --- |
| Cursor (editor, Agents Window, CLI) | `.cursor/mcp.json` in the project, or `~/.cursor/mcp.json`: the JSON below | Approve it once: Settings > MCP, or `cursor-agent mcp enable release-board`. In CLI print mode, also allow the tool in `.cursor/cli.json`: `{"permissions": {"allow": ["Mcp(release-board:release_board)"]}}` |
| Codex (app, CLI, IDE extension) | `codex mcp add release-board -- python3 <skill>/scripts/board_mcp.py`, the app's Settings > MCP servers > Add server (STDIO), or the TOML below in `~/.codex/config.toml` | Start a new thread |
| Claude Code | `claude mcp add release-board -- python3 <skill>/scripts/board_mcp.py` | In chats that have `mcp__visualize__show_widget`, the `--format html` route needs no server |
| Claude desktop and other MCP clients | An `mcpServers` entry like the JSON below | Restart the client |

```json
{
  "mcpServers": {
    "release-board": {
      "type": "stdio",
      "command": "python3",
      "args": ["<skill>/scripts/board_mcp.py"]
    }
  }
}
```

```toml
[mcp_servers.release-board]
command = "python3"
args = ["<skill>/scripts/board_mcp.py"]
```

The plugin manifests do not start this server on their own. Each plugin's MCP declaration is a
publishing decision for the owner, because directory review treats bundled local servers differently.

## What each host was seen doing

| Host | Seen on 2026-12-26 |
| --- | --- |
| Cursor CLI 2026.12.23 | Sent `io.modelcontextprotocol/ui` with `text/html;profile=mcp-app` in `initialize`, listed the tool and the view, called `release_board`, and returned the markdown board with its draw time and revision. It has no widget surface and did not fetch the view |
| Cursor editor 3.36.4 | Not yet seen. The project server waits for its approval switch in Settings > MCP |
| Codex CLI 0.180.0 (`codex exec`) | Probed `server/discover` (protocol 2026-07-28) first, then fell back to `initialize` when the server answered "method not found". It sent no UI capability and never fetched the view: a text-only host. It called `release_board` and returned the markdown board with its draw time and revision |
| Codex app | Not yet seen. OpenAI's docs say ChatGPT implements MCP Apps and reads `_meta.ui.resourceUri`; they do not say that the Codex app shows views from local stdio servers |
| Claude desktop | Not yet seen. Claude chats keep the `mcp__visualize__show_widget` route |

Update this table when a host is checked, with the date and version.

## How the view works

It follows the MCP Apps specification (2026-01-26). The view sends `ui/initialize` and, once the host
answers, `ui/notifications/initialized`. It then waits for `ui/notifications/tool-result` and puts that
result's `structuredContent.html` in place. A result without board HTML, such as an unreadable-file error,
is shown as plain text. The view takes the host's theme and its `--`-prefixed style variables, and maps
the variable names that `board.py` uses (`--surface-2`, `--border`, `--text-secondary` and others) onto
the MCP Apps ones, with fallbacks for hosts that send none. It answers `ping` and `ui/resource-teardown`,
reports its height with `ui/notifications/size-changed`, and ignores messages from any window but its
host. It declares no CSP domains, so the host's default policy applies: inline style and script only,
and no network.

Hosts may fetch and keep the view before any call. The board itself travels with each result, so a kept
view never shows an old board.

Later options, not built: a Codex thread panel adds an `openai/ui` entrypoint to this same view. A Cursor
canvas would need a second renderer for one host only.
