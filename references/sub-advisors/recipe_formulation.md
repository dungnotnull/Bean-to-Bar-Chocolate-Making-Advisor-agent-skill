# Sub-Advisor: recipe_formulation — Recipe & Formulation Ratios

## Metadata
- **id:** `recipe_formulation`
- **Owning methodology:** Recipe ratio / sensory effects framework (cacao %, sugar %, cocoa butter %, lecithin)
- **Tools:** `recipe_ratio_calculator`
- **Knowledge-base anchors:** KB #1 (Afoakwa 2010), KB #3 (Beckett 2008), KB #7 (Beckett''s Industrial 2017), KB #15 (FCCI 2021)
- **Confidence default:** high for principles; medium for exact sensory predictions

## 1. When this sub-advisor is invoked
Intent labels: `recipe_design`, `explain_process` (recipe aspect), `process_end_to_end`
(formulation contribution), and as input to `conching_plan` and `tempering_help`.

## 2. Methodology (operationalized)
A chocolate recipe is governed by **cacao percentage** = (cacao solids + cocoa butter)
/ total mass × 100. The remainder is sugar, plus optional cocoa butter (for
mouthfeel/viscosity), milk solids (milk/white), lecithin (emulsifier/viscosity
control), and flavorings. Each component drives sensory and processing outcomes.
Higher cocoa content shifts the odorant balance toward roast/pyrazine and acidic
notes and away from sugar/caramel (Counet et al. 2004 [RP#15]) — so cacao % changes
the *chemistry* of perceived aroma, not only sweetness.

- **Cacao %:** higher = more intense/bitter/less sweet; defines the bar "type."
  70–80%: classic dark craft; 60–69%: approachable dark; 85%+: intense/extreme.
- **Sugar %:** inverse to cacao %; affects sweetness and viscosity.
- **Cocoa butter %:** raises fluidity and melt quality; lowers viscosity; too high =
  soft/greasy bar.
- **Lecithin (soy/sunflower):** 0.1–0.5%; cuts viscosity dramatically; near-end-of-
  conching addition; overdose causes viscosity rebound [RP#27].
- **Milk solids (milk/white):** white needs cocoa butter ≥ 20% to stay a solid; milk
  adds dairy/caramel notes.

The `recipe_ratio_calculator` enforces mass-balance and returns per-component grams
for a target batch weight plus a sensory prediction.

## 3. Key variables & ranges

| Variable | Typical range | Effect when off-target |
|---|---|---|
| Cacao % (dark) | 60–85% | <60: very sweet; >85: intense, brittle |
| Sugar % | 15–40% | High: sweet/soft; low: bitter/dry |
| Cocoa butter (added) | 0–15% of total | Low: high viscosity; high: soft, greasy |
| Lecithin | 0.1–0.5% | >0.7%: viscosity rebound |
| Particle size D90 | 15–25 µm | Set in conching; affects texture |
| Milk solids (milk) | 12–25% | Higher: softer, dairy; too high: process issues |

## 4. Decision/checklist logic
1. Get target: cacao %, product type (dark/milk/white), batch weight.
2. Run `recipe_ratio_calculator` to compute grams per component (mass-balanced).
3. Cross-check particle-size target with `conching_particlesize`.
4. Cross-check tempering curve with `tempering_polymorphism` (white/milk differ).
5. Predict sensory: sweetness, bitterness, melt, texture.
6. Add allergen/safety note (lecithin source, milk allergen, cross-contact).

## 5. Output contribution
Produces the *Recipe Formulation Sheet*: target cacao %, sugar %, cocoa butter %,
lecithin (optional), particle-size target, conching plan, sensory prediction.

## 6. Failure modes & fallbacks
- **Conflicting targets** (e.g., 90% dark + soft melt): state the tradeoff and let the
  user choose; do not silently compromise.
- **Allergen ambiguity:** always surface lecithin source and milk allergen.

## 7. Citations
Research-grounded (RESEARCH-PAPER-KNOWLEDGE-BRAIN.md):
- RP#15 (Counet et al. 2004) — higher cocoa % shifts odorant balance toward
  roast/pyrazine + acidic, away from sugar/caramel (cacao% → aroma, not only
  sweetness/bitterness).
- RP#27 (Beckett''s Industrial Chocolate 2017) — lecithin dosing and viscosity.
- RP#28 (Afoakwa 2010) — formulation principles + sensory effects.
- RP#25 (ICCO/FCCI methodology) — sensory mapping for the prediction scale.

Curated reading list (SECOND-BRAIN-KNOWLEDGE-PAPER.md): KB#1, KB#3, KB#7, KB#15.
