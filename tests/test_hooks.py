"""Unit tests for the lifecycle hooks."""
from hooks import HOOKS


def test_pre_dispatch_classifies_defect():
    r = HOOKS["pre_dispatch"]({"user_text": "fat bloom and it bends"})
    assert r["ok"] is True
    assert "defect_troubleshoot" in r["intents"]
    assert "defect_diagnostic" in r["sub_advisors"]


def test_pre_dispatch_end_to_end():
    r = HOOKS["pre_dispatch"]({"user_text": "walk me through the whole bean-to-bar process"})
    assert "process_end_to_end" in r["intents"]
    assert len(r["sub_advisors"]) == 7


def test_pre_dispatch_compound_flavor_over_roast():
    r = HOOKS["pre_dispatch"]({"user_text": "describe the flavor profile of Madagascar cacao for a medium roast"})
    assert r["intents"][0] == "flavor_analysis"


def test_context_window_budget_trims():
    r = HOOKS["context_window_manager"]({"selected_sub_advisors": [
        "fermentation_drying", "roasting_maillard", "conching_particlesize",
        "tempering_polymorphism", "flavor_terroir", "recipe_formulation",
        "defect_diagnostic"], "budget_tokens": 2000})
    assert r["trimmed"] is True
    assert len(r["load"]) < 7


def test_post_response_missing_footer():
    env = {"intent": "x", "sub_advisors": [], "template": "t", "body": "b", "footer": {}}
    r = HOOKS["post_response"](env)
    assert r["ok"] is False
    assert any("footer" in v for v in r["violations"])


def test_post_response_patches_safety_guardrail():
    env = {"intent": "defect_troubleshoot", "sub_advisors": ["defect_diagnostic"],
           "template": "Diagnostic Memo", "body": "I see mold on the beans.",
           "footer": {"reasoning_trace": "x", "confidence": "high",
                      "sources": ["defect_diagnostic"], "guardrails": ""}}
    r = HOOKS["post_response"](env)
    assert "professional" in r["patched"]["footer"]["guardrails"].lower() or "do not" in r["patched"]["footer"]["guardrails"].lower()


def test_post_response_invalid_confidence_patched():
    env = {"intent": "x", "sub_advisors": [], "template": "t", "body": "b",
           "footer": {"reasoning_trace": "x", "confidence": "extreme",
                      "sources": [], "guardrails": "g"}}
    r = HOOKS["post_response"](env)
    assert r["patched"]["footer"]["confidence"] == "medium"


def test_on_error_returns_fallback():
    r = HOOKS["on_error"]({"error": "boom", "tool_id": "roasting_profile_calculator"})
    assert r["fallback"] is True
    assert r["confidence"] == "low"


def test_on_error_safety_escalation_for_defect_tool():
    r = HOOKS["on_error"]({"error": "boom", "tool_id": "defect_diagnostic_engine"})
    assert "professional lab testing" in r["message"].lower()