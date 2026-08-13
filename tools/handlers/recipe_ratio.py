"""recipe_ratio_calculator â€” mass-balance a chocolate recipe from cacao percentage.

Deterministic: no LLM calls. Given a target cacao percentage, product type and batch
weight, it enforces a 100% mass balance and returns per-component grams plus a
sensory prediction and an allergen note.
"""
from __future__ import annotations

import json
import os
from typing import Any, Dict, List

from ._validation import validate, ok, fail

_SCHEMA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "schemas")


def _load_schema(name: str) -> dict:
    with open(os.path.join(_SCHEMA_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def run(args: Dict[str, Any]) -> Dict[str, Any]:
    in_schema = _load_schema("recipe_ratio_input.json")
    errs = validate(args, in_schema)
    if errs:
        return fail(errs)

    product = args["product"]
    cacao_pct = float(args["cacao_pct"])
    batch = float(args["batch_weight_g"])
    added_cb = float(args.get("added_cocoa_butter_pct", 5))
    lecithin = float(args.get("lecithin_pct", 0.3))
    milk_solids = float(args.get("milk_solids_pct", 0))
    warnings: List[str] = []

    if product == "white" and cacao_pct < 28:
        return fail([f"White chocolate needs >=28% cacao (cocoa butter); got {cacao_pct}%."])
    if product == "milk" and cacao_pct > 60:
        warnings.append(f"High cacao ({cacao_pct}%) for milk chocolate â€” verify intent.")
    if product == "dark" and milk_solids > 0:
        warnings.append("Milk solids supplied for a 'dark' product â€” treating as hybrid dark.")
    if product in ("milk", "white") and milk_solids <= 0:
        warnings.append(f"{product} chocolate usually contains milk solids; none supplied.")
    if lecithin > 0.5:
        warnings.append(f"Lecithin {lecithin}% above 0.5% risks viscosity rebound; reduce.")

    # Mass balance: total = cacao% + sugar% + milk% + lecithin% = 100%
    sugar_pct = round(100.0 - cacao_pct - milk_solids - lecithin, 3)
    if sugar_pct < 0:
        return fail([f"Targets sum >100% (cacao {cacao_pct} + milk {milk_solids} + "
                     f"lecithin {lecithin}); cannot allocate sugar. Reduce a component."])
    if sugar_pct < 5 and product == "dark":
        warnings.append(f"Very low sugar ({sugar_pct}%): extremely intense/bitter dark bar.")

    components = []
    cocoa_mass_pct = round(cacao_pct - added_cb, 3)
    if cocoa_mass_pct < 0:
        return fail([f"added_cocoa_butter_pct ({added_cb}) exceeds cacao_pct ({cacao_pct})."])
    components.append({"component": "cocoa_mass", "pct": cocoa_mass_pct,
                       "grams": round(batch * cocoa_mass_pct / 100, 1)})
    if added_cb > 0:
        components.append({"component": "cocoa_butter", "pct": added_cb,
                           "grams": round(batch * added_cb / 100, 1)})
    if sugar_pct > 0:
        components.append({"component": "sugar", "pct": sugar_pct,
                           "grams": round(batch * sugar_pct / 100, 1)})
    if milk_solids > 0:
        components.append({"component": "milk_solids", "pct": milk_solids,
                           "grams": round(batch * milk_solids / 100, 1)})
    if lecithin > 0:
        components.append({"component": "lecithin", "pct": lecithin,
                           "grams": round(batch * lecithin / 100, 2)})

    # Sensory prediction (0â€“5 scales).
    sweetness = max(0, min(5, round(5 - (cacao_pct - 50) / 8)))
    bitterness = max(0, min(5, round((cacao_pct - 50) / 8)))
    if milk_solids > 0:
        sweetness = min(5, sweetness + 1)
        bitterness = max(0, bitterness - 1)
    if added_cb >= 8:
        melt = "fast"
    elif added_cb >= 3:
        melt = "medium"
    else:
        melt = "slow"
    texture = "smooth (target D90 15-25 um); refine & conch adequately."

    allergen_note = "Contains lecithin (emulsifier - confirm soy vs sunflower source)."
    if milk_solids > 0:
        allergen_note += " Contains milk - declare milk allergen and avoid cross-contact."

    result = {
        "components": components,
        "sensory_prediction": {
            "sweetness": sweetness, "bitterness": bitterness,
            "melt": melt, "texture": texture,
        },
        "allergen_note": allergen_note,
    }
    return ok(result, warnings)


SCHEMA = _load_schema("recipe_ratio_input.json")
