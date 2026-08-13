"""seed_knowledge_base.py — verify/seed the reference knowledge base.

Verifies that:
  - every paper in SECOND-BRAIN-KNOWLEDGE-PAPER.md is represented by an operational
    principle in references/knowledge_distillations.md,
  - RESEARCH-PAPER-KNOWLEDGE-BRAIN.md exists and has >= 20 research entries (RP#),
  - every registered sub-advisor cites at least one KB# or RP# anchor,
  - every registered sub-advisor cites at least one RP# research anchor.

Exit 0 = healthy, non-zero = gaps found.
"""
from __future__ import annotations

import os
import re
import sys

from _paths import ensure_path, ROOT, REFERENCES
ensure_path()

KB_PATH = os.path.join(ROOT, "SECOND-BRAIN-KNOWLEDGE-PAPER.md")
RP_PATH = os.path.join(ROOT, "RESEARCH-PAPER-KNOWLEDGE-BRAIN.md")
DISTILL_PATH = os.path.join(REFERENCES, "knowledge_distillations.md")
SUB_DIR = os.path.join(REFERENCES, "sub-advisors")


def _kb_paper_numbers() -> list:
    with open(KB_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    # Only parse the numbered research-paper list (before the "How to Use" section).
    cutoff = text.find("## How to Use")
    section = text[:cutoff] if cutoff != -1 else text
    return [int(m.group(1)) for m in re.finditer(r"^\s*(\d{1,2})\.\s+[A-Z]", section, re.M)]


def _rp_entry_numbers() -> list:
    """Count research-paper entries (### N. ...) in RESEARCH-PAPER-KNOWLEDGE-BRAIN.md."""
    if not os.path.exists(RP_PATH):
        return []
    with open(RP_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    return [int(m.group(1)) for m in re.finditer(r"^###\s+(\d{1,2})\.", text, re.M)]


def _distilled_numbers() -> list:
    with open(DISTILL_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    return [int(m.group(1)) for m in re.finditer(r"^\|\s*(\d{1,2})\s*\|", text, re.M)]


def main() -> int:
    problems = False

    kb_nums = _kb_paper_numbers()
    distilled = _distilled_numbers()
    print(f"KB papers catalogued : {len(kb_nums)}")
    print(f"KB papers distilled  : {len(distilled)}")

    gaps = set(kb_nums) - set(distilled)
    if gaps:
        problems = True
        print("  ERROR: KB papers not distilled into references/knowledge_distillations.md:",
              file=sys.stderr)
        for n in sorted(gaps):
            print(f"    - #{n}", file=sys.stderr)

    # Research-paper knowledge brain checks.
    rp_nums = _rp_entry_numbers()
    print(f"Research papers (RP) catalogued : {len(rp_nums)}")
    if not os.path.exists(RP_PATH):
        problems = True
        print("  ERROR: RESEARCH-PAPER-KNOWLEDGE-BRAIN.md missing.", file=sys.stderr)
    if len(rp_nums) < 20:
        problems = True
        print(f"  ERROR: RESEARCH-PAPER-KNOWLEDGE-BRAIN.md has {len(rp_nums)} "
              f"entries; need >= 20.", file=sys.stderr)

    # Per-sub-advisor anchor coverage (KB + RP).
    kb_gaps, rp_gaps = [], []
    print("  Sub-advisor -> KB/RP anchors:")
    for fn in sorted(os.listdir(SUB_DIR)):
        if not fn.endswith(".md") or fn.startswith("_"):
            continue
        with open(os.path.join(SUB_DIR, fn), "r", encoding="utf-8") as f:
            content = f.read()
        kb = sorted(set(int(n) for n in re.findall(r"KB\s*#?\s*(\d{1,2})", content)))
        rp = sorted(set(int(n) for n in re.findall(r"RP\s*#?\s*(\d{1,2})", content)))
        if not kb and not rp:
            kb_gaps.append(fn)
        if not rp:
            rp_gaps.append(fn)
        print(f"    {fn[:-3]:28s} -> KB{kb} RP{rp}")

    if kb_gaps:
        problems = True
        print("  ERROR: sub-advisors missing any KB#/RP# anchor:", file=sys.stderr)
        for fn in kb_gaps:
            print(f"    - {fn}", file=sys.stderr)
    if rp_gaps:
        problems = True
        print("  ERROR: sub-advisors missing RP# research anchors:", file=sys.stderr)
        for fn in rp_gaps:
            print(f"    - {fn}", file=sys.stderr)

    print("seed_knowledge_base:", "OK" if not problems else "gaps found (see above)")
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
