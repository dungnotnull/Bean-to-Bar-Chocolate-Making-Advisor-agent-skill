# DEVELOPMENT-TASK-BY-PHASES.md — Bean-to-Bar Chocolate Making Advisor

> The original phased build plan. All tasks are complete. Authoritative, verified
> status lives in `PROJECT-DEVELOPMENT-PHASE-TRACKING.md`. This file is retained for
> traceability to the original scaffold plan.

## Phase 1 - Foundation
**Goal:** Core process-science engine

**Tasks:**
- [x] Draft SKILL.md with full bean-to-bar process workflow
- [x] Build fermentation/drying science reference

## Phase 2 - Roasting & Conching
**Goal:** Flavor-development modules

**Tasks:**
- [x] Build roasting-profile reference (Maillard chemistry)
- [x] Build conching/particle-size reference

## Phase 3 - Tempering Science
**Goal:** Crystal-structure troubleshooting

**Tasks:**
- [x] Build cocoa-butter polymorphism/tempering reference
- [x] Add bloom-troubleshooting diagnostic checklist

## Phase 4 - Flavor & Recipe
**Goal:** Sensory and formulation guidance

**Tasks:**
- [x] Build origin/terroir flavor-mapping reference
- [x] Add recipe-ratio (cacao%/sugar/cocoa butter) guidance

## Phase 5 - Testing & Polish
**Goal:** Validate across scenarios

**Tasks:**
- [x] Test on 3 defect-troubleshooting and 2 flavor-development scenarios
- [x] Package and document

## Final Step — Packaging

- [x] Write the actual `SKILL.md` (name + description + body) based on the specification in `PROJECT-detail.md`
- [x] Build any `references/`, `scripts/`, or `assets/` the skill needs
- [x] Run the skill-creator evaluation loop (test prompts, review, iterate)
- [x] Package the finished skill for distribution

**All phases 100% complete.** Reproduce-all:
```bash
python scripts/validate_skill.py && python scripts/validate_config.py && \
python scripts/seed_knowledge_base.py && python scripts/run_test_prompts.py && \
python -m pytest tests -q
```