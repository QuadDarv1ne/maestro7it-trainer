"""Тесты редактора кода с автодополнением (CompletionEditor).

Чистые функции проверяются напрямую; UI-часть (появление списка,
вставка по Tab) — через headless-запуск тренажёра (textual run_test).
"""

import asyncio
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from textual.widgets import TextArea

from maestro7it_trainer.app import CoachApp
from maestro7it_trainer.editor import (
    Completion,
    CompletionEditor,
    _candidates,
    _word_before_cursor,
)
from maestro7it_trainer.progress import ProgressStore
from maestro7it_trainer.screens import TaskScreen


# ------------------------------------------------------------ чистые функции
def test_candidates_keywords():
    inserts = [c.insert for c in _candidates("pri")]
    assert inserts == ["print"]
    assert "def" in [c.insert for c in _candidates("def")]
    assert "for" in [c.insert for c in _candidates("f")]


def test_candidates_builtins_prefix_match():
    inserts = [c.insert for c in _candidates("so")]
    assert "sorted" in inserts
    assert "sort" in inserts
    # Совпадения с начала слова идут первыми, затем по алфавиту
    assert inserts == sorted(inserts, key=lambda s: (not s.startswith("so"), s.lower()))


def test_candidates_dot_member():
    assert [c.insert for c in _candidates("text.up")] == ["text.upper"]
    math_items = [c.insert for c in _candidates("math.")]
    assert "math.sqrt" in math_items
    assert "math.pi" in math_items
    random_items = [c.insert for c in _candidates("random.")]
    assert "random.randint" in random_items


def test_candidates_limit():
    # Короткий префикс даёт много совпадений — список всегда ограничен
    assert len(_candidates("s")) <= 12


def test_candidates_unknown_prefix():
    assert _candidates("zzzz") == []


def test_word_before_cursor():
    assert _word_before_cursor("x = so", 0, 6) == "so"
    assert _word_before_cursor("text.up", 0, 7) == "text.up"
    # Курсор сразу после имени
    assert _word_before_cursor("print()", 0, 5) == "print"
    # Курсор после открывающей скобки — слова нет
    assert _word_before_cursor("print(", 0, 6) == ""
    assert _word_before_cursor("", 0, 0) == ""
    assert _word_before_cursor("a = 1", 0, 1) == "a"


def test_completion_dataclass():
    c = Completion(insert="print", hint="print(...) — вывод")
    assert c.insert == "print"


# ---------------------------------------------------------------- UI-часть
def _run_headless(scenario) -> None:
    """Запустить headless-сценарий: CoachApp с временным хранилищем."""
    tmpdir = tempfile.mkdtemp(prefix="m7t_editor_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store)
    asyncio.run(scenario(app))


async def _open_task_editor(app: CoachApp) -> "tuple":
    """Открыть экран первой задачи; вернуть (pilot, editor)."""
    async with app.run_test(size=(150, 45)) as pilot:
        await pilot.pause()
        await pilot.press("enter")
        await pilot.pause()
        await pilot.press("enter")
        await pilot.pause()
        assert isinstance(app.screen, TaskScreen)
        editor = app.screen.query_one("#code", CompletionEditor)
        editor.focus()
        await pilot.pause()
        return pilot, editor


def test_editor_is_completion_editor():
    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            assert isinstance(app.screen, TaskScreen)
            editor = app.screen.query_one("#code", CompletionEditor)
            assert isinstance(editor, TextArea)
            assert editor._dropdown is not None

    _run_headless(scenario)


def test_typing_opens_dropdown_and_tab_inserts():
    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.text = ""
            editor.focus()
            await pilot.pause()

            for ch in "pri":
                await pilot.press(ch)
            await pilot.pause()

            assert editor._dropdown.is_open
            assert editor._dropdown.current is not None
            assert editor._dropdown.current.insert == "print"

            await pilot.press("tab")
            await pilot.pause()
            assert editor.text == "print"
            assert not editor._dropdown.is_open

    _run_headless(scenario)


def test_escape_closes_dropdown():
    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.text = ""
            editor.focus()
            await pilot.pause()

            for ch in "prin":
                await pilot.press(ch)
            await pilot.pause()
            assert editor._dropdown.is_open

            await pilot.press("escape")
            await pilot.pause()
            assert not editor._dropdown.is_open
            # Текст не изменился
            assert editor.text == "prin"

    _run_headless(scenario)


def test_no_dropdown_for_short_word():
    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.focus()
            await pilot.pause()

            await pilot.press("x")
            await pilot.pause()
            assert not editor._dropdown.is_open

    _run_headless(scenario)


def test_unknown_word_no_dropdown():
    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.focus()
            await pilot.pause()

            for ch in "zzzz":
                await pilot.press(ch)
            await pilot.pause()
            assert not editor._dropdown.is_open

    _run_headless(scenario)
