"""references.registry — fast runtime resolver over assets/reference_cache.json.

The router/resolver reads the pre-built cache instead of re-parsing SKILL.md.
``Resolver`` exposes sub-advisor, tool, and intent→template lookups with
feature-flag awareness. Use ``Resolver.load()`` (re-uses an in-process cache).
"""
from __future__ import annotations

import json
import os
from functools import lru_cache
from typing import Dict, List, Optional

_CACHE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                           "assets", "reference_cache.json")


class Resolver:
    def __init__(self, cache: dict):
        self.cache = cache

    @classmethod
    @lru_cache(maxsize=2)
    def load(cls) -> "Resolver":
        with open(_CACHE_PATH, "r", encoding="utf-8") as f:
            return cls(json.load(f))

    @staticmethod
    def refresh() -> "Resolver":
        """Rebuild the cache (via the builder) and reload it."""
        Resolver.load.cache_clear()
        try:
            import scripts.build_reference_cache as b  # type: ignore
            b.main()
        except Exception:
            pass  # builder may be unavailable in some installs; cache file is the source
        return Resolver.load()

    def sub_advisor(self, sub_id: str) -> Optional[dict]:
        return self.cache["sub_advisors"].get(sub_id)

    def is_sub_advisor_enabled(self, sub_id: str) -> bool:
        sa = self.sub_advisor(sub_id)
        return bool(sa and sa.get("enabled", True))

    def tool(self, tool_id: str) -> Optional[dict]:
        return self.cache["tools"].get(tool_id)

    def is_tool_enabled(self, tool_id: str) -> bool:
        t = self.tool(tool_id)
        return bool(t and t.get("enabled", True))

    def intent(self, intent: str) -> Optional[dict]:
        return self.cache["intents"].get(intent)

    def template_for(self, intent: str) -> Optional[str]:
        info = self.intent(intent)
        return info["template"] if info else None

    def tool_for(self, intent: str) -> Optional[str]:
        info = self.intent(intent)
        return info["tool"] if info else None

    def sub_advisors_for(self, intent: str) -> List[str]:
        info = self.intent(intent)
        return list(info["sub_advisors"]) if info else []

    @property
    def default_intent(self) -> str:
        return self.cache.get("default_intent", "explain_process")

    def all_sub_advisors(self) -> Dict[str, dict]:
        return dict(self.cache["sub_advisors"])

    def all_tools(self) -> Dict[str, dict]:
        return dict(self.cache["tools"])


__all__ = ["Resolver"]