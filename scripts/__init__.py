"""scripts package — automation, validation, seeding, and test harnesses for the skill.

Each script imports `from _paths import ...`. When run directly
(`python scripts/<x>.py`) the scripts dir is on sys.path automatically; when
imported as a package (`from scripts import <x>`) we add it here so `_paths`
resolves in both modes.
"""
import os as _os
import sys as _sys

_SCRIPTS_DIR = _os.path.dirname(_os.path.abspath(__file__))
if _SCRIPTS_DIR not in _sys.path:
    _sys.path.insert(0, _SCRIPTS_DIR)