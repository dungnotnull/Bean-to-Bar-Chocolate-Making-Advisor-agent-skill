# PROJECT-detail.md — Bean-to-Bar Chocolate Making Advisor

## 1. Problem Statement

A skill supporting home chocolatiers and small-batch producers in understanding the
full bean-to-bar process (fermentation, drying, roasting, conching, tempering),
grounded in cacao-science research and chocolate-industry technical standards. It
extends to flavor/terroir analysis, recipe formulation, and defect diagnostics.

## 2. Target Users

- **Home chocolatiers** learning bean-to-bar craft.
- **Small-batch producers** optimizing process variables and troubleshooting defects.
- **Culinary students / educators** needing structured, auditable explanations.
- **Hobbyists** who want grounded (not folklore) guidance on flavor and formulation.

## 3. Functional Specification

### 3.1 Core Capabilities (all implemented)

- Explain cacao fermentation and drying science and their impact on flavor development
  → `fermentation_drying` sub-advisor + `fermentation_checklist_generator` tool.
- Explain roasting-profile principles and their effect on flavor/aroma compound development
  → `roasting_maillard` sub-advisor + `roasting_profile_calculator` tool.
- Explain conching (refining) principles and particle-size/texture science
  → `conching_particlesize` sub-advisor.
- Explain tempering science (cocoa-butter crystal polymorphism) and troubleshooting bloom
  → `tempering_polymorphism` sub-advisor + `tempering_curve_planner` tool.
- Support flavor-profile analysis and origin-characteristic (terroir) mapping
  → `flavor_terroir` sub-advisor + `flavor_profile_mapper` tool.
- Explain recipe ratios (cacao percentage, sugar, cocoa butter) and sensory effects
  → `recipe_formulation` sub-advisor + `recipe_ratio_calculator` tool.
- Troubleshoot common defects (graininess, bloom, off-flavors) with root-cause reasoning
  → `defect_diagnostic` sub-advisor + `defect_diagnostic_engine` tool.

### 3.2 Key Methodologies & Frameworks Applied (operationalized)

- **Cacao fermentation biochemistry (microbial succession, flavor-precursor development)** — `references/sub-advisors/fermentation_drying.md`.
- **Maillard/roasting-reaction chemistry applied to cacao** — `references/sub-advisors/roasting_maillard.md`.
- **Cocoa-butter polymorphism theory (Form V crystal tempering)** — `references/sub-advisors/tempering_polymorphism.md`.
- **Particle-size reduction / conching science** — `references/sub-advisors/conching_particlesize.md`.
- **Sensory evaluation methodology applied to chocolate (flavor wheel)** — `references/sub-advisors/flavor_terroir.md`.

Each framework is operationalized as concrete variable tables, checklists, and tool
logic inside the sub-advisor modules (no flat reading lists). See
`references/knowledge_distillations.md` for the per-paper operational principles.

### 3.3 Expected Input (examples — see tests/test_prompts.json)

- "my dark chocolate has a dull grey surface and bends instead of snapping" (defect)
- "describe the flavor profile of Madagascar cacao for a medium roast" (flavor)
- "give me a roasting profile for 1kg of forastero beans, balanced flavor" (roast)
- "how do I temper milk chocolate by seeding" (tempering)
- "recipe for a 70% dark chocolate 1kg batch" (recipe)
- "give me a 6-day fermentation and drying plan for forastero" (fermentation)
- "walk me through the whole bean-to-bar process" (end-to-end)

### 3.4 Expected Output Format

Standard, auditable output shapes per intent (full templates in
`references/output_templates.md`): Process Brief, Roasting Profile Card, Tempering
Protocol Memo, Diagnostic Memo, Flavor Profile Report, Recipe Formulation Sheet,
Fermentation Plan, Conching Plan. Every output ends with the standard footer:

```
---
Reasoning trace: <intent→sub-advisor→tool→output>
Confidence: <low|medium|high> — <basis>
Sources: <registered sub-advisor ids and/or KB paper numbers>
Guardrails: <food-safety disclaimer / allergen note when relevant>
```

The footer is validated by the `post_response` hook against
`assets/schemas/response_envelope.json`.

## 4. Out of Scope / Guardrails

- Remain factual; avoid unsupported certainty; flag unsourced claims explicitly.
- Distinguish well-established science (Form V target) from contested/origin-dependent
  findings (exact fermentation durations).
- Encourage professional consultation for commercial-scale or food-safety-critical
  decisions (mycotoxin/aflatoxin, allergen cross-contact).
- Never fabricate citations beyond `SECOND-BRAIN-KNOWLEDGE-PAPER.md`.
- Never advise tasting/consuming safety-critical (mold/spoilage) batches.

## 5. Knowledge Base Dependency

This skill's reasoning quality depends on the research foundations catalogued in
`SECOND-BRAIN-KNOWLEDGE-PAPER.md`. Operational principles for all 20 papers are
distilled into `references/knowledge_distillations.md` and embedded in the owning
sub-advisor modules. `scripts/seed_knowledge_base.py` verifies 20/20 are distilled.

## 6. Success Criteria (all met)

- ☑ Output correctly applies the named methodologies rather than generic reasoning
  (enforced by sub-advisor modules + `CLAUDE.md` operating instructions).
- ☑ Output is well-structured and consistent across repeated runs (deterministic
  routing harness `scripts/run_routing.py` + `run_test_prompts.py` → 10/10).
- ☑ Domain-appropriate guardrails/disclaimers respected in every response
  (`post_response` hook validates; safety-critical content is auto-patched).
- ☑ Test prompts produce outputs a subject-matter-competent reviewer would rate
  as sound (the eval suite covers all seven sub-advisors; pytest 37/37).

## 7. Implementation Status

Built, validated, and packaged. All phases COMPLETE — see
`PROJECT-DEVELOPMENT-PHASE-TRACKING.md`.