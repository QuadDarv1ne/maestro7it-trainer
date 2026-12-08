"""Отображение сложности задач звёздами.

Сложность выводится из XP задачи: 20 XP — ★ (простая), 30 XP — ★★
(средняя), 40 XP — ★★★ (сложная). Используется в TUI (список задач
и заголовок экрана задачи) и в CLI.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any, Dict, Optional

#: Соответствие XP задачи и числа звёзд сложности (1-3).
XP_STARS: Dict[int, int] = {
    20: 1,
    30: 2,
    40: 3,
}


def difficulty_stars(task: Dict[str, Any]) -> str:
    """Строка звёзд сложности задачи ("★", "★★", "★★★").

    Для неизвестного XP возвращается средний уровень ("★★").
    """
    stars = XP_STARS.get(int(task.get("xp", 30)), 2)
    return "★" * stars


def difficulty_level(task: Dict[str, Any]) -> Optional[int]:
    """Число звёзд сложности задачи (1-3) или None для неизвестного XP."""
    return XP_STARS.get(int(task.get("xp", 0)))


__all__ = ["XP_STARS", "difficulty_level", "difficulty_stars"]
