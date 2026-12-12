"""Тесты на ограничение длины сессии (MAX_SESSION_SECONDS)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.progress import MAX_SESSION_SECONDS, ProgressStore


def test_add_time_spent_normal_session(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.add_time_spent(600)
    assert store.load().time_spent_seconds == 600


def test_add_time_spent_rejects_oversized_session(tmp_path):
    """Регрессия: сессия 'в 29 тысяч лет' (сон ОС/простой на ночь) не пишется."""
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.add_time_spent(MAX_SESSION_SECONDS + 1)
    assert store.load().time_spent_seconds == 0
    store.add_time_spent(10**12)
    assert store.load().time_spent_seconds == 0


def test_add_time_spent_accepts_long_legit_session(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.add_time_spent(MAX_SESSION_SECONDS)  # ровно 4 часа — граница
    assert store.load().time_spent_seconds == MAX_SESSION_SECONDS


def test_add_time_spent_ignores_non_positive(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.add_time_spent(0)
    store.add_time_spent(-5)
    assert store.load().time_spent_seconds == 0


def test_load_clamps_absurd_total(tmp_path):
    """Уже записанные «тысячи лет» подрезаются при чтении и сохраняются."""
    path = tmp_path / "progress.json"
    path.write_text('{"xp": 10, "time_spent_seconds": 100000000000}', encoding="utf-8")
    store = ProgressStore(path=str(path))
    from maestro7it_trainer.progress import MAX_TOTAL_SECONDS

    assert store.load().time_spent_seconds == MAX_TOTAL_SECONDS
    assert store.load().xp == 10
    raw = path.read_text(encoding="utf-8")
    assert str(MAX_TOTAL_SECONDS) in raw
