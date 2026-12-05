"""Контент курса «Python с нуля»: уроки, задачи, правила разблокировки.

После основного курса идут два дополнительных модуля: «SQL» (базы
данных SQLite) и «Алгоритмы» (поиск, сортировки, рекурсия).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from .basics import LESSONS_1_7
from .loops_collections import LESSONS_8_15
from .functions import LESSONS_16_21
from .oop import LESSONS_22_25
from .sql import LESSONS_26_28
from .algorithms import LESSONS_29_31

#: Все уроки курса по порядку.
LESSONS: List[Dict[str, Any]] = (
    LESSONS_1_7 + LESSONS_8_15 + LESSONS_16_21 + LESSONS_22_25
    + LESSONS_26_28 + LESSONS_29_31
)

#: Общее количество задач в курсе.
TOTAL_TASKS = sum(len(lesson["tasks"]) for lesson in LESSONS)


def task_by_id(task_id: str) -> Optional[Dict[str, Any]]:
    """Найти задачу по идентификатору."""
    for lesson in LESSONS:
        for task in lesson["tasks"]:
            if task["id"] == task_id:
                return task
    return None


def lesson_solved_count(lesson: Dict[str, Any], solved_ids: List[str]) -> int:
    """Сколько задач урока уже решено."""
    return sum(1 for task in lesson["tasks"] if task["id"] in solved_ids)


def lesson_unlocked(lesson: Dict[str, Any], lesson_index: int, solved_ids: List[str]) -> bool:
    """Открыт ли урок.

    Первый урок открыт всегда. Следующий открывается, когда в предыдущем
    решено не менее половины задач — так курс проходится по порядку,
    но без занудного «решите все задачи до последней».
    """
    if lesson_index == 0:
        return True
    previous = LESSONS[lesson_index - 1]
    needed = max(1, -(-len(previous["tasks"]) // 2))  # ceil(n / 2)
    return lesson_solved_count(previous, solved_ids) >= needed


def course_completed(solved_ids: List[str]) -> bool:
    """Пройден ли весь курс."""
    return len(solved_ids) >= TOTAL_TASKS


__all__ = [
    "LESSONS",
    "TOTAL_TASKS",
    "task_by_id",
    "lesson_solved_count",
    "lesson_unlocked",
    "course_completed",
]
