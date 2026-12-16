"""Сторонние пакеты для экспериментов в редакторе (урок мониторинга и др.).

Автопроверка задач по-прежнему не зависит от установленных библиотек;
здесь только подсказки pip и диагностика для ученика.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import importlib.util
import sys
from dataclasses import dataclass
from typing import Iterator

__all__ = [
    "OPTIONAL_PACKAGES",
    "OptionalPackage",
    "is_module_available",
    "iter_optional_package_status",
    "pip_install_command",
    "pip_spec_for_module",
    "student_python_executable",
]


@dataclass(frozen=True, slots=True)
class OptionalPackage:
    """Импортируемое имя модуля и аргумент для ``pip install``."""

    module: str
    pip_spec: str


# Имя import может отличаться от имени на PyPI (pynvml → nvidia-ml-py).
OPTIONAL_PACKAGES: tuple[OptionalPackage, ...] = (
    OptionalPackage("psutil", "maestro7it-trainer[monitoring]"),
    OptionalPackage("pynvml", "maestro7it-trainer[gpu]"),
    OptionalPackage("tree_sitter", "maestro7it-trainer[syntax]"),
)


def student_python_executable() -> str:
    """Интерпретатор, в котором выполняется код ученика."""
    return sys.executable


def pip_spec_for_module(top_level_module: str) -> str:
    """Строка для ``pip install`` по верхнему имени модуля."""
    for pkg in OPTIONAL_PACKAGES:
        if pkg.module == top_level_module:
            return pkg.pip_spec
    return top_level_module


def pip_install_command(top_level_module: str) -> str:
    """Команда pip для установки в тот же Python, что и тренажёр."""
    return f'"{sys.executable}" -m pip install {pip_spec_for_module(top_level_module)}'


def is_module_available(module: str) -> bool:
    """Есть ли модуль в site-packages этого интерпретатора."""
    try:
        return importlib.util.find_spec(module) is not None
    except (ModuleNotFoundError, ValueError, ImportError):
        return False


def iter_optional_package_status() -> Iterator[tuple[OptionalPackage, bool]]:
    """Пары (описание пакета, установлен ли модуль)."""
    for pkg in OPTIONAL_PACKAGES:
        yield pkg, is_module_available(pkg.module)
