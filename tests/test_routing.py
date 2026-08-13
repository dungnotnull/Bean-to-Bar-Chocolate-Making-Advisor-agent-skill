"""Integration tests for the deterministic routing harness."""
import json

from scripts import run_routing
from config.config import load_config


def _route(prompt):
    return run_routing.route(prompt, load_config(env={}))


def test_defect_prompt_routes_to_diagnostic_memo():
    env = _route("my dark chocolate has fat bloom and bends")
    assert env["intent"] == "defect_troubleshoot"
    assert env["template"] == "Diagnostic Memo"
    assert env["_post_response_ok"] is True


def test_flavor_prompt_routes_to_flavor_report():
    env = _route("describe the flavor profile of Madagascar cacao")
    assert env["intent"] == "flavor_analysis"
    assert env["template"] == "Flavor Profile Report"


def test_roast_prompt_routes_to_profile_card():
    env = _route("give me a roasting profile for 1kg forastero beans")
    assert env["intent"] == "roasting_design"
    assert env["template"] == "Roasting Profile Card"
    assert "```json" in env["body"]


def test_end_to_end_routes_to_process_brief():
    env = _route("walk me through the whole bean-to-bar process")
    assert env["intent"] == "process_end_to_end"
    assert env["template"] == "Process Brief"


def test_envelope_canonical_fields_present():
    env = _route("how do I temper dark chocolate by seeding")
    for k in ("intent", "sub_advisors", "template", "body", "footer"):
        assert k in env
    for k in ("reasoning_trace", "confidence", "sources", "guardrails"):
        assert k in env["footer"]


def test_guardrails_present_on_every_response():
    for p in ["recipe for 70% dark 1kg", "my bar is sour", "temper milk chocolate by seeding"]:
        env = _route(p)
        assert env["footer"]["guardrails"].strip() != ""