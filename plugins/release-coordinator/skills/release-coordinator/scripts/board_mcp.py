#!/usr/bin/env python3
"""Serve the release board to MCP Apps hosts (Cursor, the Codex app, Claude and others) as a widget.

A stdio MCP server with one read-only tool, release_board. Each call draws the board afresh with board.py
from the coordination file it names and returns it twice: the markdown board as the tool's text, which the
model and hosts without MCP Apps see, and board.py's HTML, unchanged, for the ui:// view (board_view.html),
which MCP Apps hosts render in the chat. The view has no controls: approvals stay typed in the coordinator's
chat. Standard library only. It never writes the file.

Usage, as the command of an MCP server entry:  python3 board_mcp.py
"""
import datetime as dt
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import board  # noqa: E402  (board.py, next to this file, draws the board; it is reused as it is)

NAME, VERSION = 'release-board', '0.2.0'
VIEW = HERE / 'board_view.html'
VIEW_URI = 'ui://release-coordinator/board'
VIEW_MIME = 'text/html;profile=mcp-app'
PROTOCOLS = ('2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05')
STALE_HOURS = 4.0  # board.py's --stale-hours default

TOOL = {
    'name': 'release_board',
    'title': 'Release board',
    'description': (
        'Draw the release board from a release coordination file (for example RELEASE-COORDINATION.md): what is '
        'waiting on the owner, what is in flight, what is live with where and when it was read, the queue, outside '
        'moves and the coordinator. Read-only. Hosts that support MCP Apps show it as a widget; the text result is '
        'the same board in markdown. A drawn board never updates itself: call this again after every change to '
        'the file.'),
    'inputSchema': {
        'type': 'object',
        'properties': {'file': {'type': 'string', 'description': (
            'Path of the coordination file. Use an absolute path: a relative one is read from the '
            "server's working directory.")}},
        'required': ['file'],
        'additionalProperties': False,
    },
    'annotations': {'readOnlyHint': True, 'destructiveHint': False, 'idempotentHint': True,
                    'openWorldHint': False},
    '_meta': {'ui': {'resourceUri': VIEW_URI}},
}
RESOURCE = {'uri': VIEW_URI, 'name': 'release-board', 'title': 'Release board', 'mimeType': VIEW_MIME,
            'description': 'The widget that shows a release_board result. It has no controls.'}


def now_utc():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def reply(id_, result):
    return {'jsonrpc': '2.0', 'id': id_, 'result': result}


def error(id_, code, message):
    return {'jsonrpc': '2.0', 'id': id_, 'error': {'code': code, 'message': message}}


def tool_error(text):
    return {'content': [{'type': 'text', 'text': text}], 'isError': True}


def draw(arguments, clock):
    file = arguments.get('file') if isinstance(arguments, dict) else None
    if not isinstance(file, str) or not file.strip():
        return tool_error('board: give the coordination file as "file", e.g. /path/to/RELEASE-COORDINATION.md')
    path = Path(file).expanduser()
    try:
        text = path.read_text(encoding='utf-8')
    except (OSError, UnicodeDecodeError) as problem:
        reason = getattr(problem, 'strerror', None) or problem
        return tool_error(f'board: cannot read {path}: {reason}')
    b = board.read_board(text, clock(), STALE_HOURS, path.name)
    return {'content': [{'type': 'text', 'text': board.markdown(b)}],
            'structuredContent': {'html': board.html_board(b), 'drawn': b['drawn'], 'source': b['source']}}


def handle(message, clock=now_utc):
    """Answer one JSON-RPC message; None for a notification or a response, which need no answer."""
    if not isinstance(message, dict) or message.get('jsonrpc') != '2.0':
        return error(message.get('id') if isinstance(message, dict) else None, -32600, 'Invalid request')
    if 'id' not in message or 'method' not in message:
        return None
    id_, method, params = message['id'], message['method'], message.get('params') or {}
    if method == 'initialize':
        asked = params.get('protocolVersion')
        return reply(id_, {
            'protocolVersion': asked if asked in PROTOCOLS else PROTOCOLS[0],
            'capabilities': {'tools': {'listChanged': False}, 'resources': {'listChanged': False}},
            'serverInfo': {'name': NAME, 'title': 'Release board', 'version': VERSION},
            'instructions': ('release_board draws the release board from a coordination file. It only shows '
                             'state: approvals are still typed by the owner in the coordinator\'s chat.')})
    if method == 'ping':
        return reply(id_, {})
    if method == 'tools/list':
        return reply(id_, {'tools': [TOOL]})
    if method == 'tools/call':
        if params.get('name') != TOOL['name']:
            return error(id_, -32602, f"Unknown tool: {params.get('name')}")
        return reply(id_, draw(params.get('arguments') or {}, clock))
    if method == 'resources/list':
        return reply(id_, {'resources': [RESOURCE]})
    if method == 'resources/templates/list':
        return reply(id_, {'resourceTemplates': []})
    if method == 'resources/read':
        if params.get('uri') != VIEW_URI:
            return error(id_, -32002, f"Resource not found: {params.get('uri')}")
        page = VIEW.read_text(encoding='utf-8')
        return reply(id_, {'contents': [{'uri': VIEW_URI, 'mimeType': VIEW_MIME, 'text': page}]})
    return error(id_, -32601, f'Method not found: {method}')


def serve(lines, write, clock=now_utc):
    for line in lines:
        if not line.strip():
            continue
        try:
            message = json.loads(line)
        except ValueError:
            answer = error(None, -32700, 'Parse error')
        else:
            try:
                answer = handle(message, clock)
            except Exception as problem:  # one bad message must not stop the board for the session
                answer = error(message.get('id') if isinstance(message, dict) else None, -32603,
                               f'Internal error: {problem}')
        if answer is not None:
            write(json.dumps(answer, ensure_ascii=False) + '\n')


def main():
    sys.stdin.reconfigure(encoding='utf-8')
    sys.stdout.reconfigure(encoding='utf-8', newline='\n')

    def write(text):
        sys.stdout.write(text)
        sys.stdout.flush()

    serve(sys.stdin, write)
    return 0


if __name__ == '__main__':
    sys.exit(main())
