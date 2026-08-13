"""run_test_prompts.py Ă¢â‚¬â€ run the skill's eval test prompts (Phase 5).

Loads `tests/test_prompts.json` and runs each through the deterministic routing
harness (scripts/run_routing.py), asserting structural invariants:
  - post_response ok = True
  - envelope matches the response_envelope schema
  - tool ok = True for prompts that bind a tool
  - confidence is in {low, medium, high}

Exit 0 = all pass, 1 = any failure.
"""
from __future__ import annotations

import json
import os
import sys

from _paths import ensure_path, ROOT
ensure_path()

from scripts import run_routing  # type: ignore
from tools.handlers._validation import validate  # type: ignore
from config.config import load_config  # type: ignore


def _load_envelope_schema():
    with open(os.path.join(ROOT, "assets", "schemas", "response_envelope.json"),
              "r", encoding="utf-8") as f:
        return json.load(f)


def main() -> int:
    prompts_path = os.path.join(ROOT, "tests", "test_prompts.json")
    with open(prompts_path, "r", encoding="utf-8") as f:
        suite = json.load(f)
    env_schema = _load_envelope_schema()
    cfg = load_config(env={})

    failures = 0
    for case in suite["cases"]:
        prompt = case["prompt"]
        expect_intent = case.get("expect_intent")
        expect_template = case.get("expect_template")
        expect_tool_ok = case.get("expect_tool_ok", True)

        envelope = run_routing.route(prompt, cfg)

        errs = []
        # Validate the canonical 5-field envelope only (strip runtime diagnostics).
        canonical = {k: envelope[k] for k in ("intent", "sub_advisors", "template", "body", "footer")}
        v = validate(canonical, env_schema)
        if v:
            errs.append(f"envelope schema: {v}")
        # post_response
        if not envelope.get("_post_response_ok"):
            errs.append(f"post_response violations: {envelope.get('_violations')}")
        # intent/template expectations
        if expect_intent and envelope["intent"] not in (expect_intent if isinstance(expect_intent, list) else [expect_intent]):
            errs.append(f"intent {envelope['intent']} not in expected {expect_intent}")
        if expect_template and envelope["template"] != expect_template:
            errs.append(f"template {envelope['template']} != {expect_template}")
        # confidence enum
        if envelope["footer"]["confidence"] not in ("low", "medium", "high"):
            errs.append("bad confidence")
        # When a tool was expected to succeed and produced a JSON result, the
        # envelope confidence must not be "low" (low indicates the tool failed).
        if expect_tool_ok and "```json" in envelope["body"]:
            if envelope["footer"]["confidence"] == "low":
                errs.append("tool expected to succeed but confidence is 'low'")

        status = "PASS" if not errs else "FAIL"
        if errs:
            failures += 1
        print(f"[{status}] {prompt[:70]}")
        print(f"        intent={envelope['intent']} template={envelope['template']} "
              f"confidence={envelope['footer']['confidence']}")
        for e in errs:
            print(f"        - {e}")

    print(f"\n{len(suite['cases']) - failures}/{len(suite['cases'])} passed")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())