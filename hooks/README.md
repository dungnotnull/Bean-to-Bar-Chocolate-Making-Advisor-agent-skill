# hooks/ — Lifecycle Hooks for the Bean-to-Bar Chocolate Advisor

Hooks are deterministic Python functions called by the runtime at well-defined
points in the router's execution. They never call an LLM and never block on user
input; they inspect/transform state and return decisions + diagnostics. The
router contract (SKILL.md §3) calls them in this order:

```
pre_dispatch(intent) ─► route ─► sub-advisor(s) ─► tools ─► draft envelope
                                                          │
context_window_manager(state) ◄──── (loads refs)          │
                                                          ▼
                                          post_response(envelope) ─► final output
on_error(error, context) ◄──── (only on tool/reference failure)
```

## Hook contract

| Hook | When called | Input | Returns |
|------|------------|-------|---------|
| `pre_dispatch` | before intent classification is acted on | `{ "user_text": str, "tentative_intent": str\|null, "config": dict }` | `{ "ok": bool, "intent": str, "notes": [...], "block": bool }` |
| `context_window_manager` | before loading sub-advisor references | `{ "selected_sub_advisors": [..], "budget_tokens": int }` | `{ "load": [..], "trimmed": bool, "notes": [...] }` |
| `post_response` | after the envelope is drafted | the response envelope dict | `{ "ok": bool, "violations": [...], "patched": envelope }` |
| `on_error` | on tool/reference failure | `{ "error": str, "tool_id": str\|null, "context": dict }` | `{ "fallback": bool, "message": str, "confidence": str }` |

## Files
- `hooks.py` — all four hook implementations + the `HOOKS` registry.
- `_intent.py` — intent classifier (keyword + rule based; deterministic).
- `__init__.py` — package marker re-exporting `HOOKS`.

## Integration
A runtime harness (or `scripts/run_tool.py` / `scripts/run_test_prompts.py`)
imports `from hooks import HOOKS` and calls them at the points above. Each hook
logs structured diagnostics to stderr when `config.feature_flags.log_level` >=
"info".