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
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import Screen
from textual.widgets import Button, Header, ListItem, ListView, Static

from .i18n import apply_app_binding_translations, apply_binding_translations, t
from .progress import ProgressStore
from .theme_mode import (
    MODE_MANUAL,
    MODE_SCHEDULE,
    MODE_SYSTEM,
    THEME_MODES,
    detect_system_theme,
    theme_for_time,
)
from .themes import THEMES, THEMES_BY_ID, theme_description, theme_title
from .ui_widgets import M7TFooter, NonWrappingListView, escape_markup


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


def _mode_labels() -> dict:
    """Подписи режимов темы для кнопок (перевод в момент вызова)."""
    return {
        MODE_MANUAL: t("theme_mode_manual"),
        MODE_SYSTEM: t("theme_mode_system"),
        MODE_SCHEDULE: t("theme_mode_schedule"),
    }


def _mode_hints() -> dict:
    """Подсказки режимов темы (перевод в момент вызова)."""
    return {
        MODE_MANUAL: t("theme_mode_manual_hint"),
        MODE_SYSTEM: t("theme_mode_system_hint"),
        MODE_SCHEDULE: t("theme_mode_schedule_hint"),
    }


class ThemeScreen(Screen):
    """Список тем: стрелки — предпросмотр, Enter — применить, Esc — отмена."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "cancel", "binding_cancel", id="binding_cancel"),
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
        overflow-y: auto;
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
                yield Button(t("theme_mode_manual"), id="mode_manual", variant="default")
                yield Button(t("theme_mode_system"), id="mode_system", variant="default")
                yield Button(t("theme_mode_schedule"), id="mode_schedule", variant="default")
            yield NonWrappingListView(id="theme_list")
            yield Static(t("theme_preview_hint"), id="theme_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("theme_screen_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self.original_theme = self.app.theme

        self._refresh_header()

        theme_list = self.query_one("#theme_list", NonWrappingListView)
        current = self.app.theme
        for theme in THEMES:
            theme_id = theme["id"]
            mark = "[green]●[/]" if theme_id == current else "[dim]○[/]"
            label = (
                f"{mark} [b]{escape_markup(theme_title(theme_id))}[/]  {_swatches(theme_id)}\n"
                f"   [dim]{escape_markup(theme_description(theme_id))}[/]"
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
                "\n[dim]"
                + t(
                    "theme_schedule_line",
                    **{"from": dark_from.strftime("%H:%M"), "to": dark_to.strftime("%H:%M")},
                )
                + "[/]"
            )
        header.update(
            "[b]"
            + t("theme_screen_title")
            + "[/]  ·  "
            + t("theme_mode_label")
            + " [b]"
            + _mode_labels()[mode]
            + "[/]  "
            "[dim](" + _mode_hints()[mode] + ")[/]" + schedule + "\n"
            "[dim]" + t("theme_header_note") + "[/]"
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
            t("theme_mode_set", mode=_mode_labels()[mode]),
            title=t("theme_saved_title"),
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
            t("theme_saved", name=theme_title(theme_id)),
            title=t("theme_saved_title"),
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
