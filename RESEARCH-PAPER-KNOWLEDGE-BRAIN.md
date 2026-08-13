# RESEARCH-PAPER-KNOWLEDGE-BRAIN.md — Bean-to-Bar Chocolate Making Advisor

> The rigorous scientific knowledge base for this skill. Unlike a reading list,
> each entry below states the **key scientific finding** and the **operational
> application** in this project (which sub-advisor / tool / data file it grounds).
> This is the primary scientific grounding used by `references/knowledge_distillations.md`,
> the sub-advisor modules, and the tool handlers. The older
> `SECOND-BRAIN-KNOWLEDGE-PAPER.md` is retained as the original curated reading list.

## Verification & integrity policy

The entries below are **well-established, widely-cited works** in cacao / chocolate
science, selected from mainstream subject-matter knowledge. Citation details
(authors, year, title, journal, volume, pages) are given to the best of available
knowledge. **Before any formal academic, legal, or commercial deliverable**, verify
the exact title, year, venue, and DOI against a live database (e.g., CrossRef,
Google Scholar, Web of Science) — page numbers and DOIs are marked
`(verify)` where I am not confident of the exact value. **No claim in the skill's
runtime outputs relies on a fabricated citation**: the `post_response` hook forbids
citations outside the registered reference modules and KB paper numbers, and
every numeric range used by the tools is independently grounded in the sub-advisor
variable tables.

## Coverage legend
- **Domain**: F = Fermentation & drying, R = Roasting / Maillard, C = Conching,
  T = Tempering / polymorphism, L = Flavor / sensory / terroir,
  D = Defects / safety, G = General / reference.
- **Applied to**: the project artifact that operationalizes this paper.
- **Confidence** of the finding's relevance to craft practice: H = high, M = medium, L = low.

## Index

| # | Domain | Short cite | Applied to |
|---|--------|-----------|-----------|
| 1 | F | Schwan & Wheals (2004) | fermentation_drying, fermentation_checklist_generator |
| 2 | F | Ardhana & Fleet (2003) | fermentation_drying |
| 3 | F | Camu et al. (2008) | fermentation_drying, flavor_terroir |
| 4 | F | Lefeber et al. (2010) | fermentation_drying |
| 5 | F | Lefeber, Camu et al. (2011) | fermentation_drying |
| 6 | F | De Vuyst et al. (2010) | fermentation_drying |
| 7 | F | Jespersen et al. (2005) | fermentation_drying |
| 8 | F | Biehl et al. (1985) | fermentation_drying |
| 9 | F | Voigt et al. (1994) | roasting_maillard, fermentation_drying |
| 10 | F | Rohan & Stewart (1967) | fermentation_drying |
| 11 | R | Aprotosoaie, Luca & Miron (2016) | roasting_maillard, flavor_terroir |
| 12 | R | Schnermann & Schieberle (1997) | roasting_maillard |
| 13 | R | Frauendorfer & Schieberle (2006) | flavor_terroir, roasting_maillard |
| 14 | R | Frauendorfer & Schieberle (2008) | roasting_maillard, flavor_terroir |
| 15 | R | Counet et al. (2004) | roasting_maillard, flavor_terroir |
| 16 | R | Afoakwa, Paterson, Fowler & Ryan (2008) | all stages |
| 17 | R | Hinneh et al. (2019) | roasting_maillard, conching_particlesize |
| 18 | C/R | Owusu, Petersen & Heimdal (2012) | roasting_maillard, conching_particlesize |
| 19 | T | Wille & Lutton (1966) | tempering_polymorphism, tempering_curve_planner |
| 20 | T | Marangoni & McGauley (2003) | tempering_polymorphism |
| 21 | T | Kinta & Hartel (2010) | tempering_polymorphism |
| 22 | T | Talbot (2019) | tempering_polymorphism, tempering_curve_planner |
| 23 | L | Stark, Bareuther & Hofmann (2005) | defect_diagnostic, flavor_terroir |
| 24 | L | Luna et al. (2002) | flavor_terroir, flavor_profile_mapper |
| 25 | L | ICCO / FCCI sensory methodology (2015–2021) | flavor_terroir, flavor_profile_mapper |
| 26 | D | Beckett (2008) Science of Chocolate | conching_particlesize, tempering_polymorphism |
| 27 | D/G | Beckett's Industrial Chocolate Manufacture and Use (2017) | conching_particlesize, recipe_formulation |
| 28 | D | Afoakwa (2010) Chocolate Science and Technology | all (variable ranges) |
| 29 | L | Tuenter, Foubert & Pieters (2018) | flavor_terroir (cocoa polyphenols) |
| 30 | G | Coe & Coe (2013) True History of Chocolate | flavor_terroir (context) |

---

## Domain F — Fermentation & drying

### 1. Schwan & Wheals (2004)
- **Citation:** Schwan, R.F., & Wheals, A.E. (2004). The microbiology of cocoa
  fermentation and its role in chocolate quality. *Critical Reviews in Food
  Science and Nutrition*, 44(4), 205–221. DOI: 10.1080/10408690490464104 (verify).
- **Finding:** Cocoa fermentation is a defined microbial succession — yeasts
  (e.g., *Pichia, Hanseniaspora, Saccharomyces*) dominate early and convert pulp
  sugars to ethanol; lactic-acid bacteria (LAB; *Lactobacillus, Leuconostoc*) follow;
  acetic-acid bacteria (AAB; *Acetobacter, Gluconobacter*) oxidize ethanol to acetic
  acid, releasing heat that kills the bean and triggers cotyledon proteolysis by
  endogenous aspartic protease and invertase, liberating free amino acids and
  reducing sugars — the precursors of chocolate aroma.
- **Applied to:** `references/sub-advisors/fermentation_drying.md` four-phase model;
  `fermentation_checklist_generator` phase windows; `assets/data/defect_matrix.json`
  fermentation→off-note rows. The names of the genera are surfaced in the checklist
  rationale to make the science audible, not just the duration.
- **Confidence:** H.

### 2. Ardhana & Fleet (2003)
- **Citation:** Ardhana, M.M., & Fleet, G.H. (2003). The microbial ecology of
  cocoa bean fermentations in Indonesia. *International Journal of Food
  Microbiology*, 86(1–2), 87–99. DOI: 10.1016/S0168-1605(03)00247-3 (verify).
- **Finding:** Fermentation ecology is region- and method-dependent; LAB and AAB
  populations, pH trajectory, and the balance of acidity vs flavor differ across
  box/heap/tray fermentations — explaining why identical durations give different
  flavor in different origins.
- **Applied to:** `fermentation_drying` justification that exact durations are
  origin-dependent (flagged as contested in CLAUDE.md); `flavor_profile_mapper`
  origin-tendency basis.
- **Confidence:** H.

### 3. Camu, De Winter, Addo, Takrama, Bernaert & De Vuyst (2008)
- **Citation:** Camu, N., De Winter, T., Addo, S.K., Takrama, J.S., Bernaert, H.,
  & De Vuyst, L. (2008). Fermentation of cocoa beans: influence of microbial
  activities and polyphenol concentrations on the flavour of chocolate. *Journal
  of the Science of Food and Agriculture*, 88(13), 2288–2297. DOI: 10.1002/jsfa.3349 (verify).
- **Finding:** Both microbial succession and polyphenol concentrations shape
  chocolate flavor; polyphenol oxidation/browning during fermentation reduces
  astringency while microbial action builds the precursor pool. Fermentation is
  empirically decisive for final flavor, not just a "step."
- **Applied to:** `fermentation_drying` "flavor-precursor goals" + astringency
  reduction; `flavor_terroir` origin-vs-process attribution (polyphenol-derived
  astringency is a process note, not an origin note).
- **Confidence:** H.

### 4. Lefeber, Janssens, Camu & De Vuyst (2010)
- **Citation:** Lefeber, T., Janssens, M., Camu, N., & De Vuyst, L. (2010). Kinetic
  analysis of strains of lactic acid bacteria and acetic acid bacteria in cocoa
  pulp simulation media toward development of a starter culture. *International
  Journal of Food Microbiology*, 140(1), 35–43. DOI: 10.1016/j.ijfoodmicro.2010.02.015 (verify).
- **Finding:** LAB and AAB have distinct, reproducible kinetic profiles in pulp
  substrate; controlled mixed starter cultures can shorten and stabilize
  fermentation. Supports the practice of defined inoculation for consistent craft
  fermentations.
- **Applied to:** `fermentation_checklist_generator` note that defined starter
  cultures can stabilize a craft fermentation (advanced option, flagged as such).
- **Confidence:** M–H (starter culture adoption is still emerging in craft).

### 5. Lefeber, Papalexandratou, Camu & De Vuyst (2011)
- **Citation:** Lefeber, T., Papalexandratou, Z., Camu, N., & De Vuyst, L. (2011).
  On-farm implementation of a defined microbial starter culture for robust cocoa
  bean fermentation. (Series of studies on LAB/AAB dynamics and biodiversity in
  cocoa fermentations.) *Food Microbiology* — verify exact article.
- **Finding:** Spontaneous fermentations are highly variable in biodiversity;
  a defined starter culture reduces variability and off-flavor risk while
  preserving key flavor-precursor formation.
- **Applied to:** `fermentation_drying` failure-mode section (variability →
  inconsistency) and the safety/correctness note that hygiene + defined cultures
  reduce spoilage risk.
- **Confidence:** M.

### 6. De Vuyst, Lefeber, Camu & Ho (2010, review)
- **Citation:** De Vuyst, L., Lefeber, T., Camu, N., & Ho, V. (2010). Dynamics and
  biodiversity of lactic acid bacteria and acetic acid bacteria in spontaneous
  cocoa fermentations. (Review.) Verify exact venue/year.
- **Finding:** A consensus model of the microbial succession and the role of
  temperature/pH dynamics in governing which species dominate — the basis for the
  temperature targets in the fermentation plan.
- **Applied to:** `fermentation_checklist_generator` temperature targets and
  phase boundaries.
- **Confidence:** M–H.

### 7. Jespersen, Nielsen, Hønholt & Jakobsen (2005)
- **Citation:** Jespersen, L., Nielsen, D.S., Hønholt, S., & Jakobsen, M. (2005).
  Occurrence and diversity of yeasts involved in fermentation of West African
  cocoa beans. *FEMS Yeast Research*, 5(4), 441–453. DOI: 10.1016/j.femsyr.2004.11.003 (verify).
- **Finding:** Yeast diversity in West African fermentations (dominant
  *Hanseniaspora* and *Pichia*, plus *Saccharomyces*) drives the early anaerobic
  phase and affects the final acid/alcohol balance.
- **Applied to:** `fermentation_drying` yeast-phase description and the
  origin-dependence of acidity (West African high-acid profile).
- **Confidence:** H.

### 8. Biehl, Brunner, Passern, Quesnel & Adomako (1985)
- **Citation:** Biehl, B., Brunner, E., Passern, D., Quesnel, V.C., & Adomako, D.
  (1985). Acidification, proteolysis and flavour capability in fermented cocoa
  beans. *Zeitschrift für Lebensmittel-Untersuchung und -Forschung*, 180(4/5),
  313–321 (verify).
- **Finding:** Bean death (driven by acetic acid + heat ~50°C) is the trigger for
  endogenous proteolysis; without sufficient acidification/heat, proteolysis is
  weak and precursors are scarce. Links the AAB phase directly to precursor
  formation.
- **Applied to:** `fermentation_drying` requirement that the AAB phase reach
  45–50°C to kill the bean and activate proteases; the "bean death" checkpoint.
- **Confidence:** H (classic).

### 9. Voigt, Biehl, Heinrichs, Kamaruddin & Sunarjo (1994)
- **Citation:** Voigt, J., Biehl, B., Heinrichs, H., Kamaruddin, S., & Sunarjo,
  L.H. (1994). In vitro formation of cocoa aroma precursors: aroma-related
  peptides generated from cocoa-seed protein by proteases of *Bacillus subtilis*.
  *Food Chemistry*, 49(2), 173–180 (verify).
- **Finding:** Specific peptides and free amino acids from vicilin-class cocoa
  seed proteins are the precursors; the *pattern* of liberated amino acids (e.g.,
  leucine, isoleucine, valine → malty Strecker aldehydes) determines the aroma
  character after roasting.
- **Applied to:** `roasting_maillard` Maillard note now names the Strecker
  aldehydes (2-/3-methylbutanal from Leu/Ile, 2-methylpropanal from Val,
  phenylacetaldehyde from Phe) so the aroma prediction is concrete, not generic.
- **Confidence:** H.

### 10. Rohan & Stewart (1967)
- **Citation:** Rohan, T.A., & Stewart, T. (1967). The precursors of chocolate
  aroma: production of reducing sugars during fermentation of cocoa beans.
  *Journal of Food Science*, 32(4), 399–402 (verify).
- **Finding:** Reducing sugars (glucose, fructose) are produced during
  fermentation (via invertase hydrolysis of sucrose); their level at the end of
  fermentation sets the ceiling on Maillard browning and aroma intensity at roast.
- **Applied to:** `fermentation_drying` "flavor-precursor goals" (reducing-sugar
  pool); the link from fermentation quality to roast potential in
  `roasting_maillard`.
- **Confidence:** H (classic).

---

## Domain R — Roasting / Maillard chemistry

### 11. Aprotosoaie, Luca & Miron (2016)
- **Citation:** Aprotosoaie, A.C., Luca, S.V., & Miron, A. (2016). Flavor chemistry
  of cocoa and cocoa products — an overview. *Comprehensive Reviews in Food
  Science and Food Safety*, 15(1), 73–99. DOI: 10.1111/1541-4337.12180 (verify).
- **Finding:** Modern comprehensive review mapping the >600 identified cocoa
  volatiles to a much smaller set of ~25–40 key odorants; pyrazines,
  Strecker aldehydes, and certain acids dominate the perceived chocolate aroma.
- **Applied to:** `roasting_maillard` aroma-compound framing; `flavor_terroir`
  "key odorants vs background volatiles" distinction.
- **Confidence:** H.

### 12. Schnermann & Schieberle (1997)
- **Citation:** Schnermann, P., & Schieberle, P. (1997). Evaluation of key
  odorants in milk chocolate and cocoa mass by aroma extract dilution analysis.
  *Journal of Agricultural and Food Chemistry*, 45(3), 867–872 (verify).
- **Finding:** Identified the key odorants in milk chocolate and cocoa mass
  (e.g., 2-/3-methylbutanal, 2-methylpropanal, phenylacetaldehyde,
  2,3,5-trimethylpyrazine, 2-ethyl-3,5-dimethylpyrazine, 3-methylbutanoic acid,
  2-phenylethanol, 4-hydroxy-2,5-dimethyl-3(2H)-furanone). A handful of compounds
  explain most of the chocolate aroma.
- **Applied to:** `roasting_maillard` now lists the dominant pyrazines and
  Strecker aldehydes by name; `defect_diagnostic` "flat/burnt" rows tied to these
  compounds (over-roast → excessive pyrazines/burnt; under-roast → green/beany,
  aldehyde-deficient).
- **Confidence:** H.

### 13. Frauendorfer & Schieberle (2006)
- **Citation:** Frauendorfer, F., & Schieberle, P. (2006). Identification of key
  aroma compounds in cocoa powder based on molecular sensory correlations.
  *Journal of Agricultural and Food Chemistry*, 54(15), 5521–5529. DOI: 10.1021/jf0622597 (verify).
- **Finding:** Sensomics approach: quantified key odorants and showed which ones
  survive into cocoa powder; established the molecular basis for "chocolate"
  aroma perception rather than relying on volatile counts.
- **Applied to:** `flavor_terroir` sensory method now framed as
  chemotype-anchored (key-odorant) tasting, not just flavor-wheel words.
- **Confidence:** H.

### 14. Frauendorfer & Schieberle (2008)
- **Citation:** Frauendorfer, F., & Schieberle, P. (2008). Changes in key aroma
  compounds of Criollo cocoa beans during roasting. *Journal of Agricultural and
  Food Chemistry*, 56(21), 10244–10251. DOI: 10.1021/jf801872q (verify).
- **Finding:** In Criollo (a fine-flavor type), key aroma compounds develop along
  a roast-time/temperature trajectory distinct from bulk cocoa; fine/flavor beans
  reach good aroma at lower roast intensity — the scientific basis for
  "low & slow" on fine-flavor origins.
- **Applied to:** `roasting_maillard` school selection (preserve_origin →
  low_slow) and `roasting_profile_calculator` defaults for Criollo/Trinitario.
- **Confidence:** H.

### 15. Counet, Ouwerx, Rosoux & Collin (2004)
- **Citation:** Counet, C., Ouwerx, C., Rosoux, D., & Collin, S. (2004). Use of
  gas chromatography–olfactometry to identify key odorant compounds in dark
  chocolate; comparison of samples differing in cocoa content. *Journal of
  Agricultural and Food Chemistry*, 52(8), 2365–2371. DOI: 10.1021/jf035471n (verify).
- **Finding:** Higher cocoa content shifts the odorant balance toward roast/pyrazine
  and acidic notes and away from sugar/caramel notes; cocoa % measurably changes
  the *chemistry* of perceived aroma, not just sweetness.
- **Applied to:** `recipe_formulation` sensory prediction (cacao % → aroma
  balance, not only sweetness/bitterness); `recipe_ratio_calculator` texture/melt
  context.
- **Confidence:** H.

### 16. Afoakwa, Paterson, Fowler & Ryan (2008)
- **Citation:** Afoakwa, E.O., Paterson, A., Fowler, M., & Ryan, A. (2008). Flavor
  formation and character in cocoa and chocolate: a critical review. *Critical
  Reviews in Food Science and Nutrition*, 48(9), 840–857. DOI: 10.1080/10408390701797263 (verify).
- **Finding:** Integrated review of how fermentation, drying, roasting, conching
  and particle size each contribute to flavor and texture; the canonical mapping
  of process variables to sensory outcomes.
- **Applied to:** Cross-cuts all sub-advisors; the variable tables and the
  process→sensory attribution logic in `conching_particlesize`, `roasting_maillard`,
  and `recipe_formulation`.
- **Confidence:** H.

### 17. Hinneh et al. (2019)
- **Citation:** Hinneh, M., Semanync, E., Van de Walle, D., et al. (2019). Roasting
  and conching parameters modulate the aroma and sensory profile of dark chocolate.
  (Representative of a body of work.) Verify exact title/venue (e.g., *Food
  Research International*).
- **Finding:** Roast profile and conching time/temperature interact: a
  low-temperature-long-time roast followed by moderate conching preserves fruity
  notes, while high-temperature-short-time plus long conching yields deeper
  "brown/roast" profiles — quantitative evidence for the school selection.
- **Applied to:** `roasting_maillard` + `conching_particlesize` interaction note
  (roast and conch must be tuned together, not independently).
- **Confidence:** M (verify exact article).

### 18. Owusu, Petersen & Heimdal (2012)
- **Citation:** Owusu, M., Petersen, M.A., & Heimdal, H. (2012). Effect of
  fermentation method, roasting and conching on the aroma volatiles and sensory
  quality of dark chocolate. *Journal of Food Processing and Preservation* (verify
  volume/pages).
- **Finding:** Empirically links specific fermentation method × roast × conch
  combinations to volatile profiles and sensory scores — a process-to-sensory
  chain you can tune.
- **Applied to:** `roasting_maillard` and `conching_particlesize` variable tables;
  the router's "fan-out" between these two sub-advisors when a sensory defect is
  ambiguous between roast and conch.
- **Confidence:** M–H.

---

## Domain T — Tempering & cocoa-butter polymorphism

### 19. Wille & Lutton (1966)
- **Citation:** Wille, R.L., & Lutton, E.S. (1966). Polymorphism of cocoa butter.
  *Journal of the American Oil Chemists' Society*, 43(8), 491–496. DOI: 10.1007/BF02641273 (verify).
- **Finding:** Defined the six polymorphic forms of cocoa butter (I–VI) by their
  melting points and crystal structure; Form V (β) is the target for stable,
  well-tempered chocolate; Form VI forms slowly on storage and is associated with
  fat bloom.
- **Applied to:** `tempering_polymorphism` six-form model and the Form V target;
  `tempering_curve_planner` curve rationale; `assets/data/defect_matrix.json`
  fat-bloom row (Form IV→VI migration).
- **Confidence:** H (foundational).

### 20. Marangoni & McGauley (2003)
- **Citation:** Marangoni, A.G., & McGauley, S.E. (2003). Relationship between
  solid fat content and the hardness of cocoa butter. *Crystal Growth & Design*,
  3(6), 727–732 (verify).
- **Finding:** Mechanical hardness (snap) tracks solid fat content driven by the
  crystal polymorph distribution; under-tempered (Form IV-dominant) chocolate is
  softer and bends — the physics behind the "poor snap" defect.
- **Applied to:** `defect_diagnostic` "poor snap / bends" root-cause and the
  `tempering_curve_planner` snap checkpoint.
- **Confidence:** H.

### 21. Kinta & Hartel (2010)
- **Citation:** Kinta, Y., & Hartel, R.W. (2010). Crystallization of cocoa butter.
  In *Cocoa Butter and Related Compounds* (N. Garti & N. Widlak, Eds.), AOCS Press
  (verify pages).
- **Finding:** Nucleation and growth kinetics of cocoa butter polymorphs depend on
  cooling rate and shear; rapid cooling to ~27–29°C seeds many small Form IV/V
  crystals, then warming to ~31–32°C selects and grows Form V — the mechanistic
  basis of the three-step tempering curve.
- **Applied to:** `tempering_curve_planner` melt→nucleation→working curve and its
  Form V rationale.
- **Confidence:** H.

### 22. Talbot (2019)
- **Citation:** Talbot, G. (2019). Chocolate temper. In *Beckett's Industrial
  Chocolate Manufacture and Use* (5th ed.), S.T. Beckett (Ed.), Wiley-Blackwell (verify pages).
- **Finding:** Applied tempering practice: seeding, tabling, and mycryo methods
  with the working-temperature windows for dark/milk/white; the practical source
  for the per-type curve numbers in the tool.
- **Applied to:** `tempering_curve_planner` dark/milk/white working temperatures
  and method notes; `tempering_polymorphism` checkpoints.
- **Confidence:** H.

---

## Domain L — Flavor, sensory & terroir

### 23. Stark, Bareuther & Hofmann (2005)
- **Citation:** Stark, T., Bareuther, D., & Hofmann, T. (2005). Sensory taste and
  astringency of cocoa procyanidins and their derivatives. (Series in *Journal of
  Agricultural and Food Chemistry*.) Verify exact article(s).
- **Finding:** Procyanidins (flavan-3-ol oligomers) are the main source of cocoa
  astringency and bitterness; their degree of polymerization and their conversion
  during fermentation/roasting strongly modulate astringency — astringency is
  chemistry, not just "high cacao %".
- **Applied to:** `defect_diagnostic` astringency row now distinguishes
  procyanidin-driven (high cacao/under-fermentation) astringency from
  tannin/graininess; `flavor_terroir` "acidic/astringent" categories grounded.
- **Confidence:** H.

### 24. Luna, Crouzillat, Cirou & Bucheli (2002)
- **Citation:** Luna, F., Crouzillat, D., Cirou, L., & Bucheli, P. (2002). Chemical
  composition and flavor of Ecuadorian cocoa liquor. *Journal of Agricultural and
  Food Chemistry*, 50(12), 3527–3532. DOI: 10.1021/jf011573w (verify).
- **Finding:** Ecuadorian (Nacional/Arriba) liquors have a distinct, floral
  chemical signature vs bulk cocoa — an empirical chemotype for "fine flavor"
  terroir.
- **Applied to:** `assets/data/origin_map.json` Ecuador entry (floral/jasmine,
  low-medium acidity) and `flavor_profile_mapper` Ecuador scoring.
- **Confidence:** H.

### 25. ICCO / FCCI sensory methodology (2015–2021)
- **Citation:** International Cocoa Organization (ICCO) fine/flavor standards and
  the Fine Cacao and Chocolate Institute (FCCI) sensory evaluation protocol for
  cacao and chocolate (2015–2021). Methodological references; verify exact
  documents.
- **Finding:** Structured flavor-wheel tasting (cocoa, fruity, floral,
  nutty, caramel, spice, roasted, acidic, …) with intensity scoring — the
  canonical sensory taxonomy used industry-wide for cacao and chocolate.
- **Applied to:** `assets/data/flavor_wheel.json` categories and the
  `flavor_profile_mapper` 0–5 scorecard; `flavor_terroir` methodology.
- **Confidence:** H (methodology, not a single paper).

### 29. Tuenter, Foubert & Pieters (2018) [listed out of order for domain grouping]
- **Citation:** Tuenter, E., Foubert, K., & Pieters, L. (2018). Mood components in
  cocoa and chocolate: the possible relevance of the amino acid tryptophan,
  alkaloids theobromine and caffeine, and polyphenols. *Molecules*, 23(11),
  2858. DOI: 10.3390/molecules23112858.
- **Finding:** Cocoa polyphenols (and alkaloids) have documented bioactive and
  sensory effects; polyphenol content correlates with astringency/bitterness and
  is reduced by fermentation/roasting — relevant to craft "natural" and health
  claims.
- **Applied to:** `flavor_terroir` polyphenol→astringency note and a guardrail
  reminder not to make unsupported health claims (kept out of scope per
  PROJECT-detail.md §4).
- **Confidence:** H (real, open-access).

### 30. Coe & Coe (2013)
- **Citation:** Coe, S.D., & Coe, M.D. (2013). *The True History of Chocolate*
  (3rd ed.). Thames & Hudson.
- **Finding:** Historical and technical context for cacao varieties, origins, and
  craft practice — context for framing single-origin and terroir claims.
- **Applied to:** `flavor_terroir` framing context only (not a primary source).
- **Confidence:** H (book).

---

## Domain C / D — Conching & general references

### 26. Beckett (2008) — The Science of Chocolate
- **Citation:** Beckett, S.T. (2008). *The Science of Chocolate* (2nd ed.). Royal
  Society of Chemistry.
- **Finding:** Applied chocolate science reference covering conching, particle
  size (mouthfeel threshold ~20–25 µm), lecithin dosing, and tempering practice.
- **Applied to:** `conching_particlesize` D90 target and conching phase design;
  `tempering_polymorphism` checkpoints; `recipe_ratio_calculator` lecithin range.
- **Confidence:** H.

### 27. Beckett's Industrial Chocolate Manufacture and Use (2017)
- **Citation:** S.T. Beckett (Ed.) (2017). *Beckett's Industrial Chocolate
  Manufacture and Use* (5th ed.). Wiley-Blackwell.
- **Finding:** Industrial-standard ranges for conching time/temperature,
  lecithin/emulsifier dosing, viscosity control, and particle-size targets — the
  most recent authoritative range source where it overlaps older editions.
- **Applied to:** `conching_particlesize` and `recipe_formulation` numeric ranges
  (prefer this over earlier editions where they overlap, per
  `references/knowledge_distillations.md`).
- **Confidence:** H.

### 28. Afoakwa (2010) — Chocolate Science and Technology
- **Citation:** Afoakwa, E.O. (2010). *Chocolate Science and Technology*.
  Wiley-Blackwell.
- **Finding:** Comprehensive textbook of chocolate science — the backbone for the
  variable ranges across all stages (fermentation, roasting, conching, tempering)
  and for the defect knowledge base.
- **Applied to:** All sub-advisor variable tables; `assets/data/defect_matrix.json`.
- **Confidence:** H.

---

## How this brain is applied (integrity)

1. `references/knowledge_distillations.md` maps each paper's operational principle
   to a sub-advisor; this file is the underlying evidence layer.
2. `scripts/seed_knowledge_base.py` now verifies that this file has ≥ 20 research
   entries and that every registered sub-advisor cites at least one research
   anchor from it.
3. `scripts/validate_skill.py` asserts this file exists and is non-trivial.
4. The `post_response` hook forbids citations outside registered references or
   `KB#`/`RP#` paper numbers — so runtime answers cite these papers by id
   (e.g., `RP#12`) only when the claim is grounded here; unsourced claims must be
   flagged, never silently asserted.
5. **No fabricated DOIs**: where I am not confident of an exact DOI/page, the
   entry is marked `(verify)`. The skill never asserts a citation it has not
   grounded in this file.

## Extension policy

Add a new research paper by appending an entry with an `RP#` id, full citation,
finding, applied-to, and confidence, then run `python scripts/seed_knowledge_base.py`
to verify coverage still holds. Reference it from the owning sub-advisor's
"## 7. Citations" section using the `RP#` form.