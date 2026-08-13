"""references.i18n — output localization (English + Vietnamese).

Provides localized template titles, footer labels, the guardrails message, and a
localized preamble. The canonical envelope keeps English `template` ids (machine-facing,
stable, validated by the post_response hook); the localized `template_label` and
guardrails text are the human-facing layer.

Language resolution order:
  1. env CHOCO_ADVISOR_OUTPUT_LANGUAGE
  2. config/skill.config.json -> output.language
  3. "en" (default)
"""
from __future__ import annotations

import json
import os
from typing import Dict

SUPPORTED = ("en", "vi")

LABELS: Dict[str, Dict[str, str]] = {
    "en": {"reasoning_trace": "Reasoning trace", "confidence": "Confidence",
           "sources": "Sources", "guardrails": "Guardrails"},
    "vi": {"reasoning_trace": "Dòng suy luận", "confidence": "Độ tin cậy",
           "sources": "Nguồn", "guardrails": "Lưu ý an toàn"},
}

TEMPLATE_TITLES: Dict[str, Dict[str, str]] = {
    "Process Brief":             {"en": "Process Brief",             "vi": "Tóm tắt quy trình"},
    "Roasting Profile Card":      {"en": "Roasting Profile Card",      "vi": "Phiếu hồ sơ rang"},
    "Tempering Protocol Memo":    {"en": "Tempering Protocol Memo",    "vi": "Biên bản quy trình tempering"},
    "Diagnostic Memo":            {"en": "Diagnostic Memo",            "vi": "Biên bản chẩn đoán"},
    "Flavor Profile Report":      {"en": "Flavor Profile Report",      "vi": "Báo cáo hương vị"},
    "Recipe Formulation Sheet":   {"en": "Recipe Formulation Sheet",   "vi": "Phiếu phối chế công thức"},
    "Fermentation Plan":          {"en": "Fermentation Plan",          "vi": "Kế hoạch lên men"},
    "Conching Plan":              {"en": "Conching Plan",              "vi": "Kế hoạch conching"},
}

GUARDRAILS_MSG = {
    "en": ("Food-safety disclaimer: for mold/spoilage, recommend professional lab "
           "testing; do not consume safety-critical batches."),
    "vi": ("Lưu ý an toàn thực phẩm: với mốc/hư hỏng, khuyến nghị kiểm nghiệm "
           "chuyên nghiệp; không tiêu thụ các mẻ có nguy cơ an toàn."),
}

PREAMBLE = {
    "en": "Structured advisory from the Bean-to-Bar Chocolate Advisor.",
    "vi": "Tư vấn có cấu trúc từ Trình tư vấn sô-cô-la từ hạt đến thanh.",
}


def _config_lang() -> str:
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        cfg = os.path.join(here, "..", "config", "skill.config.json")
        with open(cfg, "r", encoding="utf-8") as f:
            return json.load(f).get("output", {}).get("language", "en")
    except Exception:
        return "en"


def language() -> str:
    lang = os.environ.get("CHOCO_ADVISOR_OUTPUT_LANGUAGE") or _config_lang()
    return lang if lang in SUPPORTED else "en"


def template_title(template: str, lang: str | None = None) -> str:
    lang = lang or language()
    return TEMPLATE_TITLES.get(template, {}).get(lang, template)


def guardrails_message(lang: str | None = None) -> str:
    lang = lang or language()
    return GUARDRAILS_MSG.get(lang, GUARDRAILS_MSG["en"])


def footer_labels(lang: str | None = None) -> Dict[str, str]:
    lang = lang or language()
    return dict(LABELS.get(lang, LABELS["en"]))


def preamble(lang: str | None = None) -> str:
    lang = lang or language()
    return PREAMBLE.get(lang, PREAMBLE["en"])


__all__ = ["SUPPORTED", "language", "template_title", "guardrails_message",
           "footer_labels", "preamble"]
