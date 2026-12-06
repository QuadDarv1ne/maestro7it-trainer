"""Темы оформления тренажёра Maestro7IT Code Coach.

Тема — это набор цветов Textual (textual.theme.Theme), который сразу
применяется ко всем экранам: фон, панели, рамки, акценты, кнопки и подсветка.
Выбрать тему можно в главном меню (Ctrl+T) или флагом --theme;
выбор запоминается в файле прогресса.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from textual.app import App
from textual.theme import Theme

#: Тема по умолчанию — светлая лавандовая.
DEFAULT_THEME = "m7t-lavender"

#: Все темы курса в порядке показа в меню.
THEMES: List[Dict[str, Any]] = [
    {
        "id": "m7t-lavender",
        "title": "Лаванда",
        "description": "светлая лавандово-фиолетовая (по умолчанию)",
        "aliases": ["lavender", "лаванда", "светло-фиолетовая", "lilac", "сирень"],
        "theme": Theme(
            name="m7t-lavender",
            primary="#7c5cd6",
            secondary="#9a7be0",
            accent="#a855f7",
            warning="#b45309",
            error="#c62828",
            success="#2e7d32",
            foreground="#2a2237",
            background="#faf8ff",
            surface="#ffffff",
            panel="#efe9fb",
            dark=False,
        ),
    },
    {
        "id": "m7t-dark",
        "title": "Тёмная",
        "description": "графит и бирюзовые акценты",
        "aliases": ["dark", "темная", "ночь"],
        "theme": Theme(
            name="m7t-dark",
            primary="#4dd0e1",
            secondary="#7c4dff",
            accent="#ffb300",
            warning="#ffa726",
            error="#ef5350",
            success="#66bb6a",
            foreground="#e6edf3",
            background="#0d1117",
            surface="#161b22",
            panel="#1f2630",
            dark=True,
        ),
    },
    {
        "id": "m7t-light",
        "title": "Светлая",
        "description": "дневной режим для светлых терминалов",
        "aliases": ["light", "светлая", "день"],
        "theme": Theme(
            name="m7t-light",
            primary="#0b6bcb",
            secondary="#6a4bd6",
            accent="#d97706",
            warning="#b45309",
            error="#c62828",
            success="#2e7d32",
            foreground="#1b2430",
            background="#f7f9fc",
            surface="#ffffff",
            panel="#e8eef7",
            dark=False,
        ),
    },
    {
        "id": "m7t-ocean",
        "title": "Океан",
        "description": "глубокий сине-бирюзовый",
        "aliases": ["ocean", "океан", "море"],
        "theme": Theme(
            name="m7t-ocean",
            primary="#22d3ee",
            secondary="#0ea5e9",
            accent="#38bdf8",
            warning="#fbbf24",
            error="#fb7185",
            success="#34d399",
            foreground="#d7f5ff",
            background="#04202e",
            surface="#062b3d",
            panel="#08374d",
            dark=True,
        ),
    },
    {
        "id": "m7t-lime",
        "title": "Лайм",
        "description": "сочный лайм и зелёный",
        # emerald/изумруд — прежнее название темы, оставлено для совместимости
        "aliases": ["lime", "лайм", "зеленая", "emerald", "изумруд", "m7t-emerald"],
        "theme": Theme(
            name="m7t-lime",
            primary="#34d399",
            secondary="#10b981",
            accent="#a3e635",
            warning="#facc15",
            error="#f87171",
            success="#4ade80",
            foreground="#e3fbf1",
            background="#04180f",
            surface="#06251a",
            panel="#0a3324",
            dark=True,
        ),
    },
    {
        "id": "m7t-blue",
        "title": "Синяя",
        "description": "спокойный ночной синий",
        "aliases": ["blue", "синяя", "голубая"],
        "theme": Theme(
            name="m7t-blue",
            primary="#60a5fa",
            secondary="#3b82f6",
            accent="#93c5fd",
            warning="#fbbf24",
            error="#f87171",
            success="#4ade80",
            foreground="#e6efff",
            background="#0a1428",
            surface="#101d38",
            panel="#16264a",
            dark=True,
        ),
    },
    {
        "id": "m7t-orange",
        "title": "Оранжевая",
        "description": "тёплый закатный янтарь",
        "aliases": ["orange", "оранжевая", "янтарь"],
        "theme": Theme(
            name="m7t-orange",
            primary="#fb923c",
            secondary="#f97316",
            accent="#fbbf24",
            warning="#facc15",
            error="#ef4444",
            success="#4ade80",
            foreground="#fff2e6",
            background="#1a0f06",
            surface="#24160b",
            panel="#33200f",
            dark=True,
        ),
    },
    {
        "id": "m7t-violet",
        "title": "Фиолетовая",
        "description": "лаванда и глубокий индиго",
        "aliases": ["violet", "фиолетовая", "сиреневая"],
        "theme": Theme(
            name="m7t-violet",
            primary="#a78bfa",
            secondary="#8b5cf6",
            accent="#c4b5fd",
            warning="#fbbf24",
            error="#fb7185",
            success="#4ade80",
            foreground="#f0e9ff",
            background="#120a24",
            surface="#1a1033",
            panel="#241645",
            dark=True,
        ),
    },
]

#: Быстрый доступ к темам по идентификатору.
THEMES_BY_ID: Dict[str, Dict[str, Any]] = {theme["id"]: theme for theme in THEMES}


def _normalize(name: str) -> str:
    """Привести название темы к сравнимому виду."""
    return name.strip().lower().replace("ё", "е").replace("_", "-")


def resolve_theme(name: Optional[str]) -> Optional[str]:
    """Найти идентификатор темы по id, названию или псевдониму.

    Возвращает None, если тема не найдена.
    """
    if not name:
        return None
    key = _normalize(name)
    for theme in THEMES:
        if key == _normalize(theme["id"]) or key == _normalize(theme["title"]):
            return theme["id"]
        if any(key == _normalize(alias) for alias in theme["aliases"]):
            return theme["id"]
    return None


def theme_title(theme_id: Optional[str]) -> str:
    """Локализованное название темы (или id, если тема неизвестна)."""
    from .i18n import t

    theme = THEMES_BY_ID.get(theme_id or DEFAULT_THEME)
    if theme:
        return (
            t("theme_name_" + theme["id"])
            if _has_translation("theme_name_" + theme["id"])
            else theme["title"]
        )
    return theme_id or THEMES_BY_ID[DEFAULT_THEME]["title"]


def theme_description(theme_id: Optional[str]) -> str:
    """Локализованное описание темы (или исходное, если перевода нет)."""
    from .i18n import t

    theme = THEMES_BY_ID.get(theme_id or DEFAULT_THEME)
    if theme:
        key = "theme_desc_" + str(theme["id"])
        return t(key) if _has_translation(key) else str(theme["description"])
    return ""


def _has_translation(key: str) -> bool:
    """Есть ли ключ в таблице активного языка (без fallback на русский)."""
    from . import i18n

    table = i18n._STRINGS.get(i18n._current_language) or {}
    return key in table


def theme_ids() -> List[str]:
    """Идентификаторы всех доступных тем."""
    return [theme["id"] for theme in THEMES]


def next_theme(theme_id: Optional[str]) -> str:
    """Следующая тема по кругу — для быстрого переключения."""
    ids = theme_ids()
    try:
        index = ids.index(theme_id or DEFAULT_THEME)
    except ValueError:
        return DEFAULT_THEME
    return ids[(index + 1) % len(ids)]


def register_themes(app: App) -> None:
    """Зарегистрировать все темы курса в приложении Textual."""
    for theme in THEMES:
        app.register_theme(theme["theme"])


__all__ = [
    "DEFAULT_THEME",
    "THEMES",
    "THEMES_BY_ID",
    "next_theme",
    "register_themes",
    "resolve_theme",
    "theme_ids",
    "theme_title",
]
