"""release-coordinator: scripts/board_mcp.py serves the release board to MCP Apps hosts (Cursor, the Codex app,
Claude and others) as a read-only widget, reusing board.py unchanged. Temporary files only, no network.

The server speaks MCP over stdio (newline-delimited JSON-RPC). The view, scripts/board_view.html, is checked in
node with a stand-in host when node is installed."""
import datetime as dt
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_release_coordinator import COORDINATION, NOW

SCRIPTS = (Path(__file__).resolve().parents[1]
           / 'plugins/release-coordinator/skills/release-coordinator/scripts')
SERVER = SCRIPTS / 'board_mcp.py'
VIEW = SCRIPTS / 'board_view.html'
BOARD = SCRIPTS / 'board.py'
VIEW_URI = 'ui://release-coordinator/board'
VIEW_MIME = 'text/html;profile=mcp-app'
CONTROLS = ('<button', '<input', '<form', '<textarea', '<select', 'onclick', 'sendprompt')


def rpc(id_, method, params=None):
    message = {'jsonrpc': '2.0', 'id': id_, 'method': method}
    if params is not None:
        message['params'] = params
    return message


def converse(*messages, raw=()):
    """Run the server once over stdio; send raw lines first, then the messages; return its replies."""
    lines = list(raw) + [json.dumps(m) for m in messages]
    out = subprocess.run([sys.executable, '-I', str(SERVER)], input='\n'.join(lines) + '\n',
                         capture_output=True, text=True, timeout=30)
    assert out.returncode == 0, out.stderr
    return [json.loads(line) for line in out.stdout.splitlines() if line.strip()]


def initialize(id_=1, version='2025-06-18'):
    return rpc(id_, 'initialize', {
        'protocolVersion': version, 'clientInfo': {'name': 'test-host', 'version': '1'},
        'capabilities': {'extensions': {'io.modelcontextprotocol/ui': {'mimeTypes': [VIEW_MIME]}}}})


def server_module():
    sys.path.insert(0, str(SCRIPTS))
    try:
        import board_mcp
    finally:
        sys.path.remove(str(SCRIPTS))
    return board_mcp


class Protocol(unittest.TestCase):
    def setUp(self):
        self.file = Path(tempfile.mkdtemp()) / 'RELEASE-COORDINATION.md'
        self.file.write_text(COORDINATION)

    def call(self, arguments, id_=3):
        return rpc(id_, 'tools/call', {'name': 'release_board', 'arguments': arguments})

    def test_initialize_answers_the_asked_version_and_offers_tools_and_resources(self):
        reply = converse(initialize())[0]
        self.assertEqual(reply['id'], 1)
        result = reply['result']
        self.assertEqual(result['protocolVersion'], '2025-06-18')
        self.assertIn('tools', result['capabilities'])
        self.assertIn('resources', result['capabilities'])
        self.assertEqual(result['serverInfo']['name'], 'release-board')

    def test_the_one_tool_is_read_only_takes_a_file_and_links_its_view(self):
        tools = converse(initialize(), rpc(2, 'tools/list'))[1]['result']['tools']
        self.assertEqual([t['name'] for t in tools], ['release_board'])
        tool = tools[0]
        self.assertEqual(tool['_meta']['ui']['resourceUri'], VIEW_URI)
        self.assertEqual(set(tool['inputSchema']['properties']), {'file'})
        self.assertEqual(tool['inputSchema']['required'], ['file'])
        self.assertTrue(tool['annotations']['readOnlyHint'])

    def test_the_view_is_a_whole_mcp_app_document_with_no_controls_and_no_network(self):
        replies = converse(initialize(), rpc(2, 'resources/list'), rpc(3, 'resources/read', {'uri': VIEW_URI}))
        listed = replies[1]['result']['resources']
        self.assertEqual([(r['uri'], r['mimeType']) for r in listed], [(VIEW_URI, VIEW_MIME)])
        content = replies[2]['result']['contents'][0]
        self.assertEqual((content['uri'], content['mimeType']), (VIEW_URI, VIEW_MIME))
        page = content['text']
        self.assertTrue(page.lstrip().lower().startswith('<!doctype html>'))
        for message in ('ui/initialize', 'ui/notifications/initialized', 'ui/notifications/tool-result'):
            self.assertIn(message, page)
        for control in CONTROLS + ('tools/call', 'ui/message', 'http://', 'https://'):
            self.assertNotIn(control, page.lower(), control)

    def test_the_call_returns_the_markdown_board_and_board_py_html_unchanged(self):
        result = converse(initialize(), self.call({'file': str(self.file)}))[1]['result']
        self.assertFalse(result.get('isError', False))
        text = result['content'][0]['text']
        html = result['structuredContent']['html']
        self.assertTrue(text.startswith('## Release board'))
        self.assertIn('Ship web #88 at 5e6f7a8 after api?', text)
        self.assertIn('&lt;script&gt;', html)
        self.assertNotIn('&amp;lt;', html, 'board text was escaped twice')
        self.assertNotIn('<script', html.lower())
        for control in CONTROLS:
            self.assertNotIn(control, html.lower(), control)
        self.assertIn('revision 7', html)
        self.assertRegex(html, r'Drawn \d{4}-\d{2}-\d{2} \d{2}:\d{2} UTC')

    def test_an_unreadable_file_is_a_tool_error_and_the_server_keeps_answering(self):
        replies = converse(initialize(), self.call({'file': str(self.file.with_name('absent.md'))}),
                           self.call({}, id_=4), rpc(5, 'ping'))
        for reply in replies[1:3]:
            self.assertTrue(reply['result']['isError'], reply)
        self.assertIn('absent.md', replies[1]['result']['content'][0]['text'])
        self.assertEqual(replies[3], {'jsonrpc': '2.0', 'id': 5, 'result': {}})

    def test_notifications_get_no_reply_and_unknown_or_broken_messages_get_errors(self):
        replies = converse({'jsonrpc': '2.0', 'method': 'notifications/initialized'},
                           rpc(2, 'no/such/method'),
                           rpc(3, 'resources/read', {'uri': 'ui://elsewhere/x'}),
                           raw=['this is not json'])
        self.assertEqual(replies[0]['error']['code'], -32700)
        self.assertIsNone(replies[0]['id'])
        self.assertEqual((replies[1]['id'], replies[1]['error']['code']), (2, -32601))
        self.assertEqual(replies[2]['id'], 3)
        self.assertIn('error', replies[2])
        self.assertEqual(len(replies), 3, 'a notification was answered')

    def test_the_server_never_writes_the_file(self):
        before = (self.file.read_bytes(), self.file.stat().st_mtime_ns)
        converse(initialize(), self.call({'file': str(self.file)}))
        self.assertEqual(before, (self.file.read_bytes(), self.file.stat().st_mtime_ns))


class SameBoard(unittest.TestCase):
    """At one draw time the widget shows exactly what board.py prints: no second escape, no second renderer."""

    def test_markdown_and_html_match_board_py_byte_for_byte(self):
        file = Path(tempfile.mkdtemp()) / 'RELEASE-COORDINATION.md'
        file.write_text(COORDINATION)
        now = dt.datetime(2026, 12, 26, 15, 0, tzinfo=dt.timezone.utc)
        reply = server_module().handle(
            rpc(1, 'tools/call', {'name': 'release_board', 'arguments': {'file': str(file)}}), clock=lambda: now)
        result = reply['result']
        for fmt, got in (('markdown', result['content'][0]['text']), ('html', result['structuredContent']['html'])):
            printed = subprocess.run([sys.executable, '-I', str(BOARD), str(file), '--now', NOW, '--format', fmt],
                                     capture_output=True, text=True)
            self.assertEqual(printed.returncode, 0, printed.stderr)
            self.assertEqual(got, printed.stdout, fmt)
        self.assertEqual(result['structuredContent']['drawn'], '2026-12-26 15:00 UTC')


HOST = r"""
const vm = require('vm');
const fs = require('fs');
const page = fs.readFileSync(process.argv[2], 'utf8');
const scripts = [...page.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const sent = [];
const listeners = [];
const props = {};
const parent = { postMessage: (m) => sent.push(JSON.parse(JSON.stringify(m))) };
const stranger = { postMessage: () => {} };
const rootStyle = { height: '', colorScheme: '', setProperty: (k, v) => { props[k] = v; } };
const board = { innerHTML: 'waiting', textContent: '', children: [],
                appendChild(child) { this.children.push(child); return child; } };
Object.defineProperty(board, 'textContent', { set(v) { this.children = []; this.innerHTML = ''; }, get() { return ''; } });
const document = {
  getElementById: (id) => (id === 'board' ? board : null),
  documentElement: { style: rootStyle, getBoundingClientRect: () => ({ height: 321 }) },
  body: {},
  createElement: (tag) => ({ tag, textContent: '' }),
};
const window = { parent, innerWidth: 600, addEventListener: (type, f) => { if (type === 'message') listeners.push(f); } };
const context = { window, document, requestAnimationFrame: (f) => f(), ResizeObserver: class { observe() {} } };
for (const src of scripts) vm.runInNewContext(src, context);
const deliver = (data, source = parent) => listeners.forEach((f) => f({ source, data }));
const out = {};
out.beforeInit = sent.map((m) => m.method || 'response');
const init = sent.find((m) => m.method === 'ui/initialize');
out.init = init;
deliver({ jsonrpc: '2.0', method: 'ui/notifications/tool-result',
          params: { structuredContent: { html: '<b>stranger</b>' } } }, stranger);
out.afterStranger = board.innerHTML;
deliver({ jsonrpc: '2.0', id: init.id, result: { protocolVersion: '2026-01-26', hostInfo: { name: 'test' },
          hostContext: { theme: 'dark', styles: { variables: { '--color-text-primary': '#fafafa', 'color': 'red' } } } } });
out.afterInit = sent.map((m) => m.method || 'response');
out.props = props;
out.colorScheme = rootStyle.colorScheme;
const html = process.argv[3];
deliver({ jsonrpc: '2.0', method: 'ui/notifications/tool-input', params: { arguments: { file: 'x.md' } } });
deliver({ jsonrpc: '2.0', method: 'ui/notifications/tool-result',
          params: { content: [{ type: 'text', text: 'markdown' }], structuredContent: { html } } });
out.shown = board.innerHTML;
deliver({ jsonrpc: '2.0', method: 'ui/notifications/tool-result',
          params: { isError: true, content: [{ type: 'text', text: 'board: cannot read x.md' }] } });
out.errorChildren = board.children.map((c) => [c.tag, c.textContent]);
out.errorInnerHTML = board.innerHTML;
deliver({ jsonrpc: '2.0', id: 9, method: 'ping' });
deliver({ jsonrpc: '2.0', id: 10, method: 'ui/resource-teardown', params: { reason: 'closed' } });
out.sent = sent;
process.stdout.write(JSON.stringify(out));
"""


@unittest.skipUnless(shutil.which('node'), 'node is not installed')
class View(unittest.TestCase):
    """The view handshakes as MCP Apps requires, then puts board.py's HTML in place as it came."""

    def run_view(self, html):
        host = Path(tempfile.mkdtemp()) / 'host.js'
        host.write_text(HOST)
        out = subprocess.run(['node', str(host), str(VIEW), html], capture_output=True, text=True, timeout=30)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout)

    def test_it_asks_to_initialize_first_and_says_initialized_only_after_the_answer(self):
        seen = self.run_view('<p>x</p>')
        self.assertEqual(seen['init']['method'], 'ui/initialize')
        params = seen['init']['params']
        self.assertEqual(params['protocolVersion'], '2026-01-26')
        self.assertEqual(params['appInfo']['name'], 'release-board')
        self.assertEqual(params['appCapabilities']['availableDisplayModes'], ['inline'])
        self.assertNotIn('ui/notifications/initialized', seen['beforeInit'])
        self.assertIn('ui/notifications/initialized', seen['afterInit'])

    def test_it_takes_the_hosts_theme_and_style_variables_only(self):
        seen = self.run_view('<p>x</p>')
        self.assertEqual(seen['props'], {'--color-text-primary': '#fafafa'})
        self.assertEqual(seen['colorScheme'], 'dark')

    def test_it_shows_board_html_as_given_and_ignores_other_windows(self):
        html = '<h2 class="sr-only">Release board</h2><p>#88 &lt;script&gt;alert(1)&lt;/script&gt;</p>'
        seen = self.run_view(html)
        self.assertEqual(seen['afterStranger'], 'waiting')
        self.assertEqual(seen['shown'], html)

    def test_a_result_without_board_html_shows_its_text_as_text(self):
        seen = self.run_view('<p>x</p>')
        self.assertEqual(seen['errorChildren'], [['pre', 'board: cannot read x.md']])
        self.assertEqual(seen['errorInnerHTML'], '')

    def test_it_answers_ping_and_teardown_reports_its_height_and_calls_nothing(self):
        seen = self.run_view('<p>x</p>')
        answers = {m['id']: m for m in seen['sent'] if 'method' not in m}
        self.assertEqual(answers[9]['result'], {})
        self.assertEqual(answers[10]['result'], {})
        sizes = [m['params'] for m in seen['sent'] if m.get('method') == 'ui/notifications/size-changed']
        self.assertIn({'width': 600, 'height': 321}, sizes)
        methods = {m.get('method') for m in seen['sent']}
        self.assertEqual(methods - {None, 'ui/initialize', 'ui/notifications/initialized',
                                    'ui/notifications/size-changed'}, set())


if __name__ == '__main__':
    unittest.main()
