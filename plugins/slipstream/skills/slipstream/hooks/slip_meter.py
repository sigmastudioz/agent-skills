#!/usr/bin/env python3
"""UserPromptSubmit hook: measure live context from the transcript and nudge a handoff.

Never blocks. Silent below the threshold. Above it, once per +STEP band, it tells the agent
the measured size and to hand off at the next task boundary (never mid-step). The handoff
route follows the app the session runs in (read from the transcript): the desktop app gets
a one-click fresh-session card, the terminal gets the /clear step, anything else a file.
Env: SLIPSTREAM_GROWTH (default 100000), SLIPSTREAM_STEP (default 50000).

`slip_meter.py --board TRANSCRIPT` prints the same figure as markdown for a pane beside the chat: what each
call re-sends, the trend since the last compaction, and when the hand-off comes. It only reads the transcript."""
import json, math, os, sys, tempfile, time

GROWTH = int(os.environ.get("SLIPSTREAM_GROWTH", 100000))
STEP = int(os.environ.get("SLIPSTREAM_STEP", 50000))


def ctx_of(u):
    return (u.get("input_tokens", 0) or 0) + (u.get("cache_read_input_tokens", 0) or 0) + (u.get("cache_creation_input_tokens", 0) or 0)


def calls(path):
    """The main chain's context at each call, in order (subagent calls left out), and the app it runs in."""
    sizes, app = [], None
    with open(path, "rb") as fh:
        for raw in fh:
            if app is None and b'"entrypoint"' in raw:
                try:
                    app = json.loads(raw).get("entrypoint")
                except Exception:
                    pass
            if b'"usage"' not in raw or b'"isSidechain":true' in raw:
                continue
            try:
                d = json.loads(raw)
            except Exception:
                continue
            u = (d.get("message") or {}).get("usage")
            if d.get("type") == "assistant" and u:
                sizes.append(ctx_of(u))
    return sizes, app


def compactions(sizes):
    """Where a call's context drops 30%+ below the previous one: a compaction."""
    return [i for i in range(1, len(sizes)) if sizes[i - 1] and sizes[i] < 0.7 * sizes[i - 1]]


def measure(path):
    sizes, app = calls(path)
    first = next((c for c in sizes if c), 0)
    return first, (sizes[-1] if sizes else 0), app, len(compactions(sizes))


WRITE = ("Finish the current step. At the next task boundary (never mid-step), write a handoff of 40 lines "
         "or fewer (goal, decisions and why, files touched, state, next step, verify command, and 'Skills in use:' "
         "with exact skill names so the next session reloads them) to the project's tracker or HANDOFF.md. ")


def route(app, first, last):
    """How the user continues fresh: the step this app can actually take."""
    if app == "claude-desktop":
        return ("Then, in the same turn, offer the fresh session as one click: call the app's start-session tool "
                "(mcp__ccd_session__start_session; load it with ToolSearch first if it is deferred) with initiation "
                "\"own_initiative\", context \"fresh\", a short title, and a brief that names the handoff file and "
                "contains its text. Do not start it yourself. Tell the user in one line that the card continues "
                f"the work at about {first // 1000}K per call instead of {last // 1000}K, and that ignoring it keeps "
                "this session going. ")
    if app == "cli":
        return ("Then tell the user, in one line, to run /clear and type 'continue from <handoff path>': the next "
                f"call starts near {first // 1000}K instead of {last // 1000}K. ")
    return "Then suggest continuing in a fresh session that starts from the handoff file. "


def k(tokens):
    return f"{tokens // 1000}K"


def board(path):
    """The meter's figure as markdown; numbers and fixed words only, nothing from the transcript."""
    sizes, _ = calls(path)
    first, last, _, epoch = measure(path)
    out = ["## Context", "Drawn %s from this session's transcript, %d call%s." % (
        time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), len(sizes), "" if len(sizes) == 1 else "s"), ""]
    if not sizes:
        return "\n".join(out + ["No calls measured yet."]) + "\n"
    growth = last - first
    out += [f"This session re-sends about **{k(last)} tokens** on every call: {k(growth)} of conversation on top "
            f"of a {k(first)} start.", ""]
    since = sizes[(compactions(sizes) or [0])[-1]:]
    span = min(10, len(since) - 1)
    pace = (since[-1] - since[-1 - span]) / span if span else 0
    trend = (f"**Trend:** {pace / 1000:+.1f}K per call over the last {span} call{'' if span == 1 else 's'} "
             f"({k(since[-1 - span])} to {k(since[-1])})." if span else "**Trend:** needs a second call.")
    if epoch:
        trend += f" {epoch} compaction{'' if epoch == 1 else 's'} so far; the trend counts calls since it."
    out += [trend, ""]
    if growth >= GROWTH:
        again = first + GROWTH + ((growth - GROWTH) // STEP + 1) * STEP
        out.append(f"**Hand-off:** due. At the next task boundary, never mid-step, write a handoff and continue in a "
                   f"fresh session from about {k(first)} per call instead of {k(last)}. The meter asks again at "
                   f"about {k(again)}.")
    else:
        left = first + GROWTH - last
        when = (f" (about {math.ceil(left / pace)} call{'' if math.ceil(left / pace) == 1 else 's'} at this pace)"
                if pace > 0 else "")
        out.append(f"**Hand-off:** not yet. The meter asks for one at about {k(first + GROWTH)} per call, "
                   f"{k(left)} from now{when}.")
    return "\n".join(out) + "\n"


def main():
    if sys.argv[1:2] == ["--board"] and len(sys.argv) == 3:
        try:
            sys.stdout.write(board(sys.argv[2]))
        except OSError as e:
            print(f"slipstream: cannot read {sys.argv[2]}: {e.strerror or e}", file=sys.stderr)
            sys.exit(2)
        return
    try:
        ev = json.load(sys.stdin)
        first, last, app, epoch = measure(ev["transcript_path"])
    except Exception:
        return  # a meter must never break the session
    growth = last - first
    if growth < GROWTH:
        return
    band = (growth - GROWTH) // STEP
    state = os.path.join(tempfile.gettempdir(), f"slipstream-{ev.get('session_id', 'x')}")
    try:
        seen = open(state).read().split() if os.path.exists(state) else []
        if len(seen) == 2 and int(seen[0]) == epoch and int(seen[1]) >= band:
            return  # already nudged at this size since the last compaction
        open(state, "w").write(f"{epoch} {band}")
    except OSError:
        pass
    note = (f"slipstream: this session now re-sends ~{last // 1000}K tokens on every call "
            f"({growth // 1000}K of conversation on top of a {first // 1000}K start). " + WRITE + route(app, first, last)
            + "If the user's next request is unrelated, suggest a new session first.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": note},
                      "systemMessage": f"slipstream: context ~{last // 1000}K per call. A fresh session with a handoff would be cheaper."}))


if __name__ == "__main__":
    main()
