#!/usr/bin/env python3
"""Draw the release board from a coordination file. Read-only: it never writes the file.

The board puts what is waiting on the owner first, then what is in flight, what is live (with where each
value was read and how old it is), the queue, outside moves and the coordinator. Markdown works in any
agent tool; --format html prints a fragment for an in-chat widget (for example mcp__visualize__show_widget).
A drawn board does not refresh itself: redraw it at every state change. Standard library only.

Usage:
  python3 board.py RELEASE-COORDINATION.md [--format markdown|html] [--now ISO-TIME] [--stale-hours 4]
"""
import argparse
import datetime as dt
import html
import re
import sys
from pathlib import Path

TIME = re.compile(r'(\d{4}-\d{2}-\d{2})[ T](\d{2}):(\d{2})(?::(\d{2}))?(?:\.\d+)?\s*(?:Z|UTC|\+00:?00)?',
                  re.I)


def parse_time(text):
    m = TIME.search(text or '')
    if not m:
        return None
    day, hour, minute, second = m.group(1), m.group(2), m.group(3), m.group(4) or '00'
    return dt.datetime.fromisoformat(f'{day}T{hour}:{minute}:{second}+00:00')


def time_after(text, *words):
    """The time that follows one of the words ("asked 2026-12-26 14:20Z"), else None."""
    for word in words:
        m = re.search(rf'\b{word}\b[:\s]+({TIME.pattern})', text or '', re.I)
        if m:
            return parse_time(m.group(1))
    return None


def age(when, now):
    if when is None:
        return 'age unknown'
    seconds = (now - when).total_seconds()
    ahead, seconds = seconds < 0, abs(seconds)
    if seconds < 60:
        span = 'under a minute'
    elif seconds < 3600:
        span = f'{int(seconds // 60)} min'
    elif seconds < 48 * 3600:
        span = f'{int(seconds // 3600)} h'
    else:
        span = f'{int(seconds // 86400)} d'
    return f'in {span}' if ahead else f'{span} ago'


def placeholder(text):
    return text.startswith('<') and '>' in text


def sections(text):
    found, name = {}, None
    for line in text.splitlines():
        m = re.match(r'##\s+(.+?)\s*$', line)
        if m:
            name = m.group(1).strip().lower()
            found[name] = []
        elif name is not None:
            found[name].append(line)
    return found


def section(found, prefix):
    return next((lines for name, lines in found.items() if name.startswith(prefix)), [])


def cells(line):
    inner = line.strip()
    inner = inner[1:] if inner.startswith('|') else inner
    inner = inner[:-1] if inner.endswith('|') and not inner.endswith('\\|') else inner
    return [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', inner)]


def table(lines):
    rows = [cells(line) for line in lines if line.strip().startswith('|')]
    if not rows:
        return []
    header = [h.lower() for h in rows[0]]
    body = [r for r in rows[1:] if not all(re.fullmatch(r':?-{3,}:?', c) for c in r if c)]
    out = []
    for r in body:
        if all(not c or placeholder(c) for c in r):
            continue
        out.append(dict(zip(header, r + [''] * (len(header) - len(r)))))
    return out


def col(row, prefix):
    return next((v for k, v in row.items() if k.startswith(prefix)), '')


def bullets(lines):
    items = []
    for line in lines:
        m = re.match(r'([-*])\s+(.*)', line)
        if m:
            items.append(m.group(2).strip())
        elif items and line.strip() and line[:1] in (' ', '\t'):
            items[-1] += ' ' + line.strip()
    return [i for i in items if i and not placeholder(i) and i.lower() not in ('none', '<none>')]


def read_board(text, now, stale_hours, source):
    found = sections(text)
    rev = re.search(r'^Revision:\s*(\d+)\s*$', text, re.M)
    file_source = f'{source} revision {rev.group(1) if rev else "unknown"}'
    stale = dt.timedelta(hours=stale_hours)

    def item(text_, *words):
        when = time_after(text_, *words) or parse_time(text_)
        return {'text': text_, 'source': 'coordination file', 'age': age(when, now), 'flags': []}

    live, seen = [], set()
    for row in table(section(found, 'live')):
        unit, when = col(row, 'unit'), parse_time(col(row, 'when'))
        flags = []
        if when is None:
            flags.append('age unknown, read again')
        elif now - when > stale:
            flags.append('stale, read again before acting')
        seen.add(unit.lower())
        live.append({'unit': unit, 'value': col(row, 'live'), 'source': col(row, 'read from') or 'unknown',
                     'age': age(when, now), 'flags': flags})
    for row in table(section(found, 'release map')):
        unit = col(row, 'unit')
        if unit and unit.lower() not in seen:
            where = col(row, 'read back') or 'unknown'
            live.append({'unit': unit, 'value': 'never read back', 'source': f'release map (read from {where})',
                         'age': 'age unknown', 'flags': ['never read back']})

    queue = [{'unit': col(r, 'unit'), 'item': col(r, 'item'), 'ready': col(r, 'ready'),
              'status': col(r, 'status'), 'source': col(r, 'by') or 'unknown',
              'age': age(parse_time(col(r, 'added')), now), 'flags': []}
             for r in table(section(found, 'queue'))]

    coordinator = []
    for b in bullets(section(found, 'coordinator')):
        entry = item(b, 'last active', 'since')
        active = time_after(b, 'last active')
        if active and now - active > stale:
            entry['flags'].append('quiet; only the owner names a new coordinator')
        coordinator.append(entry)

    return {
        'source': file_source,
        'drawn': now.strftime('%Y-%m-%d %H:%M UTC'),
        'waiting': [item(b, 'asked') for b in bullets(section(found, 'waiting'))],
        'in_flight': [item(b, 'approved', 'asked') for b in bullets(section(found, 'in flight'))],
        'live': live,
        'queue': queue,
        'outside': [item(b) for b in bullets(section(found, 'outside'))],
        'coordinator': coordinator,
        'policy': [item('Policy: ' + b) for b in bullets(section(found, 'policy'))],
    }


MD_ACTIVE = re.compile(r'([\\`*_\[\]<>!|&~])')


def md_text(text):
    """File text is data: backslash-escape every character markdown acts on (the backslash first, so an
    escape in the file cannot cancel ours), and fold line breaks, so a chat renderer shows it as typed."""
    return MD_ACTIVE.sub(r'\\\1', ' '.join((text or '').splitlines()))


def md_cell(text):
    return md_text(text or '-')


def md_when(entry):
    return ' · '.join([entry['age'], *entry['flags']])


def markdown(b):
    out = ['## Release board',
           f"Drawn {b['drawn']} from {md_text(b['source'])}. A snapshot: it changes only when it is redrawn.", '']

    def items(title, entries, empty):
        out.append(f'### {title} ({len(entries)})')
        if not entries:
            out.append(empty)
        for e in entries:
            out.append(f"- {md_text(e['text'])} — {md_when(e)} · source: {md_text(e['source'])}")
        out.append('')

    items('Waiting on you', b['waiting'], 'Nothing is waiting on you.')
    items('In flight', b['in_flight'], 'Nothing is in flight.')
    out += ['### Live (last read back)', '| Unit | Live | Source | Age |', '| --- | --- | --- | --- |']
    out += [f"| {md_cell(r['unit'])} | {md_cell(r['value'])} | {md_cell(r['source'])} | {md_cell(md_when(r))} |"
            for r in b['live']] or ['| - | nothing recorded | - | - |']
    out += ['', f"### Queue ({len(b['queue'])})", '| Unit | Item | Ready? | Status | Source | Age |',
            '| --- | --- | --- | --- | --- | --- |']
    out += [f"| {md_cell(r['unit'])} | {md_cell(r['item'])} | {md_cell(r['ready'])} | {md_cell(r['status'])} "
            f"| {md_cell(r['source'])} | {md_cell(r['age'])} |" for r in b['queue']] or ['| - | empty | - | - | - | - |']
    out.append('')
    items('Outside moves', b['outside'], 'None recorded.')
    items('Coordinator', b['coordinator'] + b['policy'], 'No coordinator recorded. Only the owner names one.')
    return '\n'.join(out).rstrip() + '\n'


E = html.escape
CARD = 'background:var(--surface-2);border:0.5px solid var(--border);border-radius:12px;padding:12px 16px;'
H3 = 'font-size:16px;font-weight:500;margin:20px 0 8px;display:flex;align-items:center;gap:8px'
STYLE = ('<style>.rb table{width:100%;table-layout:fixed;border-collapse:collapse;font-size:13px}'
         '.rb th,.rb td{text-align:left;vertical-align:top;padding:6px 8px;border-bottom:0.5px solid var(--border);'
         'overflow-wrap:anywhere}.rb th{font-weight:500;color:var(--text-secondary)}'
         '.rb .m{font-family:var(--font-mono);font-size:12px}.rb .s{color:var(--text-secondary);font-size:12px}'
         '.rb .p{display:inline-block;font-size:12px;padding:1px 8px;border-radius:var(--radius);margin:2px 4px 0 0}'
         '.rb .w{background:var(--bg-warning);color:var(--text-warning)}'
         '.rb .d{background:var(--bg-danger);color:var(--text-danger)}</style>')


def pills(flags):
    return ''.join(f'<span class="p {"d" if "never" in f else "w"}">{E(f)}</span>' for f in flags)


def heading(icon, title, count=None):
    n = '' if count is None else f'<span class="s">{count}</span>'
    return f'<h3 style="{H3}"><i class="ti ti-{icon}" aria-hidden="true"></i>{E(title)}{n}</h3>'


def html_items(entries, empty, border='var(--border)'):
    if not entries:
        return f'<p class="s" style="margin:0">{E(empty)}</p>'
    rows = []
    for e in entries:
        rows.append(f'<div style="{CARD}border-color:{border};margin:0 0 8px">'
                    f'<div style="font-size:14px;line-height:1.6">{E(e["text"])}</div>'
                    f'<div class="s">{E(e["age"])} · source: {E(e["source"])}</div>{pills(e["flags"])}</div>')
    return ''.join(rows)


def html_table(headers, rows, mono=()):
    head = ''.join(f'<th>{E(h)}</th>' for h in headers)
    body = ''
    for r in rows:
        body += '<tr>' + ''.join(
            f'<td{" class=m" if i in mono else ""}>{cell}</td>' for i, cell in enumerate(r)) + '</tr>'
    return f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def html_board(b):
    summary = (f"Release board, {b['source']}: {len(b['waiting'])} waiting on you, {len(b['in_flight'])} in "
               f"flight, {len(b['queue'])} queued.")
    out = [f'<h2 class="sr-only">{E(summary)}</h2>', STYLE, '<div class="rb" style="padding:0.5rem 0">',
           f'<p class="s" style="margin:0">Drawn {E(b["drawn"])} from {E(b["source"])}. '
           'A snapshot: it changes only when it is redrawn.</p>',
           heading('hand-stop', 'Waiting on you', len(b['waiting'])),
           html_items(b['waiting'], 'Nothing is waiting on you.', 'var(--border-warning)'),
           heading('rocket', 'In flight', len(b['in_flight'])),
           html_items(b['in_flight'], 'Nothing is in flight.'),
           heading('broadcast', 'Live (last read back)')]
    live = [[E(r['unit']), E(r['value']), E(r['source']), E(r['age']) + pills(r['flags'])] for r in b['live']]
    out.append(html_table(['Unit', 'Live', 'Source', 'Age'], live, mono=(1,)) if live
               else '<p class="s" style="margin:0">Nothing recorded.</p>')
    out.append(heading('list-check', 'Queue', len(b['queue'])))
    queue = [[E(r['unit']), E(r['item']), E(r['ready']), E(r['status']), E(r['source']), E(r['age'])]
             for r in b['queue']]
    out.append(html_table(['Unit', 'Item', 'Ready?', 'Status', 'Source', 'Age'], queue) if queue
               else '<p class="s" style="margin:0">Empty.</p>')
    out += [heading('alert-triangle', 'Outside moves', len(b['outside'])),
            html_items(b['outside'], 'None recorded.'),
            heading('user', 'Coordinator'),
            html_items(b['coordinator'] + b['policy'], 'No coordinator recorded. Only the owner names one.'),
            '</div>']
    return '\n'.join(out) + '\n'


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('file', help='the coordination file, e.g. RELEASE-COORDINATION.md')
    p.add_argument('--format', choices=('markdown', 'html'), default='markdown')
    p.add_argument('--now', help='draw time in UTC, ISO 8601 (default: the clock)')
    p.add_argument('--stale-hours', type=float, default=4.0,
                   help='flag read-backs and coordinator activity older than this (default 4)')
    a = p.parse_args(argv)
    path = Path(a.file)
    try:
        text = path.read_text(encoding='utf-8')
    except OSError as error:
        print(f'board: cannot read {path}: {error.strerror or error}', file=sys.stderr)
        return 2
    now = parse_time(a.now) if a.now else dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    if now is None:
        print(f'board: --now is not a UTC time: {a.now}', file=sys.stderr)
        return 2
    b = read_board(text, now, a.stale_hours, path.name)
    sys.stdout.write(html_board(b) if a.format == 'html' else markdown(b))
    return 0


if __name__ == '__main__':
    sys.exit(main())
