"""Сохранение кода ученика из редактора в файл.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import os
from pathlib import Path

from .progress import default_data_dir, ensure_private_dir, secure_file_permissions

EXPORT_SUBDIR = "exports"


def export_directory() -> Path:
    """Каталог для ``.py``-файлов (``M7T_EXPORT_DIR`` или ``M7T_HOME``/данные)."""
    override = os.environ.get("M7T_EXPORT_DIR")
    if override:
        root = Path(override)
    else:
        root = Path(default_data_dir())
    return root / EXPORT_SUBDIR


def export_task_code(task_id: str, code: str, *, title: str = "") -> Path:
    """Записать код в ``exports/<task_id>.py``; вернуть путь к файлу."""
    directory = export_directory()
    ensure_private_dir(str(directory))
    path = directory / f"{task_id}.py"
    header = f"# Maestro7IT Code Coach — {task_id}"
    if title:
        header += f" — {title}"
    header += "\n\n"
    path.write_text(header + code.rstrip() + "\n", encoding="utf-8")
    secure_file_permissions(str(path))
    return path
