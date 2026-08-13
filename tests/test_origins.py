"""Tests for the expanded origin dataset (assets/data/origin_profiles.json + handler)."""
import json
import os

from tools.handlers import TOOLS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _profiles():
    with open(os.path.join(ROOT, "assets", "data", "origin_profiles.json"),
              "r", encoding="utf-8") as f:
        return json.load(f)["origins"]


def test_at_least_twenty_origins():
    assert len(_profiles()) >= 20


def test_handler_and_data_in_sync():
    # Every profile key resolves through the handler.
    profiles = _profiles()
    for key in profiles:
        out = TOOLS["flavor_profile_mapper"].run({"origin": key})
        assert out["ok"] is True, key
        assert out["result"]["origin_matched"] == key


def test_multiword_origin_match():
    out = TOOLS["flavor_profile_mapper"].run({"origin": "Papua New Guinea", "roast_level": "medium"})
    assert out["ok"] is True
    assert out["result"]["origin_matched"] == "papua_new_guinea"


def test_unknown_origin_falls_back():
    out = TOOLS["flavor_profile_mapper"].run({"origin": "Atlantis"})
    assert out["ok"] is True
    assert out["result"]["origin_matched"] is None
    assert out["warnings"]


def test_origin_map_json_matches_profiles():
    with open(os.path.join(ROOT, "assets", "data", "origin_map.json"),
              "r", encoding="utf-8") as f:
        om = json.load(f)
    profiles = _profiles()
    assert set(om["origins"]).issubset(set(profiles))
    assert len(om["origins"]) == len(profiles)  # 1:1 coverage