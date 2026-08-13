"""Tests for the i18n layer (English + Vietnamese)."""
import os

import pytest

from references import i18n
from scripts import run_routing
from config.config import load_config

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def test_default_language_en():
    # No env override -> config default "en".
    assert i18n.language() == "en"


def test_env_override_vi(monkeypatch):
    monkeypatch.setenv("CHOCO_ADVISOR_OUTPUT_LANGUAGE", "vi")
    assert i18n.language() == "vi"


def test_env_override_invalid_falls_back_to_en(monkeypatch):
    monkeypatch.setenv("CHOCO_ADVISOR_OUTPUT_LANGUAGE", "klingon")
    assert i18n.language() == "en"


def test_all_template_titles_have_vi_and_en():
    for t, langs in i18n.TEMPLATE_TITLES.items():
        assert "en" in langs and "vi" in langs


def test_guardrails_messages_present():
    for lang in i18n.SUPPORTED:
        assert i18n.guardrails_message(lang)
        assert i18n.footer_labels(lang)


def test_routing_envelope_has_template_label(monkeypatch):
    monkeypatch.setenv("CHOCO_ADVISOR_LOG_LEVEL", "silent")
    monkeypatch.setenv("CHOCO_ADVISOR_OUTPUT_LANGUAGE", "vi")
    e = run_routing.route("how do I temper dark chocolate by seeding", load_config(env={}))
    # canonical English id stays for tooling
    assert e["template"] == "Tempering Protocol Memo"
    assert e["language"] == "vi"
    assert e["template_label"] == i18n.template_title("Tempering Protocol Memo", "vi")


def test_routing_vi_post_response_ok(monkeypatch):
    monkeypatch.setenv("CHOCO_ADVISOR_LOG_LEVEL", "silent")
    monkeypatch.setenv("CHOCO_ADVISOR_OUTPUT_LANGUAGE", "vi")
    e = run_routing.route("my chocolate has fat bloom and bends", load_config(env={}))
    assert e["_post_response_ok"] is True
    assert e["_violations"] == []


def test_vi_templates_file_exists():
    assert os.path.exists(os.path.join(ROOT, "references", "output_templates.vi.md"))