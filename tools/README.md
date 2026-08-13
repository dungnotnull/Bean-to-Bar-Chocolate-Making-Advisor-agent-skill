# tools/ — Typed Tools for the Bean-to-Bar Chocolate Advisor

Each tool is **schema-validated** (input + output) and **deterministic**: given the
same input it returns the same output, with no LLM calls. The router/sub-advisors
invoke them when a quantitative or structured value is needed.

## Design contract
- One module per tool in `handlers/`, each exposing a `run(args: dict) -> dict`
  function and a `SCHEMA` constant.
- Input/output JSON Schemas live in `../assets/schemas/` and are referenced by name.
- Validation uses `jsonschema` if available, else a built-in fallback validator
  (`handlers/_validation.py`).
- Every tool returns `{ "ok": bool, "result" | "errors": ..., "warnings": [...] }`.

## Registry
`registry.json` lists all tools: id, summary, input_schema, output_schema, owning
sub-advisor. `handlers/__init__.py` builds a `TOOLS` dict mapping id → run function.
`scripts/validate_skill.py` checks that registry, schemas, and handlers agree.

## Tools

| id | Purpose | Owning sub-advisor | Input schema | Output schema |
|----|---------|--------------------|---------------|---------------|
| `roasting_profile_calculator` | Compute a time/temp roasting curve | roasting_maillard | `roasting_profile_input.json` | `roasting_profile_output.json` |
| `tempering_curve_planner` | Compute the three-step tempering curve | tempering_polymorphism | `tempering_curve_input.json` | `tempering_curve_output.json` |
| `recipe_ratio_calculator` | Mass-balance a recipe from cacao % | recipe_formulation | `recipe_ratio_input.json` | `recipe_ratio_output.json` |
| `defect_diagnostic_engine` | Score root-cause hypotheses from symptoms | defect_diagnostic | `defect_diagnostic_input.json` | `defect_diagnostic_output.json` |
| `flavor_profile_mapper` | Map origin → flavor-wheel scorecard | flavor_terroir | `flavor_profile_input.json` | `flavor_profile_output.json` |
| `fermentation_checklist_generator` | Generate a per-day fermentation checklist | fermentation_drying | `fermentation_checklist_input.json` | `fermentation_checklist_output.json` |

## Calling convention (from a sub-advisor narrative)
1. Pick tool id and gather inputs per its input schema.
2. `from handlers import TOOLS; out = TOOLS[<id>].run(args)` (or via the CLI in
   `scripts/run_tool.py`).
3. If `out["ok"]` is False, surface `out["errors"]` and run the `on_error` hook
   (graceful fallback). If True, fold `out["result"]` into the structured output.
