---
managed-by: Skill(llm-subtask)
---

# Todo

Use subtasks, not sections for organization. Ordered by intended completion.
Narrative in `../session.kb/`.

- [x] Decide whether `driftwatch.sh` should run `--promote` itself. Ruled
      2026-09-01 ("Yes that's my proposal"), landed 58e801c: the watch runs
      the pass on every wake, the pass commits, and each fixture is announced
      with a diff against its nearest committed sibling -- the glance a reader
      still owes it. The playbook every line keys into: cf671f1. Narrative:
      `../session.kb/2026-09-01-relitigating-what-the-watch-owes-a-reader.md`.

- [x] <https:todo.kb/2026-10-01-000-Anchor-patch-templates-to-line-boundaries.md>
      -- templates compile unanchored, so a rule can match mid-line. Demonstrated:
      a quoted copy of a rule file is deleted while the live target survives,
      silently. Zero-width line anchors in `template_to_regex` plus seven config
      edits, measured against all 44 fixtures.
  - [x] Anchor the templates.
  - [x] Follow-on, same session: a uniform trailing-newline convention. Strip
        one on read, append one on write, so a file's trailing newline stops
        being load-bearing. Deletes `borrow_newline`, kills the right-anchor
        branch the first half added, and needs its data migration in the same
        commit.

- [ ] Rule on thinkpatch's two v2.1.327 judgment calls
      (`../CLAUDE.kb/thinking-display.md`).
  - [ ] Set `showThinkingSummaries: true` in `~/.claude/settings.json`?
        That setting makes Claude Code request `"summarized"` itself and
        render it. The body patch then only acts as a fallback, and its
        `"updates"` overwrite stops firing.
  - [ ] Ratify or veto the `[!DRAFT]` decision to pass `"highlights"`
        through. It's known from the binary only; check it against the
        first `"highlights"` request seen on the wire.

- [ ] <https:todo.kb/2026-10-01-004-Correct-the-role-system-coverage-rationale.md>
      -- `prompt-loci-coverage.md` spares `<system-reminder>` envelopes because
      their bulk is the user's own content, then justifies patching the
      `role: "system"` locus with "none of this text is the user's". Measured
      2026-10-01: 10.5% of that locus is the user's CLAUDE.md, 14.6% is
      system-reminder payloads, 3.7% skills/agents listings. Same bytes spared at
      one address and patched at another. Doc correction is small; whether the
      walk should spare them is a ruling, and may reduce to nothing if 005 lands.

- [ ] <https:todo.kb/2026-10-01-001-Derive-check-provenance-from-declared-inputs.md>
      -- whether a red from `monitoring/` is upstream drift to triage or a defect
      in this commit is recorded three times over: the hook's `files:` regex,
      `REQUIRES`, and prose. All three are projections of what each check reads
      and who writes it. Declare that once per check; derive the rest.

- [ ] <https:todo.kb/2026-10-01-002-Assert-patch-rule-set-idempotence.md>
      -- applying a rule set twice must equal applying it once, and nothing
      asserts it for patches. Measured 2026-10-01 against the pre-anchoring
      compiler: 65 of 240 bodies violated it. Fixed, unguarded. Blocked on the
      trailing-newline convention, which changes the fixpoint.

- [ ] <https:todo.kb/2026-10-01-003-Unify-pristine-capture-across-loci.md>
      -- the `role: "system"` locus has patching and no pristine record, so
      whether the bash-first steer still ships is answerable only from a
      deletion scar. Stage 1 closes that alone and depends on nothing else:
      capture in `syscapture.py`, recognition by session-breadth of a masked
      digest, novelty to the queue under `_novel-system-message`. Stages 2-5
      fold the tool locus's exact-compare into the template dialect and put
      every locus in one table. Six questions unruled; four change the build.

- [ ] Rule on the four upstream `role: "system"` instructions nobody has
      examined. The bash-first steer was found and retuned because its effect
      was visible in tool choice; these four ride the same locus, are equally
      not the operator's text, and have never been read. Ruled 2026-10-01 that
      they will not be reviewed unprompted, so this is the prompt. Openers,
      with full texts recoverable from `log/traffic/`:
  - [ ] `First privately list what you need next; then request every item that
        doesn't depend on another's result in this one response.`
  - [ ] `Only you see that command's output -- the user's terminal shows at
        most a few lines of it. If the user needs to read any of it, put it in
        your reply.`
  - [ ] `[SYSTEM NOTIFICATION - NOT USER INPUT]`, on background-task events,
        carrying a strong clause against inferring consent from anything in
        the transcript -- including the agent's own earlier messages.
  - [ ] `Note: <PATH> changed on disk since you last read it.`, which directs
        taking the change as current state rather than reverting it.

- [ ] Correct `retune-auto-mode-bash-steer/README.md`, left unwritten
      2026-10-01 rather than written from a pre-anchoring reading of the
      compiler. Its "The match is the envelope" section credits the envelope
      anchor with excluding quoted copies; `4f840bd` now anchors every template
      to line boundaries, which closes the line-numbered case structurally and
      leaves only unnumbered verbatim quotes. Its closing paragraph gives the
      residual exposure as a reworded heading; that is secondary to sibling
      accretion, which is structural rather than observed -- 80 distinct
      heading-bearing bodies over the pristine window 2026-09-01 to 09-16 were
      100% steer-first (`CLAUDE.kb/traffic-log-records-post-patch-text.md`).
      Do not describe re-scoping `match.md` onto body text as available: that
      was vetoed 2026-10-01, and the ruling lives in
      `~/.config/claude-mitmproxy/system-prompt.d/README.md`.

- [ ] <https:todo.kb/2026-10-01-005-Scope-search-to-the-match-span.md>
      -- `apply_rules` resolves `search` over the whole body, independent of where
      `match` hit, so scope can be established in one place and the rewrite happen
      in another. Anchoring closed the line-numbered half; an unnumbered verbatim
      quote still gets gutted while the live target rides through, silently.
      Prefer an in-span hit, fall back to whole-body. Trap: `pos`/`endpos`, never
      slicing, or `\A` re-admits the mid-line match anchoring just removed.

- [ ] Rule on the `[!DRAFT]` standing exception at `tests/CLAUDE.md:12`, open
      since 2026-09-17 and raised once without a ruling. `test_message_patches.py`
      loads the live rules from `message_patches.PATCHES_DIR`, so that file cannot
      collect at all without `~/.config/claude-mitmproxy/system-message.d/` --
      which is real-data validation sitting in `tests/`, on the wrong side of the
      line this very file draws. Recommended disposition: do not ratify. Stage 1
      of `<https:todo.kb/2026-10-01-003-Unify-pristine-capture-across-loci.md>`
      supplies captured bodies for this locus, which moves the live-rule
      assertions into a `check_*` module where the convention already puts them
      and dissolves the exception rather than blessing it. Blocked on 003.

- [ ] Revamp the logging story across the addons. Every addon logs through
      `logging`, mitmdump sends the lot to stderr (`proxy.sh` does `exec >&2`),
      and nothing captures it -- `log/` holds only `compress_traffic.log`, from
      the compressor subprocess. So the proxy announces facts it knows exactly
      once and then discards the announcement. A `logging_handlers.py` addon is
      the likely shape: one place deciding where addon output lands, live-
      reloadable like everything else, and `-s`-loaded first so the other
      `load` hooks' startup inventories are captured too. It has precedent --
      `reload.py` and `quietconn.py` are both module-level config addons rather
      than hook carriers, and `quietconn` (capping `mitmproxy.proxy.server` at
      WARNING so connection chatter cannot bury real events) is already a
      fragment of this story that probably folds in.
  - [x] Separate *logs* from *events*. Landed: `logging_handlers.py` (the
        `EventFileHandler` routing logger name to path, plus
        `reinstall_log_handlers`/`uninstall_log_handlers`), the `-s` addon that
        loads before everything else, `syscapture` emitting both capture events
        to their own loggers, and `reload.py` reinstalling after a module
        reload so both reload paths converge on one function while importing
        stays side-effect free. `tests/test_logging_handlers.py` (6, three
        mutations verified). Design:
        `design/040-design.kb/events-are-separate-from-logs.md`.
        Two findings worth keeping. The events logger must set its own level:
        inheriting leaves it at root's `WARNING` under a bare CLI, so every
        event silently vanished outside mitmproxy (which sets root to `DEBUG`).
        And pytest's `caplog` captures records by a route that survives
        `propagate = False`, so the first propagation test passed against a
        handler that had stopped reaching the root at all -- it uses a root
        handler of its own now.
  - [x] First consumer, and why this came up: `driftwatch.sh`. **The original
        arithmetic here was wrong and is corrected: the events file buys
        almost none of the claimed reduction.** Measured 2026-08-31: the
        predicate costs 1.03s, the 300s ceiling accounts for 288 of the ~290
        daily wakes, and real capture events run ~4/day (30-day sample of
        `log/prompt-captures/` mtimes, 2 files per new body). Because
        `save_prompt` writes only on a new masked digest, that directory is
        already content-addressed and *already* changes only on news -- so
        swapping it for an events file removes ~0.7% of the wakes. The lever
        is the ceiling, and it is independent of this task.
        What the swap does genuinely buy: a `masks.d/` edit makes
        `load_masked_digests` rewrite every stale masked sibling on the next
        request, up to ~150 `close_write` events in a burst, each costing a
        re-derivation for an input the predicate does not even read (it reads
        `blocks.d/`). Watching an events file drops that burst. Note also that
        only one of the three watches can ever be replaced: `system-prompts.kb/`
        and `blocks.d/` change when a fixture is promoted by hand, which is not
        a proxy event, and promoting is what clears a standing report.
        The shape that delivers ~10x: keep inotify on those two, swap
        `log/prompt-captures` for `log/events/capture`, raise
        `DRIFTWATCH_FLOOR` to 3600 (~30 wakes/day, ~31s CPU against ~5 min).
        The stronger version -- proxy evaluates the promotion
        predicate itself and logs only drift -- was weighed and set aside: it
        makes `system-prompts.kb/` a runtime input to the request path,
        reversing the direction `020-goals.kb/pristine-fixture-supply.md` and
        `offline-validation.md` establish.
        Landed as planned, plus two things the plan did not have. `modify` had
        to join the event set: the handler appends through an fd it holds for
        the proxy's lifetime, so a capture event's `close_write` arrives only
        when the proxy exits, and the swap as written would have been a watch
        that never fired -- the exact silent failure the ceiling exists to
        bound. And the loop `mkdir -p`s the watched directory, which the first
        event of its kind would otherwise create days later: inotifywait on a
        missing path fails, and this loop answers a failed watch by degrading
        to polling at the ceiling, which is now an hour. Verified live: an
        append through a held-open fd wakes it inside the ceiling (twice --
        the write, then the close), and the arming pass still prints once.
  - [ ] Keep the existing output conventions: gitignored under `log/`, append
        rather than truncate across restarts. Ruled 2026-08-31, against the
        earlier guess that one unsharded file would do: events are time-series
        output like `log/traffic/`, not content-addressed artifacts like
        `log/prompt-captures/`, and the date in the path is what makes a shard
        *finished* -- the unit compression, retention and `held_open()` all
        need. Naming is `log/events/<category…>/<type>.$DATE.log`, date as a
        leaf suffix so a type's whole history is one glob and `.log` stays the
        suffix `compress_traffic` reads. A stable `tail -F` target is a
        symlink beside it (verified: GNU tail 9.7 follows a symlink swap,
        reopening from the start, so no line is lost at midnight).
        Leaving mitmdump's own event log on stderr is a feature, not an
        oversight -- that stream is for watching a proxy interactively.
        Built except the symlink: shards, dates, append-across-restart and the
        gitignore are live, and `driftwatch.sh` consumes the directory rather
        than a stable filename, so nothing needs the `tail -F` target yet.
        Left unbuilt deliberately -- the constraint on its shape comes from the
        compression subtask below, which must not compress a symlink to the
        shard a proxy is holding open, so building it first would be building
        it blind.
  - [x] Reload-safe flocked fds, the primitive the handler needs.
        Landed: `flocked_logs.py` (`reopen_flocked_file`, `reopen_log_file`)
        plus `tests/test_flocked_logs.py` (7, both discriminating assertions
        mutation-verified). Design: `design/040-design.kb/ease-of-operation.kb/
        open-files-are-rediscovered-not-remembered.md` -- addon-reload and module-reload are
        exactly synonymous, so no `done()`/`DoneHook` and no module state; the
        fd is recovered by scanning `/proc/self/fd`, and flock's
        same-fd-idempotent / second-fd-conflicting pair makes a leaked reload
        distinguishable from a second proxy for free.
  - [x] The logger taxonomy, the published interface. **Ratified 2026-08-31**
        (agent-drafted, approved on no comment):
        `events.capture.{system-prompt,subagent-prompt}`,
        `events.incident.{patch-miss,strip-floor,uncaught}`,
        `events.lifecycle.{startup,reload}`,
        `events.housekeeping.{gc,compress}`. Four domains because each
        plausibly wants different handler config; segments are message
        categories, never emitting modules, so a refactor is not a breaking
        change. `log/compress_traffic.log` (3.6K, undated, the one existing
        append log with no date) folds into `housekeeping.compress`.
  - [x] Restart the proxy so `-s logging_handlers.py` takes effect. Done by the
        operator 2026-09-01T10:00:34; pid 19086 carries the load-first ordering
        and wrote its own `lifecycle.reload` line on the way up.
  - [ ] Rule on four defaults a session chose, none of them ratified
        (`Skill(review-open-questions)` batch, not loose ends -- the work
        around them is finished, so no sweep will surface them):
    - [x] **Ruled 2026-09-01** ("i don't love 1/2"): the events logger is
          `DEBUG`, not `INFO`. Setting a level at all is what keeps a durable
          record independent of console verbosity, but `INFO` added a second
          restriction nobody asked for -- it made a `debug`-grade event
          impossible, foreclosing the "perhaps with a debug-grade note" channel
          named for the rotator. `DEBUG` gates nothing here; `termlog_verbosity`
          decides what prints.
    - [x] **Ruled 2026-09-01** ("why direct to stderr? use the incident
          system?"): a failed write files an `_uncaught-events-log` incident.
          The stated default was also wrong -- `emit` had no `try`, so a
          `BlockingIOError` propagated out of the `logging.info()` call into
          the addon hook rather than reaching `handleError` at all. Now caught,
          filed, deduplicated, and guarded against re-entering this handler
          when `incidents` grows an `events.incident.*` record.
    - [ ] The 2 MB growth tripwire threshold, and `MIN_COMPRESS_BYTES = 1 MiB`.
          Both are round numbers over a measured ~13 KB/month, not derived.
    - [ ] The two testing rules added to `design/040-design.kb/` are marked
          agent-authored and vetoable in place; they are normative text a
          session wrote, not a ruling.
  - [ ] Wire the three taxonomy names that still have no emitter:
        `lifecycle.startup` (the three `load`-hook inventories in
        `syspatch`/`toolpatch`) and `housekeeping.{gc,compress}` still announce
        to stderr only. `incident.*` landed 0334fd4 (the `logging.warning`
        stays -- the warning is the alarm, the event is the record) and
        `promotion.*` arrived wired (58e801c). Publishing a name and leaving it
        dead is the same defect this task exists to fix, one rung out; until
        wired, each dead name's `playbook.kb/` entry says so.
  - [x] Known edge, found by verifying against the live proxy: it holds the
        shard's flock for its lifetime, so a *second* process that emits an
        event is refused -- correct by design (one writer, loud on contention);
        since the 2026-09-01 ruling the line is dropped and an
        `_uncaught-events-log` incident records why. Settled 2026-09-07
        (agent, vetoable) by construction rather than by a suffix: an offline
        tool emits only into a domain no proxy process writes -- `promotion.*`,
        written by `survey_captures --promote` alone (58e801c) -- so no shard
        ever has two writers. A tool that wanted to emit into a proxy domain
        reopens this; the per-process shard suffix is the alternative.
  - [ ] Growth tripwire, since the size estimate predates the system:
        ~13 KB/month predicted for `events.capture.*`, so alarm at 2 MB across
        `log/events/` (>100x). Occasion: proxy start, beside
        `gc_patch_failures.sweep_at_startup`; files an `_events-log-growth`
        incident rather than inventing a channel. Re-derive the threshold from
        measured rate once the taxonomy is populated.
  - [ ] Compression: wire `log/events` in, but give `compressible()` a minimum
        size so it self-noops (a 440-byte shard must not become a 300-byte
        `.zst`). One constant, and it correctly covers a tiny traffic shard
        too. Generalizing is `TRAFFIC_DIR`/`SUFFIXES` becoming parameters with
        a second call site under the existing lock -- not a second compressor.
- [ ] <https:../proxy-memory-leak-2026-08-18/todo.kb/2026-08-18-000-confirm-store-retention-and-adopt-a-bound.md>
      (outside `.claude/`, so this breadcrumb is its only sweep visibility):
      restart done, fix-verification RSS capture done 2026-08-21 (99 MiB →
      141 MiB / ~66.6 h, ~30x slower than the pre-fix leak) — only the
      standing-RSS-monitoring ruling is left, open question for the user.

- [ ] Make `check_laws.masks_that_split_a_class` leave-one-out incremental.
      It re-masks all 240 bodies once per left-out mask (17 passes, 4080
      `apply_masks` calls) and was ~23 of the suite's 31s before the anchor swap
      took a pass from 1.5s to 0.5s. Exact and cheap: a dropped mask that does
      not change a body in the full chain cannot change that body's result, so
      recompute only the bodies it touches; and cache `template_to_regex` per
      template, which is recompiled on every call. Found by another session's
      timing of the suite, 2026-10-01; not yet measured here.

- [ ] Resolve the dangling `tests/test_all_checks.py` citation.
      `check_verdict.py` (`NOT_A_CHECK`) and `monitoring/CLAUDE.md` both say it
      is what holds check discovery and the normal form together; the file does
      not exist (db94148). Either write it -- `tests/test_check_inventory.py`
      may already be the intended home -- or correct the two citations.

- [ ] Rule on `dcdfba5`, which is pushed with the wrong message. Its subject
      says it adds the `003` todo entry; its tree also carries the
      `(?m:^)`/`(?m:$)` anchor swap in `rule_templates.py`. Cause, 2026-10-01:
      an agent reworded what it took to be its own HEAD while a parallel
      session committed on top, and the original (`926dbef`, "rule_templates:
      anchor with (?m:^) and (?m:$)", with the 1.55s -> 0.53s measurement)
      went orphan. Same tree, so nothing is lost but the message. Options:
      leave it (`git log -S'(?m:^)'` finds it; recommended), or
      force-push a reword over 11+ commits of other sessions' work. The
      original message is kept at `trash/orig-926dbef.msg` (gitignored, local
      only), so if leaving it, paste it into `session.kb/` instead.

- [ ] Rule on six defaults chosen while landing line anchoring and the
      trailing-newline convention, none ratified (`Skill(review-open-questions)`
      batch -- the work around them is finished, so no sweep will surface them).
      Where each lives: `.claude/todo.kb/2026-10-01-000-Anchor-patch-templates-to-line-boundaries.md`
      (the "Resolved" paragraphs) and `../session.kb/2026-10-01-templates-matched-as-substrings.md`.
  - [ ] The three prose masks (`auto-memory-dir`, `memory-dir`,
        `background-job-tmp-dir`) extend verbatim to the line end instead of
        ending in a hole, so an upstream reword breaks the mask and shows as
        digest churn rather than hiding in it.
  - [ ] `background-job-tmp-dir` is therefore two files, one per upstream tail
        on disk (v2.1.214, v2.1.246).
  - [ ] `fix-tone-conciseness` going 16 -> 15 fixture hits is accepted, not
        repaired: the lost hit was the rule matching its own replacement.
  - [ ] The three empty-commits fixtures' patched body is one trailing newline
        shorter, because `strip-git-status/match.d/v2.1.221.md` alone had lost
        its terminator and so alone never took the line break its siblings do.
  - [ ] The helper pair lives in a new module, `textfile`, not `repo_paths`.
  - [ ] `masks.d/cc-version.md` reads `$PREcc_version=...`, legible only if
        you know `$PRE` is the hole.

- [ ] Not before 2027-01-18: delete binpatch, filed 2026-12-18. `PATCHES` has
      been empty since b00bb60, when upstream dropped the only target at
      2.1.347, so the hook scans the whole binary on every session start and
      gains nothing. The wait is only so that, if upstream reverts within a
      month, the patch can be restored with a revert. Git history keeps the
      design either way. [!DRAFT] 2026-12-18, vetoable: the month is the
      agent's choice; "dated" was the operator's.
  - [ ] Remove the SessionStart entry from `~/.claude/settings.json` (another
        repo) first. It prints a "binpatch skipped: not found" `systemMessage`
        when the file is missing, so deleting the module first would trade
        one session-start notice for another.
  - [ ] Delete `lib/claude_mitmproxy/binpatch.py` and
        `CLAUDE.kb/binpatch-and-its-session-hook.md`. Rewrite the passages
        that cite them: README.md (lines 8 and 136-148), CLAUDE.md's
        "Binary patches" section, and the binpatch exception in
        `design/020-goals.kb/decoupled-from-the-cli.md`.
  - [ ] Drop the two `## Later` items below that exist only because binpatch
        does (renaming the repo to cover both surfaces, and weaving binpatch
        into `design/`).

## Later

- [ ] Consider injecting the attention signal into live session context, as a
      patch. Mostly superseded by `driftwatch.sh`, which covers the same ground
      far more cheaply; what is left is the one gap the design entry admits —
      the watch is only as live as the session that armed it, so drift that
      lands while no maintenance window is open waits for the next one. Prompt
      rewriting is the only push channel that does not need a window. Costs, if
      it is ever worth closing that gap: it rides every request until the
      condition clears (wants one-shot gating on the content-addressed dedup,
      not a standing paragraph), it reaches every subagent rather than the
      operator, and it moves the patched/original ratio `check_strip_floor`
      reads. It does *not* contaminate the drift measurement -- `syscapture`
      loads before `syspatch`, so captures stay pre-patch -- which was the
      objection worth checking first, and it comes back clean.
- [ ] Consider renaming this repo to encompass both works -- the proxy and
      `binpatch.py` (on-disk patches). The two-surface framing already landed in
      README + CLAUDE.md, so what's left is mechanical: the name is carried by
      the repo dir, the git remote (`claude-code-mitmproxy`), pyproject
      `name`/`description`, the package `claude_mitmproxy` (dir + every import +
      `claude-mitmproxy-*` script), the README h1, and CLAUDE.md's lead; plus two
      external references -- the `~/.claude/settings.json` SessionStart hook path
      and the `~/.config/claude-mitmproxy/{system-prompt,tool-description}.d/README.md`
      that cite `~/claude/mitmproxy/`. `grep -rwin mitmproxy` scopes it.
- [ ] Finish weaving binpatch into `design/`'s why-chain. The sharpest
      contradiction is already reconciled --
      `020-goals.kb/decoupled-from-the-cli.md` now records binpatch as the
      deliberate exception for behavior unreachable on the wire. Still open:
      `010-mission.kb/final-say-over-injected-behavior.md` is wire-centric
      ("the text it injects into every request"; "CLI upgrades require no
      rework beyond re-verifying targets") -- true of the proxy surface, but
      the binpatch surface re-applies per upgrade, so the mission's scope and
      that success criterion want a one-line caveat. Then decide whether
      binpatch earns its own `020-goals.kb/` and/or `040-design.kb/` node, or
      stays a documented exception on the decoupling goal alone.
