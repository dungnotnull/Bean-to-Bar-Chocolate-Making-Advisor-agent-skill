"""serve.py — optional FastAPI service exposing the skill's deterministic core.

Endpoints:
  GET  /                 -> skill info + tool list
  GET  /health           -> liveness
  GET  /tools            -> registered tool ids + summaries
  POST /tool/{tool_id}   -> invoke a tool (args in JSON body; units auto-normalized)
  POST /route            -> route a prompt text through the deterministic router

The LLM host is NOT part of this service; it serves the deterministic tools/router
that the host model mirrors. FastAPI/uvicorn are optional (`pip install -e .[server]`).
"""
from __future__ import annotations

import json
import os
import sys
from typing import Any, Dict

from _paths import ensure_path
ensure_path()

from tools.handlers import TOOLS  # type: ignore
from tools.handlers._units import normalize  # type: ignore
from config.config import load_config  # type: ignore
from scripts import run_routing  # type: ignore


def _envelope(ok: bool, result: Any = None, errors=None, warnings=None) -> Dict[str, Any]:
    return {"ok": ok, "errors": errors or [], "warnings": warnings or [], "result": result}


def create_app():
    """Build and return the FastAPI app. Raises a clear error if FastAPI missing."""
    try:
        from fastapi import FastAPI, HTTPException  # type: ignore
    except ImportError as e:  # pragma: no cover
        raise ImportError(
            "FastAPI is not installed. Install the server extras with: "
            "pip install -e \".[server]\""
        ) from e

    app = FastAPI(
        title="Bean-to-Bar Chocolate Advisor",
        version="1.0.0",
        description="Deterministic core (tools + router) for the bean-to-bar skill.",
    )

    @app.get("/")
    def root():
        return {"skill": "bean-to-bar-chocolate-advisor", "version": "1.0.0",
                "tools": sorted(TOOLS.keys()),
                "tools_count": len(TOOLS)}

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/tools")
    def list_tools():
        with open(os.path.join(os.path.dirname(__file__), "..", "tools",
                               "registry.json"), "r", encoding="utf-8") as f:
            reg = json.load(f)
        return {"tools": reg["tools"]}

    @app.post("/tool/{tool_id}")
    def invoke_tool(tool_id: str, args: Dict[str, Any]):
        if tool_id not in TOOLS:
            raise HTTPException(status_code=404, detail=f"unknown tool {tool_id}")
        cfg = load_config(env={})
        if not cfg.is_tool_enabled(tool_id):
            raise HTTPException(status_code=409, detail=f"tool {tool_id} disabled by feature flag")
        norm = normalize(args, TOOLS[tool_id].SCHEMA)
        out = TOOLS[tool_id].run(norm)
        return out

    @app.post("/route")
    def route(payload: Dict[str, Any]):
        prompt = payload.get("prompt", "") if isinstance(payload, dict) else ""
        cfg = load_config(env={})
        envelope = run_routing.route(prompt, cfg)
        # Strip runtime-only internals before serving.
        envelope.pop("_post_response_ok", None)
        envelope.pop("_violations", None)
        return envelope

    return app


def main() -> int:
    try:
        import uvicorn  # type: ignore
    except ImportError:  # pragma: no cover
        print("uvicorn is not installed. Install the server extras with: "
              "pip install -e \".[server]\"", file=sys.stderr)
        return 2
    app = create_app()
    host = os.environ.get("CHOCO_ADVISOR_HOST", "127.0.0.1")
    port = int(os.environ.get("CHOCO_ADVISOR_PORT", "8080"))
    print(f"Serving bean-to-bar-chocolate-advisor on http://{host}:{port}")
    uvicorn.run(app, host=host, port=port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())