"""run_routing.py — deterministic end-to-end routing harness (no LLM).

Demonstrates the SKILL.md routing pipeline using only deterministic components:
  pre_dispatch hook -> intent classification -> context_window_manager hook ->
  sub-advisor/tool invocation -> envelope assembly -> post_response hook.

This is the "reference runtime" the host LLM should mirror. It produces a
standards-compliant `response_envelope` (assets/schemas/response_envelope.json)
from the user's text by mapping intents to tool invocations and rendering the
matching output template with the tool's computed values.

Usage:
    python scripts/run_routing.py "my dark chocolate has fat bloom and bends"
    python scripts/run_routing.py --json "how do I temper milk chocolate by seeding?"
    python scripts/run_routing.py --file prompts.txt   # one prompt per line

Exit 0 if every envelope passes post_response; 1 if any violation remains.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any, Dict, List

from _paths import ensure_path, ROOT
ensure_path()

from hooks import HOOKS  # type: ignore
from tools.handlers import TOOLS  # type: ignore
from config.config import load_config  # type: ignore
from references import i18n  # type: ignore


# Intent -> (template name, tool_id, args_builder, renderer)
def _roasting_args(text: str) -> dict:
    # crude defaults; the harness is deterministic, not a parser.
    return {"bean_type": "forastero", "batch_weight_g": 1000,
            "target_flavor": "balanced", "equipment": "convection_oven"}


def _temper_args(text: str) -> dict:
    t = text.lower()
    ctype = "milk" if "milk" in t else ("white" if "white" in t else "dark")
    method = "tabling" if "tabling" in t else "mycryo" if "mycryo" in t else "seeding"
    return {"chocolate_type": ctype, "method": method, "seed_pct": 3}


def _recipe_args(text: str) -> dict:
    import re
    m = re.search(r"(\d{2,3})\s*%", text)
    pct = int(m.group(1)) if m else 70
    pct = max(30, min(100, pct))
    product = "white" if "white" in text.lower() else ("milk" if "milk" in text.lower() else "dark")
    return {"product": product, "cacao_pct": pct, "batch_weight_g": 1000}


def _flavor_args(text: str) -> dict:
    # crude origin extraction
    known = ["madagascar", "ecuador", "ghana", "venezuela", "vietnam",
             "peru", "colombia", "tanzania"]
    t = text.lower()
    origin = next((k for k in known if k in t), "madagascar")
    return {"origin": origin, "roast_level": "medium"}


def _ferment_args(text: str) -> dict:
    bean = "criollo" if "criollo" in text.lower() else (
        "trinitario" if "trinitario" in text.lower() else "forastero")
    return {"bean_type": bean, "duration_days": 6, "drying_method": "sun"}


def _defect_args(text: str) -> dict:
    # Pass the user text as a pseudo-symptom list + minimal history.
    return {"symptoms": [text], "process_history": {}}


_INTENT_PLAN = {
    "roasting_design": ("Roasting Profile Card", "roasting_profile_calculator", _roasting_args),
    "tempering_help": ("Tempering Protocol Memo", "tempering_curve_planner", _temper_args),
    "recipe_design": ("Recipe Formulation Sheet", "recipe_ratio_calculator", _recipe_args),
    "flavor_analysis": ("Flavor Profile Report", "flavor_profile_mapper", _flavor_args),
    "fermentation_plan": ("Fermentation Plan", "fermentation_checklist_generator", _ferment_args),
    "defect_troubleshoot": ("Diagnostic Memo", "defect_diagnostic_engine", _defect_args),
    "conching_plan": ("Conching Plan", None, None),
    "explain_process": ("Process Brief", None, None),
    "process_end_to_end": ("Process Brief", None, None),
}


def _render_body(template: str, tool_out: Dict[str, Any] | None, intent: str) -> str:
    if tool_out and tool_out.get("ok"):
        return f"# {template}\n\n```json\n{json.dumps(tool_out['result'], indent=2, ensure_ascii=False)}\n```\n"
    if template == "Process Brief":
        return ("# Process Brief — Bean-to-Bar\n\nA full pipeline summary is requested. "
                "Apply the named methodologies for each stage "
                "(fermentation biochemistry, Maillard roasting, particle-size conching, "
                "Form V polymorphism). See references/output_templates.md for the full "
                "template; quantitative curves are produced by the relevant tools.")
    if template == "Conching Plan":
        return ("# Conching Plan\n\nTarget D90 < 20-25 um; sequence dry (45-60C) -> liquefying "
                "(60-80C dark, lower for milk) -> final (lecithin at end, <=0.5%). "
                "Manage volatiles/acidity; fan to roasting if acidity persists.")
    return f"# {template}\n\n(No quantitative tool bound to this intent; use the matching reference.)"


def route(text: str, cfg) -> Dict[str, Any]:
    pre = HOOKS["pre_dispatch"]({"user_text": text, "tentative_intent": None, "config": cfg.to_dict()})
    intents = pre["intents"]
    sub_advisors = pre["sub_advisors"]

    cw = HOOKS["context_window_manager"](
        {"selected_sub_advisors": sub_advisors,
         "budget_tokens": cfg.context.default_budget_tokens})

    primary_intent = intents[0]
    template, tool_id, args_builder = _INTENT_PLAN.get(
        primary_intent, ("Process Brief", None, None))

    tool_out = None
    if tool_id and cfg.is_tool_enabled(tool_id):
        args = args_builder(text)
        tool_out = TOOLS[tool_id].run(args)
    elif tool_id:
        tool_out = HOOKS["on_error"](
            {"error": f"tool {tool_id} disabled by feature flag", "tool_id": tool_id,
             "context": {}})

    body = _render_body(template, tool_out, primary_intent)

    sources = list(sub_advisors)
    confidence = "high" if tool_out and tool_out.get("ok") else "medium"
    if tool_out and not tool_out.get("ok"):
        confidence = "low"

    lang = i18n.language()
    envelope = {
        "intent": primary_intent,
        "sub_advisors": sub_advisors,
        "template": template,                       # canonical English id (machine-facing)
        "template_label": i18n.template_title(template, lang),  # localized title (human-facing)
        "language": lang,
        "body": body,
        "footer": {
            "reasoning_trace": f"{primary_intent} -> {sub_advisors} -> {tool_id or 'no tool'} -> {template}",
            "confidence": confidence,
            "sources": sources,
            "guardrails": i18n.guardrails_message(lang),
        },
        "context_window": {"loaded": cw["load"], "trimmed": cw["trimmed"]},
        "notes": pre["notes"] + cw["notes"],
    }
    if tool_out and tool_out.get("warnings"):
        envelope["warnings"] = tool_out["warnings"]

    pr = HOOKS["post_response"](envelope)
    envelope = pr["patched"]
    envelope["_post_response_ok"] = pr["ok"]
    envelope["_violations"] = pr["violations"]
    return envelope


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt", nargs="?", help="User prompt text")
    ap.add_argument("--json", action="store_true", help="Print raw JSON envelope")
    ap.add_argument("--file", help="File with one prompt per line")
    a = ap.parse_args()

    cfg = load_config(env={})
    prompts: List[str] = []
    if a.file:
        with open(a.file, "r", encoding="utf-8") as f:
            prompts = [ln.strip() for ln in f if ln.strip()]
    elif a.prompt:
        prompts = [a.prompt]
    else:
        ap.print_help()
        return 2

    overall_ok = True
    for p in prompts:
        env = route(p, cfg)
        ok = env["_post_response_ok"]
        overall_ok = overall_ok and ok
        if a.json:
            print(json.dumps(env, indent=2, ensure_ascii=False))
        else:
            print("=" * 72)
            print(f"PROMPT: {p}")
            print(f"intent={env['intent']} | sub_advisors={env['sub_advisors']} | "
                  f"template={env['template']} | confidence={env['footer']['confidence']}")
            print(f"loaded refs={env['context_window']['loaded']} trimmed={env['context_window']['trimmed']}")
            print("-" * 72)
            print(env["body"])
            print("-" * 72)
            print(f"reasoning_trace: {env['footer']['reasoning_trace']}")
            print(f"sources: {env['footer']['sources']}")
            print(f"guardrails: {env['footer']['guardrails']}")
            if env["_violations"]:
                print(f"POST_RESPONSE violations: {env['_violations']}")
            print(f"post_response ok: {ok}")
        print()
    return 0 if overall_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())