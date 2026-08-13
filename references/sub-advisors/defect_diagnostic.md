# Sub-Advisor: defect_diagnostic — Defect Diagnostics (Troubleshooting)

## Metadata
- **id:** `defect_diagnostic`
- **Owning methodology:** Root-cause diagnostic reasoning (defect → cause → fix)
- **Tools:** `defect_diagnostic_engine`
- **Knowledge-base anchors:** KB #17 (Nightingale 2010), KB #1 (Afoakwa 2010), KB #3 (Beckett 2008), KB #4 (Schwan & Wheals 2004)
- **Confidence default:** medium (defects are multi-causal; require evidence)

## 1. When this sub-advisor is invoked
Intent label: `defect_troubleshoot`. This is a **router-style** sub-advisor: it scores
root-cause hypotheses then fans out to the upstream sub-advisor(s) owning the top
cause(s).

## 2. Methodology (operationalized)
Use a scored root-cause diagnostic. For each reported symptom, the
`defect_diagnostic_engine` returns candidate root causes with:
- a confidence score (0–1) computed from symptom-keyword + process-history match,
- the owning upstream stage (fermentation/roast/conch/temper/storage/recipe),
- ranked corrective actions, and
- a prevention checklist.

Decision discipline:
1. Gather symptoms + available process history (fermentation duration, roast
   profile, conching time, tempering curve, storage conditions).
2. Run `defect_diagnostic_engine` for a scored hypothesis list.
3. Fan out to the top 1–2 stages'' sub-advisors for corrective detail.
4. Rank fixes by impact × cost × ease.
5. Deliver the *Diagnostic Memo*.

## 3. Defect → root-cause matrix (core knowledge)

| Symptom | Likely root cause | Owning stage | Typical fix |
|---|---|---|---|
| Fat bloom (grey, dull, no sugar crystals) | Poor tempering; Form IV→VI migration during thermal cycling [RP#19] | tempering/storage | Re-temper to Form V; store 18–22°C, <50% RH, no temperature swings |
| Sugar bloom (rough, gritty surface, dissolves on tongue) | Moisture condensation on chocolate (sugar dissolved then recrystallized) | storage | Control humidity/condensation; wrap well |
| Grainy / sandy mouthfeel | Particle size D90 > 30 µm (under-refined) | conching | Extend refining/refining-conching; check melangeur/refiner |
| Poor snap / bends | Under-tempered Form IV-dominant (low solid fat content) [RP#20] or too much cocoa butter | tempering/recipe | Re-temper to Form V; reduce cocoa butter |
| Dull finish | Under/over-tempered; cooled too slow; mold condensation | tempering/storage | Re-temper; improve cooling/airflow |
| Excessive acidity / sour | Under-fermentation / under-roast OR under-conching | fermentation/roast/conch | Diagnose stage; extend the deficient one |
| Astringency / bitter-chalky | Under-fermentation (low procyanidin conversion); over-roast; high cacao % (procyanidin load) [RP#23] | fermentation/roast/recipe | Extend fermentation; reduce roast; adjust cacao % |
| Burnt / ashy | Over-roast (>145°C internal) | roasting | Lower temp/time; cool fast |
| Hammy / putrid / off-note | Over-fermentation; microbial spoilage | fermentation/storage | Shorten ferment; check hygiene; discard if safety-risk |
| Flat / flavorless | Under-roast (too low/slow) or over-conching stripping volatiles | roasting/conching | Increase development; shorten conching |
| Poor contraction / demolding | Under-tempered; insufficient cooling | tempering | Re-temper; cool 10–15°C |
| Viscosity too high | Low cocoa butter; coarse particles; no lecithin | recipe/conching | Add cocoa butter; refine; add lecithin ≤0.5% |
| Mold growth | Beans stored >8% moisture; condensation | fermentation-drying/storage | Discard; professional testing if consumed |

## 4. Decision/checklist logic
1. Map symptoms to the matrix; if a symptom is missing, ask for one piece of process
   history (do not stall beyond one question).
2. Run `defect_diagnostic_engine` for scored hypotheses.
3. Fan to top stage(s)'' sub-advisor(s) for the fix detail.
4. Rank fixes: impact × cost × ease.
5. If safety-critical (mold/aflatoxin), recommend professional testing and do not
   advise tasting.

## 5. Output contribution
Produces the *Diagnostic Memo*: observed symptoms, scored root-cause hypothesis,
upstream stage attribution, ranked corrective actions, prevention checklist.

## 6. Failure modes & fallbacks
- **No process history:** score hypotheses from symptoms only, label confidence low,
  and request the single most decisive missing variable.
- **Multiple competing hypotheses:** present the top 2 ranked, with the
  differentiating evidence the user should gather.
- **Safety-critical:** stop optimization advice and route to professional testing.

## 7. Citations
Research-grounded (RESEARCH-PAPER-KNOWLEDGE-BRAIN.md):
- RP#19 (Wille & Lutton 1966) — Form IV→VI migration = fat bloom.
- RP#20 (Marangoni & McGauley 2003) — solid fat content → snap (physics of bends).
- RP#23 (Stark, Bareuther & Hofmann 2005) — procyanidin astringency (chemistry,
  not just "high cacao %").
- RP#3 (Camu et al. 2008) — under-fermentation → low precursor + high
  polyphenol/astringency.
- RP#28 (Afoakwa 2010) — defect knowledge backbone + variable ranges.

Curated reading list (SECOND-BRAIN-KNOWLEDGE-PAPER.md): KB#17, KB#1, KB#3, KB#4.
