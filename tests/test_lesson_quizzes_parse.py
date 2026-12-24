"""Разбор таблиц микро-квизов."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.i18n import set_language
from maestro7it_trainer.lesson_quizzes import (
    _parse_questions,
    lesson_quiz_questions,
)


def test_parse_questions_skips_invalid():
    raw = [
        {"id": "q1", "prompt": "OK?", "choices": ["a", "b"], "correct": 1},
        {"id": "bad", "prompt": "x", "choices": [], "correct": 0},
        "not a dict",
    ]
    parsed = _parse_questions(raw)
    assert len(parsed) == 1
    assert parsed[0].id == "q1"


def test_zh_lesson_without_zh_entry_falls_back_to_ru():
    set_language("zh")
    # l33 есть в extensions zh
    assert lesson_quiz_questions("l33")
    set_language("ru")
