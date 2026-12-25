"""Короткие headless smoke-тесты навигации Textual (регрессии экранов)."""

import asyncio
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from nav_helpers import open_lesson_from_menu
from textual.widgets import Button, ListView, Static

from maestro7it_trainer.app import CoachApp, MainMenuScreen
from maestro7it_trainer.content import LESSONS
from maestro7it_trainer.extra_screens import HelpScreen, LibraryReferenceScreen
from maestro7it_trainer.progress import ProgressStore
from maestro7it_trainer.screens import LessonScreen, TaskScreen
from maestro7it_trainer.theme_screen import ThemeScreen
from maestro7it_trainer.ui_widgets import NonWrappingListView


async def _open_bonus_l41(pilot, app) -> None:
    assert isinstance(app.screen, MainMenuScreen)
    lesson_list = app.screen.query_one("#lesson_list", ListView)
    lesson_list.focus()
    # index 0 — «Продолжить», l41 — LESSONS[40]
    for _ in range(41):
        await pilot.press("down")
    await pilot.press("enter")
    await pilot.pause()
    assert isinstance(app.screen, LessonScreen)
    assert app.screen.lesson["id"] == "l41"


def test_smoke_list_navigation_stops_at_boundaries():
    tmpdir = tempfile.mkdtemp(prefix="m7t_smoke_bounds_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _run() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            lesson_list = app.screen.query_one("#lesson_list", NonWrappingListView)
            lesson_list.focus()
            lesson_list.index = 0
            await pilot.press("up")
            await pilot.pause()
            assert lesson_list.index == 0

            lesson_list.index = len(lesson_list.children) - 1
            await pilot.press("down")
            await pilot.pause()
            assert lesson_list.index == len(lesson_list.children) - 1

            await pilot.press("down")
            await pilot.pause()
            assert lesson_list.index == len(lesson_list.children) - 1

    asyncio.run(_run())


def test_smoke_help_and_theme_screens():
    tmpdir = tempfile.mkdtemp(prefix="m7t_smoke_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _run() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            assert isinstance(app.screen, MainMenuScreen)
            await pilot.press("f1")
            await pilot.pause()
            assert isinstance(app.screen, HelpScreen)
            help_keys = app.screen.query_one("#help_keys", Static)
            help_text = str(help_keys.render())
            assert "--radio" in help_text
            assert "--export" in help_text
            await pilot.press("escape")
            await pilot.pause()
            assert isinstance(app.screen, MainMenuScreen)

            await pilot.press("ctrl+t")
            await pilot.pause()
            assert isinstance(app.screen, ThemeScreen)
            await pilot.press("escape")
            await pilot.pause()
            assert isinstance(app.screen, MainMenuScreen)

    asyncio.run(_run())


def test_smoke_menu_lesson_task_and_back():
    tmpdir = tempfile.mkdtemp(prefix="m7t_smoke_nav_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _run() -> None:
        async with app.run_test(size=(140, 45)) as pilot:
            await pilot.pause()
            await open_lesson_from_menu(pilot)
            await pilot.pause()
            assert isinstance(app.screen, LessonScreen)
            assert app.screen.lesson["id"] == LESSONS[0]["id"]

            await pilot.press("enter")
            await pilot.pause()
            assert isinstance(app.screen, TaskScreen)

            await pilot.press("escape")
            await pilot.pause()
            assert isinstance(app.screen, LessonScreen)

            await pilot.press("escape")
            await pilot.pause()
            assert isinstance(app.screen, MainMenuScreen)


def test_smoke_task_previous_next_navigation():
    tmpdir = tempfile.mkdtemp(prefix="m7t_smoke_task_nav_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _run() -> None:
        async with app.run_test(size=(140, 45)) as pilot:
            await pilot.pause()
            app.push_screen(LessonScreen(store, 0))
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            assert isinstance(app.screen, TaskScreen)

            previous = app.screen.query_one("#btn_previous", Button)
            assert previous.disabled
            assert "Alt+←" in str(previous.tooltip)
            assert app.screen.current_task["id"] == "l01t1"

            await pilot.press("alt+right")
            await pilot.pause()
            assert app.screen.current_task["id"] == "l01t2"
            assert not app.screen.query_one("#btn_previous", Button).disabled

            await pilot.press("alt+left")
            await pilot.pause()
            assert app.screen.current_task["id"] == "l01t1"
            assert app.screen.query_one("#btn_previous", Button).disabled

    asyncio.run(_run())


def test_smoke_library_reference_from_menu():
    tmpdir = tempfile.mkdtemp(prefix="m7t_smoke_lib_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _run() -> None:
        async with app.run_test(size=(120, 45)) as pilot:
            await pilot.pause()
            lesson_list = app.screen.query_one("#lesson_list", ListView)
            lesson_list.focus()
            lib_index = next(
                index
                for index, child in enumerate(lesson_list.children)
                if getattr(child, "is_libraries", False)
            )
            lesson_list.index = lib_index
            await pilot.press("enter")
            await pilot.pause()
            assert isinstance(app.screen, LibraryReferenceScreen)
            assert app.screen.query_one("#libref_scroll")

    asyncio.run(_run())


def test_smoke_bonus_lesson_l41_unlocked():
    tmpdir = tempfile.mkdtemp(prefix="m7t_smoke_l41_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _run() -> None:
        async with app.run_test(size=(120, 50)) as pilot:
            await pilot.pause()
            await _open_bonus_l41(pilot, app)
            await pilot.press("enter")
            await pilot.pause()
            assert isinstance(app.screen, TaskScreen)
            assert app.screen.current_task["id"] == "l41t1"

    asyncio.run(_run())
