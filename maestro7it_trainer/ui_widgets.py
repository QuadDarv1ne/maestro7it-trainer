"""Общие виджеты TUI тренажёра.

Вынесен отдельно от app.py, чтобы screens/extra_screens/theme_screen
импортировали футер без кольцевых импортов.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any, ClassVar, Union

from textual import events
from textual.binding import Binding
from textual.message import Message
from textual.widgets import Footer, Input, ListView, Markdown, RichLog, Static, TextArea

from .textual_compat import Selection

TextInputWidget = Union[Input, TextArea]
#: Виджеты, для которых доступно копирование текста правой кнопкой мыши.
CopyableWidget = Union[Static, Markdown, RichLog]


class ContextMenuRequested(Message):
    """Запрос на открытие общего контекстного меню для текстового поля."""

    def __init__(self, target: TextInputWidget, x: int, y: int) -> None:
        super().__init__()
        self.target = target
        self.x = x
        self.y = y


class ContextMenuInput(Input):
    """Однострочное поле ввода с общим контекстным меню.

    Ctrl+A выделяет весь текст поля (перекрывает встроенное «в начало строки»);
    биндинг виджета в фокусе приоритетнее экранного (достижения).
    """

    BINDINGS: ClassVar[list] = [
        Binding("ctrl+a", "ctx_select_all", show=False, id="binding_input_select_all"),
    ]

    def action_ctx_select_all(self) -> None:
        """Ctrl+A: выделить весь текст поля (кастомное имя — встроенный select_all
        в Textual 8 коллизирует с keymap-командой и не срабатывает из биндинга)."""
        self.select_all()

    async def _on_mouse_down(self, event: events.MouseDown) -> None:
        if event.button == 3:
            event.stop()
            event.prevent_default()
            return
        await super()._on_mouse_down(event)

    async def _on_mouse_up(self, event: events.MouseUp) -> None:
        if event.button == 3:
            event.stop()
            event.prevent_default()
            self.post_message(ContextMenuRequested(self, event.screen_x - 2, event.screen_y + 1))
            return
        await super()._on_mouse_up(event)


class ContextMenuTextArea(TextArea):
    """Многострочное поле ввода с общим контекстным меню.

    Ctrl+A выделяет весь текст поля (перекрывает встроенное «в начало строки»);
    биндинг виджета в фокусе приоритетнее экранного (достижения).
    """

    BINDINGS: ClassVar[list] = [
        Binding("ctrl+a", "ctx_select_all", show=False, id="binding_textarea_select_all"),
    ]

    def action_ctx_select_all(self) -> None:
        """Ctrl+A: выделить весь текст поля (кастомное имя — встроенный select_all
        в Textual 8 коллизирует с keymap-командой и не срабатывает из биндинга)."""
        self.select_all()

    async def _on_mouse_down(self, event: events.MouseDown) -> None:
        if event.button == 3:
            event.stop()
            event.prevent_default()
            return
        await super()._on_mouse_down(event)

    async def _on_mouse_up(self, event: events.MouseUp) -> None:
        if event.button == 3:
            event.stop()
            event.prevent_default()
            self.post_message(ContextMenuRequested(self, event.screen_x - 2, event.screen_y + 1))
            return
        await super()._on_mouse_up(event)


def widget_full_text(widget: Any) -> str:
    """Извлечь весь текст виджета (Static/Markdown/RichLog) без разметки."""
    if isinstance(widget, Markdown):
        # Markdown.get_selection возвращает None (рендер не Text/Content);
        # исходник хранится в .source — копируем Markdown как есть.
        return widget.source
    if isinstance(widget, RichLog):
        # RichLog хранит отображённые строки как Strip; собираем построчно
        # (с markup=True текст уже без тегов разметки).
        return "\n".join(strip.text for strip in widget.lines)
    if isinstance(widget, Static):
        # Static.get_selection с Selection(None, None) отдаёт весь текст.
        result = widget.get_selection(Selection(None, None))
        if result is not None:
            return result[0].rstrip("\n")
    return ""


class TextCopyRequested(Message):
    """Запрос на открытие меню копирования для статического виджета."""

    def __init__(self, target: CopyableWidget, x: int, y: int) -> None:
        super().__init__()
        self.target = target
        self.x = x
        self.y = y


class CopyOnRightClick:
    """Примесь: правый клик открывает меню копирования текста виджета."""

    async def _on_mouse_down(self, event: events.MouseDown) -> None:
        if event.button == 3:
            event.stop()
            event.prevent_default()
            return
        await super()._on_mouse_down(event)  # type: ignore[misc]

    async def _on_mouse_up(self, event: events.MouseUp) -> None:
        if event.button == 3:
            event.stop()
            event.prevent_default()
            # В примеси mypy не знает о post_message/self-виджете — гасим оба кода.
            self.post_message(TextCopyRequested(self, event.screen_x - 2, event.screen_y + 1))  # type: ignore[attr-defined,arg-type]
            return
        await super()._on_mouse_up(event)  # type: ignore[misc]


class CopyableStatic(CopyOnRightClick, Static):
    """Статический текст с копированием правой кнопкой мыши."""

    DEFAULT_CSS = """
    CopyableStatic {
        overflow-y: auto;
    }
    """


class CopyableMarkdown(CopyOnRightClick, Markdown):
    """Markdown-текст (условие задачи, интро урока) с копированием правым кликом."""

    DEFAULT_CSS = """
    CopyableMarkdown {
        overflow-y: auto;
    }
    """


class CopyableRichLog(CopyOnRightClick, RichLog):
    """Лог вывода программы с копированием правой кнопкой мыши."""

    DEFAULT_CSS = """
    CopyableRichLog {
        overflow-y: auto;
    }
    """


def escape_markup(text: str) -> str:
    """Показать текст как есть в разметке Textual и Rich.

    Оба парсера считают ``[`` началом тега, поэтому ``phones[name]``
    превращается в ``phones``, а ``dict[str, int]`` — в ``dict``.
    Экранируется только открывающая скобка: ``\\]`` парсеры не снимают
    и оставляют видимый обратный слэш.
    """
    return text.replace("[", "\\[")


class NonWrappingListView(ListView):
    """Список с остановкой курсора на первой и последней строке."""

    def action_cursor_up(self) -> None:
        """Выбрать предыдущий доступный пункт, не перебираться в конец списка."""
        nodes = list(self.children)
        if not nodes:
            self.index = None
            return
        if self.index is None:
            self.index = 0
            return
        for index in range(max(0, self.index - 1), -1, -1):
            if not getattr(nodes[index], "disabled", False):
                self.index = index
                return

    def action_cursor_down(self) -> None:
        """Выбрать следующий доступный пункт, не перебираться в начало списка."""
        nodes = list(self.children)
        if not nodes:
            self.index = None
            return
        if self.index is None:
            for index, item in enumerate(nodes):
                if not getattr(item, "disabled", False):
                    self.index = index
                    return
            return
        for index in range(min(len(nodes) - 1, self.index + 1), len(nodes)):
            if not getattr(nodes[index], "disabled", False):
                self.index = index
                return


class M7TFooter(Footer):
    """Footer без стандартного пункта command palette (Ctrl+P).

    Ctrl+P в тренажёре — случайная задача; встроенная палитра команд
    Textual с тем же сочетанием отображалась в футере непереведённой
    строкой "palette" и перехватывала нажатие.
    """

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(show_command_palette=False, **kwargs)
