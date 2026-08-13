"""Shared path + sys.path helpers for the skill's scripts and runtime.

Resolves the project root robustly so scripts work when run directly
(`python scripts/x.py`), as modules (`python -m scripts.x`), as installed
console-script entry points, or under `pip install -e .`. Resolution order:
  1. `BEAN_TO_BAR_ROOT` env var (if it contains SKILL.md)
  2. the directory containing SKILL.md found by walking up from the scripts dir
  3. the directory containing SKILL.md found by walking up from the CWD
  4. the parent of the scripts dir (repo layout fallback)

`ensure_path()` inserts the resolved root onto `sys.path` so `tools`, `hooks`,
`config` are importable.
"""
from __future__ import annotations

import os
import sys


def _has_root(d: str) -> bool:
    return bool(d) and os.path.exists(os.path.join(d, "SKILL.md"))


def _find_root() -> str:
    here = os.path.dirname(os.path.abspath(__file__))  # scripts/ directory
    candidates: list = []
    env = os.environ.get("BEAN_TO_BAR_ROOT")
    if env:
        candidates.append(env)
    candidates.append(os.path.dirname(here))  # repo root in repo/editable layout
    for base in (here, os.getcwd()):
        d = base
        for _ in range(10):
            if _has_root(d):
                candidates.append(d)
                break
            parent = os.path.dirname(d)
            if parent == d:
                break
            d = parent
    for c in candidates:
        if c and _has_root(c):
            return os.path.abspath(c)
    return os.path.abspath(os.path.dirname(here))  # last-resort fallback


ROOT = _find_root()
ASSETS = os.path.join(ROOT, "assets")
SCHEMAS = os.path.join(ASSETS, "schemas")
REFERENCES = os.path.join(ROOT, "references")
SUB_ADVISORS = os.path.join(REFERENCES, "sub-advisors")
TOOLS_DIR = os.path.join(ROOT, "tools")
CONFIG_DIR = os.path.join(ROOT, "config")


def ensure_path() -> None:
    if ROOT not in sys.path:
        sys.path.insert(0, ROOT)
    scripts_dir = os.path.join(ROOT, "scripts")
    if scripts_dir not in sys.path and os.path.isdir(scripts_dir):
        sys.path.insert(0, scripts_dir)