"""Тесты контента курса: структура, уникальность, эталонные решения."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.checker import check_task
from maestro7it_trainer.content import (
    LESSONS,
    TOTAL_TASKS,
    continue_task,
    lesson_solved_count,
    lesson_unlocked,
    task_location,
)


def test_course_size():
    from maestro7it_trainer.content import CORE_TOTAL_TASKS

    assert len(LESSONS) == 42
    assert TOTAL_TASKS == 155
    assert CORE_TOTAL_TASKS == 142


def test_unique_ids_and_fields():
    seen = set()
    for lesson in LESSONS:
        assert lesson["id"]
        assert lesson["title"]
        assert lesson["intro"]
        for task in lesson["tasks"]:
            assert task["id"] not in seen, f"дубликат id: {task['id']}"
            seen.add(task["id"])
            assert task["title"]
            assert task["statement"]
            assert task["xp"] > 0
            assert task["kind"] in ("io", "func")
            assert task["tests"], f"нет тестов: {task['id']}"
            assert task["solution"], f"нет решения: {task['id']}"
            if task["kind"] == "func":
                assert task.get("target")
    assert len(seen) == TOTAL_TASKS


def test_reference_solutions_pass():
    """Эталонные решения должны проходить все автотесты."""
    for lesson in LESSONS:
        for task in lesson["tasks"]:
            with_solution = dict(task)
            with_solution["code"] = task["solution"]
            result = check_task(with_solution)
            assert result.ok, f"{task['id']} ({task['title']}): " + (
                result.error
                or "; ".join(
                    f"{c.name}: got={c.got!r} exp={c.expected!r}" for c in result.cases if not c.ok
                )
            )


def test_starter_solutions_do_not_pass():
    """Стартовый код не должен проходить проверку (задачи не решены заранее)."""
    checked = 0
    for lesson in LESSONS:
        task = lesson["tasks"][0]
        with_starter = dict(task)
        with_starter["code"] = task.get("starter", "")
        result = check_task(with_starter)
        if not result.ok:
            checked += 1
    # Стартовые коды содержат только заготовки — все должны проваливаться
    assert checked == len(LESSONS)


def test_bonus_tracks_at_the_end():
    """Дополнительные модули SQL и Алгоритмы идут после основного курса."""
    assert LESSONS[25]["id"] == "l26"
    assert LESSONS[27]["id"] == "l28"
    assert LESSONS[28]["id"] == "l29"
    assert LESSONS[30]["id"] == "l31"
    assert LESSONS[31]["id"] == "l32"
    assert LESSONS[33]["id"] == "l34"
    assert LESSONS[34]["id"] == "l35"
    assert LESSONS[36]["id"] == "l37"
    assert LESSONS[37]["id"] == "l38"
    assert LESSONS[39]["id"] == "l40"
    assert LESSONS[40]["id"] == "l41"
    assert LESSONS[41]["id"] == "l42"
    bonus_xp = sum(task["xp"] for lesson in LESSONS[25:] for task in lesson["tasks"])
    assert bonus_xp == 2620


def test_hints_cover_all_tasks():
    """У каждой задачи курса есть подсказка — и только у задач курса."""
    from maestro7it_trainer.content.hints import HINTS, hint_for

    course_ids = {task["id"] for lesson in LESSONS for task in lesson["tasks"]}
    assert set(HINTS) == course_ids
    for hint in HINTS.values():
        assert hint.strip()
    assert hint_for("no-such-task") is None


def test_unlock_rule():
    solved_two = [LESSONS[0]["tasks"][0]["id"], LESSONS[0]["tasks"][1]["id"]]
    solved_one = [LESSONS[0]["tasks"][0]["id"]]

    assert lesson_unlocked(LESSONS[0], 0, [])
    assert not lesson_unlocked(LESSONS[1], 1, solved_one)
    assert lesson_unlocked(LESSONS[1], 1, solved_two)
    assert lesson_solved_count(LESSONS[0], solved_two) == 2
    assert lesson_unlocked(LESSONS[40], 40, [])
    assert lesson_unlocked(LESSONS[41], 41, [])


def test_task_location_and_continue():
    assert task_location("l01t1") == (0, 0)
    assert task_location("missing") is None
    solved: list[str] = []
    assert continue_task(solved, None) == (0, 0)
    assert continue_task(solved, "l01t2") == (0, 1)
    # Заблокированный урок основного курса — откат к первой нерешённой
    assert continue_task(solved, "l40t1") == (0, 0)
    # Мини-проекты открыты без прохождения курса
    assert continue_task(solved, "l41t1") == (40, 0)
