# research_index.md — RESEARCH-PAPER-KNOWLEDGE-BRAIN.md → project application map

> Quick cross-reference: each `RP#` research paper and exactly which project
> artifact operationalizes it. The authoritative text is
> `RESEARCH-PAPER-KNOWLEDGE-BRAIN.md`; this index is a navigational aid.

## Fermentation & drying (RP# 1–10)
| RP# | Paper | Applied to |
|-----|-------|-------------|
| 1 | Schwan & Wheals (2004) | sub-advisors/fermentation_drying.md; fermentation_checklist_generator; assets/data/defect_matrix.json |
| 2 | Ardhana & Fleet (2003) | fermentation_drying.md (origin-dependence) |
| 3 | Camu et al. (2008) | fermentation_drying.md; flavor_terroir.md (polyphenol→astringency) |
| 4 | Lefeber et al. (2010) | fermentation_drying.md (starter cultures) |
| 5 | Lefeber et al. (2011) | fermentation_drying.md (variability/spoilage) |
| 6 | De Vuyst et al. (2010) | fermentation_checklist_generator (temp/pH targets) |
| 7 | Jespersen et al. (2005) | fermentation_drying.md (yeast phase, West Africa) |
| 8 | Biehl et al. (1985) | fermentation_drying.md (bean death → proteolysis) |
| 9 | Voigt et al. (1994) | roasting_maillard.md (Strecker aldehydes) |
| 10 | Rohan & Stewart (1967) | fermentation_drying.md (reducing-sugar pool) |

## Roasting / Maillard (RP# 11–18)
| RP# | Paper | Applied to |
|-----|-------|-------------|
| 11 | Aprotosoaie, Luca & Miron (2016) | roasting_maillard.md; flavor_terroir.md |
| 12 | Schnermann & Schieberle (1997) | roasting_maillard.md (key odorants list) |
| 13 | Frauendorfer & Schieberle (2006) | flavor_terroir.md (sensomics) |
| 14 | Frauendorfer & Schieberle (2008) | roasting_profile_calculator (low&slow fine-flavor) |
| 15 | Counet et al. (2004) | recipe_formulation.md (cacao% → aroma balance) |
| 16 | Afoakwa, Paterson, Fowler & Ryan (2008) | all sub-advisor variable tables |
| 17 | Hinneh et al. (2019) | roasting_maillard + conching_particlesize interaction |
| 18 | Owusu, Petersen & Heimdal (2012) | roasting_maillard + conching_particlesize tables |

## Tempering / polymorphism (RP# 19–22)
| RP# | Paper | Applied to |
|-----|-------|-------------|
| 19 | Wille & Lutton (1966) | tempering_polymorphism.md; tempering_curve_planner; defect_matrix |
| 20 | Marangoni & McGauley (2003) | defect_diagnostic (poor snap physics) |
| 21 | Kinta & Hartel (2010) | tempering_curve_planner (curve kinetics) |
| 22 | Talbot (2019) | tempering_curve_planner (per-type windows) |

## Flavor / sensory / terroir (RP# 23–25, 29–30)
| RP# | Paper | Applied to |
|-----|-------|-------------|
| 23 | Stark, Bareuther & Hofmann (2005) | defect_diagnostic (procyanidin astringency) |
| 24 | Luna et al. (2002) | flavor_profile_mapper / origin_map (Ecuador chemotype) |
| 25 | ICCO/FCCI sensory methodology | flavor_wheel.json; flavor_profile_mapper scorecard |
| 29 | Tuenter, Foubert & Pieters (2018) | flavor_terroir (polyphenols; health-claim guardrail) |
| 30 | Coe & Coe (2013) | flavor_terroir (context only) |

## Conching & general (RP# 26–28)
| RP# | Paper | Applied to |
|-----|-------|-------------|
| 26 | Beckett (2008) Science of Chocolate | conching_particlesize; tempering_polymorphism |
| 27 | Beckett's Industrial Chocolate (2017) | conching_particlesize; recipe_formulation (ranges) |
| 28 | Afoakwa (2010) Chocolate Science and Technology | all variable tables; defect_matrix |

## Citation conventions in runtime output
- `KB#n` → `SECOND-BRAIN-KNOWLEDGE-PAPER.md` (curated reading list).
- `RP#n` → `RESEARCH-PAPER-KNOWLEDGE-BRAIN.md` (rigorous scientific grounding).
The `post_response` hook accepts both `KB#` and `RP#` prefixes as valid sources.