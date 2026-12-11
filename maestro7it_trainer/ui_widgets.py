"""Общие виджеты TUI тренажёра.

Вынесен отдельно от app.py, чтобы screens/extra_screens/theme_screen
импортировали футер без кольцевых импортов.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Any

from textual.widgets import Footer


def escape_markup(text: str) -> str:
    """Показать текст как есть в разметке Textual и Rich.

    Оба парсера считают ``[`` началом тега, поэтому ``phones[name]``
    превращается в ``phones``, а ``dict[str, int]`` — в ``dict``.
    Экранируется только открывающая скобка: ``\\]`` парсеры не снимают
    и оставляют видимый обратный слэш.
    """
    return text.replace("[", "\\[")


class M7TFooter(Footer):
    """Footer без стандартного пункта command palette (Ctrl+P).

    Ctrl+P в тренажёре — случайная задача; встроенная палитра команд
    Textual с тем же сочетанием отображалась в футере непереведённой
    строкой "palette" и перехватывала нажатие.
    """

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(show_command_palette=False, **kwargs)
