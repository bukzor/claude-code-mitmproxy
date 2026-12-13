"""The live `system-message.d/` rules against the bodies Claude Code sends.

The rules are loaded from `message_patches.PATCHES_DIR`, not from a fixture
directory: what is worth knowing is that the operator's real config agrees
with the real wire. The upstream bodies are carried here verbatim instead,
since this locus has no captured fixtures (`system-message.d/README.md`).

The bash-first steer was sunset 2026-12-13 -- upstream stopped sending it -- so
its rule is a regression assertion: silent while the steer is absent, loud and
not deleting if it returns.
"""

from __future__ import annotations

import pytest

from claude_mitmproxy import incidents
from claude_mitmproxy import message_patches
from claude_mitmproxy import rule_templates

RULES = rule_templates.load_rules(message_patches.PATCHES_DIR)

# The two arms of the `tengu_cozy_teapot` gate, verbatim as served.
STRICT = "Do your work through the Bash tool wherever it can accomplish the job: read files with cat, head, or sed -n, search with grep and find, and make file changes with sed, heredocs, or short scripts, rather than using the dedicated Read, Edit, or Write tools. Fall back to a dedicated tool only when Bash genuinely cannot do the job."
RELAXED = "You can do much of your work through the Bash tool when it is the simpler route: read files with cat, head, or sed -n, search with grep and find, and make small, mechanical file changes with sed, heredocs, or short scripts instead of the dedicated Read, Edit, or Write tools. The choice is yours: prefer Edit or Write when a shell edit would be fragile, such as exact or multi-line replacements, or sed/awk flags that differ between GNU and BSD/macOS."

# The message the steer rides in on: a plan-mode transition, then the heading.
ENVELOPE = (
    "## Exited Plan Mode\n\n"
    "You have exited plan mode. You can now make edits, run tools, and take actions.\n\n"
    "While auto mode is active:\n\n"
)
# What upstream sends now under the heading, verbatim (2026-12-13).
CURRENT = (
    "If you ask the user in your message to approve an action, end with that "
    "question in a paragraph of its own, so they can see exactly what they would "
    "be approving. Name each action and its target in plain words, without links "
    "(for example: Want me to send this draft to Dana by email?). This changes "
    "how you ask, not how often.\n\n"
    "Stop only the programs that you started, by their task or process id, unless "
    "the user asks you to stop another."
)
RETURNED = [("retune-auto-mode-bash-steer", "matched-despite-upstream-removed")]

# A tool result quoting the rule files themselves, as observed on the wire
# 2026-09-17. The heading arrives here too, followed by `2\t` rather than a
# blank line, and the steer body sits a tool result further down.
QUOTED = (
    'Called the Read tool with the following input: {"file_path":"match.md"}\n'
    "Result of calling the Read tool:\n"
    "1\tWhile auto mode is active:\n"
    "2\t\n"
    "\n"
    'Called the Read tool with the following input: {"file_path":"strict.md"}\n'
    "Result of calling the Read tool:\n"
    "1\t" + STRICT + "\n"
    "2\t\n"
)


@pytest.fixture
def reported(monkeypatch):
    """Every incident the patches would file, collected instead of filed."""
    calls: list[tuple[str, list]] = []
    monkeypatch.setattr(
        incidents,
        "report_issues",
        lambda text, issues, capture_dir, origin: calls.append((text, issues)),
    )
    return calls


def _issues(reported):
    return [(m.rule, m.kind) for _text, issues in reported for m in issues]


def test_current_wire_is_silent(reported):
    messages = [{"role": "system", "content": ENVELOPE + CURRENT}]
    changed = message_patches.patch_system_messages(messages, RULES, capture_dir=None)
    assert not changed
    assert messages[0]["content"] == ENVELOPE + CURRENT
    assert reported == []


@pytest.mark.parametrize("arm", [STRICT, RELAXED], ids=["strict", "relaxed"])
def test_returned_arm_is_loud_and_kept(reported, arm):
    messages = [{"role": "system", "content": ENVELOPE + arm}]
    changed = message_patches.patch_system_messages(messages, RULES, capture_dir=None)
    assert not changed
    assert messages[0]["content"] == ENVELOPE + arm
    assert _issues(reported) == RETURNED


def test_quoted_rule_files_untouched(reported):
    """The heading arrives quoted as `1\\t...` with the steer a tool result
    further down; neither is a live envelope, so nothing is reported."""
    messages = [{"role": "system", "content": QUOTED}]
    changed = message_patches.patch_system_messages(messages, RULES, capture_dir=None)
    assert not changed
    assert messages[0]["content"] == QUOTED
    assert reported == []


def test_block_content_shape(reported):
    messages = [
        {"role": "system", "content": [{"type": "text", "text": ENVELOPE + STRICT}]}
    ]
    message_patches.patch_system_messages(messages, RULES, capture_dir=None)
    assert _issues(reported) == RETURNED


def test_non_system_roles_untouched(reported):
    messages = [{"role": "user", "content": ENVELOPE + STRICT}]
    changed = message_patches.patch_system_messages(messages, RULES, capture_dir=None)
    assert not changed
    assert messages[0]["content"] == ENVELOPE + STRICT
    assert reported == []


def test_live_steer_reported_beside_numbered_quote(reported):
    """A numbered quotation earlier in the body must not hide the live steer."""
    content = QUOTED + "\n" + ENVELOPE + STRICT
    messages = [{"role": "system", "content": content}]
    message_patches.patch_system_messages(messages, RULES, capture_dir=None)
    assert _issues(reported) == RETURNED


def test_indented_copy_of_envelope_untouched(reported):
    """An indented code block keeps its blank lines empty, so nothing about the
    quoting breaks the template except that the heading is not at a line start."""
    indented = "\n".join(
        f"    {line}" if line else line for line in (ENVELOPE + STRICT).split("\n")
    )
    messages = [{"role": "system", "content": indented}]
    changed = message_patches.patch_system_messages(messages, RULES, capture_dir=None)
    assert not changed
    assert messages[0]["content"] == indented
    assert reported == []
