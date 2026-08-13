# assets/ — Static Resources for the Bean-to-Bar Chocolate Advisor

Static, non-executable resources. Schemas are loaded by tools; diagrams are for
documentation; data files back tool handlers and reference modules.

## Layout
- `schemas/` — JSON Schemas for tool inputs/outputs and the response envelope.
- `diagrams/` — Mermaid diagrams (architecture, process pipeline, tempering curve, router decision tree).
- `data/` — flavor wheel, origin map, defect matrix (the canonical data behind the handlers).

## Diagrams (Mermaid)
| File | Shows |
|------|-------|
| `architecture.mmd` | Hook/router/sub-advisor/tool/dataflow. |
| `process_pipeline.mmd` | Bean-to-bar stages in order. |
| `tempering_curve.mmd` | The three-step Form V curve. |
| `router_decision.mmd` | Intent → sub-advisor routing. |

## Data
| File | Used by |
|------|---------|
| `flavor_wheel.json` | `flavor_profile_mapper` and `flavor_terroir` sub-advisor. |
| `origin_map.json` | `flavor_profile_mapper` origin tendencies. |
| `defect_matrix.json` | `defect_diagnostic_engine` and `defect_diagnostic` sub-advisor. |