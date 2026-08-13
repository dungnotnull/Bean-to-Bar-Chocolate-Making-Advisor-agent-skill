"""validate_skill.py â€” verify the skill is internally consistent.

Checks:
1. Every sub-advisor row in SKILL.md has its reference file on disk.
2. tools/registry.json ids each have a handler in tools/handlers/__init__.py TOOLS.
3. Every tool's input/output schema file exists.
4. Every config file is valid JSON.
5. (Optional) the manifest matches the filesystem (built first if missing).
6. Hooks package imports and exposes HOOKS.
7. Each data file (assets/data/*.json) is valid JSON.

Exit code 0 = healthy, non-zero = problems found (printed to stderr).
"""
from __future__ import annotations

import json
import os
import re
import sys

from _paths import (ensure_path, ROOT, ASSETS, SCHEMAS, SUB_ADVISORS,
                    TOOLS_DIR, CONFIG_DIR, REFERENCES)

ensure_path()

problems = []


def note(msg: str) -> None:
    problems.append(msg)
    print(f"  - {msg}", file=sys.stderr)


def main() -> int:
    # 1. Parse SKILL.md registry and check reference files.
    skill_path = os.path.join(ROOT, "SKILL.md")
    if not os.path.exists(skill_path):
        print("FATAL: SKILL.md missing", file=sys.stderr)
        return 3
    with open(skill_path, "r", encoding="utf-8") as f:
        skill_md = f.read()
    rows = re.findall(r"\|\s*`([a-z_]+)`\s*\|\s*[^|]+\|\s*`([^|]+\.md)`\s*\|", skill_md)
    sub_ids = []
    for sid, ref in rows:
        sub_ids.append(sid)
        ref_full = os.path.join(ROOT, ref)
        if not os.path.exists(ref_full):
            note(f"sub-advisor {sid}: reference file missing: {ref}")

    # 2. tools/registry.json vs handlers.
    reg_path = os.path.join(TOOLS_DIR, "registry.json")
    with open(reg_path, "r", encoding="utf-8") as f:
        reg = json.load(f)
    try:
        from tools.handlers import TOOLS  # type: ignore
    except Exception as e:  # pragma: no cover
        note(f"cannot import tools.handlers.TOOLS: {e}")
        TOOLS = {}

    for tool in reg["tools"]:
        tid = tool["id"]
        if tid not in TOOLS:
            note(f"registry tool {tid}: no handler in TOOLS")
            continue
        # 3. Schema files exist.
        for key in ("input_schema", "output_schema"):
            rel = tool[key]
            schema_path = os.path.join(ROOT, rel)
            if not os.path.exists(schema_path):
                note(f"tool {tid}: missing schema {rel}")
                continue
            try:
                with open(schema_path, "r", encoding="utf-8") as f:
                    json.load(f)
            except json.JSONDecodeError as e:
                note(f"tool {tid}: invalid JSON in {rel}: {e}")

    # 4. Config files valid JSON.
    for cf in os.listdir(CONFIG_DIR):
        if not cf.endswith(".json"):
            continue
        try:
            with open(os.path.join(CONFIG_DIR, cf), "r", encoding="utf-8") as f:
                json.load(f)
        except json.JSONDecodeError as e:
            note(f"config/{cf}: invalid JSON: {e}")

    # 5. Build/refresh manifest AND reference cache.
    try:
        import scripts.build_manifest as bm  # type: ignore
        if bm.main() != 0:
            note("build_manifest returned non-zero")
    except Exception as e:  # pragma: no cover
        note(f"build_manifest failed: {e}")
    try:
        import scripts.build_reference_cache as brc  # type: ignore
        if brc.main() != 0:
            note("build_reference_cache returned non-zero")
    except Exception as e:  # pragma: no cover
        note(f"build_reference_cache failed: {e}")


    # 6. Hooks import.
    try:
        from hooks import HOOKS  # type: ignore
        for name in ("pre_dispatch", "context_window_manager",
                     "post_response", "on_error"):
            if name not in HOOKS:
                note(f"hooks.HOOKS missing {name}")
    except Exception as e:  # pragma: no cover
        note(f"cannot import hooks.HOOKS: {e}")

    # 7. Data files valid JSON.
    data_dir = os.path.join(ASSETS, "data")
    if os.path.isdir(data_dir):
        for df in os.listdir(data_dir):
            if not df.endswith(".json"):
                continue
            try:
                with open(os.path.join(data_dir, df), "r", encoding="utf-8") as f:
                    json.load(f)
            except json.JSONDecodeError as e:
                note(f"assets/data/{df}: invalid JSON: {e}")

    # 7b. Research knowledge brain + index exist.
    for rel in ("RESEARCH-PAPER-KNOWLEDGE-BRAIN.md", "references/research_index.md",
                "assets/reference_cache.json"):
        if not os.path.exists(os.path.join(ROOT, rel)):
            note(f"missing knowledge artifact: {rel}")
    # 8. config loader works.
    try:
        from config.config import load_config  # type: ignore
        cfg = load_config(env={})
        if cfg.env_errors:
            note(f"config loader produced env_errors with empty env: {cfg.env_errors}")
    except Exception as e:  # pragma: no cover
        note(f"config.config.load_config failed: {e}")

    print(f"validate_skill: {len(sub_ids)} sub-advisors, "
          f"{len(reg['tools'])} tools, problems={len(problems)}")
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())