"""Unit tests for the tool handlers (deterministic, schema-validated)."""
import json

import pytest

from tools.handlers import TOOLS
from tools.handlers._validation import validate


def _schema(name):
    import os
    p = os.path.join(os.path.dirname(__file__), "..", "assets", "schemas", name)
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


ROAST_ARGS = {"bean_type": "forastero", "batch_weight_g": 1000,
              "target_flavor": "balanced", "equipment": "convection_oven"}
TEMPER_ARGS = {"chocolate_type": "dark", "method": "seeding", "seed_pct": 3}
RECIPE_ARGS = {"product": "dark", "cacao_pct": 70, "batch_weight_g": 1000}
DEFECT_ARGS = {"symptoms": ["dull grey surface", "bends"], "process_history": {"tempered": False}}
FLAVOR_ARGS = {"origin": "Madagascar", "roast_level": "medium"}
FERM_ARGS = {"bean_type": "forastero", "duration_days": 6}

CASES = [
    ("roasting_profile_calculator", ROAST_ARGS, "roasting_profile_output.json"),
    ("tempering_curve_planner", TEMPER_ARGS, "tempering_curve_output.json"),
    ("recipe_ratio_calculator", RECIPE_ARGS, "recipe_ratio_output.json"),
    ("defect_diagnostic_engine", DEFECT_ARGS, "defect_diagnostic_output.json"),
    ("flavor_profile_mapper", FLAVOR_ARGS, "flavor_profile_output.json"),
    ("fermentation_checklist_generator", FERM_ARGS, "fermentation_checklist_output.json"),
]


@pytest.mark.parametrize("tool_id,args,out_schema", CASES)
def test_tool_success_and_schema(tool_id, args, out_schema):
    out = TOOLS[tool_id].run(args)
    assert out["ok"] is True, out.get("errors")
    # Output must satisfy its declared output schema.
    errs = validate(out, _schema(out_schema))
    assert errs == [], errs


def test_recipe_white_requires_min_cacao():
    out = TOOLS["recipe_ratio_calculator"].run({"product": "white", "cacao_pct": 20, "batch_weight_g": 500})
    assert out["ok"] is False
    assert any("minimum" in e for e in out["errors"])


def test_recipe_mass_balance_sums_to_100():
    out = TOOLS["recipe_ratio_calculator"].run(RECIPE_ARGS)
    total = sum(c["pct"] for c in out["result"]["components"])
    assert abs(total - 100.0) < 0.01


def test_defect_safety_flag_on_mold():
    out = TOOLS["defect_diagnostic_engine"].run({
        "symptoms": ["fuzzy mold on stored beans"],
        "process_history": {"final_moisture_pct": 9, "storage_rh_pct": 70},
    })
    assert out["ok"] is True
    assert out["result"]["safety_flag"] is True
    assert "professional" in out["result"]["safety_message"].lower()


def test_defect_unknown_returns_no_hypothesis_warning():
    out = TOOLS["defect_diagnostic_engine"].run({"symptoms": ["purple sparkles"]})
    assert out["ok"] is True
    assert out["result"]["hypotheses"] == []
    assert out["warnings"]


def test_flavor_unknown_origin_uses_default():
    out = TOOLS["flavor_profile_mapper"].run({"origin": "Atlantis"})
    assert out["ok"] is True
    assert out["result"]["origin_matched"] is None
    assert any("assumption" in w.lower() for w in out["warnings"])


def test_roast_school_selection():
    low = TOOLS["roasting_profile_calculator"].run({**ROAST_ARGS, "target_flavor": "preserve_origin"})
    high = TOOLS["roasting_profile_calculator"].run({**ROAST_ARGS, "target_flavor": "develop_roast"})
    assert low["result"]["school"] == "low_slow"
    assert high["result"]["school"] == "high_fast"
    # Low&slow development internal temp must be lower than high&fast.
    low_dev = [s for s in low["result"]["curve"] if s["step"] == "Development"][0]
    high_dev = [s for s in high["result"]["curve"] if s["step"] == "Development"][0]
    assert low_dev["internal_target_c"] < high_dev["internal_target_c"]


def test_tempering_curve_chocolate_type_differs():
    dark = TOOLS["tempering_curve_planner"].run({"chocolate_type": "dark", "method": "seeding"})
    milk = TOOLS["tempering_curve_planner"].run({"chocolate_type": "milk", "method": "seeding"})
    dark_work = [s for s in dark["result"]["curve"] if s["step"] == "Warm (working)"][0]
    milk_work = [s for s in milk["result"]["curve"] if s["step"] == "Warm (working)"][0]
    assert dark_work["target_c"] > milk_work["target_c"]


def test_invalid_input_rejected():
    out = TOOLS["tempering_curve_planner"].run({"chocolate_type": "ruby", "method": "seeding"})
    assert out["ok"] is False