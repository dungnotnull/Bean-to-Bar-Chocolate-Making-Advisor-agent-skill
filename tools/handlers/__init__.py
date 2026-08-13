"""Tool handler registry for the Bean-to-Bar Chocolate Advisor.

`TOOLS` maps tool id -> module, exposing `.run(args)` and `.SCHEMA`. The router and
`scripts/run_tool.py` import from here. `scripts/validate_skill.py` verifies this
registry matches `tools/registry.json`.
"""
from __future__ import annotations

from . import (
    roasting_profile,
    tempering_curve,
    recipe_ratio,
    defect_diagnostic,
    flavor_profile,
    fermentation_checklist,
)

# id -> handler module (each exposes run(args) and SCHEMA)
TOOLS = {
    "roasting_profile_calculator": roasting_profile,
    "tempering_curve_planner": tempering_curve,
    "recipe_ratio_calculator": recipe_ratio,
    "defect_diagnostic_engine": defect_diagnostic,
    "flavor_profile_mapper": flavor_profile,
    "fermentation_checklist_generator": fermentation_checklist,
}

__all__ = ["TOOLS"]
