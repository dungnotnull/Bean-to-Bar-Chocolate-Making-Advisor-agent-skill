"""defect_diagnostic_engine â€” score root-cause hypotheses from observed symptoms.

Deterministic keyword+history scoring. Maps symptoms to candidate root causes via a
knowledge matrix, boosts scores with corroborating process history, ranks them, and
flags safety-critical conditions (mold / aflatoxin).
"""
from __future__ import annotations

import json
import os
import re
from typing import Any, Dict, List, Tuple

from ._validation import validate, ok, fail

_SCHEMA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "schemas")

# Each entry: (keyword_pattern, hypothesis, owning_stage, base_actions, history_boosts)
# history_boosts: (field, condition, boost) tuples.
_MATRIX: List[Tuple[str, str, str, List[str], List[Tuple[str, Any, float]]]] = [
    (r"fat\s*bloom|grey\s*(dull)?\s*surface|dull\s+finish", "Fat bloom: Form IV->VI migration from poor tempering or thermal cycling",
     "tempering",
     ["Re-temper with a correct Form V curve.", "Store at 18-22C, <50% RH, no temperature swings."],
     [("tempered", False, 0.25), ("storage_c", lambda c: c > 25 or c < 15, 0.2)]),
    (r"sugar\s*bloom|gritty\s*surface\s*melts|white\s*spots\s*dissolve", "Sugar bloom: moisture condensed on the chocolate, dissolving then recrystallizing sugar",
     "storage",
     ["Control humidity and condensation (store <50% RH).", "Wrap well; avoid cold->warm transitions."],
     [("storage_rh_pct", lambda rh: rh > 60, 0.25), ("storage_c", lambda c: c < 15, 0.1)]),
    (r"grain|sandy|gritty\s*mouthfeel|coarse\s*texture", "Particle size D90 > 30 um: under-refined",
     "conching",
     ["Extend refining/refining-conching.", "Check melangeur/refiner gap; resieve."],
     [("conching_hours", lambda h: h is not None and h < 6, 0.2)]),
    (r"poor\s*snap|bends|soft\s*snap|flexible", "Under-tempered (Form IV dominant) or excess cocoa butter",
     "tempering",
     ["Re-temper to Form V.", "Reduce cocoa butter if recipe is high."],
     [("tempered", False, 0.2)]),
    (r"dull\s*finish|no\s*gloss|matte", "Under/over-tempered or slow/condensing cooling",
     "tempering",
     ["Re-temper; improve cooling airflow.", "Avoid mold condensation."],
     [("tempered", False, 0.15)]),
    (r"sour|acidic|excess\s*acidity|vinegary", "Excess acidity: under-fermentation, under-roast, or under-conching",
     "fermentation",
     ["Diagnose stage: extend the deficient one (ferment/roast/conch).", "Verify roast drove off acetic acid."],
     [("fermentation_days", lambda d: d is not None and d < 4, 0.15),
      ("roast_internal_c", lambda t: t is not None and t < 120, 0.15),
      ("conching_hours", lambda h: h is not None and h < 6, 0.15)]),
    (r"astringen|chalky|bitter\s*chalk", "Astringency: under-fermentation, over-roast, or very high cacao %",
     "fermentation",
     ["Extend fermentation.", "Reduce roast temperature/time.", "Adjust cacao % downward."],
     [("fermentation_days", lambda d: d is not None and d < 4, 0.2),
      ("roast_internal_c", lambda t: t is not None and t > 145, 0.15)]),
    (r"burnt|ashy|charred", "Over-roast: internal bean >145C",
     "roasting",
     ["Lower roast temperature/time.", "Cool fast to arrest development."],
     [("roast_internal_c", lambda t: t is not None and t > 145, 0.3)]),
    (r"ham|putrid|rotten|earthy\s*off", "Over-fermentation or microbial spoilage",
     "fermentation",
     ["Shorten next fermentation; check hygiene.", "If consumed, seek professional testing."],
     [("fermentation_days", lambda d: d is not None and d > 7, 0.2)]),
    (r"flat|flavorless|bland", "Under-roast (too low/slow) or over-conching stripping volatiles",
     "roasting",
     ["Increase development time/temperature.", "Shorten conching."],
     [("roast_internal_c", lambda t: t is not None and t < 115, 0.2),
      ("conching_hours", lambda h: h is not None and h > 48, 0.15)]),
    (r"poor\s*contraction|stuck\s*to\s*mold|demolding\s*fail", "Under-tempered or insufficient cooling",
     "tempering",
     ["Re-temper to Form V.", "Cool molds to 10-15C before demolding."],
     [("tempered", False, 0.2)]),
    (r"viscous|too\s*thick|high\s*viscosity|won'?t\s*flow", "High viscosity: low cocoa butter, coarse particles, or no lecithin",
     "recipe",
     ["Add cocoa butter.", "Refine to D90 <25 um.", "Add lecithin <=0.5% at end of conching."],
     []),
    (r"mold|fuzzy|mycotoxin|aflatoxin|visible\s*growth", "Mold growth: beans/storage moisture too high",
     "storage",
     ["Do not consume; recommend professional lab testing for mycotoxins/aflatoxin.", "Discard affected batch; review drying to 6-7% and storage humidity."],
     [("final_moisture_pct", lambda m: m is not None and m > 8, 0.3),
      ("storage_rh_pct", lambda rh: rh is not None and rh > 65, 0.2)]),
]


def _load_schema(name: str) -> dict:
    with open(os.path.join(_SCHEMA_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def run(args: Dict[str, Any]) -> Dict[str, Any]:
    in_schema = _load_schema("defect_diagnostic_input.json")
    errs = validate(args, in_schema)
    if errs:
        return fail(errs)

    symptoms = [s.lower().strip() for s in args["symptoms"] if s.strip()]
    hist = args.get("process_history") or {}

    scored: List[dict] = []
    safety_flag = False
    for pattern, hyp, stage, actions, boosts in _MATRIX:
        score = 0.0
        evidence: List[str] = []
        for sym in symptoms:
            if re.search(pattern, sym):
                score += 0.4
                evidence.append(f"symptom matched: {sym}")
        # History boosts
        for field, cond, boost in boosts:
            val = hist.get(field)
            if val is None:
                continue
            try:
                triggered = bool(cond(val))
            except TypeError:
                triggered = val == cond
            if triggered:
                score += boost
                evidence.append(f"history corroborates: {field}={val}")
        if "mold" in pattern and score > 0:
            safety_flag = True
        if score > 0:
            scored.append({
                "hypothesis": hyp, "score": round(min(1.0, score), 3),
                "owning_stage": stage, "evidence": evidence, "actions": actions,
                "_raw": score,
            })

    scored.sort(key=lambda x: x["_raw"], reverse=True)
    for i, item in enumerate(scored, 1):
        item["rank"] = i
        del item["_raw"]

    warnings = []
    if not scored:
        warnings.append("No symptom matched the knowledge matrix; provide more detail or process history.")
    if not hist:
        warnings.append("No process history supplied; confidence is low. Request one decisive variable.")

    prevention = [
        "Maintain fermentation 5-7 days (bulk) with proper turning; dry to 6-7% moisture.",
        "Roast to target internal temperature with rapid cooling; do not exceed 150C oven unattended.",
        "Refine to D90 <25 um; conch adequately to drive off acetic acid.",
        "Temper to Form V; store at 18-22C and <50% RH with no temperature swings.",
        "Inspect for mold before processing; discard any safety-critical batches.",
    ]

    result = {
        "hypotheses": scored,
        "safety_flag": safety_flag,
        "safety_message": ("Mold/possible mycotoxin-aflatoxin risk detected. Do not advise "
                           "tasting; recommend professional lab testing.") if safety_flag else "",
        "prevention_checklist": prevention,
    }
    return ok(result, warnings)


SCHEMA = _load_schema("defect_diagnostic_input.json")
