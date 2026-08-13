# Sub-Advisor: roasting_maillard — Roasting Profile & Maillard Chemistry

## Metadata
- **id:** `roasting_maillard`
- **Owning methodology:** Maillard/roasting-reaction chemistry applied to cacao
- **Tools:** `roasting_profile_calculator`
- **Knowledge-base anchors:** KB #8 (Dimick & Hoskin 1999), KB #12 (Aprotosoaie et al. 2016), KB #14 (Owusu et al. 2012), KB #1 (Afoakwa 2010)
- **Confidence default:** high for principles; medium for exact times (origin-dependent)

## 1. When this sub-advisor is invoked
Intent labels: `roasting_design`, `explain_process` (roast stage), `process_end_to_end`,
and fan-out from `defect_diagnostic` when defects trace to under-/over-roast (flat,
burnt, ashy, excessively bitter) or to roasting failing to drive off acetic acid.

## 2. Methodology (operationalized)
Roasting drives three reaction families simultaneously: **Maillard** (reducing sugars
+ amino acids → pyrazines, furans, aldehydes — the "chocolate/roasted/nutty" aroma),
**Strecker degradation** (amino acids → aldehydes), and **caramelization** (sugar
browning at higher temps). It also evaporates volatile acids (acetic acid from
fermentation) reducing acidity, and develops color (brown) and shell looseness for
winnowing.

The key odorants of chocolate are a small set of **Strecker aldehydes** and
**pyrazines** (per Schnermann & Schieberle 1997 [RP#12]; Frauendorfer & Schieberle
2006/2008 [RP#13, RP#14]; Aprotosoaie et al. 2016 [RP#11]):
- **2-/3-methylbutanal** (from leucine/isoleucine) — malty, chocolate
- **2-methylpropanal** (from valine) — malty, fruity
- **phenylacetaldehyde** (from phenylalanine) — honey, floral
- **2,3,5-trimethylpyrazine** and **2-ethyl-3,5-dimethylpyrazine** — roasted, nutty
- **3-methylbutanoic acid** — cheesy/sweaty (excess = fault)
- **2-phenylethanol** — floral/rose
- **4-hydroxy-2,5-dimethyl-3(2H)-furanone (HDMF)** — caramel
These come from the amino acids + reducing sugars liberated in fermentation
[RP#9, RP#10]. Over-roast pushes pyrazines/burnt notes and suppresses the delicate
Strecker aldehydes; under-roast leaves a green/beany, aldehyde-deficient profile.
Fine-flavor (Criollo/Trinitario) beans reach good aroma at lower roast intensity
[RP#14] — the scientific basis for "low & slow" on fine-flavor origins.

Operationalize as a profile with two phases:
1. **Drying/ramp phase:** drive off surface moisture and loosen shell; gentle ramp
   avoids case-hardening. Targets 100→140°C bean surface.
2. **Development phase:** reach target internal bean temperature for Maillard onset
   (~120–130°C) and hold to the desired development time. Internal bean temperature,
   not oven set-point, governs flavor.

Two roasting schools:
- **Low & slow (110–125°C, 20–40 min):** preserves fine/flavor origin notes; lower
  bitter/ash risk; preferred for Criollo/Trinitario and single-origin craft bars.
- **High & fast (130–150°C, 10–20 min):** fuller roast, more pyrazine "brown" notes,
  more bitterness; suits some bulk Forastero and milk-chocolate base.

## 3. Key variables & ranges

| Variable | Typical range | Effect when off-target |
|---|---|---|
| Internal bean temp (development) | 120–140°C | <115°C: flat, underdeveloped, raw/beany; >145°C: burnt/ashy, bitter, origin notes lost |
| Total roast time | 10–40 min (method-dependent) | Too short: acid + astringent; too long: dry/burnt |
| Ramp rate | gradual | Too fast: shell splits / case-hardening, uneven roast |
| Bean size uniformity | sorted | Mixed sizes: uneven development |
| Origin bean moisture (pre-roast) | 6–7% | Too dry: muted Maillard; too wet: steaming, off-notes |
| Final bean moisture | ~2–3% (after roast) | Higher: storage/conching issues |

## 4. Decision/checklist logic
1. Ask/run `roasting_profile_calculator` with: bean type, bean size, target flavor
   (preserve origin vs develop roast notes), batch weight, equipment type.
2. Select school (low&slow for fine/flavor; high&fast for bulk/roast-forward).
3. Set oven temperature, ramp, and target internal bean temperature.
4. Define endpoints: internal temp + time at temp + aroma/visual cues (loose shell,
   even brown, nutty aroma).
5. Document cooling: rapid cooling arrests development and prevents over-roast.
6. Risk flags: storage, smoke points, fire risk at >150°C oven unattended.

## 5. Output contribution
Produces the *Roasting Profile Card*: bean specs, target flavor, time/temp curve
(table), Maillard note, risk flags, and checkpoints. Provides root-cause data to
`defect_diagnostic` when defects trace to the roast stage.

## 6. Failure modes & fallbacks
- **No bean type/origin:** default to low&slow profile and state assumption.
- **No equipment type:** provide both convection-oven and drum-roaster variants.
- **Safety-critical (smoke/fire):** recommend attended roasting, ventilation, and
  never exceeding 150°C oven set-point for unassisted craft runs.

## 7. Citations
Research-grounded (RESEARCH-PAPER-KNOWLEDGE-BRAIN.md):
- RP#9 (Voigt et al. 1994) — peptides/amino acids → Strecker aldehydes.
- RP#10 (Rohan & Stewart 1967) — reducing-sugar pool set by fermentation.
- RP#11 (Aprotosoaie, Luca & Miron 2016) — key odorants of cocoa.
- RP#12 (Schnermann & Schieberle 1997) — key odorant identification (named compounds above).
- RP#13 (Frauendorfer & Schieberle 2006) — sensomics of cocoa aroma.
- RP#14 (Frauendorfer & Schieberle 2008) — Criollo roast trajectory → low&slow.
- RP#17 (Hinneh et al. 2019) — roast × conch interaction.
- RP#18 (Owusu, Petersen & Heimdal 2012) — process → sensory chain.
- RP#16 (Afoakwa et al. 2008) — process-variable → sensory mapping.

Curated reading list (SECOND-BRAIN-KNOWLEDGE-PAPER.md): KB#8, KB#12, KB#14, KB#1, KB#3.
