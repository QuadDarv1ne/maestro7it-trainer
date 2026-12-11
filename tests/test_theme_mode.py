"""Тесты режимов темы: системная тема, расписание, хранение в прогрессе."""

import os
import sys
import tempfile
from datetime import datetime, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.progress import ProgressStore
from maestro7it_trainer.theme_mode import (
    DARK_THEME_ID,
    LIGHT_THEME_ID,
    MODE_MANUAL,
    MODE_SCHEDULE,
    MODE_SYSTEM,
    THEME_MODES,
    _gnome_color_scheme_theme,
    _gnome_gtk_theme,
    _kde_color_scheme_theme,
    detect_system_theme,
    format_schedule,
    is_dark_time,
    parse_schedule,
    parse_time,
    theme_for_time,
)


# ------------------------------------------------------------- парсинг
def test_parse_time():
    assert parse_time("19:00") == time(19, 0)
    assert parse_time("7:30") == time(7, 30)
    assert parse_time("23:59") == time(23, 59)
    assert parse_time("24:00") is None
    assert parse_time("19:60") is None
    assert parse_time("abc") is None
    assert parse_time("") is None


def test_parse_schedule():
    assert parse_schedule("19:00-07:00") == (time(19, 0), time(7, 0))
    assert parse_schedule("08:00-22:30") == (time(8, 0), time(22, 30))
    assert parse_schedule("19:00") is None
    assert parse_schedule("19:00-") is None
    assert parse_schedule("-07:00") is None
    assert parse_schedule("25:00-07:00") is None
    assert parse_schedule("") is None


def test_format_schedule():
    assert format_schedule(time(19, 0), time(7, 0)) == "19:00-07:00"
    assert format_schedule(time(8, 5), time(22, 30)) == "08:05-22:30"


# ----------------------------------------------------------- расписание
def test_is_dark_time_default_interval():
    # Интервал 19:00-07:00 пересекает полночь, включительно слева
    dark_from, dark_to = time(19, 0), time(7, 0)
    assert is_dark_time(datetime(2026, 12, 6, 22, 0), dark_from, dark_to)
    assert is_dark_time(datetime(2026, 12, 6, 3, 0), dark_from, dark_to)
    assert is_dark_time(datetime(2026, 12, 6, 19, 0), dark_from, dark_to)
    assert is_dark_time(datetime(2026, 12, 6, 6, 59), dark_from, dark_to)
    assert not is_dark_time(datetime(2026, 12, 6, 18, 59), dark_from, dark_to)
    assert not is_dark_time(datetime(2026, 12, 6, 7, 0), dark_from, dark_to)
    assert not is_dark_time(datetime(2026, 12, 6, 12, 0), dark_from, dark_to)


def test_is_dark_time_same_bounds():
    # Начало == конец — интервал пуст, тёмной темы нет
    assert not is_dark_time(datetime(2026, 12, 6, 22, 0), time(19, 0), time(19, 0))


def test_theme_for_time():
    assert theme_for_time(datetime(2026, 12, 6, 22, 0)) == DARK_THEME_ID
    assert theme_for_time(datetime(2026, 12, 6, 5, 0)) == DARK_THEME_ID
    assert theme_for_time(datetime(2026, 12, 6, 12, 0)) == LIGHT_THEME_ID
    # Свое расписание: тёмная 20:00-08:00
    assert theme_for_time(datetime(2026, 12, 6, 20, 30), time(20, 0), time(8, 0)) == DARK_THEME_ID
    assert theme_for_time(datetime(2026, 12, 6, 9, 0), time(20, 0), time(8, 0)) == LIGHT_THEME_ID


# ------------------------------------------------------- системная тема
def test_detect_system_theme_returns_valid_id():
    assert detect_system_theme() in (DARK_THEME_ID, LIGHT_THEME_ID)


def test_gnome_color_scheme_prefers():
    assert _gnome_color_scheme_theme("'prefer-dark'") == DARK_THEME_ID
    assert _gnome_color_scheme_theme("'prefer-light'") == LIGHT_THEME_ID
    assert _gnome_color_scheme_theme("'default'") is None


def test_gnome_gtk_theme_names():
    assert _gnome_gtk_theme("'Adwaita-dark'") == DARK_THEME_ID
    assert _gnome_gtk_theme("'Adwaita'") is None
    assert _gnome_gtk_theme("'Yaru-light'") == LIGHT_THEME_ID


def test_kde_color_scheme_names():
    assert _kde_color_scheme_theme("BreezeLight") == LIGHT_THEME_ID
    assert _kde_color_scheme_theme("BreezeDark") == DARK_THEME_ID


# ------------------------------------------------------------- прогресс
def _tmp_store() -> ProgressStore:
    tmpdir = tempfile.mkdtemp(prefix="m7t_mode_")
    return ProgressStore(path=os.path.join(tmpdir, "progress.json"))


def test_theme_mode_defaults():
    store = _tmp_store()
    assert store.load_theme_mode() == MODE_MANUAL
    progress = store.load()
    assert progress.theme_mode == MODE_MANUAL
    assert progress.theme_schedule_times == (time(19, 0), time(7, 0))


def test_theme_mode_persisted():
    store = _tmp_store()
    store.save_theme_mode(MODE_SYSTEM)
    assert store.load_theme_mode() == MODE_SYSTEM

    store.save_theme_mode(MODE_SCHEDULE, "20:30-08:15")
    assert store.load_theme_mode() == MODE_SCHEDULE
    progress = store.load()
    assert progress.theme_schedule == "20:30-08:15"
    assert progress.theme_schedule_times == (time(20, 30), time(8, 15))

    # XP и решённые задачи не теряются при смене режима
    store.solve("l01t1", 20)
    store.save_theme_mode(MODE_SYSTEM)
    progress = store.load()
    assert progress.theme_mode == MODE_SYSTEM
    assert progress.is_solved("l01t1")


def test_theme_mode_schedule_empty_string_keeps_default():
    store = _tmp_store()
    store.save_theme_mode(MODE_SCHEDULE, "21:00-09:00")
    # Пустое расписание не стирает сохранённое
    store.save_theme_mode(MODE_SCHEDULE, "")
    progress = store.load()
    assert progress.theme_schedule == "21:00-09:00"


def test_broken_schedule_falls_back_to_default():
    store = _tmp_store()
    progress = store.load()
    progress.theme_schedule = "непонятно"
    assert progress.theme_schedule_times == (time(19, 0), time(7, 0))


def test_old_progress_without_theme_mode_loads():
    # Прогресс старой версии без полей theme_mode/theme_schedule
    tmpdir = tempfile.mkdtemp(prefix="m7t_old_")
    path = os.path.join(tmpdir, "progress.json")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write('{"xp": 150, "solved": {"l01t1": "2026-12-05"}}')
    store = ProgressStore(path=path)
    progress = store.load()
    assert progress.theme_mode == MODE_MANUAL
    assert progress.theme_schedule is None
    assert progress.xp == 150
    assert progress.is_solved("l01t1")


def test_theme_modes_constant():
    assert MODE_MANUAL in THEME_MODES
    assert MODE_SYSTEM in THEME_MODES
    assert MODE_SCHEDULE in THEME_MODES
