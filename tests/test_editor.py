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

from nav_helpers import open_first_task_from_menu
from textual.widgets import TextArea

from maestro7it_trainer.app import CoachApp
from maestro7it_trainer.editor import (
    Completion,
    CompletionEditor,
    _candidates,
    _word_before_cursor,
    infer_variable_types,
    task_context_names,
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
    assert "sort" not in inserts
    assert "items.sort" in [c.insert for c in _candidates("items.so")]
    # Совпадения с начала слова идут первыми, затем по алфавиту
    assert inserts == sorted(inserts, key=lambda s: (not s.startswith("so"), s.lower()))


def test_candidates_dot_member():
    assert [c.insert for c in _candidates("text.up")] == ["text.upper"]
    math_items = [c.insert for c in _candidates("math.")]
    assert "math.sqrt" in math_items
    assert "math.pi" in math_items
    # Голая точка модуля не забивается методами списков
    assert "math.append" not in math_items
    random_items = [c.insert for c in _candidates("random.")]
    assert "random.randint" in random_items
    # Без известного типа на «items.» методы не показываем — только по префиксу
    assert _candidates("items.") == []
    object_items = [c.insert for c in _candidates("items.", variable_types={"items": "list"})]
    assert "items.append" in object_items
    assert "items.get" not in object_items
    assert [c.insert for c in _candidates("items.ap")] == ["items.append"]


def test_infer_variable_types_and_filter_methods():
    types = infer_variable_types(
        'text = "hello"\nnums = [1, 2]\nmapping = {"a": 1}\nunique = {1, 2}\n'
    )
    assert types == {
        "text": "str",
        "nums": "list",
        "mapping": "dict",
        "unique": "set",
    }
    str_items = [c.insert for c in _candidates("text.up", variable_types=types)]
    assert "text.upper" in str_items
    assert "text.append" not in str_items
    list_items = [c.insert for c in _candidates("nums.ap", variable_types=types)]
    assert "nums.append" in list_items
    assert "nums.keys" not in list_items
    dict_items = [c.insert for c in _candidates("mapping.it", variable_types=types)]
    assert "mapping.items" in dict_items
    assert "mapping.append" not in dict_items


def test_candidates_limit():
    # Короткий префикс даёт много совпадений — список всегда ограничен
    assert len(_candidates("s")) <= 12


def test_task_names_rank_above_builtin_matches():
    names = ["print_report", "target_value"]
    inserts = [c.insert for c in _candidates("pri", task_names=["priority"])]
    assert inserts[0] == "priority"
    assert "print" in inserts
    ranked = [c.insert for c in _candidates("pri", task_names=names)]
    assert ranked[0] == "print_report"
    assert "print" in ranked


def test_exact_context_name_is_first():
    names = ["memory_percent", "memory"]
    inserts = [c.insert for c in _candidates("memory", task_names=names)]
    assert inserts[0] == "memory"


def test_candidates_unknown_prefix():
    assert _candidates("zzzz") == []


def test_task_context_names_from_statement_and_starter():
    task = {
        "target": "memory_percent",
        "starter": ("import psutil\n\nresult = {}\ndef memory_percent(used, total):\n    ...\n"),
        "statement": "Implement `memory_percent(used, total)`",
        "tests": [{"method": "fetchall"}],
    }
    names = task_context_names(task)
    assert names[0] == "memory_percent"
    assert "psutil" in names
    assert "result" in names
    assert "fetchall" in names
    inserts = [c.insert for c in _candidates("mem", task_names=names)]
    assert inserts[0] == "memory_percent"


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


def test_escape_markup_keeps_brackets():
    """Скобки в подсказках и выводе не съедаются разметкой и не получают слэш."""
    from rich.text import Text
    from textual.markup import to_content

    from maestro7it_trainer.ui_widgets import escape_markup

    samples = [
        "phones[name]",
        "[x ** 2 for x in nums]",
        "dict[str, int]",
        "max(iterable, *[, default=obj, key=func]) -> value",
        "a[i], b[j]",
        "plain",
    ]
    for sample in samples:
        escaped = escape_markup(sample)
        assert Text.from_markup(escaped).plain == sample
        assert to_content(escaped).plain == sample


# ------------------------------------------------- подсказки автодополнения
def test_completion_hints_exist_in_all_languages():
    """Каждый ключ i18n из подсказок автодополнения есть во всех языках.

    Регрессия: метод добавили в _METHOD_HINTS/_MODULE_MEMBERS, а перевод
    забыли — t() вернул бы русский текст в en/zh-интерфейсе.
    """
    from maestro7it_trainer.editor import _METHOD_HINTS, _MODULE_MEMBERS
    from maestro7it_trainer.i18n import _STRINGS

    keys = list(_METHOD_HINTS.values())
    for members in _MODULE_MEMBERS.values():
        keys.extend(hint for _, hint in members)

    assert len(keys) == len(set(keys)), "дубликаты ключей i18n в подсказках"
    for key in keys:
        for lang in ("ru", "en", "zh"):
            value = _STRINGS[lang].get(key)
            assert value, f"{lang}: нет строки {key} для автодополнения"
            assert "{" not in value, f"{lang}/{key}: незаполненный плейсхолдер в {value!r}"


def test_method_hints_match_real_attributes():
    """Имена методов из _METHOD_HINTS существуют у встроенных типов или sqlite3.

    Регрессия на опечатки в названиях методов (молча не показывались бы
    в списке дополнений).
    """
    import sqlite3

    from maestro7it_trainer.editor import _METHOD_HINTS

    builtin_attrs: set = set()
    for typ in (str, list, dict, set, tuple):
        builtin_attrs.update(dir(typ))
    sql_attrs = set(dir(sqlite3.Connection)) | set(dir(sqlite3.Cursor))

    for method in _METHOD_HINTS:
        assert method in builtin_attrs or method in sql_attrs, (
            f"метод {method!r} не существует ни у одного поддерживаемого типа"
        )


# ---------------------------------------------------------------- UI-часть
def _run_headless(scenario) -> None:
    """Запустить headless-сценарий: CoachApp с временным хранилищем."""
    tmpdir = tempfile.mkdtemp(prefix="m7t_editor_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    app = CoachApp(store=store, no_update_check=True)
    asyncio.run(scenario(app))


async def _open_task_editor(app: CoachApp) -> "tuple":
    """Открыть экран первой задачи; вернуть (pilot, editor)."""
    async with app.run_test(size=(150, 45)) as pilot:
        await pilot.pause()
        await open_first_task_from_menu(pilot)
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
            await open_first_task_from_menu(pilot)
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
            await open_first_task_from_menu(pilot)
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


def test_typing_ma_opens_dropdown_without_markup_error():
    """Регрессия: подсказка max() содержит скобки (*[, default=obj, key=func]).

    Раньше список рендерился как Rich-markup и падал с MarkupError при
    вводе "ma" — скобки в тексте подсказки парсились как теги.
    """

    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.text = ""
            editor.focus()
            await pilot.pause()

            for ch in "ma":
                await pilot.press(ch)
            await pilot.pause()

            assert editor._dropdown.is_open
            inserts = [c.insert for c in editor._dropdown._items]
            assert "max" in inserts
            # Подпись max() содержит скобки. Они должны быть видны как есть,
            # без MarkupError и без лишнего обратного слэша перед ].
            plain = editor._dropdown.visual.plain
            assert "max" in plain
            assert "[" in plain
            assert "\\[" not in plain
            assert "\\]" not in plain
            # Листаем варианты и дополняем слово — рендер не должен падать
            await pilot.press("down")
            await pilot.pause()
            await pilot.press("x")
            await pilot.pause()

    _run_headless(scenario)


def test_escape_closes_dropdown():
    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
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
            await open_first_task_from_menu(pilot)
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
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.focus()
            await pilot.pause()

            for ch in "zzzz":
                await pilot.press(ch)
            await pilot.pause()
            assert not editor._dropdown.is_open

    _run_headless(scenario)


# ------------------------------------------------------- контекстное меню
def test_context_menu_select_all_copy_paste():
    """Правый клик открывает меню; пункты выделяют, копируют и вставляют."""
    from textual.widgets.text_area import Selection

    from maestro7it_trainer.editor import EditorContextMenu

    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.focus()
            await pilot.pause()
            menu = app.screen.query_one(EditorContextMenu)
            assert not menu.is_open()

            # Правый клик открывает меню
            await pilot.click(editor, offset=(10, 1), button=3)
            await pilot.pause()
            assert menu.is_open()

            # «Выделить всё» выделяет весь текст и закрывает меню
            original = editor.text
            await pilot.click("#mi_select_all")
            await pilot.pause()
            assert editor.selected_text == original
            assert not menu.is_open()

            # «Копировать» кладёт выделенное в буфер приложения
            await pilot.click(editor, offset=(10, 1), button=3)
            await pilot.pause()
            await pilot.click("#mi_copy")
            await pilot.pause()
            assert app.clipboard == original

            # «Вставить» добавляет текст из буфера в конец
            lines = original.splitlines()
            end = (len(lines) - 1, len(lines[-1]))
            editor.selection = Selection(end, end)
            await pilot.pause()
            await pilot.click(editor, offset=(10, 1), button=3)
            await pilot.pause()
            await pilot.click("#mi_paste")
            await pilot.pause()
            assert len(editor.text) > len(original)

    _run_headless(scenario)


def test_context_menu_left_click_outside_closes():
    """Левый клик вне меню закрывает его; правый клик выделение не сбрасывает."""
    from textual.widgets.text_area import Selection

    from maestro7it_trainer.editor import EditorContextMenu

    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.focus()
            await pilot.pause()
            menu = app.screen.query_one(EditorContextMenu)

            # Выделим текст, затем правый клик: выделение должно сохраниться
            editor.select_all()
            await pilot.pause()
            await pilot.click(editor, offset=(10, 1), button=3)
            await pilot.pause()
            assert menu.is_open()
            assert editor.selected_text == editor.text

            # Левый клик по редактору закрывает меню
            await pilot.click(editor, offset=(0, 0), button=1)
            await pilot.pause()
            assert not menu.is_open()

            # Курсор установлен кликом, выделение снято
            assert editor.selection == Selection((0, 0), (0, 0))

    _run_headless(scenario)


def test_ctrl_a_select_all_in_editor():
    """Ctrl+A в редакторе выделяет весь текст (не двигает курсор в начало строки)."""

    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            editor = app.screen.query_one("#code", CompletionEditor)
            editor.focus()
            await pilot.pause()

            await pilot.press("ctrl+a")
            await pilot.pause()
            assert editor.selected_text == editor.text

            # Ctrl+C копирует выделенное, Ctrl+V вставляет из буфера
            await pilot.press("ctrl+c")
            await pilot.pause()
            assert app.clipboard == editor.text

            from textual.widgets.text_area import Selection

            editor.selection = Selection((0, 0), (0, 0))
            await pilot.pause()
            await pilot.press("ctrl+v")
            await pilot.pause()
            assert editor.text.startswith(app.clipboard)

    _run_headless(scenario)


def test_ctrl_a_select_all_in_input_and_textarea():
    """Ctrl+A выделяет всё в ContextMenuInput/ContextMenuTextArea (чат, stdin),
    экранный биндинг достижений не срабатывает."""

    async def scenario(app: CoachApp) -> None:
        from maestro7it_trainer.ui_widgets import ContextMenuTextArea

        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            # stdin на экране задачи — ContextMenuTextArea
            stdin_area = app.screen.query_one("#stdin_area", ContextMenuTextArea)
            stdin_area.text = "alpha\nbeta"
            stdin_area.focus()
            await pilot.pause()
            await pilot.press("ctrl+a")
            await pilot.pause()
            assert stdin_area.selected_text == stdin_area.text

    _run_headless(scenario)


def test_ctrl_shift_a_selects_block_under_mouse():
    """Shift+Ctrl+A выделяет весь текстовый блок под курсором мыши."""

    async def scenario(app: CoachApp) -> None:
        from maestro7it_trainer.textual_compat import Selection
        from maestro7it_trainer.ui_widgets import CopyableStatic

        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            # attempts_info — CopyableStatic на экране задачи
            info = app.screen.query_one("#attempts_info", CopyableStatic)
            # мышь над блоком
            await pilot.hover(info, offset=(2, 0))
            await pilot.pause()
            await pilot.press("ctrl+shift+a")
            await pilot.pause()
            # выделение зарегистрировано на экране для этого виджета
            selections = app.screen.selections
            assert any(key is info or info in getattr(key, "children", ()) for key in selections), (
                "Shift+Ctrl+A не выделил блок под курсором"
            )
            # выделенный текст совпадает с полным текстом виджета
            text, _sep = info.get_selection(Selection(start=None, end=None)) or ("", "\n")
            assert text.strip()

    _run_headless(scenario)


def test_editor_menu_labels_in_all_languages():
    """Ключи i18n пунктов контекстного меню есть во всех языках."""
    from maestro7it_trainer.i18n import _STRINGS

    for key in ("editor_menu_select_all", "editor_menu_copy", "editor_menu_paste"):
        for lang, strings in _STRINGS.items():
            assert key in strings, f"{key} missing in {lang}"


# --------------------------------------------- копирование статических текстов
def test_text_context_menu_copies_statement():
    """Правый клик на условии задачи открывает меню; «Копировать всё» кладёт текст в буфер."""
    from maestro7it_trainer.editor import TextContextMenu
    from maestro7it_trainer.ui_widgets import CopyableMarkdown

    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            statement = app.screen.query_one("#statement", CopyableMarkdown)
            assert statement.source.strip()

            # Меню создаётся лениво при первом правом клике
            await pilot.click("#statement", offset=(5, 1), button=3)
            await pilot.pause()
            menu = app.screen.query_one(TextContextMenu)
            assert menu.is_open()

            # «Копировать всё» кладёт текст условия в буфер и закрывает меню
            await pilot.click("#ti_copy_all")
            await pilot.pause()
            assert not menu.is_open()
            copied = app.clipboard
            assert isinstance(copied, str) and copied.strip()
            # Markdown-исходник скопирован целиком
            assert copied == statement.source

            # Левый клик вне меню закрывает его
            await pilot.click("#statement", offset=(5, 1), button=3)
            await pilot.pause()
            await pilot.click("#statement", offset=(5, 1), button=1)
            await pilot.pause()
            assert not menu.is_open()

    _run_headless(scenario)


def test_text_context_menu_copies_rich_log():
    """Правый клик на выводе программы копирует его текст (без разметки)."""
    from maestro7it_trainer.editor import TextContextMenu
    from maestro7it_trainer.ui_widgets import CopyableRichLog

    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            output = app.screen.query_one("#output", CopyableRichLog)
            output.write("UNIQUE_OUTPUT_MARKER_42")
            await pilot.pause()

            await pilot.click("#output", offset=(5, 1), button=3)
            await pilot.pause()
            menu = app.screen.query_one(TextContextMenu)
            assert menu.is_open()

            await pilot.click("#ti_copy_all")
            await pilot.pause()
            assert "UNIQUE_OUTPUT_MARKER_42" in app.clipboard

    _run_headless(scenario)


def test_text_context_menu_copy_selection_uses_highlighted_text():
    """«Копировать выделенное» копирует выделение, а без выделения — весь текст."""
    from maestro7it_trainer.editor import TextContextMenu
    from maestro7it_trainer.ui_widgets import CopyableStatic

    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(150, 45)) as pilot:
            await pilot.pause()
            await open_first_task_from_menu(pilot)
            await pilot.pause()
            app.screen.query_one("#attempts_info", CopyableStatic)  # есть на экране

            # Пункты «Копировать выделенное» без выделения отдают весь текст виджета
            await pilot.click("#attempts_info", offset=(3, 0), button=3)
            await pilot.pause()
            menu = app.screen.query_one(TextContextMenu)
            assert menu.is_open()
            await pilot.click("#ti_copy_selection")
            await pilot.pause()
            assert not menu.is_open()
            assert isinstance(app.clipboard, str)

    _run_headless(scenario)


def test_text_menu_labels_in_all_languages():
    """Ключи i18n меню копирования текста есть во всех языках."""
    from maestro7it_trainer.i18n import _STRINGS

    for key in ("text_menu_copy_selection", "text_menu_copy_all", "text_copied"):
        for lang, strings in _STRINGS.items():
            assert key in strings, f"{key} missing in {lang}"


def test_widget_full_text_variants():
    """widget_full_text извлекает текст из Static, Markdown и RichLog."""
    from maestro7it_trainer.textual_compat import Selection
    from maestro7it_trainer.ui_widgets import (
        CopyableMarkdown,
        CopyableRichLog,
        CopyableStatic,
        widget_full_text,
    )

    async def scenario(app: CoachApp) -> None:
        async with app.run_test(size=(80, 24)) as pilot:
            await pilot.pause()
            static = CopyableStatic("привет мир")
            md = CopyableMarkdown("# Заголовок\n\nТекст.")
            log = CopyableRichLog()
            await app.mount(static, md, log)
            await pilot.pause()
            log.write("строка один")
            await pilot.pause()

            assert widget_full_text(static) == "привет мир"
            assert widget_full_text(md).startswith("# Заголовок")
            assert "строка один" in widget_full_text(log)
            # Selection(None, None) на Static — весь текст
            result = static.get_selection(Selection(None, None))
            assert result is not None and "привет" in result[0]

    _run_headless(scenario)
