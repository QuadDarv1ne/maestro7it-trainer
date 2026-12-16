"""Микро-квизы в теории уроков."""

from __future__ import annotations

import json
from pathlib import Path

from maestro7it_trainer.i18n import set_language
from maestro7it_trainer.lesson_quizzes import lesson_quiz_questions
from maestro7it_trainer.progress import ProgressStore


def test_l01_has_two_questions_ru():
    set_language("ru")
    questions = lesson_quiz_questions("l01")
    assert len(questions) == 2
    assert questions[0].correct < len(questions[0].choices)


def test_l01_english():
    set_language("en")
    questions = lesson_quiz_questions("l01")
    assert questions
    assert "print" in questions[0].prompt.lower()


def test_quiz_answers_persist(tmp_path: Path):
    store = ProgressStore(str(tmp_path / "progress.json"))
    store.save_lesson_quiz_answer("l01", "q1", 1)
    assert store.lesson_quiz_choice("l01", "q1") == 1
    raw = json.loads((tmp_path / "progress.json").read_text(encoding="utf-8"))
    assert raw["lesson_quizzes"]["l01"]["q1"] == 1


def test_no_quiz_for_unknown_lesson():
    set_language("ru")
    assert lesson_quiz_questions("l99") == []


def test_l01_chinese():
    set_language("zh")
    questions = lesson_quiz_questions("l01")
    assert len(questions) == 2
    assert "print" in questions[0].prompt


def test_all_lessons_have_quizzes():
    from maestro7it_trainer.content import LESSONS

    set_language("ru")
    missing = [
        lesson["id"]
        for lesson in LESSONS
        if not lesson_quiz_questions(str(lesson["id"]))
    ]
    assert missing == [], missing