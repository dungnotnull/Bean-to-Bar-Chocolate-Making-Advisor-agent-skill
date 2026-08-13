"""validate_config.py — validate config files + environment overrides.

Loads the config bundle, reports any env-validation errors, and prints a summary.
Exit 0 if healthy, 1 if env errors present.
"""
from __future__ import annotations

import os
import sys

from _paths import ensure_path
ensure_path()

from config.config import load_config  # type: ignore


def main() -> int:
    cfg = load_config()
    print("Config validation")
    print(f"  router.default_confidence : {cfg.router.default_confidence}")
    print(f"  llm.model.temperature      : {cfg.llm.model.temperature}")
    print(f"  llm.model.max_tokens        : {cfg.llm.model.max_tokens}")
    print(f"  feature_flags.log_level     : {cfg.flags.log_level}")
    print(f"  context.default_budget      : {cfg.context.default_budget_tokens}")
    enabled_tools = [k for k, v in cfg.flags_dict.get("tools", {}).items() if v]
    print(f"  enabled tools               : {len(enabled_tools)}/{len(cfg.flags_dict.get('tools', {}))}")
    if cfg.env_warnings:
        print("  env overrides:")
        for w in cfg.env_warnings:
            print(f"    - {w}")
    if cfg.env_errors:
        print("  ENV ERRORS:")
        for e in cfg.env_errors:
            print(f"    - {e}", file=sys.stderr)
        return 1
    print("  OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())