"""build_manifest.py — generate assets/skill_manifest.json from the SKILL.md registry.

Parses the registry table in SKILL.md (§2) plus tools/registry.json and config, and
emits a single machine-readable manifest describing the skill. The validate_skill.py
script cross-checks the manifest against the filesystem.
"""
from __future__ import annotations

import json
import os
import re
import sys

from _paths import ensure_path, ROOT, ASSETS, SUB_ADVISORS, TOOLS_DIR, CONFIG_DIR

ensure_path()


def _parse_registry_table(skill_md: str):
    """Return list of dicts: {id, sub_advisor, reference, methodology, tools}."""
    # Match the markdown table rows under §2. Columns: id | Sub-advisor | Reference | Methodology | Tools
    rows = []
    table_re = re.compile(
        r"\|\s*`(?P<id>[a-z_]+)`\s*\|\s*(?P<name>[^|]+)\|\s*`(?P<ref>[^|]+\.md)`\s*\|"
        r"\s*(?P<method>[^|]+)\|\s*(?P<tools>[^|]+)\|"
    )
    for m in table_re.finditer(skill_md):
        tools = [t.strip().strip("`") for t in m.group("tools").split(",") if t.strip().strip("`")]
        rows.append({
            "id": m.group("id"),
            "sub_advisor": m.group("name").strip(),
            "reference": m.group("ref"),
            "methodology": m.group("method").strip(),
            "tools": tools,
        })
    return rows


def main() -> int:
    skill_path = os.path.join(ROOT, "SKILL.md")
    if not os.path.exists(skill_path):
        print("ERROR: SKILL.md not found", file=sys.stderr)
        return 2

    with open(skill_path, "r", encoding="utf-8") as f:
        skill_md = f.read()

    sub_advisors = _parse_registry_table(skill_md)
    if not sub_advisors:
        print("ERROR: could not parse registry table from SKILL.md", file=sys.stderr)
        return 2

    with open(os.path.join(TOOLS_DIR, "registry.json"), "r", encoding="utf-8") as f:
        tools_registry = json.load(f)

    config_files = sorted(
        f for f in os.listdir(CONFIG_DIR)
        if f.endswith(".json") and not f.startswith("_")
    )

    # Reference files present on disk.
    ref_files = sorted(
        f for f in os.listdir(SUB_ADVISORS) if f.endswith(".md") and f != "_TEMPLATE.md"
    )

    manifest = {
        "skill": "bean-to-bar-chocolate-advisor",
        "version": "1.0.0",
        "generated_from": "SKILL.md",
        "sub_advisors": sub_advisors,
        "tools": tools_registry["tools"],
        "config_files": config_files,
        "reference_files_on_disk": ref_files,
    }

    out_path = os.path.join(ASSETS, "skill_manifest.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Wrote {out_path}")
    print(f"  sub_advisors registered: {len(sub_advisors)}")
    print(f"  tools registered:        {len(tools_registry['tools'])}")
    print(f"  config files:            {len(config_files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())