# Sub-Advisor: tempering_polymorphism — Tempering & Cocoa-Butter Polymorphism

## Metadata
- **id:** `tempering_polymorphism`
- **Owning methodology:** Cocoa-butter polymorphism theory (Form V crystal tempering)
- **Tools:** `tempering_curve_planner`
- **Knowledge-base anchors:** KB #9 (Talbot 2019), KB #10 (Wille & Lutton 1966), KB #3 (Beckett 2008), KB #17 (Nightingale 2010)
- **Confidence default:** high (Form V theory is well established; exact curves equipment-dependent)

## 1. When this sub-advisor is invoked
Intent labels: `tempering_help`, `explain_process` (tempering stage), `process_end_to_end`,
and fan-out from `defect_diagnostic` when defects are bloom (fat/sugar), poor snap,
dull finish, poor contraction (demolding), or melting-point issues.

## 2. Methodology (operationalized)
Cocoa butter is polymorphic — it crystallizes in six forms (I–VI), defined by Wille &
Lutton (1966) [RP#19] by their melting points and crystal structure. Only **Form V**
(beta) gives the desired snap, gloss, contraction, and melt-near-body-temperature
behavior; Form VI forms slowly on storage and is associated with fat bloom. The
physics linking crystal polymorph to snap is quantified by Marangoni & McGauley (2003)
[RP#20]: solid fat content tracks hardness, so under-tempered (Form IV-dominant)
chocolate is soft and bends. Tempering manipulates the temperature curve to nucleate
and grow a dominant Form V population (Kinta & Hartel 2010 [RP#21]):

1. **Melt fully (45–50°C):** erase all existing crystal memory (destroy forms I–IV).
2. **Cool to nucleation (≈27–29°C):** seed Form IV + V nuclei; the rapid cooling
   creates many small crystals.
3. **Warm to working/temper point (≈30–32°C for dark; 28–30°C for milk; 29–31°C for
   white):** Form IV melts, Form V remains and grows; this is the "temper" state.
4. **Use quickly:** work within the temper window; over-seeding thickens, under-seeding
   loses temper. Applied working temperatures follow Talbot (2019) [RP#22].

Curves vary by chocolate type (dark/milk/white) and method (seeding, tabling/slab,
mycryo, full-temperature-curve).

## 3. Key variables & ranges

| Variable | Typical range | Effect when off-target |
|---|---|---|
| Melt temperature | 45–50°C | <45°C: residual crystals survive; >55°C: scorch risk |
| Nucleation (cooling) temperature | 27–29°C (dark) | Too high: insufficient nucleation → untempered; too low: over-seeded, thick |
| Working temperature | 30–32°C (dark); 28–30 (milk); 29–31 (white) | High: lost temper (bloom); low: too viscous to work |
| Seed % (seeding method) | 1–5% of tempered mass | Too little: weak temper; too much: too thick |
| Time at temper | < minutes | Over-holding: thickens, over-seeds |

## 4. Decision/checklist logic
1. Determine chocolate type (dark/milk/white) — sets the curve via
   `tempering_curve_planner`.
2. Pick method (seeding recommended for beginners; tabling for speed).
3. Apply the three-step curve with the tool''s exact temperatures.
4. Verify temper: cool on a spatula/blade — should set within 3–5 min with streak-free
   satin gloss; or use a temper meter.
5. Set bloom-risk flag: high humidity, temperature swings, or improper cooling
   increase fat-bloom risk.

## 5. Output contribution
Produces the *Tempering Protocol Memo*: method, temperature curve (table), Form V
rationale, bloom-risk assessment, checkpoints. Feeds `defect_diagnostic` bloom cases.

## 6. Failure modes & fallbacks
- **No equipment:** give the manual tabling + seeding curves and qualitative
  temper tests (spoon test, snap, gloss).
- **Lost temper mid-work:** gently re-warm to 32–33°C and re-seed; do not re-melt
  to 50°C unless starting over.
- **Bloom observed on stored product:** route to `defect_diagnostic` to distinguish
  fat bloom (Form IV→VI migration, thermal history) from sugar bloom (moisture).

## 7. Citations
Research-grounded (RESEARCH-PAPER-KNOWLEDGE-BRAIN.md):
- RP#19 (Wille & Lutton 1966) — six polymorphic forms I–VI; Form V target; Form VI
  forms on slow storage and is associated with fat bloom.
- RP#20 (Marangoni & McGauley 2003) — solid fat content → hardness/snap; under-
  tempered (Form IV-dominant) chocolate is soft and bends.
- RP#21 (Kinta & Hartel 2010) — nucleation/growth kinetics; rapid cooling to
  27–29°C then warming to ~31–32°C selects Form V.
- RP#22 (Talbot 2019) — applied per-type working temperatures (dark/milk/white).

Curated reading list (SECOND-BRAIN-KNOWLEDGE-PAPER.md): KB#9, KB#10, KB#3, KB#17.
