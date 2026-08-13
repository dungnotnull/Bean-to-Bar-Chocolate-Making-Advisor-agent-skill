# Knowledge Distillations — Bean-to-Bar Chocolate Advisor

Operational principles distilled from each paper in `SECOND-BRAIN-KNOWLEDGE-PAPER.md`.
The rigorous scientific grounding lives in `RESEARCH-PAPER-KNOWLEDGE-BRAIN.md`
(30 research papers, cited by `RP#`); this file is the per-paper operational
bridge to the sub-advisor modules. `references/research_index.md` maps each `RP#`
to the project artifact that applies it. The `post_response` hook accepts both
`KB#` and `RP#` as valid source citations.
Each entry states the paper, the operational principle (what the skill does with it),
and the sub-advisor that owns it. This file is the bridge between the reading-list
knowledge base and the executable sub-advisor modules.

> **Sourcing caveat** (per the KB file): titles/years/venues were compiled from
> subject-matter knowledge and should be independently verified before formal
> citation. The operational principles below reflect established cacao science.

| # | Paper (as catalogued) | Operational principle used by the skill | Owning sub-advisor |
|---|---|---|---|
| 1 | Afoakwa (2010), Chocolate Science and Technology | Reference backbone for fermentation, roasting, conching, texture, and defect science; provides variable ranges. | all |
| 2 | Afoakwa, Paterson, Fowler, Ryan (2008), Flavor Formation and Character | Fermentation develops the reducing sugars + free amino acids that roasting turns into aroma. | fermentation_drying |
| 3 | Beckett (2008), The Science of Chocolate | Applied tempering & conching reference; defines particle-size thresholds and tempering curves. | tempering_polymorphism, conching_particlesize |
| 4 | Schwan & Wheals (2004), Microbiology of Cocoa Fermentation | Four-phase microbial succession (yeast→LAB→AAB→oxidation) drives flavor-precursor liberation. | fermentation_drying |
| 5 | Kadow, Bohnenkamp et al. (2013), Main Fine/Flavour Components | Empirical basis for origin→flavor-component mapping. | flavor_terroir |
| 6 | Camu, De Winter, Addo et al. (2008), Fermentation & Polyphenols on Flavour | Microbial activity + polyphenol concentrations shape chocolate flavor; fermentation is empirically decisive. | fermentation_drying, flavor_terroir |
| 7 | Beckett, Talbot, Fowler (2017), Beckett's Industrial Chocolate Manufacture & Use | Industrial-standard ranges for conching, lecithin dosing, viscosity. | conching_particlesize, recipe_formulation |
| 8 | Dimick & Hoskin (1999), Chemistry of Flavour Development | Maillard + Strecker reactions create the chocolate/roasted/nutty aroma during roasting. | roasting_maillard |
| 9 | Talbot (2019), Chocolate Temper | Form V tempering practice: three-step curve, seeding, working temperatures. | tempering_polymorphism |
| 10 | Wille & Lutton (1966), Polymorphism of Cocoa Butter | Six polymorphic forms of cocoa butter; Form V is the desired stable beta form. | tempering_polymorphism |
| 11 | Beckett (1994), Industrial Chocolate Manufacture & Use (2nd ed.) | Earlier-edition industrial baseline (superseded by #7 for current ranges). | conching_particlesize |
| 12 | Aprotosoaie, Luca, Miron (2016), Flavor Chemistry of Cocoa | Modern review of cacao flavor chemistry; supports roast/precursor reasoning. | roasting_maillard |
| 13 | Rohan & Stewart (1967), Precursors of Chocolate Aroma | Reducing sugars are produced during fermentation — the precursor pool for roasting. | fermentation_drying |
| 14 | Owusu, Petersen, Heimdal (2012), Process Variables → Sensory | Fermentation method, roast, and conching each measurably shift aroma/sensory outcomes. | roasting_maillard, conching_particlesize |
| 15 | FCCI (2021), Sensory Evaluation Methodology | Flavor-wheel structured tasting with intensity scoring — the sensory framework. | flavor_terroir |
| 16 | Coe & Coe (2013), True History of Chocolate | Historical/technical context for craft framing. | flavor_terroir |
| 17 | Nightingale (2010), Understanding Chocolate Bloom | Fat bloom (polymorphism/thermal history) vs sugar bloom (moisture) diagnostic split. | tempering_polymorphism, defect_diagnostic |
| 18 | Cook (2013), Terroir in Cocoa | Origin→flavor-characteristic mapping (terroir). | flavor_terroir |
| 19 | HCP (2020), Cacao Genetics and Flavor Quality | Genetics→flavor-quality link (variety-level tendencies). | flavor_terroir |
| 20 | WCF (2019), Cocoa Quality and Flavor Assessment Guidelines | Industry quality-assessment procedure for grounding flavor claims. | flavor_terroir, defect_diagnostic |

## Notes for the router
- When a sub-advisor needs quantitative ranges, prefer the most recent industrial
  reference for the variable (#7 > #11 > #3 where they overlap).
- When a claim is contested (e.g., exact fermentation durations), cite the
  supporting reference and flag the uncertainty rather than asserting a single value.
- Operationalize, don't cite: every claim above is already embedded in the owning
  sub-advisor's variable tables and checklists; do not restate the paper title in
  the user-facing answer unless asked.
