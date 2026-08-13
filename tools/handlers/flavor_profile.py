"""flavor_profile_mapper — map a cacao origin to a flavor-wheel scorecard."""
from __future__ import annotations

import json
import os
from typing import Any, Dict, List

from ._validation import validate, ok, fail

_SCHEMA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "schemas")
_DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "data")

# Canonical flavor-wheel order (matches assets/data/flavor_wheel.json).
_WHEEL_ORDER = ["cocoa", "fruity", "floral", "herbal_vegetative", "nutty",
                "caramel", "spice", "roasted", "sweet", "acidic"]

_WHEEL_CACHE = None
_ORIGINS_CACHE = None


def _category_descriptors() -> dict:
    """Map flavor-wheel category -> first descriptor string (from flavor_wheel.json)."""
    global _WHEEL_CACHE
    if _WHEEL_CACHE is None:
        with open(os.path.join(_DATA_DIR, "flavor_wheel.json"), "r", encoding="utf-8") as f:
            wheel = json.load(f)
        _WHEEL_CACHE = {
            c["category"]: (c["descriptors"][0] if c.get("descriptors") else c["category"])
            for c in wheel["categories"]
        }
    return _WHEEL_CACHE


def _origins() -> dict:
    """Load the full origin profile data (single source of truth: origin_profiles.json)."""
    global _ORIGINS_CACHE
    if _ORIGINS_CACHE is None:
        with open(os.path.join(_DATA_DIR, "origin_profiles.json"), "r", encoding="utf-8") as f:
            payload = json.load(f)
        _ORIGINS_CACHE = payload["origins"]
    return _ORIGINS_CACHE


_DEFAULT = {
    "variety_tendency": "unknown",
    "scorecard": {"cocoa": 3, "roasted": 2, "nutty": 2, "caramel": 2, "fruity": 2,
                  "acidic": 2, "floral": 2, "spice": 1},
    "notes": ["unknown origin - generic fine-flavor tendency assumed"],
    "pairings": ["milk", "coffee", "nuts"],
}


def _load_schema(name: str) -> dict:
    with open(os.path.join(_SCHEMA_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def run(args: Dict[str, Any]) -> Dict[str, Any]:
    in_schema = _load_schema("flavor_profile_input.json")
    errs = validate(args, in_schema)
    if errs:
        return fail(errs)

    origin = (args.get("origin") or "").lower().strip()
    roast = args.get("roast_level", "unknown")

    origins = _origins()
    matched = None
    for key, data in origins.items():
        norm_key = key.replace("_", " ")
        if key in origin or origin in key or norm_key in origin or origin in norm_key:
            matched = (key, data)
            break
    if matched is None:
        matched = (None, _DEFAULT)

    key, data = matched
    # Build full wheel scorecard in canonical order; missing -> 0.
    scorecard: List[dict] = []
    descriptors = _category_descriptors()
    for cat in _WHEEL_ORDER:
        intensity = int(data["scorecard"].get(cat, 0))
        note = descriptors.get(cat, cat) if intensity > 0 else ""
        scorecard.append({"category": cat, "intensity": intensity, "notes": note})

    origin_notes = list(data["notes"])
    process_notes: List[str] = []
    if roast == "dark":
        process_notes.append("Heavy roast boosts pyrazine/roasted notes, masking some origin notes.")
        for item in scorecard:
            if item["category"] == "roasted" and item["intensity"] < 5:
                item["intensity"] = min(5, item["intensity"] + 1)
    elif roast == "light":
        process_notes.append("Light roast preserves origin notes but may leave acidity/astringency forward.")
    elif roast == "medium":
        process_notes.append("Medium roast balances origin notes and roast development.")

    variety = args.get("variety", "unknown")
    if variety == "criollo":
        origin_notes.append("Criollo genetics: delicate, low-bitterness, floral.")
    elif variety == "trinitario":
        origin_notes.append("Trinitario genetics: complex, balanced.")
    elif variety == "forastero":
        origin_notes.append("Forastero genetics: robust cocoa, classic base.")

    warnings = []
    if key is None:
        warnings.append(f"Origin '{origin}' not in registry ({len(origins)} known); using a "
                        "generic fine-flavor tendency. Treat as assumption.")

    result = {
        "origin_matched": key,
        "scorecard": scorecard,
        "origin_notes": origin_notes,
        "process_notes": process_notes,
        "pairings": list(data["pairings"]),
    }
    return ok(result, warnings)


SCHEMA = _load_schema("flavor_profile_input.json")
