---
managed-by: Skill(llm-subtask)
status: done
required-reading:
  - ../../CLAUDE.md
  - ../../CLAUDE.kb/reloading-a-live-proxy.md
  - ../../lib/claude_mitmproxy/addons/__init__.py
  - ../../lib/claude_mitmproxy/addons/flow2jsonl.py
  - ../../design/040-design.kb/addon-pipeline.md
  - ~/.claude/must-read.kb/before/writing-python-code.md
  - ~/.claude/must-read.kb/before/writing-tests.md
  - ~/.claude/must-read.kb/before/git/commit.md
---

# Decode traffic bodies by Content-Encoding, not by sniffing

A standalone sub-agent handoff (`Skill(subagent-handoffs)`, single unit, no
parent plan). The coordinator wrote the Problem Statement. You own Steps,
Decisions, Open Questions and Final report: keep Steps current as checkboxes
(`[~]` started, `[x]` done) so an interrupted run can resume.

## Problem Statement

**Goal.** In the traffic log (`log/traffic/*.jsonl`, written by
`addons/flow2jsonl.py`), `content` should be the decoded body for every
`Content-Encoding` the server actually uses, so that `jq` can read every
record. Pick the decoding from the header. Never guess it from the bytes.
Today the code tries `gzip.decompress` and treats failure as "not gzip": that
is the sniffing to remove.

**Why.** `/v1/messages` sometimes answers with `Content-Encoding: br`
(non-streaming `application/json`). Today's `.flow` holds 1123 gzip, 42 br and
17 uncompressed responses. The br bodies were stored as untagged base64 of the
brotli bytes, which `jq` can't read: 146 such records in the retained shards
since 2026-11-18. One of them crashed the hook instead, and that response line
was dropped. `e26aaba` stopped the crash by tagging such bodies
`content_encoding: "base64"`, but br bodies are still unreadable.

**Rulings already made (by the user).**
- A body is utf-8 text (or parsed JSON) unless the record says otherwise. An
  absent `content_encoding` means exactly that, so readers of existing records
  change nothing.
- Anything still not representable as text keeps the explicit
  `content_encoding: "base64"` tag, with base64 of the bytes you could not
  decode, beside `content`.
- Don't amend or migrate old shards.

**Facts you can rely on.**
- The venv's mitmproxy has working br and zstd decoders
  (`mitmproxy.net.encoding`, `Message.get_content(strict=False)`). Library
  modules must import without mitmproxy (repo `CLAUDE.md`), so where decoding
  lives is your call.
- Today's `log/traffic/2026-12-21.flow` holds real br responses to test
  against, including the dropped one: request at 18:31:16Z, raw bytes start
  `0300060080aaaaaa`.
- Headers are stored as received, so a decoded gzip body sits under
  `Content-Encoding: gzip` already. Keep that convention.

**Your calls, each reported under Decisions.**
- What a decoding failure records: an unknown or unsupported encoding, a
  corrupt or truncated stream, a stacked encoding (`gzip, br`).
- Whether JSON-vs-text is still decided by attempting a parse, or by
  `Content-Type`. Either way, records for bodies that parse today must keep
  their current shape.
- Whether requests get the same treatment (Claude Code sends them
  uncompressed, as far as we know).
- Where the record's `content` format is documented. It has no home today.
  The doc must also give the rule that identifies legacy records: a
  `Content-Encoding: br` header with no `content_encoding` tag means
  base64-of-brotli. And it must correct `e26aaba`'s commit-message claim that
  "every older record already conforms", since a commit message can't be
  amended.

**Repo rules that bite here.**
- The addon holds only hooks. The logic moves to a library module under
  `lib/claude_mitmproxy/`, tested in `tests/`, with module-named imports
  (`reload.py` asserts).
- The proxy is live. mitmproxy re-executes the addon on every save, and a
  half-done edit files `_uncaught-flow2jsonl` incidents. So finish the library
  module first, then edit the addon in a single write. After committing, run
  `touch lib/claude_mitmproxy/addons/reload.py`.
- Run Python as `.venv/bin/python`, never `uv run`: that re-syncs the venv the
  live proxy runs from.

**Scope (only these files):**
- `lib/claude_mitmproxy/addons/flow2jsonl.py`
- one new library module of your naming
- its test file
- at most one `CLAUDE.kb/` note, if that is where the format doc goes
- this handoff file

**Done means.**
- Tests pass.
- `pre-commit` passes on your paths.
- A br response that arrives after the reload shows up in today's jsonl as a
  JSON object. The proxy carries your own session's traffic, so one is likely
  to arrive while you work. If none has by the end, say so.
- No new `_uncaught-flow2jsonl` records in `log/patch-failures/`.

**Handing back.**
- Commit your paths and this file with `git commit-files PATHS -- -m MSG`.
  Don't push; the coordinator reviews and pushes.
- Set `status: done`.
- Reply with this file's path only. The Final report goes in this file, under
  200 words.

## Steps

- [x] Survey real encodings, legacy records, and how each decoder fails
- [x] Library module, tests seen red against the old behavior
- [x] Compare old and new rendering over today's `.flow`
- [x] Register the module in `reload.py`, then switch the addon in one write
- [x] Format doc, its legacy rule checked against every retained shard
- [x] See a live br response decoded; no new incidents

## Decisions

- **Outside the scope list: `addons/reload.py`**, one import and one `RELOADED`
  entry. It asserts that every addon-imported library module is listed, so a
  new module can't load without it.
- **Failure**: unsupported encoding, corrupt or truncated stream, or non-utf-8
  result all record base64 of the untouched wire bytes, tagged. Never a partial
  decode. No incident is filed: the tag is in the record.
- **Stacked encodings** are undone last-applied first. If any layer fails, the
  whole wire body is kept.
- **Own decoders, not mitmproxy's**: `mitmproxy.net.encoding` returns the
  readable part of a truncated gzip or zstd stream as if whole, and treats
  unknown names as Python codecs. brotli and zstandard are imported at first
  use, so the module imports without them.
- **gzip, deflate, br, zstd**: all that Claude Code offers, though only gzip
  and br have been seen.
- **JSON-vs-text** is still a parse attempt, which keeps existing shapes.
- **Requests** go through the same function.
- **Format doc**: `CLAUDE.kb/traffic-log-body-format.md`. The brief's legacy
  rule needed a time bound (`timestamp_start < 1797883018`), because br records
  decoded from now on also carry the header and no tag.

## Open Questions

- `design/040-design.kb/loudness-policy.md:69` cites `flow2jsonl._default`
  passing on `BadGzipFile` as its example of a warranted handler. That handler
  is gone. The file is outside this scope, so it is unedited; it needs a new
  example or the sentence cut.

## Final report

`content` is now decoded by `Content-Encoding`; the sniffing is gone.

- Today's `.flow`: all 2466 non-br bodies render exactly as before. All 43 br
  bodies, the dropped one included, now render as JSON objects.
- Live: the br response at 19:57:22Z is a JSON object in today's jsonl. No new
  `_uncaught-flow2jsonl` incidents.
- Retained shards: 136 legacy untagged br records and 11 tagged ones, 147 where
  the brief said 146. All decode by the documented rule.
- Full test suite passes (217, 22 of them new); pyright is clean on the package.

For review: the `reload.py` edit, and the stale `loudness-policy.md` example.
