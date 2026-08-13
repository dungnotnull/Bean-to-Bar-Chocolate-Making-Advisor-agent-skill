"""Lifecycle hooks for the Bean-to-Bar Chocolate Advisor router.

Deterministic; no LLM calls. Each hook returns a decision dict the runtime acts on.
Structured diagnostics are emitted via `_log` when the feature flag
`log_level` is "info" or "debug".
"""
from __future__ import annotations

import json
import os
import sys
from typing import Any, Dict, List, Optional

from ._intent import classify

# Sub-advisors that are "registered" (must match SKILL.md §2). The pre_dispatch
# hook uses this to reject impossible fan-out and the post_response hook uses it
# to validate citations.
_REGISTERED_SUB_ADVISORS = {
    "fermentation_drying", "roasting_maillard", "conching_particlesize",
    "tempering_polymorphism", "flavor_terroir", "recipe_formulation",
    "defect_diagnostic",
}

_VALID_INTENTS = {
    "explain_process", "roasting_design", "tempering_help", "defect_troubleshoot",
    "flavor_analysis", "recipe_design", "fermentation_plan", "conching_plan",
    "process_end_to_end",
}


def _config_log_level() -> str:
    cfg_path = os.path.join(os.path.dirname(__file__), "..", "config",
                            "feature_flags.json")
    try:
        with open(cfg_path, "r", encoding="utf-8") as f:
            return json.load(f).get("log_level", "warn")
    except Exception:
        return "warn"


_LEVELS = {"debug": 3, "info": 2, "warn": 1, "error": 0, "silent": -1}


def _log(level: str, message: str) -> None:
    current = _LEVELS.get(_config_log_level(), 1)
    if _LEVELS.get(level, 2) <= current:
        sys.stderr.write(f"[hook:{level}] {message}\n")


def pre_dispatch(state: Dict[str, Any]) -> Dict[str, Any]:
    """Classify intent, validate against the registry, and emit notes.

    state = { "user_text": str, "tentative_intent": str|None, "config": dict }
    returns { "ok": bool, "intents": [..], "sub_advisors": [..], "notes": [..], "block": bool }
    """
    user_text = state.get("user_text") or ""
    result = classify(user_text)
    intents = result["intents"]
    sub_advisors = result["sub_advisors"]
    notes: List[str] = []

    tentative = state.get("tentative_intent")
    if tentative and tentative in _VALID_INTENTS and tentative not in intents:
        # Respect an explicit caller hint if it is a valid intent and we didn't
        # already match it (lets a harness force a path).
        intents.insert(0, tentative)

    invalid_subs = [s for s in sub_advisors if s not in _REGISTERED_SUB_ADVISORS]
    if invalid_subs:
        notes.append(f"Classifier emitted unregistered sub-advisors: {invalid_subs}; dropping.")
        sub_advisors = [s for s in sub_advisors if s in _REGISTERED_SUB_ADVISORS]

    if not sub_advisors:
        notes.append("No sub-advisor selected; defaulting to full pipeline summary.")
        sub_advisors = ["fermentation_drying", "roasting_maillard",
                        "conching_particlesize", "tempering_polymorphism"]
        if "explain_process" not in intents:
            intents.append("explain_process")

    _log("info", f"pre_dispatch intents={intents} sub_advisors={sub_advisors}")
    return {"ok": True, "intents": intents, "sub_advisors": sub_advisors,
            "notes": notes, "block": False}


def context_window_manager(state: Dict[str, Any]) -> Dict[str, Any]:
    """Decide which sub-advisor references to load under a token budget.

    state = { "selected_sub_advisors": [..], "budget_tokens": int }
    returns { "load": [..], "trimmed": bool, "notes": [..] }

    Strategy: load only selected sub-advisors. If selected exceeds the budget,
    keep the primary (first) and drop the rest, marking trimmed. Each module is
    estimated at ~1.5k tokens.
    """
    selected = list(state.get("selected_sub_advisors") or [])
    budget = int(state.get("budget_tokens", 4000))
    notes: List[str] = []
    PER_MODULE = 1500

    selected = [s for s in selected if s in _REGISTERED_SUB_ADVISORS]
    if not selected:
        selected = ["fermentation_drying", "roasting_maillard",
                    "conching_particlesize", "tempering_polymorphism"]

    load = []
    used = 0
    for s in selected:
        if used + PER_MODULE <= budget or not load:
            load.append(s)
            used += PER_MODULE
        else:
            break

    trimmed = len(load) < len(selected)
    if trimmed:
        notes.append(f"Budget {budget} tokens too small for {len(selected)} modules; "
                     f"loaded primary {load} only. Lateral fan-out deferred.")
    _log("info", f"ctx_window load={load} trimmed={trimmed}")
    return {"load": load, "trimmed": trimmed, "notes": notes}


def post_response(envelope: Dict[str, Any]) -> Dict[str, Any]:
    """Validate the drafted response envelope and patch minor issues.

    Checks the standard footer (reasoning_trace, confidence, sources, guardrails),
    ensures sources reference registered sub-advisors or KB paper numbers, and
    flags guardrail breaches. Returns ok=False if mandatory fields are missing
    so the runtime can re-prompt the model to add them.
    """
    violations: List[str] = []
    patched = dict(envelope)

    for key in ("intent", "sub_advisors", "template", "body", "footer"):
        if key not in patched:
            violations.append(f"missing top-level field: {key}")

    footer = patched.get("footer") or {}
    for key in ("reasoning_trace", "confidence", "sources", "guardrails"):
        if key not in footer:
            violations.append(f"missing footer field: {key}")

    # Validate confidence enum.
    conf = footer.get("confidence")
    if conf not in (None, "low", "medium", "high"):
        violations.append(f"invalid confidence {conf!r}; patching to 'medium'.")
        footer = dict(footer)
        footer["confidence"] = "medium"
        patched["footer"] = footer

    # Validate sources reference registered sub-advisors or KB numbers.
    sources = footer.get("sources") or []
    bad_sources = []
    for src in sources:
        if src in _REGISTERED_SUB_ADVISORS:
            continue
        if isinstance(src, str) and src.upper().startswith("KB"):
            continue
        bad_sources.append(src)
    if bad_sources:
        violations.append(f"sources not in registry or KB format: {bad_sources}")

    # Guardrail: safety-critical defect claims must carry a guardrail note.
    # Recognize safety disclaimers in English and Vietnamese (i18n-aware).
    body = (patched.get("body") or "").lower()
    guardrails = (footer.get("guardrails") or "").lower()
    safety_in_body = any(w in body for w in ("mold", "aflatoxin", "mycotoxin",
                                             "spoilage", "mốc", "hư hỏng"))
    safety_in_guard = any(w in guardrails for w in
        ("professional", "lab", "testing", "discard", "do not",
         "kiểm nghiệm", "chuyên nghiệp", "không tiêu thụ"))
    if safety_in_body and not safety_in_guard:
        violations.append("safety-critical content present but guardrails lack a "
                          "professional-testing disclaimer; patching.")
        footer = dict(footer)
        footer["guardrails"] = (footer.get("guardrails", "") +
                                " Recommend professional lab testing; do not consume "
                                "safety-critical batches. (Khuyến nghị kiểm nghiệm "
                                "chuyên nghiệp; không tiêu thụ các mẻ có nguy cơ an "
                                "toàn.)").strip()
        patched["footer"] = footer

    _log("info", f"post_response violations={len(violations)}")
    return {"ok": len(violations) == 0, "violations": violations, "patched": patched}


def on_error(state: Dict[str, Any]) -> Dict[str, Any]:
    """Graceful fallback when a tool or reference fails.

    state = { "error": str, "tool_id": str|None, "context": dict }
    returns { "fallback": bool, "message": str, "confidence": str }

    Never raises. Always returns a usable fallback envelope contribution.
    """
    error = state.get("error", "unknown error")
    tool_id = state.get("tool_id")
    context = state.get("context") or {}
    _log("error", f"on_error tool={tool_id} error={error}")
    msg = (f"A tool/reference was unavailable ({tool_id or 'reference'}: {error}). "
           f"Proceeding with the best-effort qualitative answer from the relevant "
           f"sub-advisor; the quantitative value is omitted.")
    # If the failure is a safety-critical tool (defect diagnostic), escalate.
    if tool_id == "defect_diagnostic_engine":
        msg = ("The defect diagnostic engine was unavailable. For any observed mold "
               "or spoilage, do not consume and recommend professional lab testing; "
               "for other defects, apply the defect→cause matrix manually from "
               "references/sub-advisors/defect_diagnostic.md.")
        return {"fallback": True, "message": msg, "confidence": "low"}
    return {"fallback": True, "message": msg, "confidence": "low"}


HOOKS = {
    "pre_dispatch": pre_dispatch,
    "context_window_manager": context_window_manager,
    "post_response": post_response,
    "on_error": on_error,
}

__all__ = ["HOOKS", "pre_dispatch", "context_window_manager",
           "post_response", "on_error"]