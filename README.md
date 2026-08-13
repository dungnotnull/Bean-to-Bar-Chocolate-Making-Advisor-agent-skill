# Bean-to-Bar Chocolate Making Advisor

> A production-grade, open-source Claude Skill for artisan and small-batch bean-to-bar
> chocolate making — grounded in cacao-science research and industry technical
> standards. Routes user intent through a chain-of-thought router to seven
> specialized sub-advisors, with typed tools, lifecycle hooks, schema-validated
> config, and a deterministic reference runtime.

**Category:** Artisan Food Craft / Food Science
**License:** MIT
**Status:** Built and validated (all phases complete). See `PROJECT-DEVELOPMENT-PHASE-TRACKING.md`.

## Overview

This skill helps home chocolatiers and small-batch producers understand and execute
the full bean-to-bar process — fermentation, drying, roasting, conching, tempering —
plus flavor/terroir analysis, recipe formulation, and defect diagnostics. It is
grounded in the curated research base in `SECOND-BRAIN-KNOWLEDGE-PAPER.md`, with
operational principles distilled into reference modules (no flat reading lists).

## Architecture (skill-registry + chain-of-thought router)

```
SKILL.md (Router/Registry) ──► pre_dispatch hook ──► intent classify
   ──► sub-advisor(s) (references/sub-advisors/) ──► tool(s) (tools/handlers/)
   ──► draft envelope ──► context_window_manager hook (budget refs)
   ──► post_response hook (guardrails + citations) ──► final structured output
   ──► on_error hook (graceful fallback) on any tool/reference failure
config/ governs runtime; assets/ holds schemas, diagrams, data; scripts/ automates.
```

See `assets/diagrams/architecture.mmd` for the rendered diagram.

## Directory Layout

| Path | Purpose |
|------|---------|
| `SKILL.md` | Skill registry + chain-of-thought router (entry point). |
| `CLAUDE.md` | Operating instructions for the host model running the skill. |
| `PROJECT-detail.md` | Functional & technical specification. |
| `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` | Phase tracking (100% complete). |
| `DEVELOPMENT-TASK-BY-PHASES.md` | Original phased build plan (retained). |
| `SECOND-BRAIN-KNOWLEDGE-PAPER.md` | Curated research knowledge base. |
| `DEVELOPMENT-TRACKING.md` | Build memory / decision log. |
| `references/` | Sub-advisor modules, output templates, knowledge distillations, prompt bases. |
| `references/sub-advisors/` | The seven specialist knowledge modules + template. |
| `tools/` | Tool registry (`registry.json`) + handlers (`handlers/`) + README. |
| `assets/schemas/` | JSON Schemas for tool I/O + the response envelope. |
| `assets/diagrams/` | Mermaid diagrams (architecture, process, tempering, router). |
| `assets/data/` | flavor wheel, origin map, defect matrix, generated checklists, manifest. |
| `config/` | `skill.config.json`, `llm.config.json`, `feature_flags.json`, `env.schema.json` + loader. |
| `hooks/` | `pre_dispatch`, `context_window_manager`, `post_response`, `on_error`. |
| `scripts/` | validate_skill, validate_config, seed_knowledge_base, build_manifest, run_tool, generate_checklists, run_routing, run_test_prompts. |
| `tests/` | pytest suite (tools, hooks, config, routing, struct) + test_prompts fixture. |

## Sub-Advisors

| id | Specialist | Methodology operationalized |
|----|-----------|------------------------------|
| `fermentation_drying` | Cacao Fermentation & Drying | Fermentation biochemistry (microbial succession, flavor-precursor development) |
| `roasting_maillard` | Roasting Profile & Maillard | Maillard/roasting-reaction chemistry |
| `conching_particlesize` | Conching & Particle Size | Particle-size reduction / conching science |
| `tempering_polymorphism` | Tempering & Polymorphism | Cocoa-butter polymorphism theory (Form V) |
| `flavor_terroir` | Flavor Profile & Terroir | Sensory evaluation methodology (flavor wheel) |
| `recipe_formulation` | Recipe & Formulation | Recipe ratio / sensory effects framework |
| `defect_diagnostic` | Defect Diagnostics | Root-cause diagnostic reasoning |

## Tools (deterministic, schema-validated)

- `roasting_profile_calculator` — time/temperature roasting curve
- `tempering_curve_planner` — three-step Form V tempering curve
- `recipe_ratio_calculator` — mass-balanced recipe + sensory prediction
- `defect_diagnostic_engine` — scored root-cause hypotheses
- `flavor_profile_mapper` — origin → flavor-wheel scorecard
- `fermentation_checklist_generator` — per-day fermentation & drying plan

## Quickstart

```bash
# Validate the whole skill (registry, schemas, config, hooks, data)
python scripts/validate_skill.py

# Validate config + env overrides
python scripts/validate_config.py

# Verify the knowledge base is fully distilled into references
python scripts/seed_knowledge_base.py

# Run the eval test prompts (Phase 5): 10/10 should pass
python scripts/run_test_prompts.py

# Run a prompt through the deterministic routing harness
python scripts/run_routing.py "my dark chocolate has fat bloom and bends"

# Invoke a single tool
python scripts/run_tool.py recipe_ratio_calculator '{"product":"dark","cacao_pct":70,"batch_weight_g":1000}'

# Generate ready-to-use checklists
python scripts/generate_checklists.py

# Run the full test suite (requires pytest)
python -m pytest tests -q
```

## Installation (packaging)

The skill is installable as a Python package (editable recommended):

```bash
pip install -e ".[dev]"     # core + dev/test extras (jsonschema, pytest, hypothesis, requests)
pip install -e ".[server]"  # adds the optional FastAPI service
```

This makes `tools`, `hooks`, `config`, `references`, `scripts`, `tests` importable
and installs console entry points: `bean-to-bar-validate`, `bean-to-bar-route`,
`bean-to-bar-tool`, `bean-to-bar-serve`, `bean-to-bar-manifest`,
`bean-to-bar-checklists`, `bean-to-bar-config`, `bean-to-bar-seed`.

## HTTP service (optional)

Expose the deterministic core (tools + router) over HTTP — `pip install -e .[server]`:

```bash
python scripts/serve.py            # http://127.0.0.1:8080
# or:  bean-to-bar-serve
```

Endpoints: `GET /`, `GET /health`, `GET /tools`, `POST /tool/{id}`
(args in JSON body; units auto-normalized, e.g. `{"batch_weight_g":"1 kg"}`),
`POST /route` (`{"prompt":"..."}`).

## Internationalization (i18n)

Outputs support English (`en`, default) and Vietnamese (`vi`). Set via config
(`config/skill.config.json` -> `output.language`) or env
(`CHOCO_ADVISOR_OUTPUT_LANGUAGE=vi`). The canonical envelope `template` field keeps
a stable English id for tooling; `template_label` and the guardrails text are
localized (see `references/i18n.py`, `references/output_templates.vi.md`).

## CI

`.github/workflows/ci.yml` runs the full verification matrix (Python 3.9 + 3.11):
`validate_skill`, `validate_config`, `seed_knowledge_base`, `run_test_prompts`,
`pytest`.

## Configuration

All runtime behavior is in `config/` (type-safe, env-overridable). See `config/README.md`.
Env vars are optional (see `config/env.schema.json`), e.g.:

```bash
CHOCO_ADVISOR_LOG_LEVEL=debug
CHOCO_ADVISOR_LLM_TEMPERATURE=0.3
CHOCO_ADVISOR_CONTEXT_BUDGET_TOKENS=6000
```

## Dependencies

- Python 3.9+
- Optional: `jsonschema` (enables stricter schema validation; the skill has a
  built-in fallback validator so it runs without it).
- Optional: `pytest` (for the test suite).

Install: `pip install -r requirements.txt` (optional packages only).

## Guardrails

Every response carries a standard footer (reasoning trace, confidence, sources,
guardrails) validated by the `post_response` hook. Safety-critical content
(mold/aflatoxin/spoilage) is automatically patched with a professional-testing
disclaimer; the skill never advises tasting safety-critical batches.

## License

MIT — see `LICENSE`.