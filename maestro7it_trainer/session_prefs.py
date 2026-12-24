"""Настройки сессии: колокол, режим экзамена (флаги и прогресс).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import os

from .progress import ProgressStore


def _env_truthy(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in ("1", "true", "yes", "on")


def success_bell_enabled(store: ProgressStore) -> bool:
    """Системный bell после успешной проверки."""
    if _env_truthy("M7T_BELL"):
        return True
    try:
        return bool(store.load().success_bell)
    except OSError:
        return False
