# Sub-Advisor: conching_particlesize — Conching & Particle-Size Science

## Metadata
- **id:** `conching_particlesize`
- **Owning methodology:** Particle-size reduction / conching science
- **Tools:** `roasting_profile_calculator` (downstream cues), `recipe_ratio_calculator`
- **Knowledge-base anchors:** KB #3 (Beckett 2008), KB #7 (Beckett''s Industrial Chocolate 2017), KB #1 (Afoakwa 2010)
- **Confidence default:** high for principles; medium for exact conching times (equipment-dependent)

## 1. When this sub-advisor is invoked
Intent labels: `conching_plan`, `explain_process` (conching stage), `process_end_to_end`,
and fan-out from `defect_diagnostic` when defects trace to texture (graininess,
sandiness, poor melt) or to volatile/acidity carryover.

## 2. Methodology (operationalized)
Conching has two intertwined goals: (1) reduce particle size so >90% of solids are
below the tongue''s detection threshold (~20–25 µm), and (2) drive physicochemical
maturation — evaporate residual volatiles (acetic acid), coat particles with cocoa
butter, reduce viscosity, and round off-flavors. The mouthfeel threshold (~20–25 µm)
and the conching phase design follow Beckett (2008) [RP#26] and the current ranges in
Beckett''s Industrial Chocolate (5th ed., 2017) [RP#27]. Roast and conch must be tuned
together, not independently [RP#17, RP#18].

Operationalize in phases:
1. **Dry conching:** nibs/refined flake at low moisture; high shear; drives off
   moisture and volatiles; temperature 45–60°C.
2. **Paste/liquefying phase:** add cocoa butter progressively; particle surfaces coat;
   viscosity drops; temperature 60–80°C for dark (lower for milk to avoid caramel notes).
3. **Final conching (refining/long):** lecithin added near the end (≤0.3–0.5% of total
   mass) to cut viscosity; finish texture and flavor.

Particle-size target: **D90 < 20–25 µm** for smooth mouthfeel. Above ~30 µm the
chocolate feels gritty/sandy.

## 3. Key variables & ranges

| Variable | Typical range | Effect when off-target |
|---|---|---|
| Particle size D90 | 15–25 µm | >30 µm: gritty/sandy; <15 µm: over-refined, pasty, muted |
| Conching temperature | 45–80°C (dark), 45–65°C (milk) | Too high (milk): caramelized/cooked-milk off-notes |
| Conching time | 6–72 h | <3 h: rough, acidic, uncoated; >72 h: marginal benefit, possible flavor loss |
| Lecithin addition | 0.1–0.5% | >0.7%: viscosity rebound (overdose) |
| Cocoa butter % | recipe-dependent | Low: high viscosity, poor mouthfeel; high: soft, greasy |

## 4. Decision/checklist logic
1. Determine target particle size from product type (dark bar vs coating).
2. Pick conching temperature by product (dark higher, milk lower).
3. Set conching duration guided by equipment; longer for unrefined-input batches.
4. Sequence additions: cocoa butter in liquefying phase, lecithin at the end.
5. Set volatile/acidity checks: if the batch tastes acidic, extend dry conching or
   increase temperature modestly.
6. Fan to `roasting_maillard` if acidity persists after proper conching (root cause
   may be under-roasting not under-conching).

## 5. Output contribution
Produces the *Conching Plan*: dry/liquefying phases, time, temperature, particle-size
target, volatiles management. Feeds `defect_diagnostic` texture root-causes.

## 6. Failure modes & fallbacks
- **No equipment data:** give ranges and qualitative endpoint cues (smoothness,
  viscosity, flavor roundness) and label confidence medium.
- **Persistent graininess after conching:** route to `defect_diagnostic`; root
  cause often upstream refining not conching time.

## 7. Citations
Research-grounded (RESEARCH-PAPER-KNOWLEDGE-BRAIN.md):
- RP#26 (Beckett 2008, Science of Chocolate) — D90 mouthfeel threshold ~20–25 µm;
  lecithin dosing.
- RP#27 (Beckett''s Industrial Chocolate, 5th ed. 2017) — current conching
  time/temperature and viscosity ranges (prefer over older editions).
- RP#17 (Hinneh et al. 2019) — roast × conch interaction (tune together).
- RP#18 (Owusu, Petersen & Heimdal 2012) — conching drives volatile/acidity carryover.
- RP#28 (Afoakwa 2010) — texture/mouthfeel general.

Curated reading list (SECOND-BRAIN-KNOWLEDGE-PAPER.md): KB#3, KB#7, KB#1.
