"""Tests for the reference-resolution cache and the Resolver."""
import os

from references.registry import Resolver
from scripts import run_routing, build_reference_cache

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def test_cache_file_exists_and_valid():
    assert os.path.exists(os.path.join(ROOT, "assets", "reference_cache.json"))
    r = Resolver.load()
    assert len(r.all_sub_advisors()) == 7
    assert len(r.all_tools()) == 6
    assert len(r.cache["intents"]) == 9


def test_resolver_intent_to_template_matches_routing():
    """The resolver intent->template must agree with run_routing._INTENT_PLAN."""
    r = Resolver.load()
    for intent, (template, tool_id, _subs) in run_routing._INTENT_PLAN.items():
        assert r.template_for(intent) == template, intent
        assert r.tool_for(intent) == tool_id, intent


def test_resolver_feature_flag_awareness():
    r = Resolver.load()
    for sid in r.all_sub_advisors():
        assert r.is_sub_advisor_enabled(sid) in (True, False)
    for tid in r.all_tools():
        assert r.is_tool_enabled(tid) in (True, False)


def test_resolver_end_to_end_full_fanout():
    r = Resolver.load()
    subs = r.sub_advisors_for("process_end_to_end")
    assert set(subs) == set(r.all_sub_advisors().keys())


def test_build_reference_cache_idempotent():
    rc = build_reference_cache.main()
    assert rc == 0
    Resolver.load.cache_clear()
    r = Resolver.load()
    assert len(r.all_sub_advisors()) == 7