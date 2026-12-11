"""Контент курса "Python с нуля": уроки, задачи, правила разблокировки.

После основного курса идут пять дополнительных модулей: "SQL" (базы
данных SQLite), "Алгоритмы" (поиск, сортировки, рекурсия), "Сети и
ОС" (socket, urllib, pathlib, os, время), "Файлы и данные" (JSON,
CSV — форматы обмена данными) и "Продвинутый Python" (декораторы,
генераторы, контекст-менеджеры).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import random
from datetime import date
from typing import Any, Dict, List, Optional, Tuple

from .advanced import LESSONS_38_40
from .algorithms import LESSONS_29_31
from .basics import LESSONS_1_7
from .files_data import LESSONS_35_37
from .functions import LESSONS_16_21
from .loops_collections import LESSONS_8_15
from .monitoring import LESSONS_42
from .network_os import LESSONS_32_34
from .oop import LESSONS_22_25
from .projects import LESSONS_41
from .sql import LESSONS_26_28

#: Все уроки курса по порядку.
LESSONS: List[Dict[str, Any]] = (
    LESSONS_1_7
    + LESSONS_8_15
    + LESSONS_16_21
    + LESSONS_22_25
    + LESSONS_26_28
    + LESSONS_29_31
    + LESSONS_32_34
    + LESSONS_35_37
    + LESSONS_38_40
    + LESSONS_41
    + LESSONS_42
)

#: Бонусные задачи (не нужны для сертификата).
BONUS_LESSON_IDS = frozenset({"l41", "l42"})
BONUS_TASK_IDS = frozenset(
    task["id"] for lesson in LESSONS if lesson["id"] in BONUS_LESSON_IDS for task in lesson["tasks"]
)

#: Общее количество задач (включая бонус).
TOTAL_TASKS = sum(len(lesson["tasks"]) for lesson in LESSONS)
#: Задачи основного курса — для сертификата и достижения «курс пройден».
CORE_TOTAL_TASKS = TOTAL_TASKS - len(BONUS_TASK_IDS)


def task_by_id(task_id: str) -> Optional[Dict[str, Any]]:
    """Найти задачу по идентификатору."""
    for lesson in LESSONS:
        for task in lesson["tasks"]:
            if task["id"] == task_id:
                return task
    return None


def task_location(task_id: str) -> Optional[Tuple[int, int]]:
    """Индексы урока и задачи по ``task_id`` или ``None``."""
    for lesson_index, lesson in enumerate(LESSONS):
        for task_index, task in enumerate(lesson["tasks"]):
            if task["id"] == task_id:
                return (lesson_index, task_index)
    return None


def lesson_solved_count(lesson: Dict[str, Any], solved_ids: List[str]) -> int:
    """Сколько задач урока уже решено."""
    return sum(1 for task in lesson["tasks"] if task["id"] in solved_ids)


def lesson_unlocked(lesson: Dict[str, Any], lesson_index: int, solved_ids: List[str]) -> bool:
    """Открыт ли урок.

    Первый урок и бонусные мини-проекты открыты всегда. Следующий урок
    основного курса открывается, когда в предыдущем решено не менее
    половины задач.
    """
    if lesson_index == 0 or lesson["id"] in BONUS_LESSON_IDS:
        return True
    previous = LESSONS[lesson_index - 1]
    needed = max(1, -(-len(previous["tasks"]) // 2))  # ceil(n / 2)
    return lesson_solved_count(previous, solved_ids) >= needed


def course_completed(solved_ids: List[str]) -> bool:
    """Пройден ли основной курс (бонусный урок l41 не обязателен)."""
    core_solved = sum(1 for task_id in solved_ids if task_id not in BONUS_TASK_IDS)
    return core_solved >= CORE_TOTAL_TASKS


def continue_task(solved_ids: List[str], last_task_id: Optional[str]) -> Optional[Tuple[int, int]]:
    """Урок/задача для «продолжить»: последняя открытая или первая нерешённая."""
    if last_task_id:
        location = task_location(last_task_id)
        if location is not None:
            lesson_index, _task_index = location
            lesson = LESSONS[lesson_index]
            if lesson_unlocked(lesson, lesson_index, solved_ids):
                return location
    return next_unsolved_task(solved_ids)


def next_unsolved_task(solved_ids: List[str]) -> Optional[Tuple[int, int]]:
    """Индексы первого нерешённого урока/задачи.

    Возвращает ``(lesson_index, task_index)`` — первую нерешённую задачу
    в первом доступном уроке, или ``None``, если курс пройден полностью.
    """
    for li, lesson in enumerate(LESSONS):
        if not lesson_unlocked(lesson, li, solved_ids):
            continue
        for ti, task in enumerate(lesson["tasks"]):
            if task["id"] not in solved_ids:
                return (li, ti)
    return None


def practice_choice(
    solved_ids: List[str],
    reviews: Dict[str, Dict[str, object]],
    today: Optional[str] = None,
) -> Tuple[Optional[Tuple[int, int]], str]:
    """Задача для Ctrl+P: сначала просроченное повторение, иначе случайная.

    Возвращает ``(location, kind)``, где ``kind`` — ``"review"`` или ``"random"``.
    """
    today_iso = today or date.today().isoformat()
    due_locations: List[Tuple[int, int]] = []
    for task_id, meta in reviews.items():
        if task_id not in solved_ids:
            continue
        due_on = str(meta.get("due", ""))
        if not due_on or due_on > today_iso:
            continue
        location = task_location(task_id)
        if location is not None:
            due_locations.append(location)
    if due_locations:
        random.shuffle(due_locations)
        return due_locations[0], "review"
    return random_task(solved_ids), "random"


def random_task(solved_ids: List[str]) -> Optional[Tuple[int, int]]:
    """Случайная нерешённая задача из доступных уроков.

    Уроки фильтруются по ``lesson_unlocked`` — задача не выпадет из
    ещё заблокированного модуля. Если все доступные задачи решены —
    возвращает случайную решённую задачу для повторения.
    Возвращает ``(lesson_index, task_index)`` или ``None``, если задач нет.
    """
    candidates: List[Tuple[int, int]] = []
    bonus: List[Tuple[int, int]] = []
    for li, lesson in enumerate(LESSONS):
        if not lesson_unlocked(lesson, li, solved_ids):
            continue
        bucket = bonus if lesson["id"] in BONUS_LESSON_IDS else candidates
        for ti, _task in enumerate(lesson["tasks"]):
            bucket.append((li, ti))
    if not candidates and not bonus:
        return None
    random.shuffle(candidates)
    random.shuffle(bonus)
    # Сначала нерешённые задачи основного курса, мини-проекты — если их не осталось.
    for pool in (candidates, bonus):
        for li, ti in pool:
            if LESSONS[li]["tasks"][ti]["id"] not in solved_ids:
                return (li, ti)
    return (candidates or bonus)[0]


__all__ = [
    "BONUS_LESSON_IDS",
    "BONUS_TASK_IDS",
    "CORE_TOTAL_TASKS",
    "LESSONS",
    "TOTAL_TASKS",
    "continue_task",
    "course_completed",
    "lesson_solved_count",
    "lesson_unlocked",
    "next_unsolved_task",
    "practice_choice",
    "random_task",
    "task_by_id",
    "task_location",
]
