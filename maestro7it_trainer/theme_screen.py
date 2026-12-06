"""Экран выбора темы оформления с живым предпросмотром.

Кнопки вверху экрана задают режим темы:

* "Ручная" — тема выбирается из списка и запоминается;
* "Системная" — тема следует за оформлением ОС (тёмная/светлая);
* "По времени" — тёмная ночью, светлая днём (интервал настраивается
  через ``--theme-schedule`` или хранится в прогрессе).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from datetime import datetime
from typing import ClassVar, Optional

from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.screen import Screen
from textual.widgets import Button, Footer, Header, ListItem, ListView, Static

from .progress import ProgressStore
from .theme_mode import (
    MODE_MANUAL,
    MODE_SCHEDULE,
    MODE_SYSTEM,
    THEME_MODES,
    detect_system_theme,
    theme_for_time,
)
from .themes import THEMES, THEMES_BY_ID, theme_title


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


#: Подписи и подсказки режимов темы для кнопок.
MODE_LABELS = {
    MODE_MANUAL: "Ручная",
    MODE_SYSTEM: "Системная",
    MODE_SCHEDULE: "По времени",
}
MODE_HINTS = {
    MODE_MANUAL: "тема выбирается из списка ниже",
    MODE_SYSTEM: "следует за оформлением ОС",
    MODE_SCHEDULE: "тёмная ночью, светлая днём",
}


class ThemeScreen(Screen):
    """Список тем: стрелки — предпросмотр, Enter — применить, Esc — отмена."""

    BINDINGS: ClassVar[list] = [
        ("escape", "cancel", "Отмена"),
    ]

    # Автофокус на список тем — кнопки режимов не должны перехватывать
    # курсор при открытии экрана (иначе стрелки листают кнопки).
    AUTO_FOCUS = "#theme_list"

    DEFAULT_CSS = """
    #theme_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #mode_row {
        height: auto;
        margin: 1 1 0 1;
        align: left middle;
    }
    #mode_row Button {
        margin: 0 1 0 0;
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
            with Horizontal(id="mode_row"):
                yield Button("Ручная", id="mode_manual", variant="default")
                yield Button("Системная", id="mode_system", variant="default")
                yield Button("По времени", id="mode_schedule", variant="default")
            yield ListView(id="theme_list")
            yield Static(
                "Стрелки — предпросмотр · Enter — применить и сохранить · Esc — отмена",
                id="theme_hint",
            )
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = "Тема оформления"
        self.original_theme = self.app.theme

        self._refresh_header()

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
            item.theme_id = theme_id  # type: ignore[attr-defined]
            theme_list.append(item)

        for index, theme in enumerate(THEMES):
            if theme["id"] == current:
                theme_list.index = index
                break
        if theme_list.index is None and theme_list.children:
            theme_list.index = 0

    def _current_mode(self) -> str:
        try:
            mode = self.store.load_theme_mode()
        except OSError:
            mode = MODE_MANUAL
        return mode if mode in THEME_MODES else MODE_MANUAL

    def _refresh_header(self) -> None:
        """Обновить заголовок и подсветку кнопки активного режима."""
        mode = self._current_mode()
        header = self.query_one("#theme_header", Static)
        schedule = ""
        try:
            progress = self.store.load()
        except OSError:
            progress = None
        if mode == MODE_SCHEDULE and progress is not None:
            dark_from, dark_to = progress.theme_schedule_times
            schedule = (
                f"\n[dim]Тёмная тема: {dark_from.strftime('%H:%M')}-"
                f"{dark_to.strftime('%H:%M')} "
                f"(меняется: --theme-schedule ЧЧ:ММ-ЧЧ:ММ)[/]"
            )
        header.update(
            "[b]Тема оформления[/]  ·  режим: [b]" + MODE_LABELS[mode] + "[/]  "
            "[dim](" + MODE_HINTS[mode] + ")[/]" + schedule + "\n"
            "[dim]Выберите палитру — она применится сразу ко всем экранам "
            "и запомнится для следующих запусков.[/]"
        )
        for theme_mode in THEME_MODES:
            button = self.query_one(f"#mode_{theme_mode}", Button)
            button.variant = "success" if theme_mode == mode else "default"

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if not event.button.id or not event.button.id.startswith("mode_"):
            return
        mode = event.button.id.removeprefix("mode_")
        if mode not in THEME_MODES:
            return
        self._set_mode(mode)

    def _set_mode(self, mode: str) -> None:
        """Сохранить режим темы и немедленно применить её."""
        try:
            if mode == MODE_SCHEDULE:
                progress = self.store.load()
                dark_from, dark_to = progress.theme_schedule_times
                self.store.save_theme_mode(
                    mode,
                    f"{dark_from.strftime('%H:%M')}-{dark_to.strftime('%H:%M')}",
                )
            else:
                self.store.save_theme_mode(mode)
        except OSError:
            pass

        if mode == MODE_SYSTEM:
            self.app.theme = detect_system_theme()
        elif mode == MODE_SCHEDULE:
            progress = self.store.load()
            dark_from, dark_to = progress.theme_schedule_times
            self.app.theme = theme_for_time(datetime.now(), dark_from, dark_to)

        self._refresh_header()
        self.app.notify(
            f"Режим темы: {MODE_LABELS[mode]}",
            title="Оформление",
            severity="information",
        )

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
            f'Тема "{theme_title(theme_id)}" сохранена',
            title="Оформление",
            severity="information",
        )
        self.app.pop_screen()

    def action_cancel(self) -> None:
        # Отмена возвращает предпросмотр только в ручном режиме:
        # автотемы (system/schedule) остаются применёнными.
        if self._current_mode() == MODE_MANUAL and self.original_theme:
            self.app.theme = self.original_theme
        self.app.pop_screen()


__all__ = ["ThemeScreen"]
