"""Тесты тем оформления: реестр, псевдонимы, сохранение выбора, экран выбора."""

import asyncio
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.app import CoachApp, MainMenuScreen
from maestro7it_trainer.progress import ProgressStore
from maestro7it_trainer.theme_screen import ThemeScreen
from maestro7it_trainer.themes import (
    DEFAULT_THEME,
    THEMES,
    next_theme,
    register_themes,
    resolve_theme,
    theme_ids,
    theme_title,
)
from textual.app import App
from textual.widgets import ListView


def test_theme_registry():
    assert len(THEMES) == 7
    assert theme_ids()[0] == DEFAULT_THEME
    titles = [theme["title"] for theme in THEMES]
    assert titles == [
        "Тёмная",
        "Светлая",
        "Океан",
        "Изумруд",
        "Синяя",
        "Оранжевая",
        "Фиолетовая",
    ]


def test_resolve_theme_aliases():
    assert resolve_theme("dark") == "m7t-dark"
    assert resolve_theme("Светлая") == "m7t-light"
    assert resolve_theme("океан") == "m7t-ocean"
    assert resolve_theme("ИЗУМРУД") == "m7t-emerald"
    assert resolve_theme("blue") == "m7t-blue"
    assert resolve_theme("оранжевая") == "m7t-orange"
    assert resolve_theme("violet") == "m7t-violet"
    assert resolve_theme("m7t-violet") == "m7t-violet"
    assert resolve_theme("нет такой темы") is None
    assert resolve_theme(None) is None


def test_next_theme_cycles():
    assert next_theme("m7t-dark") == "m7t-light"
    assert next_theme("m7t-violet") == "m7t-dark"
    assert next_theme("неизвестная") == DEFAULT_THEME


def test_theme_title():
    assert theme_title("m7t-ocean") == "Океан"
    assert theme_title(None) == "Тёмная"


def test_register_themes_in_app():
    app = App()
    register_themes(app)
    for theme_id in theme_ids():
        assert theme_id in app.available_themes


def test_theme_persisted_in_progress():
    tmpdir = tempfile.mkdtemp(prefix="m7t_theme_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    assert store.load_theme() is None
    store.save_theme("m7t-emerald")
    assert store.load_theme() == "m7t-emerald"
    # прогресс не должен теряться при смене темы
    store.solve("l01t1", 20)
    store.save_theme("m7t-ocean")
    progress = store.load()
    assert progress.theme == "m7t-ocean"
    assert progress.is_solved("l01t1")


async def _theme_scenario() -> dict:
    tmpdir = tempfile.mkdtemp(prefix="m7t_theme_ui_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store)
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
    assert facts["themes_listed"] == 7
    assert facts["preview_theme"] == "m7t-light"
    assert facts["after_apply_screen"] == "MainMenuScreen"
    assert facts["saved_theme"] == "m7t-light"
    assert facts["preview_changed"] is True
    assert facts["theme_after_cancel"] == "m7t-light"


async def _startup_theme_scenario() -> dict:
    tmpdir = tempfile.mkdtemp(prefix="m7t_theme_start_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    store.save_theme("m7t-violet")
    app = CoachApp(store=store)
    facts = {}
    async with app.run_test(size=(140, 45)) as pilot:
        await pilot.pause()
        facts["restored_theme"] = app.theme
    return facts


def test_saved_theme_restored_on_start():
    facts = asyncio.run(_startup_theme_scenario())
    assert facts["restored_theme"] == "m7t-violet"
