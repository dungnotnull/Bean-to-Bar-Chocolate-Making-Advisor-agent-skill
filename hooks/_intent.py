"""Deterministic intent classifier for the router's pre_dispatch hook.

Keyword + rule based, no LLM. Maps user text to one or more intent labels defined
in SKILL.md §3. Uses a two-pass strategy:

  1. Compound-phrase detection for high-specificity phrases (e.g. "flavor
     profile" vs "roasting profile") to disambiguate prompts that mention
     several stages.
  2. General keyword matching for secondary intents and fan-out.

The first intent in the returned list is the *primary* intent the runtime uses
to pick the output template and tool.
"""
from __future__ import annotations

import re
from typing import Dict, List, Tuple

# General rules: (intent, [regex patterns], owning sub-advisors)
_RULES: List[Tuple[str, List[str], List[str]]] = [
    ("defect_troubleshoot",
     [r"\bbloom\b", r"\bgritty\b", r"\bgrainy\b", r"\bsandy\b", r"\bsnap\b",
      r"\bflat\b", r"\bburnt\b", r"\bashy\b", r"\bdefect", r"\btroubleshoot",
      r"\bproblem\b", r"\bwrong with", r"\boff[- ]flavor", r"\boff flavor",
      r"\bsour\b", r"\bastringent\b", r"\bdull\b", r"\bmold\b"],
     ["defect_diagnostic"]),
    ("roasting_design",
     [r"\broast", r"\bmaillard", r"\bprofile\b"],
     ["roasting_maillard"]),
    ("tempering_help",
     [r"\btemper", r"\bform v\b", r"\bcrystal", r"\bseeding\b", r"\btabling\b"],
     ["tempering_polymorphism"]),
    ("fermentation_plan",
     [r"\bferment", r"\bdrying\b", r"\bmoisture\b", r"\bpulp\b", r"\bbean death\b"],
     ["fermentation_drying"]),
    ("conching_plan",
     [r"\bconch", r"\brefine\b", r"\bparticle\s*size\b", r"\bviscosity\b"],
     ["conching_particlesize"]),
    ("flavor_analysis",
     [r"\bflavor\b", r"\bflavour\b", r"\bterroir\b", r"\borigin\b", r"\btasting\b",
      r"\bsensory\b", r"\bnotes\b"],
     ["flavor_terroir"]),
    ("recipe_design",
     [r"\brecipe\b", r"\bratio\b", r"\bcacao\s*percent", r"\bsugar\s*percent",
      r"\bformulation\b", r"\blecithin\b", r"\bdark\s*\d+\s*%"],
     ["recipe_formulation"]),
]

# Compound overrides: (intent, pattern). Matched first; forces the primary intent.
# Order matters only for mutually-exclusive compounds (none here).
_COMPOUNDS: List[Tuple[str, str, List[str]]] = [
    ("flavor_analysis",
     r"\bflavor\s*profile\b|\bflavour\s*profile\b|\bdescribe the flavor\b|\bterroir notes\b",
     ["flavor_terroir"]),
    ("roasting_design",
     r"\broasting\s*profile\b|\broast\s*profile\b",
     ["roasting_maillard"]),
    ("recipe_design",
     r"\brecipe\s*(for|of)?\b.*\b\d{1,3}\s*%\b",
     ["recipe_formulation"]),
]

# Process end-to-end triggers cover all stages.
_ENDTOEND_PATTERNS = [r"\bbean to bar\b", r"\bbean-to-bar\b", r"\bwhole process\b",
                     r"\bfull process\b", r"\bstart to finish\b", r"\bpipeline\b"]


def _match_compounds(text: str):
    """Return (intent, sub_advisors) for the first matching compound override, or None."""
    for intent, pattern, subs in _COMPOUNDS:
        if re.search(pattern, text):
            return intent, subs
    return None


def classify(user_text: str) -> Dict[str, object]:
    text = (user_text or "").lower()

    if any(re.search(p, text) for p in _ENDTOEND_PATTERNS):
        return {
            "intents": ["process_end_to_end"],
            "sub_advisors": ["fermentation_drying", "roasting_maillard",
                             "conching_particlesize", "tempering_polymorphism",
                             "flavor_terroir", "recipe_formulation", "defect_diagnostic"],
        }

    # General keyword matches (for primary + secondaries).
    matched: List[Tuple[str, List[str]]] = []
    for intent, patterns, sub_advisors in _RULES:
        if any(re.search(p, text) for p in patterns):
            matched.append((intent, sub_advisors))

    compound = _match_compounds(text)

    if compound is not None:
        primary_intent, primary_subs = compound
    elif matched:
        primary_intent, primary_subs = matched[0]
    else:
        # Default: explain the full pipeline at summary depth.
        return {"intents": ["explain_process"],
                "sub_advisors": ["fermentation_drying", "roasting_maillard",
                                 "conching_particlesize", "tempering_polymorphism"]}

    # Build the ordered intent list: primary first, then any other matched intents.
    intents: List[str] = [primary_intent]
    for intent, _subs in matched:
        if intent not in intents:
            intents.append(intent)

    # Sub-advisors: primary first, then fan-out from secondary intents.
    sub_advisors: List[str] = list(primary_subs)
    for _intent, subs in matched:
        for s in subs:
            if s not in sub_advisors:
                sub_advisors.append(s)

    return {"intents": intents, "sub_advisors": sub_advisors}