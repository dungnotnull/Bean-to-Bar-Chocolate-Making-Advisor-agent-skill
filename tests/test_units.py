"""Tests for input-unit normalization and the run_tool CLI."""
import json
import os
import subprocess
import sys

import pytest

from tools.handlers import TOOLS
from tools.handlers._units import normalize, _parse_mass

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def test_parse_mass_units():
    assert _parse_mass("1 kg", {"g", "kg"}) == 1000.0
    assert _parse_mass("1000g", {"g", "kg"}) == 1000.0
    assert _parse_mass("1.5kg", {"g", "kg"}) == 1500.0
    assert _parse_mass("500 mg", {"g", "mg"}) == 0.5
    assert abs(_parse_mass("1 lb", {"g", "lb"}) - 453.59237) < 1e-3
    assert _parse_mass(750, {"g", "kg"}) == 750.0


def test_normalize_recipe_1kg():
    args = {"product": "dark", "cacao_pct": 70, "batch_weight_g": "1 kg"}
    norm = normalize(args, TOOLS["recipe_ratio_calculator"].SCHEMA)
    assert norm["batch_weight_g"] == 1000.0
    out = TOOLS["recipe_ratio_calculator"].run(norm)
    assert out["ok"] is True
    assert abs(sum(c["grams"] for c in out["result"]["components"]) - 1000.0) < 0.1


def test_normalize_numeric_string_coercion():
    args = {"bean_type": "forastero", "batch_weight_g": "1000",
            "target_flavor": "balanced", "equipment": "convection_oven"}
    norm = normalize(args, TOOLS["roasting_profile_calculator"].SCHEMA)
    assert norm["batch_weight_g"] == 1000.0  # x-unit mass path parses to float grams


def test_normalize_leaves_unknown_fields():
    args = {"product": "dark", "cacao_pct": 70, "batch_weight_g": "1 kg", "mystery": "x"}
    norm = normalize(args, TOOLS["recipe_ratio_calculator"].SCHEMA)
    assert norm["mystery"] == "x"


def test_run_tool_cli_with_args_file(tmp_path):
    args = {"product": "dark", "cacao_pct": 70, "batch_weight_g": "1 kg"}
    f = tmp_path / "args.json"
    f.write_text(json.dumps(args), encoding="utf-8")
    rc = subprocess.run(
        [sys.executable, os.path.join(ROOT, "scripts", "run_tool.py"),
         "recipe_ratio_calculator", "--args-file", str(f)],
        capture_output=True, text=True, env={**os.environ, "CHOCO_ADVISOR_LOG_LEVEL": "silent"})
    assert rc.returncode == 0, rc.stderr
    d = json.loads(rc.stdout)
    assert d["ok"] is True
    assert abs(sum(c["grams"] for c in d["result"]["components"]) - 1000.0) < 0.1