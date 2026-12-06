"""Главный экран приложения: статистика, список уроков, прогресс курса.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import os
from datetime import datetime
from typing import ClassVar, Optional

from textual.app import App, ComposeResult
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import Footer, Header, ListItem, ListView, ProgressBar, Static

from . import __author__, __email__, __school__, __site__, __title__, __version__
from .content import LESSONS, TOTAL_TASKS, lesson_solved_count, lesson_unlocked
from .progress import ProgressStore
from .screens import LessonScreen
from .theme_mode import (
    MODE_MANUAL,
    MODE_SCHEDULE,
    MODE_SYSTEM,
    THEME_CHECK_INTERVAL,
    detect_system_theme,
    theme_for_time,
)
from .theme_screen import ThemeScreen
from .themes import DEFAULT_THEME, register_themes, resolve_theme, theme_title

BANNER = (
    "[b]" + __title__ + "[/] [dim]v" + __version__ + "[/]\n"
    "[dim]Тренажёр Python в вашем терминале[/]\n"
    "[dim]" + __author__ + " · " + __school__ + "[/]\n"
    "[dim]" + __site__ + " · " + __email__ + "[/]"
)


class MainMenuScreen(Screen):
    """Экран выбора урока с панелью прогресса."""

    BINDINGS: ClassVar[list] = [
        ("escape", "quit", "Выход"),
        ("ctrl+t", "themes", "Тема"),
    ]

    DEFAULT_CSS = """
    #banner {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #stats_row {
        height: auto;
        margin: 0 1;
    }
    #stats {
        width: 1fr;
        height: auto;
        padding: 1 2;
        border: round $accent;
        background: $surface;
    }
    #stats_right {
        width: 1fr;
        height: auto;
        padding: 1 2;
        border: round $secondary;
        background: $surface;
    }
    #lesson_list {
        height: 1fr;
        margin: 0 1;
        border: round $primary;
        background: $surface;
    }
    #progress_row {
        height: auto;
        margin: 0 1;
        padding: 0 1;
    }
    #course_progress {
        width: 1fr;
    }
    #progress_label {
        width: auto;
        padding: 0 1;
        content-align: right middle;
    }
    """

    def __init__(self, store: ProgressStore) -> None:
        super().__init__()
        self.store = store

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        yield Static(BANNER, id="banner")
        with Horizontal(id="stats_row"):
            yield Static(id="stats")
            yield Static(id="stats_right")
        yield ListView(id="lesson_list")
        with Horizontal(id="progress_row"):
            yield ProgressBar(id="course_progress", show_percentage=False, show_eta=False)
            yield Static(id="progress_label")
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = "Главное меню"
        self.refresh_all()

    def on_screen_resume(self) -> None:
        self.refresh_all()

    def refresh_all(self) -> None:
        """Перестроить статистику и список уроков по текущему прогрессу."""
        stats = self.store.stats()
        solved_ids = list(self.store.load().solved.keys())

        self._refresh_stats(stats)
        self._refresh_lessons(solved_ids)

        progress_bar = self.query_one("#course_progress", ProgressBar)
        progress_bar.total = TOTAL_TASKS
        progress_bar.progress = int(stats["solved"])  # type: ignore[call-overload]

        percent = int(stats["solved"] * 100 / TOTAL_TASKS) if TOTAL_TASKS else 0  # type: ignore[operator]
        self.query_one("#progress_label", Static).update(
            f"[b]{stats['solved']}[/]/{TOTAL_TASKS} задач · [b]{percent}%[/]"
        )

    def _refresh_stats(self, stats: dict) -> None:
        nxt = stats["next_level"]
        if nxt is None:
            level_line = "[green]Максимальный уровень достигнут[/]"
        else:
            level_line = f'До "{nxt[0]}": [b]{nxt[2]}[/] XP'

        left = [
            f"[b]Уровень {stats['level']}[/b] · [cyan]{stats['level_name']}[/]",
            f"XP: [b]{stats['xp']}[/]",
            level_line,
            f"Серия занятий: [b]{stats['streak']}[/] дн.",
        ]
        self.query_one("#stats", Static).update("\n".join(left))

        right = [
            f"[b]Решено задач[/]  {stats['solved']} из {stats['total_tasks']}",
            f"[b]Достижения[/]   {stats['achievements']} из {stats['achievements_total']}",
            f"[b]Тема[/]         {theme_title(self.app.theme)}",
            "[dim]Ctrl+T — сменить оформление[/]",
        ]
        self.query_one("#stats_right", Static).update("\n".join(right))

    def _refresh_lessons(self, solved_ids: list) -> None:
        lesson_list = self.query_one("#lesson_list", ListView)
        lesson_list.clear()
        for index, lesson in enumerate(LESSONS):
            solved = lesson_solved_count(lesson, solved_ids)
            total = len(lesson["tasks"])
            unlocked = lesson_unlocked(lesson, index, solved_ids)

            if solved == total:
                marker = "[green]✔[/]"
            elif unlocked:
                marker = "[cyan]▸[/]"
            else:
                marker = "[dim]✕[/]"

            label = f"{marker} {index + 1:2}. {lesson['title']}  [dim]{solved}/{total}[/]"
            if not unlocked:
                label += "  [dim](заблокирован)[/]"

            item = ListItem(Static(label, markup=True))
            item.lesson_index = index  # type: ignore[attr-defined]
            item.unlocked = unlocked  # type: ignore[attr-defined]
            lesson_list.append(item)

        # Курсор на первый элемент — иначе Enter не сработает,
        # пока пользователь не нажмёт стрелку
        if lesson_list.index is None and lesson_list.children:
            lesson_list.index = 0

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        item = event.item
        index = getattr(item, "lesson_index", None)
        unlocked = getattr(item, "unlocked", False)
        if index is None:
            return
        if not unlocked:
            self.app.notify(
                "Урок заблокирован. Решите хотя бы половину задач предыдущего урока.",
                title="Урок закрыт",
                severity="warning",
            )
            return
        self.app.push_screen(LessonScreen(self.store, index))

    def action_themes(self) -> None:
        self.app.push_screen(ThemeScreen(self.store))

    def action_quit(self) -> None:
        self.app.exit()


class CoachApp(App):
    """Тренажёр Python "Maestro7IT Code Coach"."""

    TITLE = __title__
    SUB_TITLE = __author__ + " · " + __school__

    CSS = """
    Screen {
        layout: vertical;
    }
    """

    BINDINGS: ClassVar[list] = [
        ("ctrl+q", "quit", "Выход"),
        ("ctrl+t", "themes", "Тема"),
    ]

    def __init__(
        self,
        store: Optional[ProgressStore] = None,
        theme: Optional[str] = None,
        theme_mode: Optional[str] = None,
        theme_schedule: Optional[str] = None,
        no_color: bool = False,
    ) -> None:
        # NO_COLOR управляет монохромом Textual. Тренажёр — цветное
        # приложение, поэтому по умолчанию переменную убираем из окружения
        # (она часто наследуется от оболочки или агента); флаг --no-color,
        # наоборот, включает монохром явно.
        if no_color:
            os.environ["NO_COLOR"] = "1"
        else:
            os.environ.pop("NO_COLOR", None)
        super().__init__()
        self.store = store or ProgressStore()
        self._requested_theme = theme
        # Переопределения режима из CLI (--theme-mode, --theme-schedule)
        self._requested_mode = theme_mode
        self._requested_schedule = theme_schedule

    def on_mount(self) -> None:
        register_themes(self)
        self.theme = self._initial_theme()
        self.push_screen(MainMenuScreen(self.store))
        # Автопереключение темы: раз в THEME_CHECK_INTERVAL секунд
        # проверяем системную тему и расписание (не в manual-режиме).
        self.set_interval(THEME_CHECK_INTERVAL, self._apply_theme_mode)

    def _resolved_mode(self) -> str:
        """Режим темы: сначала CLI, затем сохранённый в прогрессе."""
        if self._requested_mode:
            return self._requested_mode
        try:
            return self.store.load_theme_mode()
        except OSError:
            return MODE_MANUAL

    def _scheduled_theme(self) -> str:
        """Тема по расписанию из прогресса или из CLI."""
        progress = self.store.load()
        dark_from, dark_to = progress.theme_schedule_times
        if self._requested_schedule:
            from .theme_mode import parse_schedule

            parsed = parse_schedule(self._requested_schedule)
            if parsed:
                dark_from, dark_to = parsed
        return theme_for_time(datetime.now(), dark_from, dark_to)

    def _auto_theme(self) -> Optional[str]:
        """Тема для автопринятия (system/schedule); None — ручной режим."""
        mode = self._resolved_mode()
        if mode == MODE_SYSTEM:
            return detect_system_theme()
        if mode == MODE_SCHEDULE:
            return self._scheduled_theme()
        return None

    def _apply_theme_mode(self) -> None:
        """Применить автотему, если режим не ручной и тема изменилась."""
        target = self._auto_theme()
        if target and self.theme != target:
            self.theme = target

    def _initial_theme(self) -> str:
        """Тема из флага --theme, автотемы, сохранённая, иначе тёмная."""
        # Явный --theme имеет наивысший приоритет (разовый запуск)
        if self._requested_theme:
            resolved = resolve_theme(self._requested_theme)
            if resolved:
                return resolved
        auto = self._auto_theme()
        if auto:
            return auto
        try:
            saved = self.store.load_theme()
        except OSError:
            saved = None
        return resolve_theme(saved) or DEFAULT_THEME

    def action_themes(self) -> None:
        self.push_screen(ThemeScreen(self.store))


def run_app(
    store: Optional[ProgressStore] = None,
    theme: Optional[str] = None,
    theme_mode: Optional[str] = None,
    theme_schedule: Optional[str] = None,
    no_color: bool = False,
) -> None:
    """Запустить тренажёр в интерактивном режиме."""
    CoachApp(
        store=store,
        theme=theme,
        theme_mode=theme_mode,
        theme_schedule=theme_schedule,
        no_color=no_color,
    ).run()
