"""Structural integrity test: registry, schemas, references consistency."""
import json
import os

import scripts.validate_skill as vs


def test_validate_skill_passes():
    rc = vs.main()
    assert rc == 0


def test_manifest_exists_after_validation():
    from _paths import ROOT  # noqa
    import scripts.build_manifest as bm
    rc = bm.main()
    assert rc == 0
    p = os.path.join(os.path.dirname(__file__), "..", "assets", "skill_manifest.json")
    with open(p, "r", encoding="utf-8") as f:
        m = json.load(f)
    assert len(m["sub_advisors"]) == 7
    assert len(m["tools"]) == 6