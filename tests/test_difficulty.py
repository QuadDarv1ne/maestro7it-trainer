"""Тесты звёзд сложности: XP -> ★/★★/★★★."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.content import LESSONS
from maestro7it_trainer.difficulty import XP_STARS, difficulty_level, difficulty_stars


def test_xp_to_stars_mapping():
    assert difficulty_stars({"xp": 20}) == "★"
    assert difficulty_stars({"xp": 30}) == "★★"
    assert difficulty_stars({"xp": 40}) == "★★★"


def test_unknown_xp_falls_back_to_medium():
    assert difficulty_stars({"xp": 25}) == "★★"
    assert difficulty_stars({}) == "★★"
    assert difficulty_level({"xp": 25}) is None


def test_every_course_task_has_stars():
    """Все XP курса входят в таблицу звёзд — ни одна задача не "средняя по умолчанию"."""
    for lesson in LESSONS:
        for task in lesson["tasks"]:
            assert task["xp"] in XP_STARS, task["id"]
            assert len(difficulty_stars(task)) == XP_STARS[task["xp"]]


def test_stars_grow_with_xp():
    assert XP_STARS[20] < XP_STARS[30] < XP_STARS[40]
