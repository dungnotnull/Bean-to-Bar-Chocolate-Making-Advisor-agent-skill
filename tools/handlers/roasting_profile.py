"""roasting_profile_calculator — compute a time/temperature roasting curve.

Deterministic: no LLM calls. Inputs validated against the JSON schema; the curve is
derived from the chosen school (low&slow / high&fast / balanced) and equipment.
"""
from __future__ import annotations

import json
import os
from typing import Any, Dict

from ._validation import validate, ok, fail

_SCHEMA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "schemas")

# School presets: (ramp_oven_c, dev_oven_c, dev_internal_c, dev_duration_min, total_min)
_SCHOOLS = {
    "low_slow":   {"ramp_oven": 130, "dev_oven": 120, "dev_internal": 120, "ramp_min": 12, "dev_min": 25},
    "balanced":   {"ramp_oven": 140, "dev_oven": 130, "dev_internal": 128, "ramp_min": 10, "dev_min": 18},
    "high_fast":  {"ramp_oven": 160, "dev_oven": 145, "dev_internal": 135, "ramp_min": 7,  "dev_min": 12},
}

_BEAN_NOTES = {
    "criollo":    "Delicate, low-bitterness; preserve origin with low&slow.",
    "trinitario": "Balanced complex; favor low&slow or balanced.",
    "forastero":  "Robust cocoa; tolerates balanced to high&fast.",
    "unknown":    "Unknown bean — assume robust; use balanced as a safe default.",
}


def _school_for(target_flavor: str, bean_type: str) -> str:
    if target_flavor == "preserve_origin":
        return "low_slow"
    if target_flavor == "develop_roast":
        return "high_fast"
    return "balanced"


def run(args: Dict[str, Any]) -> Dict[str, Any]:
    in_schema = _load_schema("roasting_profile_input.json")
    errs = validate(args, in_schema)
    if errs:
        return fail(errs)

    school_key = _school_for(args["target_flavor"], args["bean_type"])
    preset = _SCHOOLS[school_key]
    warnings = []

    # Moisture nudges the ramp phase duration.
    moisture = float(args.get("bean_moisture_pct", 7))
    if moisture > 7:
        ramp_min = preset["ramp_min"] + round((moisture - 7) * 1.5, 1)
        warnings.append(f"High pre-roast moisture ({moisture}%): ramp extended to {ramp_min} min.")
    else:
        ramp_min = preset["ramp_min"]

    equipment = args["equipment"]
    airflow = {"drum_roaster": "moderate", "convection_oven": "high",
               "home_convection": "high", "fluid_bed": "very high"}[equipment]
    if equipment == "drum_roaster":
        warnings.append("Drum roaster: rotate continuously; expect uneven heat without airflow.")

    curve = [
        {"step": "Ramp", "oven_c": preset["ramp_oven"],
         "internal_target_c": 100, "duration_min": ramp_min,
         "note": f"Drive off surface moisture; airflow {airflow}."},
        {"step": "Development", "oven_c": preset["dev_oven"],
         "internal_target_c": preset["dev_internal"],
         "duration_min": preset["dev_min"],
         "note": "Maillard/Strecker onset; aroma develops from precursors."},
        {"step": "Cool", "oven_c": None, "internal_target_c": None,
         "duration_min": 8, "note": "Rapid cool arrests development; prevents over-roast."},
    ]

    risk_flags = [
        "Do not exceed 150°C oven set-point unattended — smoke/fire risk.",
        "Ensure ventilation; cocoa roast smoke can irritate.",
    ]
    if args["batch_weight_g"] > 2000 and equipment in ("home_convection", "convection_oven"):
        risk_flags.append("Large batch in a home oven: rotate trays for even roasting.")

    checkpoints = [
        "Loose shell (winnowing readiness) by end of development.",
        "Even brown color; nutty/roasted aroma (not burnt).",
        f"Internal bean temperature reached {preset['dev_internal']}°C.",
    ]

    result = {
        "school": school_key,
        "curve": curve,
        "maillard_note": (f"Reducing sugars + amino acids (liberated in fermentation, RP#10) "
                          f"react at ~120-140C internal to form Strecker aldehydes "
                          f"(2-/3-methylbutanal, phenylacetaldehyde) and pyrazines "
                          f"(2,3,5-trimethylpyrazine) - the chocolate/roasted/nutty "
                          f"aroma (RP#12, RP#11). School {school_key} targets "
                          f"{preset['dev_internal']}C internal."),
        "risk_flags": risk_flags,
        "checkpoints": checkpoints,
    }
    if warnings:
        result["warnings_extra"] = warnings
    return ok(result, warnings)


def _load_schema(name: str) -> dict:
    with open(os.path.join(_SCHEMA_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


SCHEMA = _load_schema("roasting_profile_input.json")
