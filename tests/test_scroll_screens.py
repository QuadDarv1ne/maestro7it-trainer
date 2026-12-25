"""Прокрутка длинного текста на экранах справки и библиотек."""

import asyncio
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from textual.containers import VerticalScroll

from maestro7it_trainer.app import CoachApp
from maestro7it_trainer.extra_screens import CheatSheetScreen, HelpScreen, LibraryReferenceScreen
from maestro7it_trainer.progress import ProgressStore


def test_help_and_reference_screens_use_vertical_scroll():
    tmpdir = tempfile.mkdtemp(prefix="m7t_scroll_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _run() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            app.push_screen(HelpScreen())
            await pilot.pause()
            assert isinstance(app.screen, HelpScreen)
            assert app.screen.query_one("#help_scroll", VerticalScroll)
            app.pop_screen()
            await pilot.pause()
            app.push_screen(LibraryReferenceScreen())
            await pilot.pause()
            assert isinstance(app.screen, LibraryReferenceScreen)
            assert app.screen.query_one("#libref_scroll", VerticalScroll)
            app.pop_screen()
            await pilot.pause()
            app.push_screen(CheatSheetScreen())
            await pilot.pause()
            assert isinstance(app.screen, CheatSheetScreen)
            assert app.screen.query_one("#cheat_scroll", VerticalScroll)

    asyncio.run(_run())
