"""build_reference_cache.py — emit assets/reference_cache.json for fast runtime resolution.

Parses the SKILL.md registry table, tools/registry.json, and a single intent→template
map (defined here as the source of truth) into one cache file the router/resolver
reads instead of re-parsing SKILL.md at request time. validate_skill.py refreshes it.
"""
from __future__ import annotations

import json
import os
import re
import sys

from _paths import ensure_path, ROOT, ASSETS, TOOLS_DIR, CONFIG_DIR
ensure_path()


# Single source of truth: intent -> (template, tool_id|None, [owning sub-advisors]).
# Mirrors SKILL.md §3 and scripts/run_routing.py _INTENT_PLAN.
INTENT_MAP = {
    "process_end_to_end": ("Process Brief", None, ["fermentation_drying", "roasting_maillard",
        "conching_particlesize", "tempering_polymorphism", "flavor_terroir",
        "recipe_formulation", "defect_diagnostic"]),
    "explain_process": ("Process Brief", None, ["fermentation_drying", "roasting_maillard",
        "conching_particlesize", "tempering_polymorphism"]),
    "roasting_design": ("Roasting Profile Card", "roasting_profile_calculator", ["roasting_maillard"]),
    "tempering_help": ("Tempering Protocol Memo", "tempering_curve_planner", ["tempering_polymorphism"]),
    "defect_troubleshoot": ("Diagnostic Memo", "defect_diagnostic_engine", ["defect_diagnostic"]),
    "flavor_analysis": ("Flavor Profile Report", "flavor_profile_mapper", ["flavor_terroir"]),
    "recipe_design": ("Recipe Formulation Sheet", "recipe_ratio_calculator", ["recipe_formulation"]),
    "fermentation_plan": ("Fermentation Plan", "fermentation_checklist_generator", ["fermentation_drying"]),
    "conching_plan": ("Conching Plan", None, ["conching_particlesize"]),
}


def _parse_sub_advisors(skill_md: str) -> dict:
    rows = re.findall(
        r"\|\s*`(?P<id>[a-z_]+)`\s*\|\s*(?P<name>[^|]+)\|\s*`(?P<ref>[^|]+\.md)`\s*\|"
        r"\s*(?P<method>[^|]+)\|\s*(?P<tools>[^|]+)\|", skill_md)
    out = {}
    for sid, _name, ref, method, tools_cell in rows:
        tools = [t.strip().strip("`") for t in tools_cell.split(",") if t.strip().strip("`")]
        out[sid] = {"reference": ref, "methodology": method.strip(), "tools": tools,
                    "enabled": True}
    return out


def main() -> int:
    with open(os.path.join(ROOT, "SKILL.md"), "r", encoding="utf-8") as f:
        skill_md = f.read()
    subs = _parse_sub_advisors(skill_md)
    if not subs:
        print("ERROR: could not parse sub-advisor table", file=sys.stderr)
        return 2

    with open(os.path.join(TOOLS_DIR, "registry.json"), "r", encoding="utf-8") as f:
        tools_reg = json.load(f)
    tools = {t["id"]: {"input_schema": t["input_schema"],
                      "output_schema": t["output_schema"],
                      "owning_sub_advisor": t["owning_sub_advisor"],
                      "enabled": True} for t in tools_reg["tools"]}

    # Feature-flag gating.
    flags_path = os.path.join(CONFIG_DIR, "feature_flags.json")
    with open(flags_path, "r", encoding="utf-8") as f:
        flags = json.load(f)
    for sid in subs:
        subs[sid]["enabled"] = bool(flags.get("sub_advisors", {}).get(sid, True))
    for tid in tools:
        tools[tid]["enabled"] = bool(flags.get("tools", {}).get(tid, True))

    intents = {k: {"template": v[0], "tool": v[1], "sub_advisors": v[2]}
               for k, v in INTENT_MAP.items()}

    cache = {
        "version": "1.0.0",
        "source": "SKILL.md + tools/registry.json + config/feature_flags.json",
        "sub_advisors": subs,
        "tools": tools,
        "intents": intents,
        "default_intent": "explain_process",
    }
    out = os.path.join(ASSETS, "reference_cache.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2, ensure_ascii=False)
    print(f"Wrote {out}")
    print(f"  sub_advisors: {len(subs)} | tools: {len(tools)} | intents: {len(intents)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())