"""Проверка сравнения версий и флагов PyPI update check."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.update_check import (
    is_newer_version,
    should_check_today,
    update_checks_disabled,
    version_tuple,
)


def test_version_tuple():
    assert version_tuple("1.7.10") == (1, 7, 10)
    assert version_tuple("2.0.0rc1") == (2, 0, 0)


def test_is_newer_version():
    assert is_newer_version("1.8.0", "1.7.10")
    assert not is_newer_version("1.7.10", "1.7.10")
    assert not is_newer_version("1.7.9", "1.7.10")


def test_should_check_today():
    assert should_check_today(None)
    assert should_check_today("")
    from datetime import date

    assert not should_check_today(date.today().isoformat())


def test_update_checks_disabled(monkeypatch):
    monkeypatch.delenv("M7T_NO_UPDATE_CHECK", raising=False)
    assert not update_checks_disabled()
    monkeypatch.setenv("M7T_NO_UPDATE_CHECK", "1")
    assert update_checks_disabled()
