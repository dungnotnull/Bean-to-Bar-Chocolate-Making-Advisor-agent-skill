"""run_tool.py — CLI to invoke a registered tool with JSON args.

Usage:
    python scripts/run_tool.py <tool_id> '<json args>'
    python scripts/run_tool.py --list
    python scripts/run_tool.py roasting_profile_calculator '{"bean_type":"forastero","batch_weight_g":1000,"target_flavor":"balanced","equipment":"convection_oven"}'

Validates args against the tool's input schema and prints the JSON envelope.
Exit 0 on tool ok=True, 1 on tool ok=False or validation error.
"""
from __future__ import annotations

import argparse
import json
import sys

from _paths import ensure_path
ensure_path()

from tools.handlers import TOOLS  # type: ignore
from tools.handlers._units import normalize  # type: ignore


def main() -> int:
    ap = argparse.ArgumentParser(description="Invoke a Bean-to-Bar advisor tool.")
    ap.add_argument("tool_id", nargs="?", help="Tool id (see --list)")
    ap.add_argument("args_json", nargs="?", help="JSON arguments string")
    ap.add_argument("--args-file", help="Path to a JSON file of arguments (avoids shell quoting issues)")
    ap.add_argument("--list", action="store_true", help="List registered tools")
    a = ap.parse_args()

    if a.list or not a.tool_id:
        print("Registered tools:")
        for tid in TOOLS:
            print(f"  - {tid}")
        return 0

    if a.tool_id not in TOOLS:
        print(f"ERROR: unknown tool {a.tool_id}", file=sys.stderr)
        return 2
    if a.args_file:
        try:
            with open(a.args_file, "r", encoding="utf-8") as f:
                args = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print(f"ERROR: cannot read args-file {a.args_file}: {e}", file=sys.stderr)
            return 2
    elif not a.args_json:
        print(f"ERROR: provide JSON args for {a.tool_id} (or use --args-file)", file=sys.stderr)
        return 2
    else:
        try:
            args = json.loads(a.args_json)
        except json.JSONDecodeError as e:
            print(f"ERROR: invalid JSON args: {e}", file=sys.stderr)
            return 2

    in_schema = TOOLS[a.tool_id].SCHEMA
    args = normalize(args, in_schema)
    out = TOOLS[a.tool_id].run(args)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if out.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())