"""Hypothesis property tests (skipped if hypothesis not installed)."""
import pytest

hypothesis = pytest.importorskip("hypothesis")
from hypothesis import given, strategies as st, settings

from tools.handlers import TOOLS


@given(product=st.sampled_from(["dark", "milk"]),
       cacao_pct=st.floats(min_value=30.0, max_value=60.0),
       batch=st.integers(min_value=100, max_value=5000),
       added_cb=st.floats(min_value=0.0, max_value=15.0),
       lecithin=st.floats(min_value=0.0, max_value=0.5))
@settings(max_examples=20, deadline=None)
def test_recipe_always_mass_balances(product, cacao_pct, batch, added_cb, lecithin):
    out = TOOLS["recipe_ratio_calculator"].run({
        "product": product, "cacao_pct": cacao_pct, "batch_weight_g": batch,
        "added_cocoa_butter_pct": added_cb, "lecithin_pct": lecithin,
        "milk_solids_pct": 0.0})
    assert out["ok"] is True, out.get("errors")
    total = sum(c["pct"] for c in out["result"]["components"])
    assert abs(total - 100.0) < 0.01, total
    assert all(c["grams"] >= 0 for c in out["result"]["components"])


@given(symptoms=st.lists(
    st.sampled_from(["dull grey surface", "bends", "gritty mouthfeel", "burnt ashy",
                     "sour", "fuzzy mold on beans", "flat flavorless", "won't flow"]),
    min_size=1, max_size=4))
@settings(max_examples=20, deadline=None)
def test_defect_scores_in_unit_interval(symptoms):
    out = TOOLS["defect_diagnostic_engine"].run({"symptoms": symptoms,
                                                  "process_history": {}})
    assert out["ok"] is True
    for h in out["result"]["hypotheses"]:
        assert 0.0 <= h["score"] <= 1.0
    # safety_flag must imply a mold-like symptom was supplied.
    if out["result"]["safety_flag"]:
        joined = " ".join(symptoms).lower()
        assert any(w in joined for w in ("mold", "fuzzy", "aflatoxin", "mycotoxin", "spoilage"))


@given(ctype=st.sampled_from(["dark", "milk", "white"]),
       method=st.sampled_from(["seeding", "tabling", "mycryo"]),
       seed=st.floats(min_value=1.0, max_value=10.0))
@settings(max_examples=20, deadline=None)
def test_tempering_curve_ordering(ctype, method, seed):
    out = TOOLS["tempering_curve_planner"].run(
        {"chocolate_type": ctype, "method": method, "seed_pct": seed})
    assert out["ok"] is True
    curve = out["result"]["curve"]
    assert [c["step"] for c in curve] == ["Melt", "Cool (nucleation)", "Warm (working)"]
    melt, nucleation, working = (c["target_c"] for c in curve)
    assert melt > nucleation
    assert working > nucleation
    assert working < melt


@given(bean=st.sampled_from(["forastero", "trinitario", "criollo", "unknown"]),
       target=st.sampled_from(["preserve_origin", "develop_roast", "balanced"]),
       equip=st.sampled_from(["convection_oven", "drum_roaster", "home_convection", "fluid_bed"]),
       batch=st.integers(min_value=50, max_value=10000),
       moisture=st.floats(min_value=3.0, max_value=12.0))
@settings(max_examples=20, deadline=None)
def test_roasting_always_ok_and_three_steps(bean, target, equip, batch, moisture):
    out = TOOLS["roasting_profile_calculator"].run({
        "bean_type": bean, "batch_weight_g": batch, "target_flavor": target,
        "equipment": equip, "bean_moisture_pct": moisture})
    assert out["ok"] is True, out.get("errors")
    assert out["result"]["school"] in ("low_slow", "balanced", "high_fast")
    assert len(out["result"]["curve"]) == 3
    assert [c["step"] for c in out["result"]["curve"]] == ["Ramp", "Development", "Cool"]


@given(days=st.integers(min_value=2, max_value=9),
       bean=st.sampled_from(["forastero", "trinitario", "criollo"]),
       drying=st.sampled_from(["sun", "forced_air", "mixed"]))
@settings(max_examples=20, deadline=None)
def test_fermentation_checklist_one_phase_per_day(bean, days, drying):
    out = TOOLS["fermentation_checklist_generator"].run(
        {"bean_type": bean, "duration_days": days, "drying_method": drying})
    assert out["ok"] is True
    assert len(out["result"]["phases"]) == days