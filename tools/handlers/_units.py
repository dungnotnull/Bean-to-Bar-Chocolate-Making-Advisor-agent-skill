"""Input-unit normalization for the tool handlers.

Lets a user pass natural-language-ish quantities ("1 kg", "1kg", "1000 g",
"2.2 lb") and coerces them to the schema's declared unit before the handler runs.
Schemas opt in by adding a custom ``"x-unit"`` field to a property, e.g.::

    "batch_weight_g": { "type": "number", "x-unit": "mass:gram" }

Currently supports mass units (g, kg, mg, lb, oz) targeting grams; everything else
is left untouched (the handler's own schema validation still rejects bad input).
"""
from __future__ import annotations

import re
from typing import Any, Dict

# unit -> factor to convert into grams
_MASS_TO_G = {
    "g": 1.0, "gram": 1.0, "grams": 1.0,
    "kg": 1000.0, "kilo": 1000.0, "kilogram": 1000.0, "kilograms": 1000.0,
    "mg": 0.001, "milligram": 0.001, "milligrams": 0.001,
    "lb": 453.59237, "lbs": 453.59237, "pound": 453.59237, "pounds": 453.59237,
    "oz": 28.349523125, "ounce": 28.349523125, "ounces": 28.349523125,
}

# target-unit -> known aliases of that unit dimension
_TARGET_ALIASES = {
    "mass:gram": set(_MASS_TO_G),
}

_QTY_RE = re.compile(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*([a-zA-Z]*)\s*$")


def _parse_mass(value: Any, target_alias_set) -> float:
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if not isinstance(value, str):
        raise ValueError(f"cannot parse mass from {value!r}")
    m = _QTY_RE.match(value)
    if not m:
        raise ValueError(f"unparseable quantity {value!r}")
    amount = float(m.group(1))
    unit = m.group(2).lower() or "g"
    if unit not in target_alias_set:
        raise ValueError(f"unknown mass unit {unit!r}")
    return amount * _MASS_TO_G[unit]


def _coerce_number(value: Any) -> Any:
    """Coerce a numeric-looking string to int/float per its shape."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return value
    if isinstance(value, str):
        s = value.strip()
        if re.match(r"^[+-]?\d+$", s):
            return int(s)
        if re.match(r"^[+-]?\d+\.\d+$", s):
            return float(s)
        # quantity with unit like "1.5 kg" handled by the unit path, not here
    return value


def normalize(args: Dict[str, Any], input_schema: dict) -> Dict[str, Any]:
    """Return a copy of ``args`` with unit-bearing and numeric fields normalized.

    - For properties declaring ``"x-unit"``, parse the value into the target unit.
    - For properties declaring a numeric ``type`` and given a bare numeric string,
      coerce the string to a number.
    Unknown properties are passed through; schema validation later rejects the rest.
    """
    out: Dict[str, Any] = dict(args)
    props = input_schema.get("properties", {}) or {}
    for key, value in list(args.items()):
        spec = props.get(key)
        if not spec:
            continue
        xunit = spec.get("x-unit")
        if xunit in _TARGET_ALIASES:
            try:
                if xunit.startswith("mass:"):
                    out[key] = _parse_mass(value, _TARGET_ALIASES[xunit])
            except ValueError:
                # leave as-is; the handler's validator will report the bad value
                pass
            continue
        t = spec.get("type")
        if t in ("number", "integer") and isinstance(value, str):
            coerced = _coerce_number(value)
            if isinstance(coerced, (int, float)):
                out[key] = coerced
    return out


def run_normalized(handler, args: Dict[str, Any], input_schema: dict) -> Dict[str, Any]:
    """Normalize args, then invoke a handler module's ``run``."""
    return handler.run(normalize(args, input_schema))