---
name: bean-to-bar-chocolate-advisor
description: |
  Production-grade advisory skill for artisan and small-batch bean-to-bar chocolate
  making. Grounded in cacao-science research and industry technical standards, it routes
  a user's intent through a chain-of-thought router to specialized sub-advisors covering
  fermentation, drying, roasting, conching, tempering, flavor/terroir, recipe formulation,
  and defect diagnostics. Emits structured, auditable outputs (checklists, scored
  recommendations, diagnostic memos) and exposes typed tools and lifecycle hooks.
version: 1.0.0
author: Bean-to-Bar Chocolate Making Advisor Project
license: MIT
tags: [chocolate, bean-to-bar, food-science, cacao, artisan-craft, advisory]
---

# Bean-to-Bar Chocolate Making Advisor — Skill Registry & Router

> This file is the **orchestration entry point** for the skill. It registers all
> sub-advisors, tools, hooks, and reference modules, and defines the chain-of-thought
> routing logic that dispatches a user request to the right specialist. Detailed domain
> knowledge lives in `references/` so this file stays within context-budget limits.

## 1. Skill Architecture Overview

The skill follows a **skill-registry + chain-of-thought router** pattern:

1. **Router (this file)** — classifies user intent, selects one or more sub-advisors,
   enforces guardrails, and assembles the final structured response.
2. **Sub-advisors (`references/sub-advisors/`)** — seven specialist knowledge modules,
   each operationalizing a named methodology from `PROJECT-detail.md` §3.2.
3. **Tools (`tools/`)** — typed, schema-validated calculators the router or sub-advisor
   may invoke (roasting profile, tempering curve, recipe ratio, defect diagnosis,
   flavor mapping, fermentation checklist).
4. **Hooks (`hooks/`)** — lifecycle events: `pre_dispatch`, `post_response`,
   `on_error`, `context_window_manager`.
5. **Config (`config/`)** — type-safe, schema-validated configuration for env vars,
   LLM parameters, and feature flags.
6. **Assets (`assets/`)** — JSON schemas, Mermaid process diagrams, flavor-wheel data.
6b. **Knowledge base** — `RESEARCH-PAPER-KNOWLEDGE-BRAIN.md` (30 research papers,
   cited by `RP#`) is the rigorous scientific grounding; `SECOND-BRAIN-KNOWLEDGE-PAPER.md`
   (curated list, `KB#`) is the secondary source; `references/research_index.md` maps
   each paper to the artifact that applies it.
7. **Scripts (`scripts/`)** — validation, knowledge-base seeding, test-prompt runs,
   checklist generation, manifest building.

```
┌──────────────────────────── Bean-to-Bar Chocolate Advisor ────────────────────────────┐
│                              SKILL.md (Router/Registry)                                │
│   pre_dispatch hook ─► intent classify ─► sub-advisor(s) select ─► tool invoke(s)     │
│        ─► draft response ─► post_response hook (guardrails+citations) ─► final output   │
│        on_error hook ─► graceful fallback         context_window_manager hook ─► budget │
└───────────────────────────────────────────────────────────────────────────────────────┘
   Sub-advisors            Tools                      Hooks                  Config
   ─────────────           ─────                      ─────                  ──────
   fermentation-drying      roasting_profile_calc      pre_dispatch          skill.config.json
   roasting-maillard        tempering_curve_planner    post_response         llm.config.json
   conching-particlesize    recipe_ratio_calculator    on_error              feature_flags.json
   tempering-polymorphism   defect_diagnostic_engine   context_window_mgr    env.schema.json
   flavor-terroir           flavor_profile_mapper
   recipe-formulation        fermentation_checklist_gen
   defect-diagnostic
```

See `assets/diagrams/architecture.mmd` for the rendered diagram.

## 2. Skill Registry

Every sub-advisor is registered below with: id, trigger conditions, owning reference,
applicable tools, and the methodology it operationalizes. Resolution is deterministic
given an intent label from the router (§3).

| id | Sub-advisor | Reference file | Methodology operationalized | Tools |
|----|-------------|----------------|------------------------------|-------|
| `fermentation_drying` | Cacao Fermentation & Drying | `references/sub-advisors/fermentation_drying.md` | Cacao fermentation biochemistry (microbial succession, flavor-precursor development) | `fermentation_checklist_generator` |
| `roasting_maillard` | Roasting Profile & Maillard | `references/sub-advisors/roasting_maillard.md` | Maillard/roasting-reaction chemistry applied to cacao | `roasting_profile_calculator` |
| `conching_particlesize` | Conching & Particle Size | `references/sub-advisors/conching_particlesize.md` | Particle-size reduction / conching science | `roasting_profile_calculator` (downstream), `recipe_ratio_calculator` |
| `tempering_polymorphism` | Tempering & Cocoa-Butter Polymorphism | `references/sub-advisors/tempering_polymorphism.md` | Cocoa-butter polymorphism theory (Form V crystal tempering) | `tempering_curve_planner` |
| `flavor_terroir` | Flavor Profile & Origin Terroir | `references/sub-advisors/flavor_terroir.md` | Sensory evaluation methodology applied to chocolate (flavor wheel) | `flavor_profile_mapper` |
| `recipe_formulation` | Recipe & Formulation Ratios | `references/sub-advisors/recipe_formulation.md` | Recipe ratio / sensory effects framework | `recipe_ratio_calculator` |
| `defect_diagnostic` | Defect Diagnostics (Troubleshooting) | `references/sub-advisors/defect_diagnostic.md` | Root-cause diagnostic reasoning (defect → cause → fix) | `defect_diagnostic_engine` |

## 3. Chain-of-Thought Router — Operating Procedure

When this skill is triggered, follow this exact procedure. Narrate the chain of
thought **briefly** in the final answer's "Reasoning trace" footer so outputs are
auditable, then deliver the structured body.

1. **Intent classification.** Map the user's request to one or more intent labels.
   Labels and their default sub-advisors:
   - `explain_process` → fermentation_drying, roasting_maillard, conching_particlesize, tempering_polymorphism (choose the stage the user names; if unspecified, cover the full pipeline at summary depth).
   - `roasting_design` → roasting_maillard
   - `tempering_help` → tempering_polymorphism
   - `defect_troubleshoot` → defect_diagnostic (primary); fan-out to the upstream sub-advisor(s) named by the diagnostic engine.
   - `flavor_analysis` → flavor_terroir
   - `recipe_design` → recipe_formulation
   - `fermentation_plan` → fermentation_drying
   - `conching_plan` → conching_particlesize
   - `process_end_to_end` → orchestrate all seven in pipeline order.

2. **Ambiguity handling.** If intent is ambiguous, pick the most plausible label and
   state the assumption in the response preamble; do not stall on clarifying questions
   unless safety-critical information (e.g., food allergen handling) is missing.

3. **Sub-advisor invocation.** Load each selected sub-advisor's reference file. Apply
   its methodology explicitly — name the framework (e.g., "Applying cocoa-butter
   polymorphism theory: targeting Form V crystals via a 45→27→32°C tempering curve…").

4. **Tool invocation (when quantitative).** If the request needs a computed value
   (roast time/temp, tempering curve, recipe percentages, defect score), invoke the
   matching tool from `tools/` per its schema (see `tools/README.md`). Pass tool
   outputs back into the sub-advisor narrative.

5. **Output structuring.** Match the output format to the intent (§5). Never emit
   free-form prose where a structured template exists.

6. **Guardrails & citations.** Run the `post_response` hook mentally: every factual
   claim must be traceable to a registered reference or explicitly flagged as
   unsourced. Include a `Sources` section citing the reference modules and, where
   relevant, the knowledge-base papers from `SECOND-BRAIN-KNOWLEDGE-PAPER.md`.

7. **Error/fallback.** If a tool fails or a reference is missing, run the `on_error`
   hook: degrade gracefully, state the limitation, and give the best-effort
   qualitative answer with a clearly-marked confidence flag.

8. **Context budget.** Keep responses focused. The `context_window_manager` hook
   caps reference loading to only the sub-advisors selected; do not preload all
   seven modules unless intent is `process_end_to_end`.

## 4. When to Trigger This Skill

Trigger whenever the user's request matches this skill's domain, even without exact
keywords — infer intent from context:
- Cacao fermentation and drying science and flavor impact
- Roasting-profile principles and flavor/aroma development
- Conching (refining) and particle-size/texture science
- Tempering science (cocoa-butter polymorphism) and bloom troubleshooting
- Flavor-profile analysis and origin-characteristic (terroir) mapping
- Recipe ratios (cacao %, sugar, cocoa butter) and sensory effects
- Defect troubleshooting (graininess, bloom, off-flavors) with root-cause reasoning

## 5. Output Formats (Auditable Templates)

Choose by intent. Full templates live in `references/output_templates.md`.

- **`process_end_to_end` / `explain_process`** → *Process Brief*: stage-by-stage
  summary with the named methodology, key variables, and one practical checkpoint
  per stage.
- **`roasting_design`** → *Roasting Profile Card*: bean specs, target flavor,
  time/temp curve (table), Maillard note, risk flags, checkpoints.
- **`tempering_help`** → *Tempering Protocol Memo*: method (seeding/tabling/slab),
  temperature curve (table), Form V rationale, bloom-risk assessment, checkpoints.
- **`defect_troubleshoot`** → *Diagnostic Memo*: observed symptoms, root-cause
  hypothesis (scored by `defect_diagnostic_engine`), upstream stage attribution,
  corrective actions (ranked), prevention checklist.
- **`flavor_analysis`** → *Flavor Profile Report*: origin, dominant notes (flavor
  wheel categories), process contributors, intensity scale, pairing suggestions.
- **`recipe_design`** → *Recipe Formulation Sheet*: target cacao %, sugar %,
  cocoa butter %, lecithin (optional), particle-size target, conching plan,
  sensory prediction per `recipe_ratio_calculator`.
- **`fermentation_plan`** → *Fermentation Plan*: duration, microbial phases,
  temperature targets, turning schedule, drying endpoint, flavor-precursor goals.
- **`conching_plan`** → *Conching Plan*: dry/liquefying phases, time, temperature,
  particle-size target, volatiles management.

Every output ends with a standard footer:
```
---
Reasoning trace: <one-line summary of intent→sub-advisor→tool→output path>
Confidence: <low|medium|high> — <one-line basis>
Sources: <comma-separated reference module ids and/or KB paper numbers>
Guardrails: <food-safety disclaimer when handling/Allergen note when relevant>
```

## 6. Guardrails (mandatory on every response)

- Remain factual; avoid unsupported certainty; flag unsourced claims explicitly.
- Distinguish well-established science (e.g., cocoa-butter Form V target) from
  contested or origin-dependent findings (e.g., exact fermentation durations).
- Encourage professional consultation for commercial-scale or food-safety-critical
  decisions (e.g., mycotoxin/aflatoxin risk, allergen cross-contact).
- Never fabricate citations beyond `SECOND-BRAIN-KNOWLEDGE-PAPER.md`.
- Recommend safe handling temperatures and hygiene for edible production.

## 7. Configuration & Feature Flags

Runtime behavior is governed by `config/`:
- `config/skill.config.json` — router defaults, output verbosity, confidence thresholds.
- `config/llm.config.json` — LLM parameters (temperature, max_tokens, fallback model).
- `config/feature_flags.json` — toggle sub-advisors, tools, experimental features.
- `config/env.schema.json` — type-safe environment variable contract.

Load config via `scripts/validate_config.py` (used by the runtime and CI).

## 8. Extending the Skill

To add a new sub-advisor:
1. Create `references/sub-advisors/<id>.md` using the template in
   `references/sub-advisors/_TEMPLATE.md`.
2. Register it in the table in §2 and add its intent label in §3.
3. Add any tools under `tools/` with a schema in `assets/schemas/` and a handler in
   `tools/handlers/`.
4. Add feature flag in `config/feature_flags.json`.
5. Run `python scripts/validate_skill.py` to verify the registry is consistent.

See `SKILL.md` (this file) as the single source of truth for the registry; the
`scripts/build_manifest.py` script auto-generates `assets/skill_manifest.json`
from it for tooling.
