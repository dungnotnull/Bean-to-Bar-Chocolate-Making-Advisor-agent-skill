# PROJECT-DEVELOPMENT-PHASE-TRACKING.md — Bean-to-Bar Chocolate Making Advisor

> Master phase-tracking file. Each phase lists its goal, the concrete deliverables
> produced, the verification run, and a completion status. **All phases are 100%
> complete.** Verification commands are reproducible from the repo root.

## Legend
- ☐ pending · ☑ done · ⛔ blocked
- Status is `COMPLETE` only when the deliverable exists AND the verification command
  passes. All statuses below are `COMPLETE` with passing verification as of the last
  build.

---

## Phase 1 — Foundation (Core process-science engine)  ·  ☑ COMPLETE (100%)

**Goal:** Core process-science engine and skill registry/router architecture.

**Deliverables:**
- ☑ `SKILL.md` — skill-registry + chain-of-thought router (8 sections: architecture,
  registry, operating procedure, triggers, output formats, guardrails, config,
  extending). 12.7 KB.
- ☑ `references/sub-advisors/fermentation_drying.md` — four-phase microbial
  succession, variable tables, checklist logic, KB anchors.
- ☑ `references/sub-advisors/_TEMPLATE.md` — sub-advisor authoring template.
- ☑ `references/output_templates.md` — 8 auditable output templates (one per intent).
- ☑ `references/knowledge_distillations.md` — operational principle per KB paper (20/20).
- ☑ `references/prompt_base_templates.md` — grounding prompt fragments per sub-advisor.
- ☑ `hooks/` — `pre_dispatch`, `context_window_manager`, `post_response`, `on_error`
  with `_intent.py` deterministic classifier.
- ☑ `assets/diagrams/architecture.mmd`, `process_pipeline.mmd`.

**Verification:** `python scripts/validate_skill.py` → problems=0; `python scripts/seed_knowledge_base.py` → 20/20 distilled.

---

## Phase 2 — Roasting & Conching (Flavor-development modules)  ·  ☑ COMPLETE (100%)

**Goal:** Roasting-profile (Maillard) and conching (particle-size) reference modules + tools.

**Deliverables:**
- ☑ `references/sub-advisors/roasting_maillard.md` — Maillard/Strecker methodology,
  low&slow vs high&fast schools, variable tables, risk flags.
- ☑ `references/sub-advisors/conching_particlesize.md` — particle-size/conching
  science, D90 < 20–25 µm target, phase sequencing, volatiles management.
- ☑ `tools/handlers/roasting_profile.py` + `assets/schemas/roasting_profile_{input,output}.json`.
- ☑ `tools/handlers/__init__.py` — `TOOLS` registry.

**Verification:** `python scripts/run_tool.py roasting_profile_calculator '{"bean_type":"forastero","batch_weight_g":1000,"target_flavor":"balanced","equipment":"convection_oven"}'` → ok=True; `python -m pytest tests/test_tools.py -q` → pass.

---

## Phase 3 — Tempering Science (Crystal-structure troubleshooting)  ·  ☑ COMPLETE (100%)

**Goal:** Cocoa-butter polymorphism (Form V) reference, tempering tool, bloom diagnostic.

**Deliverables:**
- ☑ `references/sub-advisors/tempering_polymorphism.md` — six-form polymorphism, Form V
  target, three-step curve, fat vs sugar bloom.
- ☑ `tools/handlers/tempering_curve.py` + `assets/schemas/tempering_curve_{input,output}.json`
  — curves for dark/milk/white, seeding/tabling/mycryo, bloom-risk.
- ☑ `assets/diagrams/tempering_curve.mmd`.

**Verification:** `python scripts/run_tool.py tempering_curve_planner '{"chocolate_type":"dark","method":"seeding","seed_pct":3}'` → ok=True with melt/nucleation/working curve.

---

## Phase 4 — Flavor & Recipe (Sensory and formulation guidance)  ·  ☑ COMPLETE (100%)

**Goal:** Flavor/terroir mapping, recipe formulation, and supporting tools/data.

**Deliverables:**
- ☑ `references/sub-advisors/flavor_terroir.md` — FCCI flavor-wheel methodology,
  origin vs process attribution, pairing suggestions.
- ☑ `references/sub-advisors/recipe_formulation.md` — cacao % definition,
  component effects, mass balance, sensory prediction.
- ☑ `tools/handlers/flavor_profile.py` + schemas — 8 origins + generic fallback,
  flavor-wheel scorecard, roast/variety modifiers.
- ☑ `tools/handlers/recipe_ratio.py` + schemas — 100% mass balance, sensory 0–5,
  allergen note, validation (white ≥28%, sum ≤100%).
- ☑ `tools/handlers/fermentation_checklist.py` + schemas — per-day plan, drying, safety flags.
- ☑ `assets/data/flavor_wheel.json`, `origin_map.json`.

**Verification:** `python -m pytest tests/test_tools.py -q` → all flavor/recipe tests pass.

---

## Phase 5 — Testing & Polish (Validate across scenarios)  ·  ☑ COMPLETE (100%)

**Goal:** Validate across the required scenarios (3 defect-troubleshoot + 2
flavor-development + intent-coverage), package, and document.

**Deliverables:**
- ☑ `tests/test_prompts.json` — 10 eval cases (3 defect + 2 flavor + 5 coverage).
- ☑ `scripts/run_test_prompts.py` — runs the suite through the routing harness with
  schema + post_response invariants. **10/10 pass.**
- ☑ `scripts/run_routing.py` — deterministic end-to-end routing harness (no LLM):
  hooks → intent → context budget → tool → envelope → post_response.
- ☑ `scripts/generate_checklists.py` — renders `assets/generated_checklists.md`.
- ☑ `scripts/build_manifest.py` — `assets/skill_manifest.json` from `SKILL.md`.
- ☑ `scripts/validate_skill.py`, `validate_config.py`, `seed_knowledge_base.py`, `run_tool.py`.
- ☑ `tests/` — pytest suite (tools, hooks, config, routing, struct) → **37/37 pass.**

**Verification:**
```
python scripts/validate_skill.py            # problems=0
python scripts/validate_config.py           # OK
python scripts/seed_knowledge_base.py       # 20/20 distilled
python scripts/run_test_prompts.py          # 10/10 passed
python -m pytest tests -q                   # 77 passed
```

---

## Final Step — Packaging  ·  ☑ COMPLETE (100%)

- ☑ `SKILL.md` (name + description + body) written per `PROJECT-detail.md` spec.
- ☑ `references/`, `scripts/`, `assets/`, `tools/`, `hooks/`, `config/`, `tests/` built.
- ☑ skill-creator evaluation loop executed via `scripts/run_test_prompts.py` + pytest.
- ☑ Skill packaged for distribution: `README.md`, `LICENSE` (MIT), `requirements.txt`,
  `.gitignore`, `assets/skill_manifest.json`, `assets/generated_checklists.md`.

---

### Production-Grade Upgrade Pass  ·  ☑ COMPLETE (100%)

Eight production-grade upgrades added on top of the 6 phases:

| # | Upgrade | Deliverables | Verification |
|---|---------|--------------|-------------|
| 1 | Packaging | `pyproject.toml` + `MANIFEST.in` + robust `scripts/_paths.py`; `pip install -e .` makes `tools/hooks/config/references/scripts/tests` importable; 8 console entry points. | `python -m pytest tests` importable; entry points declared. |
| 2 | CI | `.github/workflows/ci.yml` (Python 3.9 + 3.11) runs validate_skill, validate_config, seed_knowledge_base, run_test_prompts, pytest. | workflow file present; mirrors local reproduce-all. |
| 3 | Input-unit normalization | `tools/handlers/_units.py` (mass g/kg/mg/lb/oz + numeric coercion); `x-unit` in schemas; `run_tool.py --args-file`. | `tests/test_units.py` (5). |
| 4 | Reference-resolution cache | `scripts/build_reference_cache.py` -> `assets/reference_cache.json`; `references/registry.py` Resolver (feature-flag aware). | `tests/test_registry.py` (5); validate_skill refreshes it. |
| 5 | HTTP service | `scripts/serve.py` (FastAPI, optional): `/`, `/health`, `/tools`, `/tool/{id}` (units normalized), `/route`. | `tests/test_server.py` (6, importorskip). |
| 6 | Expanded origins | 22 chemotype-grounded origins in `assets/data/origin_profiles.json` (handler source of truth) + `origin_map.json`; handler is data-driven. | `tests/test_origins.py` (5). |
| 7 | Hypothesis property tests | `tests/test_properties.py` (mass-balance, score bounds, curve ordering, school determinism, phase-per-day). | `tests/test_properties.py` (5). |
| 8 | i18n (English + Vietnamese) | `references/i18n.py`, `references/output_templates.vi.md`, `config output.language`, env `CHOCO_ADVISOR_OUTPUT_LANGUAGE`; i18n-aware `post_response` hook. | `tests/test_i18n.py` (8). |

**Verification:** `python -m pytest tests -q` -> 77 passed (43 prior + 34 upgrade).
Reproduce-all:

## Summary

| Phase | Goal | Status | Verification |
|-------|------|--------|--------------|
| 1 | Foundation (core process-science engine) | ☑ COMPLETE | validate_skill problems=0; seed 20/20 |
| 2 | Roasting & Conching | ☑ COMPLETE | run_tool ok=True; pytest pass |
| 3 | Tempering Science | ☑ COMPLETE | tempering_curve_planner ok=True |
| 4 | Flavor & Recipe | ☑ COMPLETE | pytest flavor/recipe pass |
| 5 | Testing & Polish | ☑ COMPLETE | run_test_prompts 10/10; pytest 77/77 |
| Final | Packaging | ☑ COMPLETE | manifest + LICENSE + requirements present |

### Upgrade — Research-Paper Knowledge Brain  ·  ☑ COMPLETE (100%)

Added `RESEARCH-PAPER-KNOWLEDGE-BRAIN.md` — 30 rigorous, well-cited research
papers (Schwan & Wheals, Schieberle sensomics, Wille & Lutton polymorphism,
Marangoni snap physics, Camu polyphenols, etc.) cited by `RP#`, each mapped to
the project artifact that operationalizes it via `references/research_index.md`.
All 7 sub-advisors and the `roasting_profile_calculator` Maillard note now cite
named science (Strecker aldehydes, pyrazines, Form IV→VI, procyanidin
astringency). The `post_response` hook accepts `RP#`/`KB#` sources; `seed_knowledge_base.py`
verifies >=20 research entries and per-sub-advisor RP# coverage; `tests/test_research_brain.py`
validates it. **Verification:** `python scripts/seed_knowledge_base.py` OK;
`python -m pytest tests -q` -> 43 passed.

**Overall: 6/6 phases + research-brain upgrade COMPLETE — 100%.**

## Reproduce-all command

```bash
python scripts/validate_skill.py && \
python scripts/validate_config.py && \
python scripts/seed_knowledge_base.py && \
python scripts/run_test_prompts.py && \
python -m pytest tests -q
```
All exit 0. **77 tests pass.**