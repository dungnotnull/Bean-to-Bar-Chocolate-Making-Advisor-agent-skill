# Sub-Advisor: flavor_terroir — Flavor Profile & Origin Terroir

## Metadata
- **id:** `flavor_terroir`
- **Owning methodology:** Sensory evaluation methodology applied to chocolate (flavor wheel)
- **Tools:** `flavor_profile_mapper`
- **Knowledge-base anchors:** KB #15 (FCCI 2021), KB #5 (Kadow et al. 2013), KB #18 (Cook 2013), KB #19 (HCP 2020), KB #20 (WCF 2019), KB #16 (Coe & Coe 2013)
- **Confidence default:** medium (origin profiles are statistical tendencies, not rules)

## 1. When this sub-advisor is invoked
Intent labels: `flavor_analysis`, `explain_process` (flavor/terroir aspect),
`process_end_to_end` (flavor contribution), and as context for `recipe_design`.

## 2. Methodology (operationalized)
Cacao flavor is the product of genetics (variety/clone), environment (terroir:
soil, climate, altitude), and post-harvest process (fermentation/drying/roasting).
The FCCI flavor-wheel methodology [RP#25] structures tasting into categories: cocoa,
fruity, floral, herbal/vegetative, nutty, caramel, spice, roasted, sweet, sour/acidic,
other — each with sub-descriptors and an intensity scale (0–5). Of the >600 identified
cocoa volatiles, only ~25–40 are key odorants (Aprotosoaie et al. 2016 [RP#11]);
sensomics grounds tasting in those key compounds (Frauendorfer & Schieberle 2006
[RP#13]). Ecuadorian Nacional/Arriba has a distinct floral chemotype (Luna et al.
2002 [RP#24]). Procyanidins drive astringency/bitterness (Stark et al. 2005 [RP#23]),
so astringency is chemistry, not just "high cacao %".

Operationalize flavor analysis as:
1. **Origin grounding:** map the bean''s origin to its statistical flavor tendency
   (e.g., Madagascar → bright citrus/red-fruit acidity; Ecuador Arriba → floral/
   jasmine; Ghana → classic cocoa, robust, low acidity; Trinidad → nutty/complex).
2. **Process attribution:** separate origin notes from process-derived notes
   (roast pyrazines, conching-derived smoothness, fermentation acidity).
3. **Intensity scoring:** score each flavor-wheel category 0–5.
4. **Pairing suggestion:** propose pairings from complementary categories.

## 3. Key variables & ranges

| Variable | Typical manifestation | Effect when varied |
|---|---|---|
| Origin/region | Statistical flavor tendency | Different default flavor fingerprint |
| Variety | Criollo/Trinitario/Forastero | Criollo: delicate/floral; Forastero: robust/cocoa |
| Fermentation | acidity, fruitiness | Under: astringent; over: hammy |
| Roast level | roast vs origin balance | Heavy roast masks origin notes |
| Conching | texture, acidity carryover | Under: rough, acidic |

## 4. Decision/checklist logic
1. Identify origin/variety from the user; if unknown, use `flavor_profile_mapper`
   default tendencies and state assumption.
2. Run `flavor_profile_mapper` to produce the flavor-wheel scorecard.
3. Attribute notes to origin vs process.
4. Give pairing suggestions from complementary flavor categories.
5. If defect or off-note, fan to `defect_diagnostic`.

## 5. Output contribution
Produces the *Flavor Profile Report*: origin, dominant notes (flavor-wheel
categories), process contributors, intensity scale, pairing suggestions.

## 6. Failure modes & fallbacks
- **Unknown origin:** use generic fine-flavor profile and clearly flag assumption.
- **Strong off-note:** route to `defect_diagnostic`; do not present an off-note as
  an intended origin characteristic.

## 7. Citations
Research-grounded (RESEARCH-PAPER-KNOWLEDGE-BRAIN.md):
- RP#11 (Aprotosoaie, Luca & Miron 2016) — ~25–40 key odorants among >600 volatiles.
- RP#13 (Frauendorfer & Schieberle 2006) — sensomics: chemotype-anchored tasting.
- RP#24 (Luna et al. 2002) — Ecuadorian Nacional/Arriba chemotype (floral).
- RP#23 (Stark, Bareuther & Hofmann 2005) — procyanidins drive astringency/bitterness.
- RP#25 (ICCO/FCCI methodology) — flavor-wheel taxonomy + intensity scoring.
- RP#29 (Tuenter, Foubert & Pieters 2018) — polyphenols; health claims are
  out-of-scope (PROJECT-detail.md §4) — do not make unsupported health claims.
- RP#30 (Coe & Coe 2013) — context only.

Curated reading list (SECOND-BRAIN-KNOWLEDGE-PAPER.md): KB#15, KB#5, KB#18, KB#19, KB#20, KB#16.
