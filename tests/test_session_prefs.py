"""Настройки сессии: колокол успеха."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.progress import Progress, ProgressStore
from maestro7it_trainer.session_prefs import success_bell_enabled


def test_success_bell_from_env(monkeypatch, tmp_path: Path):
    store = ProgressStore(str(tmp_path / "progress.json"))
    monkeypatch.setenv("M7T_BELL", "1")
    assert success_bell_enabled(store) is True


def test_success_bell_from_progress(tmp_path: Path, monkeypatch):
    monkeypatch.delenv("M7T_BELL", raising=False)
    store = ProgressStore(str(tmp_path / "progress.json"))
    store.save(Progress(success_bell=True))
    assert success_bell_enabled(store) is True
