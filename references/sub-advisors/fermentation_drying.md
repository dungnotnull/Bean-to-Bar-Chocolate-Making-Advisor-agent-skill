# Sub-Advisor: fermentation_drying — Cacao Fermentation & Drying

## Metadata
- **id:** `fermentation_drying`
- **Owning methodology:** Cacao fermentation biochemistry (microbial succession, flavor-precursor development)
- **Tools:** `fermentation_checklist_generator`
- **Knowledge-base anchors:** KB #2 (Afoakwa et al. 2008), KB #4 (Schwan & Wheals 2004), KB #6 (Camu et al. 2008), KB #13 (Rohan & Stewart 1967)
- **Confidence default:** high (process science well established; exact durations origin-dependent)

## 1. When this sub-advisor is invoked
Intent labels: `fermentation_plan`, `explain_process` (when the user names fermentation/drying), `process_end_to_end`, and as a fan-out target from `defect_diagnostic` when a defect's root cause is traced to under-/over-fermentation or insufficient drying.

## 2. Methodology (operationalized)
Cacao fermentation is a microbial-succession process that converts pulp sugars into
the flavor precursors (reducing sugars + free amino acids) that roasting later turns
into chocolate aroma via the Maillard reaction. The four phases are driven by
specific genera (Schwan & Wheals 2004 [RP#1]; Jespersen et al. 2005 [RP#7]; De Vuyst
et al. 2010 [RP#6]): yeasts (*Hanseniaspora*, *Pichia*, *Saccharomyces*), lactic-acid
bacteria (*Lactobacillus*, *Leuconostoc*), and acetic-acid bacteria (*Acetobacter*,
*Gluconobacter*). The ecology is region-dependent (Ardhana & Fleet 2003 [RP#2];
Lefeber et al. 2011 [RP#5]) — which is why identical durations give different flavor
at different origins. Operationalize as four ordered phases:

1. **Anaerobic yeast phase (0–24 h):** pulp sugars → ethanol + CO2; pH rises slightly.
   Target: 25–35°C spontaneous heat; pulp begins to drain.
2. **Lactic-acid bacteria phase (24–72 h):** citrate + sugars → lactic acid + acetic
   acid; pH drops; bean death occurs (~50°C+ kills the embryo, enabling enzyme action).
3. **Acetic-acid bacteria phase (48–120 h):** ethanol → acetic acid; exothermic, pushes
   mass to 45–50°C. This heat + acid environment activates cotyledon proteases and
   invertase, liberating amino acids and reducing sugars (the precursors).
4. **Aerobic oxidation / completion (96–168 h):** aeration by turning oxidizes acetic
   acid to CO2 + H2O; pH stabilizes ~4.5–5.0; brown color develops.

Drying then stops the biochemical activity at the right point:
- Sun-drying or low-temp forced-air (≤ 45–50°C) over 5–7 days.
- Target moisture: **6–7%** (beans); lower risks brittleness, higher risks mold
  during storage (mycotoxin/aflatoxin risk — safety-critical).
- Drying too fast (high heat) "fixes" excessive acidity and sulfur notes; drying
  too slow risks over-fermentation and off-flavors.

## 3. Key variables & ranges

| Variable | Typical range | Effect when off-target |
|---|---|---|
| Fermentation duration | 5–7 days (bulk, heap); 3–4 (shallow tray) | <3 days: insufficient precursors, astringency; >8 days: hammy/putrid off-flavors |
| Peak mass temperature | 45–50°C | <40°C: incomplete bean death, weak proteolysis; >55°C: over-roasting pre-cursor loss |
| Pulp:bean ratio | ~1:1 fresh | Low pulp: weak fermentation; high pulp: anaerobic spoilage risk |
| Final bean moisture | 6–7% | >8%: mold/aflatoxin risk; <5%: brittle, hard to winnow |
| Drying temperature | ≤ 45–50°C | >60°C: acid/sulfur fixation, "case hardening" |
| End pH (cotyledon) | ~4.5–5.2 | <4.3: excessive acidity; >5.5: under-fermented, bitter/astringent |
| Turning frequency | every 24–48 h after day 2 | Insufficient aeration: uneven, anaerobic off-notes |

## 4. Decision/checklist logic
1. Classify bean type (bulk/Forastero vs fine/flavor/Trinitario/Criollo) — Criollo needs
   shorter fermentation (2–4 days), Forastero longer (5–7).
2. Set target duration and peak temperature from the table above.
3. Generate the per-day checklist via `fermentation_checklist_generator` (turning
   schedule, temperature probe points, pH sample points).
4. Set drying endpoint (moisture target 6–7%) and method.
5. Flag safety-critical path: if stored >8% moisture, route to `defect_diagnostic`
   with mold/aflatoxin hypothesis and recommend professional testing.

## 5. Output contribution
Feeds the *Fermentation Plan* and the fermentation stage of the *Process Brief*:
duration, microbial-phase targets, turning schedule, drying endpoint, and
flavor-precursor goals. Provides root-cause data to `defect_diagnostic` when defects
trace to the fermentation stage.

## 6. Failure modes & fallbacks
- **Missing bean type:** assume Forastero (longer, safer default) and state assumption.
- **No fermentation data on a defect case:** reason from the observed defect backward
  (e.g., excessive astringency → likely under-fermentation) and label confidence low.
- **Safety-critical (mold/aflatoxin):** never advise "taste and see"; route to
  professional/lab testing recommendation and `defect_diagnostic`.

## 7. Citations
Research-grounded (RESEARCH-PAPER-KNOWLEDGE-BRAIN.md):
- RP#1 (Schwan & Wheals 2004) — microbial succession model.
- RP#2 (Ardhana & Fleet 2003) — region-dependent ecology → origin-dependence.
- RP#3 (Camu et al. 2008) — microbial activity + polyphenols shape flavor; polyphenol
  oxidation reduces astringency.
- RP#4 (Lefeber et al. 2010) — LAB/AAB kinetics → starter-culture option.
- RP#5 (Lefeber et al. 2011) — variability → inconsistency/spoilage risk.
- RP#6 (De Vuyst et al. 2010) — temperature/pH dynamics govern dominant species.
- RP#7 (Jespersen et al. 2005) — yeast diversity, West African acidity.
- RP#8 (Biehl et al. 1985) — bean death (acid+heat ~50°C) triggers proteolysis.
- RP#10 (Rohan & Stewart 1967) — reducing-sugar pool for roasting.

Curated reading list (SECOND-BRAIN-KNOWLEDGE-PAPER.md): KB#2, KB#4, KB#6, KB#13, KB#1.
