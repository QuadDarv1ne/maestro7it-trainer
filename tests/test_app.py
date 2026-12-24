"""Headless-тест интерфейса: навигация, проверка задач, XP, разблокировка.

Тренажёр запускается без реального терминала (textual run_test) и
управляется программно через Pilot.
"""

import asyncio
import os
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from nav_helpers import open_first_task_from_menu, open_lesson_from_menu
from textual.widgets import ListView, RichLog, Static, TextArea

from maestro7it_trainer.app import CoachApp, MainMenuScreen
from maestro7it_trainer.content import LESSONS
from maestro7it_trainer.progress import ProgressStore
from maestro7it_trainer.screens import LessonScreen, TaskScreen


async def _scenario() -> dict:
    tmpdir = tempfile.mkdtemp(prefix="m7t_test_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)
    facts = {}

    async with app.run_test(size=(150, 45)) as pilot:
        await pilot.pause()
        assert isinstance(app.screen, MainMenuScreen)
        lesson_list = app.screen.query_one("#lesson_list", ListView)
        facts["lessons_shown"] = len(lesson_list.children)

        # Первый пункт — «Продолжить»; открываем урок 1
        await pilot.press("down")
        await pilot.press("enter")
        await pilot.pause()
        assert isinstance(app.screen, LessonScreen)
        task_list = app.screen.query_one("#task_list", ListView)
        facts["tasks_shown"] = len(task_list.children)

        # Открываем первую задачу
        await pilot.press("enter")
        await pilot.pause()
        assert isinstance(app.screen, TaskScreen)
        editor = app.screen.query_one("#code", TextArea)

        # Простая команда запуска
        editor.text = 'print("привет")'
        await pilot.press("ctrl+r")
        for _ in range(40):
            await pilot.pause(0.2)
            if len(app.screen.query_one("#output", RichLog).lines) > 0:
                break
        facts["run_output_lines"] = len(app.screen.query_one("#output", RichLog).lines)

        # Ошибочная попытка
        editor.text = 'print("не то")'
        await pilot.press("ctrl+s")
        for _ in range(60):
            await pilot.pause(0.2)
            if store.load().attempts.get("l01t1"):
                break
        facts["attempts_after_wrong"] = store.load().attempts.get("l01t1")
        facts["xp_after_wrong"] = store.load().xp

        # Правильное решение
        editor.text = LESSONS[0]["tasks"][0]["solution"]
        await pilot.press("ctrl+s")
        for _ in range(60):
            await pilot.pause(0.2)
            if store.load().xp > 0:
                break
        progress = store.load()
        facts["xp_after_solve"] = progress.xp
        facts["solved_t1"] = progress.is_solved("l01t1")

        # Кнопка "Далее" открывает вторую задачу
        await pilot.click("#btn_next")
        await pilot.pause(0.1)
        editor = app.screen.query_one("#code", TextArea)
        facts["next_task_starter_loaded"] = editor.text == LESSONS[0]["tasks"][1]["starter"]

        # Решаем вторую задачу через хранилище (проверка разблокировки)
        store.record_attempt("l01t2")
        store.solve("l01t2", LESSONS[0]["tasks"][1]["xp"])

        # Возврат на экран урока: маркер решённости должен обновиться
        await pilot.press("escape")
        await pilot.pause()
        assert isinstance(app.screen, LessonScreen)
        facts["lesson_title_after_resume"] = str(
            app.screen.query_one("#lesson_title", Static).render()
        )

        # Возврат в главное меню
        await pilot.press("escape")
        await pilot.pause()
        assert isinstance(app.screen, MainMenuScreen)

        # Курсор после возврата остаётся на прежнем пункте (урок 1) —
        # список не сбрасывается к первому элементу; один шаг вниз даёт
        # разблокированный урок 2 (решено 2 из 3 в уроке 1).
        lesson_list = app.screen.query_one("#lesson_list", ListView)
        lesson_list.focus()
        await pilot.pause()
        assert lesson_list.index is not None
        assert lesson_list.children[lesson_list.index].lesson_index == 0  # type: ignore[attr-defined]
        await pilot.press("down")
        await pilot.pause()
        await pilot.press("enter")
        await pilot.pause()
        facts["lesson2_opened"] = isinstance(app.screen, LessonScreen)
        if isinstance(app.screen, LessonScreen):
            facts["lesson2_title"] = app.screen.lesson["title"]
            await pilot.press("escape")
            await pilot.pause()

    return facts


def test_app_flow():
    facts = asyncio.run(_scenario())

    # продолжить + все уроки + закладки + экзамен + справочник + поддержка
    assert facts["lessons_shown"] == len(LESSONS) + 6
    assert facts["tasks_shown"] == 3
    assert facts["run_output_lines"] > 0
    assert facts["attempts_after_wrong"] == 1
    assert facts["xp_after_wrong"] == 0
    # Первая попытка была ошибочной — только базовый XP без бонуса
    assert facts["xp_after_solve"] == LESSONS[0]["tasks"][0]["xp"]
    assert facts["solved_t1"] is True
    assert facts["next_task_starter_loaded"] is True
    assert "решено 2/3" in str(facts["lesson_title_after_resume"])
    assert facts["lesson2_opened"] is True
    assert facts["lesson2_title"] == LESSONS[1]["title"]


def test_context_menu_works_in_stdin_text_area():
    """Общее меню редактирует многострочное поле ввода на экране задачи."""
    from maestro7it_trainer.editor import EditorContextMenu

    tmpdir = tempfile.mkdtemp(prefix="m7t_context_menu_")
    app = CoachApp(
        store=ProgressStore(path=os.path.join(tmpdir, "progress.json")), no_update_check=True
    )

    async def _scenario() -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            field = app.screen.query_one("#stdin_area", TextArea)
            field.text = "stdin text"
            field.focus()

            await pilot.click(field, offset=(1, 1), button=3)
            await pilot.pause()
            assert app.screen.query_one(EditorContextMenu).is_open()
            await pilot.click("#mi_select_all")
            await pilot.pause()
            assert field.selected_text == "stdin text"

            await pilot.click(field, offset=(1, 1), button=3)
            await pilot.pause()
            await pilot.click("#mi_cut")
            await pilot.pause()
            assert app.clipboard == "stdin text"
            assert field.text == ""

            await pilot.click(field, offset=(1, 1), button=3)
            await pilot.pause()
            await pilot.click("#mi_paste")
            await pilot.pause()
            assert field.text == "stdin text"

    asyncio.run(_scenario())


def test_main_menu_activity_heatmap():
    """Теплокарта 4 недель на главном экране отражает решённые задачи."""
    from datetime import timedelta as td

    from maestro7it_trainer.app import CoachApp
    from maestro7it_trainer.progress import ProgressStore

    tmpdir = tempfile.mkdtemp(prefix="m7t_heat_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    # Сегодня: 3 задачи, вчера: 1, неделю назад: 6
    today = date.today()
    for task in LESSONS[0]["tasks"][:3]:
        store.solve(task["id"], 20)
    progress = store.load()
    progress.solved["x1"] = (today - td(days=1)).isoformat()
    progress.solved["x2"] = (today - td(days=7)).isoformat()
    progress.solved["x3"] = (today - td(days=7)).isoformat()
    progress.solved["x4"] = (today - td(days=7)).isoformat()
    progress.solved["x5"] = (today - td(days=7)).isoformat()
    progress.solved["x6"] = (today - td(days=7)).isoformat()
    progress.solved["x7"] = (today - td(days=7)).isoformat()
    store.save(progress)

    app = CoachApp(store=store, no_update_check=True)

    async def _grab() -> str:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            stats_widget = app.screen.query_one("#stats", Static)
            return str(stats_widget.render())

    text = asyncio.run(_grab())
    assert "4 недели" in text
    # 28 ячеек теплокарты: 27 dim-квадратов + 1 сегодня минус пустые дни
    assert "▫" in text  # пустые дни
    assert "▪" in text  # дни с активностью
    # 6 задач неделю назад (█) левее, чем вчера/сегодня (▪):
    # старые недели слева, текущая справа.
    assert text.find("█") < text.find("▪")


def test_no_color_controls_monochrome():
    """NO_COLOR: по умолчанию игнорируется, с --no-color включается монохром."""
    import os

    saved = os.environ.get("NO_COLOR")
    try:
        # NO_COLOR из окружения не должен включать монохром
        os.environ["NO_COLOR"] = "1"
        from maestro7it_trainer.app import CoachApp
        from maestro7it_trainer.progress import ProgressStore

        tmpdir = tempfile.mkdtemp(prefix="m7t_nocolor_")
        store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))

        app = CoachApp(store=store, no_update_check=True)
        assert "NO_COLOR" not in os.environ
        assert app.no_color is False

        # Явный флаг включает монохром
        app_mono = CoachApp(store=store, no_color=True)
        assert os.environ.get("NO_COLOR") == "1"
        assert app_mono.no_color is True
    finally:
        if saved is None:
            os.environ.pop("NO_COLOR", None)
        else:
            os.environ["NO_COLOR"] = saved


def test_task_code_draft_survives_leave_and_reopen():
    """Код в редакторе сохраняется в progress.json при уходе с экрана задачи."""
    tmpdir = tempfile.mkdtemp(prefix="m7t_draft_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    from maestro7it_trainer.content.localized import task_starter

    task = LESSONS[0]["tasks"][0]
    app = CoachApp(store=store, no_update_check=True)

    async def _run() -> tuple[str | None, str]:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            assert isinstance(app.screen, TaskScreen)
            editor = app.screen.query_one("#code", TextArea)
            expected = task_starter(task) + "\n# student\n"
            editor.text = expected
            await pilot.pause()
            app.screen.action_back()
            await pilot.pause()
            await pilot.press("enter")  # «Продолжить» → та же задача
            await pilot.pause()
            editor2 = app.screen.query_one("#code", TextArea)
            return store.task_draft(task["id"]), editor2.text

    draft, restored = asyncio.run(_run())
    expected = task_starter(task) + "\n# student\n"
    assert draft == expected
    assert restored.lstrip("\n") == expected.lstrip("\n")


def test_hint_keeps_index_brackets():
    """Подсказка с phones[name] доходит до ленты целиком, а не как phones."""
    tmpdir = tempfile.mkdtemp(prefix="m7t_hint_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    lesson_index = next(i for i, lesson in enumerate(LESSONS) if lesson["id"] == "l14")
    app = CoachApp(store=store, no_update_check=True)

    async def _grab() -> str:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            app.push_screen(TaskScreen(store, lesson_index, 0))
            await pilot.pause()
            app.screen.action_hint()
            await pilot.pause()
            log = app.screen.query_one("#output", RichLog)
            return "\n".join(strip.text for strip in log.lines)

    text = asyncio.run(_grab())
    assert "phones[name]" in text
    assert "numbers[0]" in text or "phones[name]" in text


def test_lesson_task_list_keeps_cursor_after_task():
    """Возврат с экрана задачи не сбрасывает курсор списка к первому."""
    tmpdir = tempfile.mkdtemp(prefix="m7t_scroll_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _scenario() -> int:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await open_lesson_from_menu(pilot, lesson_offset=0)
            await pilot.pause()
            assert isinstance(app.screen, LessonScreen)
            task_list = app.screen.query_one("#task_list", ListView)
            task_list.focus()
            await pilot.pause()
            await pilot.press("down")
            await pilot.pause()
            assert getattr(task_list.children[task_list.index], "task_index", None) == 1
            await pilot.press("enter")
            await pilot.pause()
            assert isinstance(app.screen, TaskScreen)
            await pilot.press("escape")
            await pilot.pause()
            assert isinstance(app.screen, LessonScreen)
            refreshed = app.screen.query_one("#task_list", ListView)
            return int(getattr(refreshed.children[refreshed.index], "task_index", -1))

    assert asyncio.run(_scenario()) == 1
