"""Экран выбора темы оформления с живым предпросмотром.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Optional

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Footer, Header, ListItem, ListView, Static

from .themes import THEMES, THEMES_BY_ID, theme_title
from .progress import ProgressStore


def _swatches(theme_id: str) -> str:
    """Цветные квадраты-превью палитры темы."""
    theme = THEMES_BY_ID[theme_id]["theme"]
    colors = [
        theme.primary,
        theme.secondary,
        theme.accent,
        theme.success,
        theme.warning,
        theme.error,
    ]
    return "".join(f"[{color}]██[/]" for color in colors if color)


class ThemeScreen(Screen):
    """Список тем: стрелки — предпросмотр, Enter — применить, Esc — отмена."""

    BINDINGS = [
        ("escape", "cancel", "Отмена"),
    ]

    DEFAULT_CSS = """
    #theme_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #theme_list {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
    }
    #theme_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    """

    def __init__(self, store: ProgressStore) -> None:
        super().__init__()
        self.store = store
        self.original_theme: Optional[str] = None

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="theme_header")
            yield ListView(id="theme_list")
            yield Static(
                "Стрелки — предпросмотр · Enter — применить и сохранить · Esc — отмена",
                id="theme_hint",
            )
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = "Тема оформления"
        self.original_theme = self.app.theme

        header = self.query_one("#theme_header", Static)
        header.update(
            "[b]Тема оформления[/]\n"
            "[dim]Выберите палитру — она применится сразу ко всем экранам "
            "и запомнится для следующих запусков.[/]"
        )

        theme_list = self.query_one("#theme_list", ListView)
        current = self.app.theme
        for theme in THEMES:
            theme_id = theme["id"]
            mark = "[green]●[/]" if theme_id == current else "[dim]○[/]"
            label = (
                f"{mark} [b]{theme['title']}[/]  {_swatches(theme_id)}\n"
                f"   [dim]{theme['description']}[/]"
            )
            item = ListItem(Static(label, markup=True))
            item.theme_id = theme_id
            theme_list.append(item)

        for index, theme in enumerate(THEMES):
            if theme["id"] == current:
                theme_list.index = index
                break
        if theme_list.index is None and theme_list.children:
            theme_list.index = 0

    def on_list_view_highlighted(self, event: ListView.Highlighted) -> None:
        theme_id = getattr(event.item, "theme_id", None)
        if theme_id:
            self.app.theme = theme_id

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        theme_id = getattr(event.item, "theme_id", None)
        if not theme_id:
            return
        self.app.theme = theme_id
        try:
            self.store.save_theme(theme_id)
        except OSError:
            pass
        self.app.notify(
            f"Тема «{theme_title(theme_id)}» сохранена",
            title="Оформление",
            severity="information",
        )
        self.app.pop_screen()

    def action_cancel(self) -> None:
        if self.original_theme:
            self.app.theme = self.original_theme
        self.app.pop_screen()


__all__ = ["ThemeScreen"]
