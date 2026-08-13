"""Tests for the research knowledge brain (RESEARCH-PAPER-KNOWLEDGE-BRAIN.md)."""
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RP_PATH = os.path.join(ROOT, "RESEARCH-PAPER-KNOWLEDGE-BRAIN.md")
SUB_DIR = os.path.join(ROOT, "references", "sub-advisors")
IDX_PATH = os.path.join(ROOT, "references", "research_index.md")


def _rp_text():
    with open(RP_PATH, "r", encoding="utf-8") as f:
        return f.read()


def test_research_brain_exists():
    assert os.path.exists(RP_PATH)


def test_at_least_twenty_research_papers():
    # Each paper is a "### N." heading in the research brain.
    nums = re.findall(r"^###\s+(\d{1,2})\.", _rp_text(), re.M)
    assert len(nums) >= 20, f"only {len(nums)} research entries"


def test_research_brain_documents_citation_convention():
    # The brain must document the RP# citation convention.
    assert "RP#" in _rp_text()


def test_each_sub_advisor_cites_research():
    for fn in sorted(os.listdir(SUB_DIR)):
        if not fn.endswith(".md") or fn.startswith("_"):
            continue
        with open(os.path.join(SUB_DIR, fn), "r", encoding="utf-8") as f:
            content = f.read()
        assert re.search(r"RP\s*#?\s*\d", content), f"{fn} has no RP# anchor"


def test_research_index_exists_and_maps_all_papers():
    assert os.path.exists(IDX_PATH)
    with open(IDX_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    # The index lists papers either as "RP# N" / "RP#N" / "| N |" rows.
    via_rp = set(int(n) for n in re.findall(r"RP#\s*(\d{1,2})", text))
    via_rows = set(int(n) for n in re.findall(r"^\|\s*(\d{1,2})\s*\|", text, re.M))
    all_ids = via_rp | via_rows
    assert len(all_ids) >= 20, f"index maps only {len(all_ids)} papers: {sorted(all_ids)}"


def test_seed_knowledge_base_passes():
    rc = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "seed_knowledge_base.py")],
                        capture_output=True)
    assert rc.returncode == 0, rc.stderr.decode("utf-8", "replace")