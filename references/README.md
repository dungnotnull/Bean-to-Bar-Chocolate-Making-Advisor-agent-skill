# references/ — Domain Knowledge for the Bean-to-Bar Chocolate Advisor

Detailed, operational knowledge the router and sub-advisors load on demand. Keeping
this content out of `SKILL.md` protects the context budget (see the
`context_window_manager` hook).

## Layout
- `sub-advisors/` — one module per specialist (the seven registered sub-advisors).
  - `fermentation_drying.md`
  - `roasting_maillard.md`
  - `conching_particlesize.md`
  - `tempering_polymorphism.md`
  - `flavor_terroir.md`
  - `recipe_formulation.md`
  - `defect_diagnostic.md`
  - `_TEMPLATE.md` — template for adding a new sub-advisor.
- `output_templates.md` — the auditable output shapes (one per intent label).
- `knowledge_distillations.md` — operational principles distilled from each
  knowledge-base paper (a bridge between `SECOND-BRAIN-KNOWLEDGE-PAPER.md` and
  the sub-advisor modules).
- `prompt_base_templates.md` — base prompt templates used to ground sub-advisor
  reasoning consistently.

## How the router loads references
The router only loads the sub-advisor modules selected by intent classification
(SKILL.md §3, step 3). It loads `output_templates.md` only for the matched
template. The full set is never loaded unless intent is `process_end_to_end`.

## Adding a reference
See `SKILL.md` §8 (Extending the Skill). Keep each module under ~6KB so the
context budget stays manageable.
