"""Tests for the optional FastAPI service (skipped if fastapi not installed)."""
import json
import os

import pytest

fastapi = pytest.importorskip("fastapi")
from fastapi.testclient import TestClient  # type: ignore

from scripts import serve

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("CHOCO_ADVISOR_LOG_LEVEL", "silent")


@pytest.fixture(scope="module")
def client():
    return TestClient(serve.create_app())


def test_root(client):
    r = client.get("/")
    assert r.status_code == 200
    body = r.json()
    assert body["skill"] == "bean-to-bar-chocolate-advisor"
    assert body["tools_count"] == 6


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_tools_list(client):
    body = client.get("/tools").json()
    assert len(body["tools"]) == 6


def test_invoke_tool_with_units(client):
    r = client.post("/tool/recipe_ratio_calculator",
                    json={"product": "dark", "cacao_pct": 70, "batch_weight_g": "1 kg"})
    assert r.status_code == 200
    body = r.json()
    assert body["ok"] is True
    assert abs(sum(c["grams"] for c in body["result"]["components"]) - 1000.0) < 0.1


def test_invoke_unknown_tool(client):
    assert client.post("/tool/nope", json={}).status_code == 404


def test_route_endpoint(client):
    r = client.post("/route", json={"prompt": "my dark chocolate has fat bloom and bends"})
    assert r.status_code == 200
    body = r.json()
    assert body["intent"] == "defect_troubleshoot"
    assert body["template"] == "Diagnostic Memo"
    assert "footer" in body and "_post_response_ok" not in body