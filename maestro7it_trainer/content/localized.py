"""Локализованный контент курса: теория, задачи, подсказки.

Переводы живут в модулях ``content.en`` и ``content.zh``. Структура
каждого модуля одинакова:

    TRANSLATIONS: Dict[str, Any] = {
        "lesson.l01": {"title": "...", "intro": "..."},
        "task.l01t1": {"title": "...", "statement": "...",
                       "starter": "...", "tests": [...], "solution": "..."},
        "hint.l01t1": "...",
    }

Ключи: ``lesson.<id урока>``, ``task.<id задачи>``, ``hint.<id задачи>``.
В записи задачи обязательны ``title`` и ``statement``; ``starter`` — если
есть в оригинале; ``tests``/``solution`` — только когда ожидаемый вывод
содержит текст (их нужно переводить согласованно: решение проходит
переведённые тесты). Отсутствие ключа или поля — используется русский
оригинал, поэтому курс можно переводить частями.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from ..i18n import get_language

#: Модули переводов по коду языка.
_TRANSLATION_MODULES: Dict[str, str] = {
    "en": ".en",
    "zh": ".zh",
}

#: Кэш загруженных таблиц переводов.
_TABLES: Dict[str, Dict[str, Any]] = {}


def _table(language: Optional[str] = None) -> Dict[str, Any]:
    """Таблица переводов для языка (пустой словарь, если переводов нет)."""
    lang = language or get_language()
    if lang in _TABLES:
        return _TABLES[lang]
    module_name = _TRANSLATION_MODULES.get(lang)
    if not module_name:
        return {}
    try:
        from importlib import import_module

        module = import_module(module_name, package=__package__)
        table = getattr(module, "TRANSLATIONS", {})
    except ImportError:
        table = {}
    _TABLES[lang] = table
    return table


def _lesson_tr(lesson_id: str) -> Dict[str, Any]:
    """Перевод урока или пустой словарь."""
    entry = _table().get("lesson." + lesson_id)
    return entry if isinstance(entry, dict) else {}


def _task_tr(task_id: str) -> Dict[str, Any]:
    """Перевод задачи или пустой словарь."""
    entry = _table().get("task." + task_id)
    return entry if isinstance(entry, dict) else {}


# ------------------------------------------------------------------ уроки
def lesson_title(lesson: Dict[str, Any]) -> str:
    """Локализованное название урока."""
    tr = _lesson_tr(str(lesson["id"]))
    translated = tr.get("title")
    return str(translated) if translated else str(lesson["title"])


def lesson_intro(lesson: Dict[str, Any]) -> str:
    """Локализованная теория урока (Markdown)."""
    tr = _lesson_tr(str(lesson["id"]))
    translated = tr.get("intro")
    return str(translated) if translated else str(lesson["intro"])


# ------------------------------------------------------------------ задачи
def task_title(task: Dict[str, Any]) -> str:
    """Локализованное название задачи."""
    tr = _task_tr(str(task["id"]))
    translated = tr.get("title")
    return str(translated) if translated else str(task["title"])


def task_statement(task: Dict[str, Any]) -> str:
    """Локализованное условие задачи (Markdown)."""
    tr = _task_tr(str(task["id"]))
    translated = tr.get("statement")
    return str(translated) if translated else str(task["statement"])


def task_starter(task: Dict[str, Any]) -> str:
    """Локализованный стартовый код задачи."""
    tr = _task_tr(str(task["id"]))
    translated = tr.get("starter")
    if translated is not None:
        return str(translated)
    return str(task.get("starter", ""))


def task_tests(task: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Локализованные тест-кейсы; без перевода — оригинальные."""
    tr = _task_tr(str(task["id"]))
    translated = tr.get("tests")
    if isinstance(translated, list) and translated:
        return translated
    return task["tests"]  # type: ignore[no-any-return]


def task_solution(task: Dict[str, Any]) -> str:
    """Локализованное решение; без перевода — оригинальное."""
    tr = _task_tr(str(task["id"]))
    translated = tr.get("solution")
    if translated is not None:
        return str(translated)
    return str(task.get("solution", task.get("starter", "")))


# ---------------------------------------------------------------- подсказки
def hint_text(task_id: str) -> Optional[str]:
    """Локализованная подсказка; без перевода — русская из hints."""
    entry = _table().get("hint." + task_id)
    if isinstance(entry, str) and entry:
        return entry
    from .hints import HINTS

    return HINTS.get(task_id)


def coverage() -> Dict[str, Dict[str, int]]:
    """Покрытие переводов: сколько уроков/задач/подсказок переведено."""
    from . import LESSONS

    lessons_total = len(LESSONS)
    tasks_total = sum(len(lesson["tasks"]) for lesson in LESSONS)
    result: Dict[str, Dict[str, int]] = {}
    for language in _TRANSLATION_MODULES:
        table = _table(language)
        lessons_done = sum(1 for lesson in LESSONS if "lesson." + str(lesson["id"]) in table)
        tasks_done = sum(
            1
            for lesson in LESSONS
            for task in lesson["tasks"]
            if "task." + str(task["id"]) in table
        )
        hints_done = sum(1 for key in table if key.startswith("hint."))
        result[language] = {
            "lessons": lessons_done,
            "lessons_total": lessons_total,
            "tasks": tasks_done,
            "tasks_total": tasks_total,
            "hints": hints_done,
        }
    return result


__all__ = [
    "coverage",
    "hint_text",
    "lesson_intro",
    "lesson_title",
    "task_solution",
    "task_starter",
    "task_statement",
    "task_tests",
    "task_title",
]
