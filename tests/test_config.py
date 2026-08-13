"""Unit tests for the config loader + env overrides."""
from config.config import load_config


def test_defaults_loaded():
    cfg = load_config(env={})
    assert cfg.router.default_confidence == "medium"
    assert cfg.llm.model.temperature == 0.2
    assert cfg.is_tool_enabled("recipe_ratio_calculator") is True
    assert cfg.env_errors == []


def test_env_override_temperature():
    cfg = load_config(env={"CHOCO_ADVISOR_LLM_TEMPERATURE": "0.7"})
    assert cfg.llm.model.temperature == 0.7
    assert cfg.env_warnings


def test_env_override_log_level():
    cfg = load_config(env={"CHOCO_ADVISOR_LOG_LEVEL": "debug"})
    assert cfg.flags.log_level == "debug"


def test_env_invalid_type_rejected():
    cfg = load_config(env={"CHOCO_ADVISOR_LLM_TEMPERATURE": "notanumber"})
    assert cfg.env_errors
    # Falls back to the schema default, not the bad value.
    assert cfg.llm.model.temperature == 0.2


def test_env_out_of_range_rejected():
    cfg = load_config(env={"CHOCO_ADVISOR_LLM_TEMPERATURE": "9.0"})
    assert cfg.env_errors
    assert cfg.llm.model.temperature == 0.2


def test_env_bool_override():
    cfg = load_config(env={"CHOCO_ADVISOR_ENABLE_FALLBACK": "false"})
    assert cfg.llm.fallback.enabled is False