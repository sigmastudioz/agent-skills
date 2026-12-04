---
name: tutor-modes
description: Teach, review or test someone on a topic in a named learning style — simplify / ELI5, 80/20, sticky notes, Feynman, mind map, quiz, study sheet, first principles, or Socratic questioning. Use when they ask to learn, drill, or be quizzed in one of those styles.
license: MIT
---

# Tutor Modes
By [Lex from SigmaStudioz](https://github.com/sigmastudioz).

This skill owns what each tutor mode means and how it teaches. It is tool-agnostic: any host can load the table and follow the rules below. It does not ship prompt strings, exit words, idle timers, or grader prompts — those stay in the host that runs the session.

## What this skill owns

Nine modes live in [references/modes.json](references/modes.json). That JSON file is the **only** place the exact wording of each mode's `shape` field lives. This page explains purpose, schema, runtime behavior, and the quiz protocol. It never repeats any `shape` text, so nothing drifts between prose and data.

Load the table as UTF-8. If the file is missing, unreadable, fails validation, or `version` is not `1`, the host should turn tutor modes off and treat every message as a normal conversation.

## Schema (version 1)

The table has a top-level `version` (must be `1`) and a `modes` array. Each mode has:

- `id` — stable key (for example `eighty_twenty`).
- `title` — short label shown to the person.
- `names` — phrases people use to ask for this mode, including sound-alikes a speech recogniser might produce (for example `fineman` for Feynman).
- `kind` — `one_shot` or `session` (see below).
- `shape` — the instruction for how the answer should be formed. Read it only from the JSON file.
- `voice` — today only `same` is defined: speak the generated text as written.

## The nine modes (purpose, not shape wording)

| Mode | Kind | When it fits |
| --- | --- | --- |
| Simplify | one shot | They want plain language, as if explaining to a young child, without jargon overload. |
| 80/20 | one shot | They want the small part that carries most of the value, not an encyclopedia. |
| Sticky notes | one shot | They want bite-sized lines they can skim or pin, not paragraphs. |
| Feynman | session | They explain the topic to you; you probe gaps with questions instead of lecturing. |
| Mind map | one shot | They want structure and hierarchy, not a single block of prose. |
| Quiz | session | They want to be tested and scored on the topic. |
| Study sheet | one shot | They want something they could reread before bed, with gaps called out honestly. |
| First principles | one shot | They want reasoning built up from truths, not from borrowed labels. |
| Socratic | session | You draw understanding out with questions; you do not supply the answer yourself. |

Exactly three modes are **session** kinds: quiz, Feynman, and Socratic. The rest are **one shot**.

## How kinds run

**One-shot** modes shape exactly one answer, then the conversation returns to normal tutoring (or whatever the host does by default).

**Session** modes stay active until the person leaves, skips out, goes idle under the host's rules, or starts a new topic that replaces the old one. Only one tutor mode is on at a time.

## Starting and recognising a mode

- A **lone mode name** applies the mode to the **current topic**. If there is no topic yet, ask what they want to work on.
- A **mode name plus a short topic** starts that mode on the given topic.
- A sentence that **only mentions** a mode word in passing is still a normal request. Examples: failing a test elsewhere, asking what a mind map is, or asking to simplify an email before sending it. The host decides parsing; this skill does not define regular expressions or token rules.

Do not attach a global skill hint on casual mode words. Optional name-based discovery can match the literal phrase "tutor modes" without firing on "quiz" in unrelated sentences.

## Quiz protocol (session)

When quiz mode is active:

1. Ask **one question at a time**, then wait. Never reveal the correct answer before they answer.
2. While a question is waiting, **every reply is treated as an answer**, including text that looks like another mode name, except explicit leave or skip intents defined by the host.
3. **The host keeps the score**, not tallies written in the model's free-form prose. Spoken progress lines (for example "That's N of M") belong to the host.
4. **Grading** is a separate model call with **no tools** that must return exactly one JSON line:

   `{"correct": true|false|null, "feedback": "...", "next_question": "...", "expected": "..."}`

   - `correct` is `null` only for the first question of a run (no prior answer to grade).
   - If the verdict does not parse as JSON, treat it as **not judged**: leave the score unchanged and ask the stored question again.
   - Silence or an empty reply is **not** an answer; do not advance the score.
   - **Skip** reveals the expected answer and does not count as correct.
   - **Leave** ends the run and states the final score.
   - After idle end, the host may offer to **resume** within about a day, per its own clocks.

Other session modes (Feynman, Socratic) follow their `shape` lines from the JSON file and the session rules above, without the quiz grader or scorekeeping.

## Where mode instructions go

Put the active mode's instruction with the person's **newest user message**, not in fixed system instructions that are identical every turn. That keeps the system prompt and tool list stable for caching and predictable hosting.

## Using the table in your host

1. Resolve `references/modes.json` relative to this skill's install path.
2. Read as UTF-8 and parse JSON.
3. Require `version == 1`, a non-empty `modes` list, unique `id` values, and every required field on each mode.
4. On any failure, log once, set modes off, and continue the chat normally.
5. Map `names` to `id` using your own normaliser (case, punctuation, speech aliases).
6. For the active mode, inject `shape` (from JSON only) alongside the user's message according to your architecture.

Guidance only: no executable helper, network service, or account is required. Hosts supply timers, exit words, grading prompts, and UI.