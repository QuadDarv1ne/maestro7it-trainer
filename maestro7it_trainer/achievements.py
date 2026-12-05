"""Достижения ученика: дополнительные цели поверх XP.

Достижение — это словарь с идентификатором, значком, названием,
описанием и функцией-условием ``check``. Условие получает сводку
прогресса (число решённых задач, XP, серия занятий и завершённые
блоки курса) и возвращает True, если достижение открыто.

Оценка достижений выполняется после каждого решения задачи: новые
достижения записываются в ``Progress.achievements`` (JSON) и
показываются ученику как уведомление.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any, Dict, List, Set

from .content import TOTAL_TASKS

#: Идентификаторы уроков дополнительных модулей.
SQL_LESSON_IDS = {"l26", "l27", "l28"}
ALGO_LESSON_IDS = {"l29", "l30", "l31"}


def _lesson_task_ids(lesson_ids: Set[str]) -> Set[str]:
    """Все идентификаторы задач перечисленных уроков."""
    from .content import LESSONS

    return {
        task["id"]
        for lesson in LESSONS
        if lesson["id"] in lesson_ids
        for task in lesson["tasks"]
    }


SQL_TASK_IDS = _lesson_task_ids(SQL_LESSON_IDS)
ALGO_TASK_IDS = _lesson_task_ids(ALGO_LESSON_IDS)


def _build_stats(solved_ids: List[str], xp: int, streak_days: int) -> Dict[str, Any]:
    """Сводка прогресса для функций-условий достижений."""
    solved_set = set(solved_ids)
    half_course = (TOTAL_TASKS + 1) // 2
    return {
        "solved": len(solved_ids),
        "xp": xp,
        "streak": streak_days,
        "first_lesson_done": len(_lesson_task_ids({"l01"}) & solved_set) == 3,
        "sql_done": SQL_TASK_IDS.issubset(solved_set),
        "algo_done": ALGO_TASK_IDS.issubset(solved_set),
        "half_course": len(solved_ids) >= half_course,
        "course_done": len(solved_ids) >= TOTAL_TASKS,
    }


#: Порог XP уровня «Инженер» — см. таблицу уровней в progress.py.
ENGINEER_XP = 700

ACHIEVEMENTS: List[Dict[str, Any]] = [
    {
        "id": "first_task",
        "icon": "★",
        "title": "Первый шаг",
        "description": "Решить первую задачу курса",
        "check": lambda s: s["solved"] >= 1,
    },
    {
        "id": "first_lesson",
        "icon": "✦",
        "title": "Разогрев",
        "description": "Полностью пройти первый урок",
        "check": lambda s: s["first_lesson_done"],
    },
    {
        "id": "ten_tasks",
        "icon": "●",
        "title": "Десятка",
        "description": "Решить 10 задач",
        "check": lambda s: s["solved"] >= 10,
    },
    {
        "id": "streak_3",
        "icon": "⚑",
        "title": "Три дня подряд",
        "description": "Заниматься 3 дня подряд",
        "check": lambda s: s["streak"] >= 3,
    },
    {
        "id": "streak_7",
        "icon": "☀",
        "title": "Неделя дисциплины",
        "description": "Заниматься 7 дней подряд",
        "check": lambda s: s["streak"] >= 7,
    },
    {
        "id": "engineer",
        "icon": "⚙",
        "title": "Инженер",
        "description": "Набрать 700 XP и достичь уровня «Инженер»",
        "check": lambda s: s["xp"] >= ENGINEER_XP,
    },
    {
        "id": "sql_master",
        "icon": "▤",
        "title": "Хранитель данных",
        "description": "Решить все задачи модуля «SQL»",
        "check": lambda s: s["sql_done"],
    },
    {
        "id": "algo_master",
        "icon": "λ",
        "title": "Алгоритмист",
        "description": "Решить все задачи модуля «Алгоритмы»",
        "check": lambda s: s["algo_done"],
    },
    {
        "id": "half_course",
        "icon": "◆",
        "title": "Экватор",
        "description": "Решить половину задач курса",
        "check": lambda s: s["half_course"],
    },
    {
        "id": "course_done",
        "icon": "♛",
        "title": "Маэстро кода",
        "description": f"Решить все {TOTAL_TASKS} задачи курса",
        "check": lambda s: s["course_done"],
    },
]

ACHIEVEMENTS_BY_ID: Dict[str, Dict[str, Any]] = {
    achievement["id"]: achievement for achievement in ACHIEVEMENTS
}

#: Общее количество достижений.
ACHIEVEMENTS_TOTAL = len(ACHIEVEMENTS)


def evaluate_achievements(
    solved_ids: List[str], xp: int, streak_days: int
) -> List[Dict[str, Any]]:
    """Вернуть список всех достижений, чьи условия выполнены."""
    stats = _build_stats(solved_ids, xp, streak_days)
    return [achievement for achievement in ACHIEVEMENTS if achievement["check"](stats)]


def new_achievements(progress: Any) -> List[Dict[str, Any]]:
    """Достижения, которые открыты, но ещё не записаны в прогресс."""
    unlocked = evaluate_achievements(
        list(progress.solved.keys()), progress.xp, progress.streak_days
    )
    return [
        achievement
        for achievement in unlocked
        if achievement["id"] not in progress.achievements
    ]


__all__ = [
    "ACHIEVEMENTS",
    "ACHIEVEMENTS_TOTAL",
    "ACHIEVEMENTS_BY_ID",
    "evaluate_achievements",
    "new_achievements",
]
