# Output Templates — Bean-to-Bar Chocolate Advisor

Standard, auditable output shapes. Each sub-advisor contributes to exactly one
template; the router selects the template by intent label (SKILL.md §5).

Every output ends with the standard footer (defined in SKILL.md §5).

## 1. Process Brief  (intents: process_end_to_end, explain_process)

```
# Process Brief — Bean-to-Bar: <scope>

## Stages
### 1. Fermentation & Drying
- Methodology applied: Cacao fermentation biochemistry
- Duration: <range> | Peak temp: <range> | Final moisture: <range>
- Checkpoint: <one concrete checkpoint>

### 2. Roasting
- Methodology applied: Maillard/roasting chemistry
- Profile: <school> | Internal target: <range> | Time: <range>
- Checkpoint: <one concrete checkpoint>

### 3. Conching
- Methodology applied: Particle-size reduction / conching science
- Particle-size target: D90 < <range> | Temp: <range> | Time: <range>
- Checkpoint: <one concrete checkpoint>

### 4. Tempering
- Methodology applied: Cocoa-butter polymorphism (Form V)
- Curve: melt <°C> → nucleation <°C> → working <°C>
- Checkpoint: <one concrete checkpoint>

## Key variables to monitor
- <bullet list>

<footer>
```

## 2. Roasting Profile Card  (intent: roasting_design)

```
# Roasting Profile Card
- Bean: <type/origin> | Batch weight: <g> | Equipment: <type>
- Target flavor: <preserve-origin | develop-roast>
- School: <low&slow | high&fast>

## Time/Temperature curve
| Step | Oven °C | Internal target °C | Duration | Note |
|------|---------|--------------------|----------|------|
| Ramp | ... | ... | ... | ... |
| Development | ... | ... | ... | Maillard onset |
| Cool | ... | — | ... | Arrest development |

## Maillard note
<which precursors → which aroma notes>

## Risk flags
- <smoke/fire, uneven bean size, etc.>

## Checkpoints
- <list>

<footer>
```

## 3. Tempering Protocol Memo  (intent: tempering_help)

```
# Tempering Protocol Memo
- Chocolate type: <dark | milk | white>
- Method: <seeding | tabling | mycryo>

## Temperature curve
| Step | Target °C | Purpose |
|------|-----------|---------|
| Melt | 45–50 | Erase crystal memory |
| Cool (nucleation) | <value> | Seed Form IV/V |
| Warm (working) | <value> | Grow Form V, melt Form IV |

## Form V rationale
<why Form V gives snap/gloss/contraction>

## Bloom-risk assessment
- <low/medium/high> — <basis>

## Checkpoints
- spoon/spatula test, snap, gloss, contraction

<footer>
```

## 4. Diagnostic Memo  (intent: defect_troubleshoot)

```
# Diagnostic Memo
## Observed symptoms
- <list>

## Scored root-cause hypotheses (from defect_diagnostic_engine)
| Rank | Hypothesis | Score (0–1) | Owning stage | Evidence |
|------|-----------|-------------|--------------|----------|
| 1 | ... | ... | ... | ... |

## Upstream stage attribution
- <primary stage> → fan-out sub-advisor: <id>

## Corrective actions (ranked impact × cost × ease)
1. <action> — <rationale>

## Prevention checklist
- [ ] <item>

<footer>
```

## 5. Flavor Profile Report  (intent: flavor_analysis)

```
# Flavor Profile Report
- Origin: <region> | Variety: <variety> | Roast: <level>

## Flavor-wheel scorecard (0–5)
| Category | Intensity | Notes |
|----------|----------|-------|
| Cocoa | ... | ... |
| Fruity | ... | ... |
| ... | ... | ... |

## Origin vs process attribution
- Origin-derived: <notes>
- Process-derived: <notes>

## Pairing suggestions
- <list>

<footer>
```

## 6. Recipe Formulation Sheet  (intent: recipe_design)

```
# Recipe Formulation Sheet
- Target cacao %: <value> | Product: <dark|milk|white> | Batch: <g>

## Components (g)
| Component | % | grams |
|-----------|---|-------|
| Cocoa mass (liquor) | ... | ... |
| Cocoa butter | ... | ... |
| Sugar | ... | ... |
| Lecithin | ... | ... |
| Milk solids | ... | ... |

## Sensory prediction (from recipe_ratio_calculator)
- Sweetness: <0–5> | Bitterness: <0–5> | Melt: <fast|medium|slow> | Texture: <target>

## Process targets
- Particle size D90: <range> | Conching: <plan> | Tempering curve: <plan>

## Allergen note
- <lecithin source, milk, cross-contact>

<footer>
```

## 7. Fermentation Plan  (intent: fermentation_plan)

```
# Fermentation Plan
- Bean type: <Forastero|Trinitario|Criollo> | Duration: <days>

## Microbial phases
| Phase | Hours | Targets | Checkpoint |
|-------|-------|---------|-----------|
| Yeast (anaerobic) | 0–24 | 25–35°C, ethanol | ... |
| LAB | 24–72 | acid, bean death | ... |
| AAB | 48–120 | 45–50°C | ... |
| Oxidation | 96–168 | pH 4.5–5.2 | ... |

## Turning schedule
- <schedule>

## Drying plan
- Method: <sun|forced-air> | Temp ≤ <°C> | Duration <days> | Moisture target 6–7%

## Safety flags
- <mold/aflatoxin risk if moisture off-target>

<footer>
```

## 8. Conching Plan  (intent: conching_plan)

```
# Conching Plan
- Product: <dark|milk|white> | Target D90: <µm>

## Phases
| Phase | Temp °C | Duration | Additions | Goal |
|-------|---------|----------|-----------|------|
| Dry | 45–60 | ... | — | Drive volatiles |
| Liquefying | 60–80 | ... | cocoa butter | Coat, drop viscosity |
| Final | ... | ... | lecithin (end) | Finish |

## Volatiles/acidity management
- <plan>

<footer>
```
