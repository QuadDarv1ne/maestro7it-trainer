"""Путь повторения после 100 % core-курса: подборка задач из разных модулей.

Список по умолчанию зашит в код; преподаватель может положить
``repetition_path.json`` в каталог данных (``M7T_HOME``) с ключом
``task_ids``: массив идентификаторов задач.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import json
import os
from typing import List, Optional, Tuple

from .content import BONUS_TASK_IDS, course_completed, task_location
from .progress import Progress, ProgressStore, default_data_dir

#: Curated-путь: разные модули, без бонусных l41/l42.
DEFAULT_REPETITION_PATH: Tuple[str, ...] = (
    "l01t1",
    "l05t3",
    "l08t2",
    "l12t3",
    "l16t2",
    "l19t3",
    "l22t2",
    "l26t1",
    "l29t2",
    "l31t3",
    "l32t3",
    "l34t3",
    "l35t2",
    "l38t2",
    "l40t4",
)

_CONFIG_NAME = "repetition_path.json"


def _config_path() -> str:
    return os.path.join(default_data_dir(), _CONFIG_NAME)


def _filter_path_ids(task_ids: List[str]) -> List[str]:
    """Оставить только существующие core-задачи без дубликатов."""
    from .content import task_by_id

    seen: set[str] = set()
    out: List[str] = []
    for task_id in task_ids:
        if not isinstance(task_id, str) or task_id in seen:
            continue
        if task_id in BONUS_TASK_IDS or task_by_id(task_id) is None:
            continue
        seen.add(task_id)
        out.append(task_id)
    return out


def load_path_task_ids() -> List[str]:
    """Идентификаторы задач пути: из JSON в данных или встроенный список."""
    path = _config_path()
    try:
        with open(path, encoding="utf-8") as fh:
            raw = json.load(fh)
    except (OSError, ValueError, TypeError):
        return list(DEFAULT_REPETITION_PATH)
    if not isinstance(raw, dict):
        return list(DEFAULT_REPETITION_PATH)
    ids = raw.get("task_ids")
    if not isinstance(ids, list):
        return list(DEFAULT_REPETITION_PATH)
    filtered = _filter_path_ids([str(item) for item in ids])
    return filtered or list(DEFAULT_REPETITION_PATH)


def path_available(solved_ids: List[str]) -> bool:
    """Путь предлагается только после прохождения основного курса."""
    return course_completed(solved_ids)


def path_progress_label(index: int, total: int) -> str:
    """Текст «3/15» для меню (1-based прогресс по индексу)."""
    shown = min(index + 1, total) if total else 0
    return f"{shown}/{total}"


def current_path_task_id(progress: Progress) -> Optional[str]:
    """Задача пути по текущему индексу или ``None``, если круг завершён."""
    ids = load_path_task_ids()
    if not ids:
        return None
    idx = int(progress.repetition_path_index) % len(ids)
    return ids[idx]


def path_location(progress: Progress) -> Optional[Tuple[int, int]]:
    """Индексы урока/задачи для пункта меню «Путь повторения»."""
    task_id = current_path_task_id(progress)
    if task_id is None:
        return None
    return task_location(task_id)


def advance_repetition_path(store: ProgressStore, task_id: str) -> None:
    """После успешного повторного решения задачи пути сдвинуть индекс."""
    progress = store.load()
    solved = list(progress.solved.keys())
    if not path_available(solved):
        return
    ids = load_path_task_ids()
    if not ids:
        return
    idx = int(progress.repetition_path_index) % len(ids)
    if task_id != ids[idx]:
        return
    progress.repetition_path_index = (idx + 1) % len(ids)
    store.save(progress)


__all__ = [
    "DEFAULT_REPETITION_PATH",
    "advance_repetition_path",
    "current_path_task_id",
    "load_path_task_ids",
    "path_available",
    "path_location",
    "path_progress_label",
]
