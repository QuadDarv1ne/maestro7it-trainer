"""Тесты тем оформления: реестр, псевдонимы, сохранение выбора, экран выбора."""

import asyncio
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from textual.app import App
from textual.widgets import ListView

from maestro7it_trainer.app import CoachApp, MainMenuScreen
from maestro7it_trainer.i18n import set_language
from maestro7it_trainer.progress import ProgressStore
from maestro7it_trainer.theme_screen import ThemeScreen
from maestro7it_trainer.themes import (
    DEFAULT_THEME,
    THEMES,
    next_theme,
    register_themes,
    resolve_theme,
    theme_description,
    theme_ids,
    theme_title,
)


def test_theme_registry():
    assert len(THEMES) == 8
    assert theme_ids()[0] == DEFAULT_THEME
    titles = [theme["title"] for theme in THEMES]
    assert titles == [
        "Лаванда",
        "Тёмная",
        "Светлая",
        "Океан",
        "Лайм",
        "Синяя",
        "Оранжевая",
        "Фиолетовая",
    ]


def test_default_theme_is_light_lavender():
    """Тема по умолчанию — светлая лавандовая."""
    assert DEFAULT_THEME == "m7t-lavender"
    assert THEMES[0]["theme"].dark is False


def test_resolve_theme_aliases():
    assert resolve_theme("lavender") == "m7t-lavender"
    assert resolve_theme("Лаванда") == "m7t-lavender"
    assert resolve_theme("светло-фиолетовая") == "m7t-lavender"
    assert resolve_theme("dark") == "m7t-dark"
    assert resolve_theme("Светлая") == "m7t-light"
    assert resolve_theme("океан") == "m7t-ocean"
    assert resolve_theme("ЛАЙМ") == "m7t-lime"
    assert resolve_theme("blue") == "m7t-blue"
    assert resolve_theme("оранжевая") == "m7t-orange"
    assert resolve_theme("violet") == "m7t-violet"
    assert resolve_theme("m7t-violet") == "m7t-violet"
    assert resolve_theme("нет такой темы") is None
    assert resolve_theme(None) is None


def test_next_theme_cycles():
    assert next_theme("m7t-dark") == "m7t-light"
    assert next_theme("m7t-violet") == "m7t-lavender"
    assert next_theme("неизвестная") == DEFAULT_THEME


def test_theme_title():
    assert theme_title("m7t-ocean") == "Океан"
    assert theme_title(None) == "Лаванда"


def test_theme_title_localized():
    set_language("en")
    try:
        assert theme_title("m7t-ocean") == "Ocean"
        assert theme_title(None) == "Lavender"
        assert theme_description("m7t-light") == "daylight mode for light terminals"
    finally:
        set_language("ru")


def test_register_themes_in_app():
    app = App()
    register_themes(app)
    for theme_id in theme_ids():
        assert theme_id in app.available_themes


def test_theme_persisted_in_progress():
    tmpdir = tempfile.mkdtemp(prefix="m7t_theme_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    assert store.load_theme() is None
    store.save_theme("m7t-lime")
    assert store.load_theme() == "m7t-lime"
    # прогресс не должен теряться при смене темы
    store.solve("l01t1", 20)
    store.save_theme("m7t-ocean")
    progress = store.load()
    assert progress.theme == "m7t-ocean"
    assert progress.is_solved("l01t1")


async def _theme_scenario() -> dict:
    tmpdir = tempfile.mkdtemp(prefix="m7t_theme_ui_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)
    facts = {}

    async with app.run_test(size=(140, 45)) as pilot:
        await pilot.pause()
        assert isinstance(app.screen, MainMenuScreen)
        facts["initial_theme"] = app.theme

        await pilot.press("ctrl+t")
        await pilot.pause()
        assert isinstance(app.screen, ThemeScreen)
        theme_list = app.screen.query_one("#theme_list", ListView)
        facts["themes_listed"] = len(theme_list.children)

        # предпросмотр: подсветка второй темы меняет тему приложения
        theme_list.focus()
        await pilot.press("down")
        await pilot.pause()
        facts["preview_theme"] = app.theme

        # Enter — применить и сохранить
        await pilot.press("enter")
        await pilot.pause()
        facts["after_apply_screen"] = type(app.screen).__name__
        facts["saved_theme"] = store.load_theme()

        # Esc на экране тем отменяет предпросмотр
        await pilot.press("ctrl+t")
        await pilot.pause()
        await pilot.press("down")
        await pilot.pause()
        preview = app.theme
        await pilot.press("escape")
        await pilot.pause()
        facts["preview_changed"] = preview != facts["saved_theme"]
        facts["theme_after_cancel"] = app.theme

    return facts


def test_theme_screen_flow():
    facts = asyncio.run(_theme_scenario())
    assert facts["initial_theme"] == DEFAULT_THEME
    assert facts["themes_listed"] == 8
    assert facts["preview_theme"] == "m7t-dark"
    assert facts["after_apply_screen"] == "MainMenuScreen"
    assert facts["saved_theme"] == "m7t-dark"
    assert facts["preview_changed"] is True
    assert facts["theme_after_cancel"] == "m7t-dark"


async def _startup_theme_scenario() -> dict:
    tmpdir = tempfile.mkdtemp(prefix="m7t_theme_start_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    store.save_theme("m7t-violet")
    app = CoachApp(store=store, no_update_check=True)
    facts = {}
    async with app.run_test(size=(140, 45)) as pilot:
        await pilot.pause()
        facts["restored_theme"] = app.theme
    return facts


def test_saved_theme_restored_on_start():
    facts = asyncio.run(_startup_theme_scenario())
    assert facts["restored_theme"] == "m7t-violet"


async def _schedule_mode_scenario() -> dict:
    """Сценарий: режим 'по времени' применяется при запуске приложения."""
    tmpdir = tempfile.mkdtemp(prefix="m7t_mode_ui_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    store.save_theme_mode("schedule", "00:00-23:59")  # тёмная всегда
    app = CoachApp(store=store, no_update_check=True)
    facts = {}
    async with app.run_test(size=(140, 45)) as pilot:
        await pilot.pause()
        facts["scheduled_theme"] = app.theme
    return facts


def test_schedule_mode_applied_on_start():
    facts = asyncio.run(_schedule_mode_scenario())
    # Интервал 00:00-23:59 покрывает весь день — тема тёмная
    assert facts["scheduled_theme"] == "m7t-dark"


async def _system_mode_scenario() -> dict:
    """Сценарий: режим 'системная' применяется при запуске приложения."""
    tmpdir = tempfile.mkdtemp(prefix="m7t_sys_ui_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    store.save_theme_mode("system")
    app = CoachApp(store=store, no_update_check=True)
    facts = {}
    async with app.run_test(size=(140, 45)) as pilot:
        await pilot.pause()
        facts["system_theme"] = app.theme
    return facts


def test_system_mode_applied_on_start():
    facts = asyncio.run(_system_mode_scenario())
    assert facts["system_theme"] in ("m7t-dark", "m7t-light")


async def _theme_screen_mode_buttons_scenario() -> dict:
    """Сценарий: кнопки режима темы на экране Ctrl+T работают."""
    tmpdir = tempfile.mkdtemp(prefix="m7t_btn_ui_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)
    facts = {}
    async with app.run_test(size=(140, 45)) as pilot:
        await pilot.pause()
        await pilot.press("ctrl+t")
        await pilot.pause()
        from textual.widgets import Button

        assert isinstance(app.screen, ThemeScreen)

        # Нажатие "Системная" сохраняет режим и применяет системную тему
        await pilot.click("#mode_system")
        await pilot.pause()
        facts["mode_after_click"] = store.load_theme_mode()
        facts["theme_after_system"] = app.theme

        # Кнопка активного режима подсвечена зелёным.
        # после нажатия экран перестраивает заголовок; даём event loop время,
        # чтобы обновление кнопки дошло до DOM (иначе гонка в полном прогоне)
        await pilot.pause(0.2)
        system_button = app.screen.query_one("#mode_system", Button)
        facts["system_variant"] = system_button.variant

        # Нажатие "По времени" переключает режим
        await pilot.click("#mode_schedule")
        await pilot.pause()
        facts["mode_after_schedule"] = store.load_theme_mode()

        # "Ручная" возвращает ручной режим
        await pilot.click("#mode_manual")
        await pilot.pause()
        facts["mode_after_manual"] = store.load_theme_mode()
    return facts


def test_theme_screen_mode_buttons():
    facts = asyncio.run(_theme_screen_mode_buttons_scenario())
    assert facts["mode_after_click"] == "system"
    assert facts["theme_after_system"] in ("m7t-dark", "m7t-light")
    assert facts["system_variant"] == "success"
    assert facts["mode_after_schedule"] == "schedule"
    assert facts["mode_after_manual"] == "manual"
