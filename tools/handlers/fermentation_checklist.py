"""fermentation_checklist_generator â€” generate a per-day fermentation & drying plan."""
from __future__ import annotations

import json
import os
from typing import Any, Dict, List

from ._validation import validate, ok, fail

_SCHEMA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "schemas")

# Phase windows as fractions of total duration (days).
_PHASE_WINDOWS = [
    ("yeast",   0.00, 0.20),   # 0-1 day for a 5-day ferment
    ("lab",     0.20, 0.45),
    ("aab",     0.40, 0.75),
    ("oxidation", 0.70, 1.00),
]

_PHASE_TEXT = {
    "yeast": ("Yeast (anaerobic)", "25-35C, ethanol + CO2; pulp drains. Check heat onset."),
    "lab": ("Lactic-acid bacteria", "citrate+sugars -> lactic/acetic; pH drops; bean death ~50C."),
    "aab": ("Acetic-acid bacteria", "ethanol -> acetic acid; 45-50C; proteolysis liberates precursors."),
    "oxidation": ("Aerobic oxidation", "aeration oxidizes acetic acid; pH 4.5-5.2; brown color."),
}

_BEAN_DEFAULTS = {
    "forastero": {"days": 6, "peak_c": 48, "end_pH": "4.6-5.0"},
    "trinitario": {"days": 5, "peak_c": 47, "end_pH": "4.5-5.2"},
    "criollo": {"days": 3, "peak_c": 45, "end_pH": "4.8-5.3"},
}


def _load_schema(name: str) -> dict:
    with open(os.path.join(_SCHEMA_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def run(args: Dict[str, Any]) -> Dict[str, Any]:
    in_schema = _load_schema("fermentation_checklist_input.json")
    errs = validate(args, in_schema)
    if errs:
        return fail(errs)

    bean = args["bean_type"]
    duration = int(args["duration_days"])
    drying = args.get("drying_method", "sun")
    preset = _BEAN_DEFAULTS[bean]
    warnings: List[str] = []

    if duration < 4 and bean == "forastero":
        warnings.append(f"{duration} days is short for Forastero (typical {preset['days']}); expect weak precursors/astringency.")
    if duration > 4 and bean == "criollo":
        warnings.append(f"{duration} days is long for Criollo (typical {preset['days']}); risk hammy/putrid off-notes.")

    phases: List[dict] = []
    # Build a day-by-day checklist assigning the active phase per day.
    for day_idx in range(duration):
        day = day_idx + 1
        frac = day_idx / max(1, duration)
        active = None
        for name, start, end in _PHASE_WINDOWS:
            if start <= frac < end:
                active = name
                break
        if active is None:
            active = "oxidation"
        label, targets = _PHASE_TEXT[active]
        checkpoint = (f"Probe mass temp (target peak ~{preset['peak_c']}C); "
                      f"sample pH (end target {preset['end_pH']}); "
                      f"{'turn' if active in ('aab','oxidation') else 'observe'} the mass.")
        phases.append({"day": f"Day {day}", "phase": label, "targets": targets, "checkpoint": checkpoint})

    turning: List[str] = []
    for d in range(2, duration + 1):
        turning.append(f"Day {d}: turn/aerate every 24-48h after day 2 for even fermentation.")
    if duration <= 2:
        turning = ["Day 2+: turn/aerate every 24-48h (short ferment - minimal turning window)."]

    drying_methods = {
        "sun": "Sun-dry, 5-7 days, surface temp <=45-50C, target 6-7% moisture.",
        "forced_air": "Forced-air dry at <=50C over 2-3 days, target 6-7% moisture; avoid >60C (acid/sulfur fixation).",
        "mixed": "Sun + supplemental forced air; target 6-7% moisture; do not exceed 50C.",
    }

    safety_flags = [
        "If stored >8% moisture, mold/aflatoxin risk is high - discard or professionally test.",
        "Do not taste-test moldy or off-fermented beans; route to professional lab testing.",
        "Maintain hygiene to avoid spoilage organisms during the yeast phase.",
    ]

    result = {
        "phases": phases,
        "turning_schedule": turning,
        "drying_plan": drying_methods[drying],
        "safety_flags": safety_flags,
    }
    return ok(result, warnings)


SCHEMA = _load_schema("fermentation_checklist_input.json")
