"""Проверки для экспериментальной PyInstaller-сборки."""

from __future__ import annotations

import importlib
from pathlib import Path


def test_build_scripts_exist():
    root = Path(__file__).resolve().parents[1]
    assert (root / "scripts" / "build_onefile.ps1").is_file()
    assert (root / "scripts" / "build_onefile.sh").is_file()
    assert (root / "scripts" / "build_nuitka.ps1").is_file()
    assert (root / "scripts" / "build_nuitka.sh").is_file()


def test_pyinstaller_hidden_import_modules():
    modules = [
        "maestro7it_trainer.content.en",
        "maestro7it_trainer.content.zh_a",
        "maestro7it_trainer.content.zh_b",
        "maestro7it_trainer.content.zh_c",
        "maestro7it_trainer.content.zh_d",
    ]
    for name in modules:
        importlib.import_module(name)
