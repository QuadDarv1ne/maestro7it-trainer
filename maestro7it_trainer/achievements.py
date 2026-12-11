"""Достижения ученика: дополнительные цели поверх XP.

Достижение — это словарь с идентификатором, значком, ключами названия
и описания (переводятся через ``i18n.t`` функцией ``achievement_title``/
``achievement_description``) и функцией-условием ``check``. Условие
получает сводку прогресса (число решённых задач, XP, серия занятий
и завершённые блоки курса) и возвращает True, если достижение открыто.

Оценка достижений выполняется после каждого решения задачи: новые
достижения записываются в ``Progress.achievements`` (JSON) и
показываются ученику как уведомление.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any, Dict, List, Set

from .content import CORE_TOTAL_TASKS, TOTAL_TASKS, course_completed

#: Идентификаторы уроков дополнительных модулей.
SQL_LESSON_IDS = {"l26", "l27", "l28"}
ALGO_LESSON_IDS = {"l29", "l30", "l31"}
NETWORK_LESSON_IDS = {"l32", "l33", "l34"}
FILES_LESSON_IDS = {"l35", "l36", "l37"}
ADVANCED_LESSON_IDS = {"l38", "l39", "l40"}


def _lesson_task_ids(lesson_ids: Set[str]) -> Set[str]:
    """Все идентификаторы задач перечисленных уроков."""
    from .content import LESSONS

    return {
        task["id"] for lesson in LESSONS if lesson["id"] in lesson_ids for task in lesson["tasks"]
    }


SQL_TASK_IDS = _lesson_task_ids(SQL_LESSON_IDS)
ALGO_TASK_IDS = _lesson_task_ids(ALGO_LESSON_IDS)
NETWORK_TASK_IDS = _lesson_task_ids(NETWORK_LESSON_IDS)
FILES_TASK_IDS = _lesson_task_ids(FILES_LESSON_IDS)
ADVANCED_TASK_IDS = _lesson_task_ids(ADVANCED_LESSON_IDS)


def _build_stats(solved_ids: List[str], xp: int, streak_days: int) -> Dict[str, Any]:
    """Сводка прогресса для функций-условий достижений."""
    solved_set = set(solved_ids)
    half_course = (TOTAL_TASKS + 1) // 2
    return {
        "solved": len(solved_ids),
        "xp": xp,
        "streak": streak_days,
        "first_lesson_done": _lesson_task_ids({"l01"}).issubset(solved_set),
        "sql_done": SQL_TASK_IDS.issubset(solved_set),
        "algo_done": ALGO_TASK_IDS.issubset(solved_set),
        "network_done": NETWORK_TASK_IDS.issubset(solved_set),
        "files_done": FILES_TASK_IDS.issubset(solved_set),
        "advanced_done": ADVANCED_TASK_IDS.issubset(solved_set),
        "half_course": len(solved_ids) >= half_course,
        "course_done": course_completed(solved_ids),
    }


#: Порог XP уровня "Инженер" — см. таблицу уровней в progress.py.
ENGINEER_XP = 700

ACHIEVEMENTS: List[Dict[str, Any]] = [
    {
        "id": "first_task",
        "icon": "★",
        "title_key": "ach_first_task",
        "description_key": "ach_first_task_desc",
        "check": lambda s: s["solved"] >= 1,
    },
    {
        "id": "first_lesson",
        "icon": "✦",
        "title_key": "ach_first_lesson",
        "description_key": "ach_first_lesson_desc",
        "check": lambda s: s["first_lesson_done"],
    },
    {
        "id": "ten_tasks",
        "icon": "●",
        "title_key": "ach_ten_tasks",
        "description_key": "ach_ten_tasks_desc",
        "check": lambda s: s["solved"] >= 10,
    },
    {
        "id": "streak_3",
        "icon": "⚑",
        "title_key": "ach_streak_3",
        "description_key": "ach_streak_3_desc",
        "check": lambda s: s["streak"] >= 3,
    },
    {
        "id": "streak_7",
        "icon": "☀",
        "title_key": "ach_streak_7",
        "description_key": "ach_streak_7_desc",
        "check": lambda s: s["streak"] >= 7,
    },
    {
        "id": "engineer",
        "icon": "⚙",
        "title_key": "ach_engineer",
        "description_key": "ach_engineer_desc",
        "check": lambda s: s["xp"] >= ENGINEER_XP,
    },
    {
        "id": "sql_master",
        "icon": "▤",
        "title_key": "ach_sql_master",
        "description_key": "ach_sql_master_desc",
        "check": lambda s: s["sql_done"],
    },
    {
        "id": "algo_master",
        "icon": "λ",
        "title_key": "ach_algo_master",
        "description_key": "ach_algo_master_desc",
        "check": lambda s: s["algo_done"],
    },
    {
        "id": "network_master",
        "icon": "⌘",
        "title_key": "ach_network_master",
        "description_key": "ach_network_master_desc",
        "check": lambda s: s["network_done"],
    },
    {
        "id": "files_master",
        "icon": "≡",
        "title_key": "ach_files_master",
        "description_key": "ach_files_master_desc",
        "check": lambda s: s["files_done"],
    },
    {
        "id": "advanced_master",
        "icon": "λ",
        "title_key": "ach_advanced_master",
        "description_key": "ach_advanced_master_desc",
        "check": lambda s: s["advanced_done"],
    },
    {
        "id": "half_course",
        "icon": "◆",
        "title_key": "ach_half_course",
        "description_key": "ach_half_course_desc",
        "check": lambda s: s["half_course"],
    },
    {
        "id": "course_done",
        "icon": "♛",
        "title_key": "ach_course_done",
        "description_key": "ach_course_done_desc",
        "check": lambda s: s["course_done"],
    },
]

ACHIEVEMENTS_BY_ID: Dict[str, Dict[str, Any]] = {
    achievement["id"]: achievement for achievement in ACHIEVEMENTS
}

#: Общее количество достижений.
ACHIEVEMENTS_TOTAL = len(ACHIEVEMENTS)


def achievement_title(achievement: Dict[str, Any]) -> str:
    """Локализованное название достижения."""
    from .i18n import t

    return t(achievement.get("title_key", achievement["id"]))


def achievement_description(achievement: Dict[str, Any]) -> str:
    """Локализованное описание достижения.

    Плейсхолдер ``{total}`` подставляется автоматически — число задач
    основного курса (бонусный урок для достижения "course_done" не нужен).
    """
    from .i18n import t

    return t(achievement.get("description_key", achievement["id"]), total=CORE_TOTAL_TASKS)


def evaluate_achievements(solved_ids: List[str], xp: int, streak_days: int) -> List[Dict[str, Any]]:
    """Вернуть список всех достижений, чьи условия выполнены."""
    stats = _build_stats(solved_ids, xp, streak_days)
    return [achievement for achievement in ACHIEVEMENTS if achievement["check"](stats)]


def new_achievements(progress: Any) -> List[Dict[str, Any]]:
    """Достижения, которые открыты, но ещё не записаны в прогресс."""
    unlocked = evaluate_achievements(
        list(progress.solved.keys()), progress.xp, progress.streak_days
    )
    return [
        achievement for achievement in unlocked if achievement["id"] not in progress.achievements
    ]


__all__ = [
    "ACHIEVEMENTS",
    "ACHIEVEMENTS_BY_ID",
    "ACHIEVEMENTS_TOTAL",
    "achievement_description",
    "achievement_title",
    "evaluate_achievements",
    "new_achievements",
]
