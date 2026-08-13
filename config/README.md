# config/ — Type-Safe Configuration for the Bean-to-Bar Chocolate Advisor

Type-safe, schema-validated configuration. The loader (`config.py`) reads the JSON
files below, applies environment-variable overrides validated against
`env.schema.json`, and exposes a `Config` object with attribute access.

## Files
| File | Purpose |
|------|---------|
| `skill.config.json` | Router defaults, output verbosity, confidence thresholds, context budget. |
| `llm.config.json` | Host model parameters (model, temperature, max_tokens) + retry/fallback. |
| `feature_flags.json` | Toggle sub-advisors, tools, experimental features, logging level. |
| `env.schema.json` | Type-safe contract for environment variables consumed by the runtime. |
| `config.py` | Loader (`load_config()`); validated env overrides; `Config` object. |

## Usage
```python
from config.config import load_config
cfg = load_config()
cfg.router.default_confidence              # 'medium'
cfg.llm.model.temperature                   # 0.2 (or env CHOCO_ADVISOR_LLM_TEMPERATURE)
cfg.is_tool_enabled("recipe_ratio_calculator")
```

## Environment variables
See `env.schema.json`. All are optional with sensible defaults. Examples:
- `CHOCO_ADVISOR_LOG_LEVEL=debug`
- `CHOCO_ADVISOR_LLM_TEMPERATURE=0.3`
- `CHOCO_ADVISOR_CONTEXT_BUDGET_TOKENS=6000`
- `CHOCO_ADVISOR_ENABLE_FALLBACK=false`

Validation: invalid env values are reported in `cfg.env_errors` (and rejected,
falling back to the schema default) rather than crashing the runtime.