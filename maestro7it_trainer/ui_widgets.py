"""Общие виджеты TUI тренажёра.

Вынесен отдельно от app.py, чтобы screens/extra_screens/theme_screen
импортировали футер без кольцевых импортов.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any, Union

from textual import events
from textual.message import Message
from textual.widgets import Footer, Input, ListView, TextArea

TextInputWidget = Union[Input, TextArea]


class ContextMenuRequested(Message):
    """Запрос на открытие общего контекстного меню для текстового поля."""

    def __init__(self, target: TextInputWidget, x: int, y: int) -> None:
        super().__init__()
        self.target = target
        self.x = x
        self.y = y


class ContextMenuInput(Input):
    """Однострочное поле ввода с общим контекстным меню."""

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
            self.post_message(
                ContextMenuRequested(self, event.screen_x - 2, event.screen_y + 1)
            )
            return
        await super()._on_mouse_up(event)


class ContextMenuTextArea(TextArea):
    """Многострочное поле ввода с общим контекстным меню."""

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
            self.post_message(
                ContextMenuRequested(self, event.screen_x - 2, event.screen_y + 1)
            )
            return
        await super()._on_mouse_up(event)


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
