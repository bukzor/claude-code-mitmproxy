import pytest

from claude_mitmproxy import prompt_location

# The v2.1.327 opening, verbatim from a live request.
V2_1_327_OPENING = (
    "\nYou are an agent working with the user toward their goals,"
    " using your own judgment along the way.\n"
)


def test_locates_the_v2_1_327_opening():
    body = {"type": "text", "text": V2_1_327_OPENING}
    system = [
        {"type": "text", "text": "x-anthropic-billing-header: cc_version=2.1.327.fda; cc_entrypoint=cli;"},
        {"type": "text", "text": "You are Claude Code, Anthropic's official CLI for Claude."},
        body,
    ]
    assert prompt_location.locate_prompt_bodies(system) == [body]


def test_string_system_with_the_v2_1_327_opening_carries_a_body():
    assert prompt_location.carries_body_marker("preamble" + V2_1_327_OPENING)


def test_text_without_any_opening_carries_no_body():
    assert not prompt_location.carries_body_marker("\nYou are a security monitor")


@pytest.mark.parametrize(
    "task",
    (
        "You are an assistant for performing a web search tool use",
        "You run a web search for another Claude model, which is waiting on the result.",
    ),
)
def test_web_search_helper_is_auxiliary_under_either_wording(task):
    system = [
        {"type": "text", "text": "x-anthropic-billing-header: cc_version=1;"},
        {"type": "text", "text": "You are Claude Code, Anthropic's official CLI for Claude."},
        {"type": "text", "text": task},
    ]
    assert prompt_location.is_auxiliary_system(system)
    assert prompt_location.locate_prompt_bodies(system) == []


def test_notification_classifier_addendum_is_auxiliary():
    """The classifier's task prompt grew a third block (v2.1.341); an unrecognized
    block anywhere in `system` made the whole request look like a drifted body."""
    system = [
        {"type": "text", "text": "x-anthropic-billing-header: cc_version=2.1.341.8e7; cc_entrypoint=cli;"},
        {"type": "text", "text": "A user kicked off a Claude Code agent to do a coding task and walked away. Read the tail."},
        {"type": "text", "text": "HANDED OVER FOR THE USER'S OWN MERGE OR REVIEW\n\nOne exception to the gate above."},
    ]
    assert prompt_location.is_auxiliary_system(system)
    assert prompt_location.locate_prompt_bodies(system) == []
