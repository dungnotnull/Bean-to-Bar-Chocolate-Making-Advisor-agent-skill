"""tempering_curve_planner â€” compute the three-step Form V tempering curve."""
from __future__ import annotations

import json
import os
from typing import Any, Dict

from ._validation import validate, ok, fail

_SCHEMA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "schemas")

# Per-chocolate-type targets: (melt, nucleation, working)
_CURVES = {
    "dark":  {"melt": 50, "nucleation": 28, "working": 31, "bloom_risk_base": "medium"},
    "milk":  {"melt": 45, "nucleation": 27, "working": 29, "bloom_risk_base": "medium"},
    "white": {"melt": 45, "nucleation": 27, "working": 30, "bloom_risk_base": "high"},
}

_METHOD_NOTES = {
    "seeding": "Add 1â€“5% tempered seed at the nucleation step, then warm to working temp.",
    "tabling": "Pour 2/3 onto a cool marble slab, work to thickened paste, mix back to warm mass.",
    "mycryo":  "Add cocoa-butter powder (~1â€“2% of mass) at working temp; simpler but costlier.",
}


def _load_schema(name: str) -> dict:
    with open(os.path.join(_SCHEMA_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def run(args: Dict[str, Any]) -> Dict[str, Any]:
    in_schema = _load_schema("tempering_curve_input.json")
    errs = validate(args, in_schema)
    if errs:
        return fail(errs)

    ctype = args["chocolate_type"]
    method = args["method"]
    preset = _CURVES[ctype]
    warnings = []

    if method == "seeding":
        seed = float(args.get("seed_pct", 3))
        if seed < 1 or seed > 10:
            return fail([f"seed_pct {seed} out of range 1â€“10"])
        if seed > 5:
            warnings.append("High seed % may over-thicken the mass; reduce if it gets stiff.")

    curve = [
        {"step": "Melt", "target_c": preset["melt"],
         "purpose": "Erase all crystal memory (destroy forms Iâ€“IV)."},
        {"step": "Cool (nucleation)", "target_c": preset["nucleation"],
         "purpose": "Seed Form IV/V nuclei; many small crystals."},
        {"step": "Warm (working)", "target_c": preset["working"],
         "purpose": "Melt Form IV, grow Form V â€” the stable beta form."},
    ]

    bloom_risk = preset["bloom_risk_base"]
    if ctype == "white":
        warnings.append("White chocolate has no cocoa solids to mask bloom; storage control is critical.")
        bloom_risk = "high"

    rationale = ("Form V (beta) cocoa-butter crystals give the desired snap, gloss, "
                 "contraction for demolding, and a near-body-temperature melt. The "
                 "three-step curve nucleates Form V then melts off the unstable Form IV.")

    checkpoints = [
        "Spatula test: a thin smear sets in 3â€“5 min with streak-free satin gloss.",
        "Snap test: a broken piece gives a clean snap and bright cross-section.",
        "Contraction: piece releases cleanly from the mold without sticking.",
        f"Method cue: {_METHOD_NOTES[method]}",
    ]

    result = {
        "curve": curve,
        "form_v_rationale": rationale,
        "bloom_risk": bloom_risk,
        "checkpoints": checkpoints,
    }
    return ok(result, warnings)


SCHEMA = _load_schema("tempering_curve_input.json")
