"""Type-safe configuration loader for the Bean-to-Bar Chocolate Advisor.

Loads `skill.config.json`, `llm.config.json`, `feature_flags.json`, and applies
overrides from environment variables validated against `env.schema.json` using the
built-in validator in `tools/handlers/_validation.py` (jsonschema optional).

Usage:
    from config.config import load_config
    cfg = load_config()
    cfg.router.default_confidence   # 'medium'
    cfg.llm.temperature              # 0.2 (or env override)
    cfg.flags.tools['recipe_ratio_calculator']
"""
from __future__ import annotations

import json
import os
from types import SimpleNamespace
from typing import Any, Dict

from tools.handlers._validation import validate

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load_json(name: str) -> dict:
    with open(os.path.join(_HERE, name), "r", encoding="utf-8") as f:
        return json.load(f)


def _wrap(value: Any) -> Any:
    """Recursively wrap dicts as SimpleNamespace for attribute access; lists/scalars pass through."""
    if isinstance(value, dict):
        return SimpleNamespace(**{k: _wrap(v) for k, v in value.items()})
    return value


# Mapping: env var -> (config path tuple, coercion). 'bool' parses '1/true/yes' etc.
_ENV_MAP = {
    "CHOCO_ADVISOR_LOG_LEVEL":          (("feature_flags", "log_level"), "str"),
    "CHOCO_ADVISOR_LLM_MODEL":          (("llm", "model", "primary"), "str"),
    "CHOCO_ADVISOR_LLM_FALLBACK_MODEL": (("llm", "model", "fallback"), "str"),
    "CHOCO_ADVISOR_LLM_MAX_TOKENS":     (("llm", "model", "max_tokens"), "int"),
    "CHOCO_ADVISOR_LLM_TEMPERATURE":   (("llm", "model", "temperature"), "float"),
    "CHOCO_ADVISOR_CONTEXT_BUDGET_TOKENS": (("skill", "context", "default_budget_tokens"), "int"),
    "CHOCO_ADVISOR_ENABLE_FALLBACK":   (("llm", "fallback", "enabled"), "bool"),
    "CHOCO_ADVISOR_TELEMETRY_ENABLED": (("feature_flags", "telemetry", "emit_structured_diagnostics"), "bool"),
}


def _coerce(value: str, kind: str):
    if kind == "str":
        return value
    if kind == "int":
        return int(value)
    if kind == "float":
        return float(value)
    if kind == "bool":
        return value.strip().lower() in ("1", "true", "yes", "on")
    raise ValueError(f"unknown coercion {kind}")


def _set_path(root: dict, path: tuple, value) -> None:
    node = root
    for key in path[:-1]:
        node = node.setdefault(key, {})
    node[path[-1]] = value


class Config:
    """Validated, environment-overridable config bundle."""

    def __init__(self, skill: dict, llm: dict, flags: dict, env_errors: list,
                 env_warnings: list):
        self.skill_dict = skill
        self.llm_dict = llm
        self.flags_dict = flags
        self.router = _wrap(skill["router"])
        self.output = _wrap(skill["output"])
        self.confidence_thresholds = _wrap(skill["confidence_thresholds"])
        self.context = _wrap(skill["context"])
        self.llm = _wrap(llm)
        self.flags = _wrap(flags)
        self.env_errors = env_errors
        self.env_warnings = env_warnings

    def to_dict(self) -> Dict[str, Any]:
        return {"skill": self.skill_dict, "llm": self.llm_dict,
                "feature_flags": self.flags_dict}

    def is_tool_enabled(self, tool_id: str) -> bool:
        return bool(self.flags_dict.get("tools", {}).get(tool_id, True))

    def is_sub_advisor_enabled(self, sub_id: str) -> bool:
        return bool(self.flags_dict.get("sub_advisors", {}).get(sub_id, True))


def load_config(env: Dict[str, str] | None = None) -> Config:
    """Load config files, validate env overrides against env.schema.json, apply them."""
    env = env if env is not None else dict(os.environ)
    skill = _load_json("skill.config.json")
    llm = _load_json("llm.config.json")
    flags = _load_json("feature_flags.json")
    env_schema = _load_json("env.schema.json")

    # Build the effective env dict restricted to schema-known keys, coerced.
    env_props = env_schema["properties"]
    effective_env: Dict[str, Any] = {}
    env_warnings: list = []
    env_errors: list = []

    for var, spec in env_props.items():
        if var in env and env[var] != "":
            raw = env[var]
            coerced = raw
            t = spec.get("type", "string")
            try:
                if t == "integer":
                    coerced = int(raw)
                elif t == "number":
                    coerced = float(raw)
                elif t == "boolean":
                    coerced = raw.strip().lower() in ("1", "true", "yes", "on")
                elif t == "string":
                    coerced = str(raw)
            except (TypeError, ValueError) as e:
                env_errors.append(f"{var}: cannot coerce {raw!r} to {t} ({e})")
                continue
            # Validate against the single-property schema.
            single_schema = {"type": t}
            if "enum" in spec:
                single_schema["enum"] = spec["enum"]
            if "minimum" in spec:
                single_schema["minimum"] = spec["minimum"]
            if "maximum" in spec:
                single_schema["maximum"] = spec["maximum"]
            errs = validate(coerced, single_schema)
            if errs:
                env_errors.append(f"{var}: {errs[0]}")
                continue
            effective_env[var] = coerced
        else:
            # Apply schema default if present.
            if "default" in spec:
                effective_env[var] = spec["default"]

    # Apply env overrides into the config dicts via _ENV_MAP.
    for var, (path, kind) in _ENV_MAP.items():
        if var in effective_env:
            target_root = {
                "skill": skill, "llm": llm, "feature_flags": flags,
            }[path[0]]
            _set_path(target_root, path[1:], effective_env[var])
            if var in env:
                env_warnings.append(f"env override: {var} -> {'.'.join(path)}")

    return Config(skill, llm, flags, env_errors, env_warnings)


# Backwards-friendly alias.
load = load_config

__all__ = ["Config", "load_config", "load"]