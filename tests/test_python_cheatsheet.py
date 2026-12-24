"""Мини-шпаргалка Python (Ctrl+K)."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.i18n import set_language
from maestro7it_trainer.python_cheatsheet import cheatsheet_markdown


def test_cheatsheet_ru_en_zh():
    set_language("ru")
    ru = cheatsheet_markdown()
    assert "print" in ru or "Переменные" in ru
    set_language("en")
    en = cheatsheet_markdown()
    assert "def greet" in en
    set_language("zh")
    zh = cheatsheet_markdown()
    assert "def greet" in zh
    assert cheatsheet_markdown("ru") == ru
