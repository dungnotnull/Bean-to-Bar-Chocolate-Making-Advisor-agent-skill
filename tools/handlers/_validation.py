"""Schema validation with a graceful fallback when `jsonschema` is unavailable.

This keeps the skill dependency-light: if the optional `jsonschema` package is
installed we use it; otherwise we fall back to a small built-in validator that
covers the subset of JSON Schema (draft-07) features used by this skill's
schemas (type, enum, required, minimum, maximum, minItems, minLength,
additionalProperties:false, items, properties).
"""
from __future__ import annotations

from typing import Any, List, Optional

try:  # pragma: no cover - exercised only when the package is installed
    import jsonschema  # type: ignore

    _HAS_JSONSCHEMA = True
except Exception:  # pragma: no cover
    _HAS_JSONSCHEMA = False


def validate(instance: Any, schema: dict) -> List[str]:
    """Return a list of validation error strings (empty list means valid)."""
    if _HAS_JSONSCHEMA:
        validator = jsonschema.Draft7Validator(schema)
        return [f"{'/'.join(map(str, e.path)) or '<root>'}: {e.message}"
                for e in validator.iter_errors(instance)]

    errors: List[str] = []
    _validate_node(instance, schema, "<root>", errors)
    return errors


def _validate_node(instance: Any, schema: dict, path: str, errors: List[str]) -> None:
    if not isinstance(schema, dict):
        return

    expected_type = schema.get("type")
    if expected_type is not None and not _type_ok(instance, expected_type):
        errors.append(f"{path}: expected type {expected_type}, got {type(instance).__name__}")
        return

    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: {instance!r} not in enum {schema['enum']}")
        return

    if isinstance(instance, dict):
        props = schema.get("properties", {})
        for key in instance:
            if key not in props and schema.get("additionalProperties") is False:
                errors.append(f"{path}: additional property {key!r} not allowed")
            elif key in props:
                _validate_node(instance[key], props[key], f"{path}.{key}", errors)
        for req in schema.get("required", []):
            if req not in instance:
                errors.append(f"{path}: missing required property {req!r}")

    if isinstance(instance, list):
        items_schema = schema.get("items")
        if isinstance(items_schema, dict):
            for i, item in enumerate(instance):
                _validate_node(item, items_schema, f"{path}[{i}]", errors)
        min_items = schema.get("minItems")
        if isinstance(min_items, int) and len(instance) < min_items:
            errors.append(f"{path}: too few items ({len(instance)} < {min_items})")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        mn = schema.get("minimum")
        mx = schema.get("maximum")
        if isinstance(mn, (int, float)) and instance < mn:
            errors.append(f"{path}: {instance} < minimum {mn}")
        if isinstance(mx, (int, float)) and instance > mx:
            errors.append(f"{path}: {instance} > maximum {mx}")

    if isinstance(instance, str):
        ml = schema.get("minLength")
        if isinstance(ml, int) and len(instance) < ml:
            errors.append(f"{path}: string too short ({len(instance)} < {ml})")


def _type_ok(instance: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(instance, dict)
    if expected == "array":
        return isinstance(instance, list)
    if expected == "string":
        return isinstance(instance, str)
    if expected == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if expected == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    if expected == "boolean":
        return isinstance(instance, bool)
    if expected == "null":
        return instance is None
    return True  # unknown type keywords are lenient


def ok(result: dict, warnings: Optional[List[str]] = None) -> dict:
    """Build a successful tool envelope, optionally carrying warnings."""
    return {"ok": True, "warnings": list(warnings or []), "errors": [], "result": result}


def fail(errors: List[str], warnings: Optional[List[str]] = None) -> dict:
    return {"ok": False, "errors": errors or ["unknown error"],
            "warnings": warnings or []}