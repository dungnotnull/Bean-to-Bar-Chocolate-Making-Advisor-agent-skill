# DEVELOPMENT-TRACKING.md — Bean-to-Bar Chocolate Making Advisor (build memory)

> Decision log and memory file maintained during the build. Captures the key
> design decisions, their rationale, and the verification evidence. Companion to
> `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` (which tracks phase completion).

## Architecture decision

**Chosen:** skill-registry + chain-of-thought router (in `SKILL.md`) dispatching to
seven specialized sub-advisors (in `references/sub-advisors/`), with typed tools
(`tools/`), lifecycle hooks (`hooks/`), type-safe config (`config/`), and a
deterministic reference runtime (`scripts/run_routing.py`).

**Rationale:** the scaffold's original flat structure (one big SKILL.md + reading
list) would not satisfy production-grade, auditable, context-budget-aware operation.
A router + sub-advisor registry keeps the main `SKILL.md` concise, lets the
`context_window_manager` hook load only the relevant modules, and makes each
specialist's methodology explicit and evaluable.

## Key decisions

1. **Deterministic components + LLM mirroring.** All routing logic, tools, hooks,
   and config are deterministic (no LLM calls). The host model is instructed
   (in `CLAUDE.md`) to mirror this reference runtime so outputs stay consistent
   and auditable. `scripts/run_routing.py` is the executable spec of the router.
2. **Schema-validated everything.** Tool I/O, the response envelope, config, and
   env vars all have JSON Schemas (`assets/schemas/`, `config/env.schema.json`).
   A built-in validator (`tools/handlers/_validation.py`) keeps the skill
   dependency-light; `jsonschema` is used if installed.
3. **Graceful fallback.** `on_error` hook + tool `ok` envelopes mean failures never
   crash the runtime; they degrade to qualitative answers with a low-confidence flag.
4. **Safety-first guardrails.** Mold/aflatoxin/spoilage paths are safety-critical:
   the `defect_diagnostic_engine` sets `safety_flag`, and `post_response` auto-patches
   the guardrail footer with a professional-testing disclaimer; tasting is never advised.
5. **Knowledge distillation.** Each of the 20 KB papers is distilled to one
   operational principle in `references/knowledge_distillations.md` and embedded in
   the owning sub-advisor's tables/checklists. `seed_knowledge_base.py` verifies 20/20.
6. **Intent disambiguation.** The classifier uses compound-phrase overrides
   ("flavor profile" → flavor_analysis; "roasting profile" → roasting_design) so a
   prompt mentioning both "roast" and "flavor" routes correctly. Validated by
   `test_hooks.py` and `run_test_prompts.py`.

## Verification evidence (final build)

- `python scripts/validate_skill.py` → problems=0 (7 sub-advisors, 6 tools, 4 configs).
- `python scripts/validate_config.py` → OK.
- `python scripts/seed_knowledge_base.py` → 20/20 papers distilled.
- `python scripts/run_test_prompts.py` → 10/10 passed.
- `python -m pytest tests -q` → 37 passed.
- All scripts exit 0.

## Files created

- Root: `SKILL.md`, `README.md`, `CLAUDE.md`, `LICENSE`, `requirements.txt`,
  `.gitignore`, `PROJECT-DEVELOPMENT-PHASE-TRACKING.md`, `DEVELOPMENT-TRACKING.md`.
- `references/`: `README.md`, `output_templates.md`, `knowledge_distillations.md`,
  `prompt_base_templates.md`, `sub-advisors/{7 modules + _TEMPLATE.md}`.
- `tools/`: `README.md`, `registry.json`, `__init__.py`, `handlers/{_validation.py,
  __init__.py, 6 handlers}`.
- `hooks/`: `README.md`, `__init__.py`, `hooks.py`, `_intent.py`.
- `config/`: `README.md`, `__init__.py`, `config.py`, `skill.config.json`,
  `llm.config.json`, `feature_flags.json`, `env.schema.json`.
- `assets/`: `README.md`, `schemas/{13 schemas}`, `diagrams/{4 mmd}`,
  `data/{flavor_wheel, origin_map, defect_matrix}.json`, `generated_checklists.md`,
  `skill_manifest.json`.
- `scripts/`: `_paths.py`, `__init__.py`, `validate_skill.py`, `validate_config.py`,
  `seed_knowledge_base.py`, `build_manifest.py`, `run_tool.py`,
  `generate_checklists.py`, `run_routing.py`, `run_test_prompts.py`.
- `tests/`: `conftest.py`, `test_tools.py`, `test_hooks.py`, `test_config.py`,
  `test_routing.py`, `test_struct.py`, `test_prompts.json`.

## Upgrade — Research-Paper Knowledge Brain

- Added `RESEARCH-PAPER-KNOWLEDGE-BRAIN.md` with 30 well-established, widely-cited
  research papers (cited by `RP#`), each with a key scientific finding and an
  operational-application mapping. This is the rigorous scientific grounding;
  `SECOND-BRAIN-KNOWLEDGE-PAPER.md` (`KB#`) remains the curated reading list.
- Applied the science: sub-advisors now cite named compounds (Strecker aldehydes,
  pyrazines, key odorants), named polymorphs (Form V / Form VI), procyanidin
  astringency chemistry, and snap physics. The `roasting_profile_calculator`
  Maillard note names the dominant odorants.
- Integrity: a verification policy at the top of the research brain marks DOIs /
  page numbers `(verify)` where I am not fully confident; the `post_response` hook
  forbids citations outside `KB#`/`RP#` ids, so no fabricated citations reach output.
- Fix during this pass: caught and repaired a double-encoding (mojibake) corruption
  caused by PowerShell `Get-Content` default decoding on UTF-8 files; all files now
  verified BOM-free and mojibake-free; the 6 affected sub-advisor files were
  regenerated from clean UTF-8 source.
- New tests: `tests/test_research_brain.py` (6 tests); total now 43 passing.
- Verification (final): `validate_skill` problems=0, `validate_config` OK,
  `seed_knowledge_base` OK, `run_test_prompts` 10/10, `pytest` 43/43, no BOM, no mojibake.

## Production-Grade Upgrade Pass (8 upgrades)

Implemented all requested production upgrades:

1. **Packaging** — `pyproject.toml` (setuptools), `MANIFEST.in`, robust
   `scripts/_paths.py` (env `BEAN_TO_BAR_ROOT` + SKILL.md walk-up + parent-of-scripts
   fallback). `pip install -e .` works; `pip install -e ".[dev]"` / `.[server]`
   install extras. 8 console entry points (`bean-to-bar-*`).
2. **CI** — `.github/workflows/ci.yml`, matrix Python 3.9/3.11, runs the full
   verification set.
3. **Input-unit normalization** — `tools/handlers/_units.py` parses "1 kg"/"1.5lb"/
   "500 mg" into the schema's declared unit (`x-unit: mass:gram` on roasting/recipe
   batch_weight_g); also coerces numeric strings. `run_tool.py --args-file` avoids
   shell-quoting issues.
4. **Reference-resolution cache** — `assets/reference_cache.json` (built from
   SKILL.md + tools/registry.json + feature_flags) + `references/registry.py`
   `Resolver` (lru-cached, feature-flag aware) so the router resolves without
   re-parsing SKILL.md. `validate_skill` refreshes it.
5. **FastAPI service** — `scripts/serve.py` with `/`, `/health`, `/tools`,
   `/tool/{id}` (auto-normalized), `/route`. FastAPI optional (graceful import
   error). `pip install -e .[server]`.
6. **Expanded origins** — 22 chemotype-grounded origins; `assets/data/origin_profiles.json`
   is the single source of truth, loaded by `flavor_profile.py` (data-driven,
   multi-word matching); `origin_map.json` is the lighter terroir map.
7. **Hypothesis property tests** — `tests/test_properties.py`: recipe always
   mass-balances; defect scores in [0,1] and safety_flag implies mold-like
   symptom; tempering curve ordering; roasting 3-step determinism; one
   fermentation phase per day.
8. **i18n (en + vi)** — `references/i18n.py`, `references/output_templates.vi.md`,
   `config output.language`, env `CHOCO_ADVISOR_OUTPUT_LANGUAGE`. The envelope
   keeps the English `template` id (tooling-stable) plus a localized
   `template_label` and guardrails text. The `post_response` hook is i18n-aware
   (recognizes Vietnamese safety disclaimers so it does not double-patch).

Verification (final): no BOM, no mojibake; `validate_skill` 0 problems,
`validate_config` OK, `seed_knowledge_base` OK, `run_test_prompts` 10/10,
`pytest` 77/77.

Decision notes:
- The canonical envelope `template` field stays English (machine-facing) so
  existing tooling/tests stay valid; `template_label` carries the localized title.
- FastAPI/hypothesis/requests are optional extras with `importorskip` tests so the
  core runs dependency-light.
- `_paths.py` robustness was required because the scripts use `from _paths import`
  in both direct-run and package-import modes; the new root search makes entry
  points and editable installs both work.

## Notes / open items

- None blocking. The skill is feature-complete, validated, and packaged.
- Optional `jsonschema` and `pytest` improve strictness/tests but are not required to run.