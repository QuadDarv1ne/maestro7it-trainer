"""Главный экран приложения: статистика, список уроков, прогресс курса.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import os
from datetime import date, datetime, timedelta
from typing import Any, ClassVar, List, Optional

from textual import events, work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal
from textual.screen import Screen
from textual.widgets import Header, ListItem, ListView, Markdown, ProgressBar, Static

from . import __author__, __email__, __school__, __site__, __title__, __version__
from .ai_chat import AIChatScreen
from .content import (
    LESSONS,
    TOTAL_TASKS,
    continue_task,
    lesson_solved_count,
    lesson_unlocked,
    practice_choice,
)
from .content.localized import lesson_title, task_title
from .editor import EditorContextMenu, TextContextMenu
from .extra_screens import (
    AchievementsScreen,
    BookmarksScreen,
    CheatSheetScreen,
    CourseSearchScreen,
    HelpScreen,
    LanguageScreen,
    LibraryReferenceScreen,
    SupportScreen,
)
from .i18n import apply_app_binding_translations, apply_binding_translations, set_language, t
from .music import MusicPlayer
from .music_screen import MusicScreen
from .progress import ProgressStore
from .repetition_path import (
    load_path_task_ids,
    path_available,
    path_location,
    path_progress_label,
)
from .screens import LessonScreen, TaskScreen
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
from .ui_widgets import (
    ContextMenuRequested,
    M7TFooter,
    NonWrappingListView,
    TextCopyRequested,
    TextInputWidget,
    escape_markup,
)


def _banner() -> str:
    """Баннер главного экрана; строится при показе, чтобы учесть язык."""
    return (
        "[b]" + __title__ + "[/] [dim]v" + __version__ + "[/]\n"
        "[dim]" + t("app_subtitle") + "[/]\n"
        "[dim]" + __author__ + " · " + __school__ + "[/]\n"
        "[dim]" + __site__ + " · " + __email__ + "[/]"
    )


class MainMenuScreen(Screen):
    """Экран выбора урока с панелью прогресса."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "quit", "binding_quit", id="binding_quit"),
        Binding("ctrl+p", "random_task", "binding_random", id="binding_random"),
        Binding("ctrl+u", "continue_course", "binding_continue", id="binding_continue"),
        Binding("f1", "help", "binding_help", id="binding_help"),
        Binding("ctrl+t", "themes", "binding_themes", id="binding_themes"),
        Binding("ctrl+l", "language", "binding_language", id="binding_language"),
        Binding("ctrl+a", "achievements", "binding_achievements", id="binding_achievements"),
        Binding("ctrl+d", "support", "binding_support", id="binding_support"),
        Binding("ctrl+g", "ai_chat", "binding_ai_chat", id="binding_ai_chat"),
        Binding("ctrl+?", "help", "binding_help", id="binding_help"),
        Binding("ctrl+f", "search", "binding_search", id="binding_search"),
        Binding("ctrl+b", "bookmarks", "binding_bookmarks", id="binding_bookmarks"),
        Binding("ctrl+k", "cheatsheet", "binding_cheatsheet", id="binding_cheatsheet"),
        Binding("ctrl+n", "music", "binding_music", id="binding_music"),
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

    def __init__(self, store: ProgressStore, check_updates: bool = True) -> None:
        super().__init__()
        self.store = store
        self._check_updates = check_updates

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        yield Static(_banner(), id="banner")
        with Horizontal(id="stats_row"):
            yield Static(id="stats")
            yield Static(id="stats_right")
        yield NonWrappingListView(id="lesson_list")
        with Horizontal(id="progress_row"):
            yield ProgressBar(id="course_progress", show_percentage=False, show_eta=False)
            yield Static(id="progress_label")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("main_menu")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self.refresh_all()
        if self._check_updates:
            self.set_timer(1.5, self._start_update_check, name="pypi_update_check")

    @work(thread=True, group="update_check", exclusive=True)
    def _start_update_check(self) -> None:
        from . import __version__
        from .update_check import (
            fetch_pypi_latest_version,
            is_newer_version,
            should_check_today,
            update_checks_disabled,
        )

        if update_checks_disabled():
            return
        progress = self.store.load()
        if not should_check_today(progress.pypi_check_date):
            return
        latest = fetch_pypi_latest_version()
        # Запись из фонового потока — на главный поток: иначе гонка с
        # сохранением решения задачи (два load-modify-save одновременно).
        self.app.call_from_thread(self.store.mark_pypi_checked)
        if not latest or not is_newer_version(latest, __version__):
            return
        self.app.call_from_thread(self._notify_new_version, latest)

    def _notify_new_version(self, latest: str) -> None:
        from . import __version__

        self.app.notify(
            t("update_available_body", current=__version__, latest=latest),
            title=t("update_available_title"),
            severity="information",
            timeout=12,
        )

    def on_screen_resume(self) -> None:
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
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
            t("progress_label", solved=stats["solved"], total=TOTAL_TASKS, percent=percent)
        )

    def _refresh_stats(self, stats: dict) -> None:
        nxt = stats["next_level"]
        if nxt is None:
            level_line = f"[green]{t('max_level_reached')}[/]"
        else:
            level_line = t("until_level", name=nxt[0], xp=nxt[2])

        left = [
            f"[b]{t('level')} {stats['level']}[/b] · [cyan]{stats['level_name']}[/]",
            f"{t('xp')}: [b]{stats['xp']}[/]",
            level_line,
            f"{t('streak')}: [b]{stats['streak']}[/] {t('days')} · {t('best_streak')}: [b]{stats['best_streak']}[/]",
        ]
        left.append(self._activity_heatmap(stats))
        self.query_one("#stats", Static).update("\n".join(left))

        right = [
            f"[b]{t('solved_tasks_of')}[/]  {stats['solved']} {t('of')} {stats['total_tasks']}",
            f"[b]{t('achievements_word')}[/]   {stats['achievements']} {t('of')} {stats['achievements_total']}",
            f"[b]{t('theme')}[/]         {theme_title(self.app.theme)}",
            f"[dim]{t('change_theme_hint')}[/]",
            f"[dim]{t('change_language_hint')}[/]",
        ]
        daily_goal = int(stats.get("daily_goal") or 0)
        if daily_goal:
            done = int(stats.get("solved_today") or 0)
            line = t("daily_goal_progress", done=done, goal=daily_goal)
            if done >= daily_goal:
                line = f"[green]{line} ✓[/]"
            right.insert(1, f"[b]{t('daily_goal_label')}[/]        {line}")
        if getattr(self.app, "exam_mode", False):
            right.insert(0, f"[yellow bold]{t('exam_mode_active')}[/]")
        self.query_one("#stats_right", Static).update("\n".join(right))

    def _activity_heatmap(self, stats: dict) -> str:
        """Теплокарта активности за 4 недели: квадраты ▫▪█ по числу решённых задач.

        0 задач — тусклый квадрат, 1-2 — зелёный, 3-4 — яркий зелёный,
        5+ — жирный яркий зелёный (насыщенность = интенсивность занятий).
        """
        progress = self.store.load()
        today = date.today()
        cells: List[str] = []
        for offset in range(27, -1, -1):
            day = (today - timedelta(days=offset)).isoformat()
            count = sum(1 for d in progress.solved.values() if d == day)
            if count == 0:
                cells.append("[dim]▫[/]")
            elif count <= 2:
                cells.append("[green]▪[/]")
            elif count <= 4:
                cells.append("[bold green]▪[/]")
            else:
                cells.append("[bold green]█[/]")
        # Ячейки уже идут от старых к новым: слева прошлые недели,
        # справа текущая (как на GitHub). Резать нужно список, не строку,
        # иначе цветовые теги порвутся посередине.
        weeks = [cells[i : i + 7] for i in range(0, 28, 7)]
        return f"[dim]{t('activity_heatmap')}[/] " + " ".join("".join(w) for w in weeks)

    @staticmethod
    def _lesson_item_key(item: object) -> tuple:
        """Ключ пункта меню — чтобы вернуть курсор после перестройки списка."""
        if getattr(item, "is_continue", False):
            return ("continue",)
        if getattr(item, "is_repetition_path", False):
            return ("path",)
        if getattr(item, "is_bookmarks", False):
            return ("bookmarks",)
        if getattr(item, "is_exam_toggle", False):
            return ("exam",)
        if getattr(item, "is_libraries", False):
            return ("libraries",)
        if getattr(item, "is_music", False):
            return ("music",)
        if getattr(item, "is_support", False):
            return ("support",)
        return ("lesson", getattr(item, "lesson_index", None))

    def _refresh_lessons(self, solved_ids: list) -> None:
        lesson_list = self.query_one("#lesson_list", NonWrappingListView)
        # Запомнить выбранный пункт и прокрутку: возврат с другого экрана
        # перестраивает список, но не должен сбрасывать курсор на первый.
        previous_key = None
        if lesson_list.index is not None and lesson_list.children:
            previous_key = self._lesson_item_key(lesson_list.children[lesson_list.index])
        previous_scroll = lesson_list.scroll_offset.y
        lesson_list.clear()
        progress = self.store.load()
        resume = continue_task(solved_ids, progress.last_task_id)
        if resume is not None:
            lesson_index, task_index = resume
            task = LESSONS[lesson_index]["tasks"][task_index]
            resume_label = (
                f"[bold cyan]▶[/] {escape_markup(t('menu_continue_item'))}: "
                f"{lesson_index + 1}.{task_index + 1} "
                f"{escape_markup(task_title(task))}"
            )
            resume_item = ListItem(Static(resume_label, markup=True))
            resume_item.is_continue = True  # type: ignore[attr-defined]
            resume_item.lesson_index = lesson_index  # type: ignore[attr-defined]
            resume_item.task_index = task_index  # type: ignore[attr-defined]
            lesson_list.append(resume_item)

        if path_available(solved_ids):
            path_ids = load_path_task_ids()
            loc = path_location(progress)
            if loc is not None and path_ids:
                lesson_index, task_index = loc
                task = LESSONS[lesson_index]["tasks"][task_index]
                step = path_progress_label(progress.repetition_path_index, len(path_ids))
                path_label = (
                    f"[bold magenta]↻[/] {escape_markup(t('menu_repetition_path'))} "
                    f"[dim]({step})[/]: {lesson_index + 1}.{task_index + 1} "
                    f"{escape_markup(task_title(task))}"
                )
                path_item = ListItem(Static(path_label, markup=True))
                path_item.is_repetition_path = True  # type: ignore[attr-defined]
                path_item.lesson_index = lesson_index  # type: ignore[attr-defined]
                path_item.task_index = task_index  # type: ignore[attr-defined]
                lesson_list.append(path_item)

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

            label = (
                f"{marker} {index + 1:2}. {escape_markup(lesson_title(lesson))}"
                f"  [dim]{solved}/{total}[/]"
            )
            if not unlocked:
                label += f"  [dim]({t('locked')})[/]"

            item = ListItem(Static(label, markup=True))
            item.lesson_index = index  # type: ignore[attr-defined]
            item.unlocked = unlocked  # type: ignore[attr-defined]
            lesson_list.append(item)

        bookmark_count = len(progress.bookmarks)
        bm_label = t("menu_bookmarks_item")
        if bookmark_count:
            bm_label = f"★ {bm_label}  [dim]({bookmark_count})[/]"
        bookmarks_item = ListItem(Static(bm_label, markup=True))
        bookmarks_item.is_bookmarks = True  # type: ignore[attr-defined]
        lesson_list.append(bookmarks_item)

        exam_on = getattr(self.app, "exam_mode", False)
        exam_label = t("menu_exam_off") if exam_on else t("menu_exam_on")
        if exam_on:
            exam_label = f"[yellow]{exam_label}[/]"
        exam_item = ListItem(Static(exam_label, markup=True))
        exam_item.is_exam_toggle = True  # type: ignore[attr-defined]
        lesson_list.append(exam_item)

        libref_item = ListItem(Static(t("menu_libraries_item"), markup=True))
        libref_item.is_libraries = True  # type: ignore[attr-defined]
        lesson_list.append(libref_item)

        music_item = ListItem(Static(t("menu_music_item"), markup=True))
        music_item.is_music = True  # type: ignore[attr-defined]
        lesson_list.append(music_item)

        # Пункт "Поддержать автора" в конце списка уроков
        support_item = ListItem(Static(t("menu_support_item"), markup=True))
        support_item.is_support = True  # type: ignore[attr-defined]
        lesson_list.append(support_item)

        # Вернуть курсор на прежний пункт (или на первый, если список
        # изменился) — иначе Enter не сработает до нажатия стрелки.
        restore = 0
        if previous_key is not None:
            for pos, candidate in enumerate(lesson_list.children):
                if self._lesson_item_key(candidate) == previous_key:
                    restore = pos
                    break
        if lesson_list.children:
            lesson_list.index = restore
            if previous_scroll:
                lesson_list.scroll_to(y=previous_scroll, animate=False)

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        item = event.item
        if getattr(item, "is_bookmarks", False):
            self.action_bookmarks()
            return
        if getattr(item, "is_exam_toggle", False):
            self.action_toggle_exam()
            return
        if getattr(item, "is_libraries", False):
            self.action_libraries()
            return
        if getattr(item, "is_music", False):
            self.action_music()
            return
        if getattr(item, "is_support", False):
            self.app.push_screen(SupportScreen(self.store))
            return
        if getattr(item, "is_continue", False):
            lesson_index = getattr(item, "lesson_index", None)
            task_index = getattr(item, "task_index", None)
            if lesson_index is not None and task_index is not None:
                self.app.push_screen(TaskScreen(self.store, lesson_index, task_index))
            return
        if getattr(item, "is_repetition_path", False):
            lesson_index = getattr(item, "lesson_index", None)
            task_index = getattr(item, "task_index", None)
            if lesson_index is not None and task_index is not None:
                self.app.notify(t("repetition_path_notify"), title=t("menu_repetition_path"))
                self.app.push_screen(TaskScreen(self.store, lesson_index, task_index))
            return
        index = getattr(item, "lesson_index", None)
        unlocked = getattr(item, "unlocked", False)
        if index is None:
            return
        if not unlocked:
            self.app.notify(
                t("lesson_locked_notify"),
                title=t("lesson_locked_title"),
                severity="warning",
            )
            return
        self.app.push_screen(LessonScreen(self.store, index))

    def action_themes(self) -> None:
        self.app.push_screen(ThemeScreen(self.store))

    def action_random_task(self) -> None:
        """Случайная задача, а если срок повторения наступил — задача из очереди."""
        progress = self.store.load()
        solved_ids = list(progress.solved.keys())
        choice, kind = practice_choice(solved_ids, progress.reviews)
        if choice is None:
            return
        lesson_index, task_index = choice
        if kind == "review":
            self.app.notify(t("review_due_notify"), title=t("review_due_title"))
        self.app.push_screen(TaskScreen(self.store, lesson_index, task_index))

    def action_continue_course(self) -> None:
        """Продолжить с последней задачи или со следующей нерешённой."""
        progress = self.store.load()
        solved_ids = list(progress.solved.keys())
        choice = continue_task(solved_ids, progress.last_task_id)
        if choice is None:
            self.app.notify(t("cli_course_complete"), severity="information")
            return
        lesson_index, task_index = choice
        self.app.push_screen(TaskScreen(self.store, lesson_index, task_index))

    def action_language(self) -> None:
        self.app.push_screen(LanguageScreen(self.store))

    def action_achievements(self) -> None:
        self.app.push_screen(AchievementsScreen(self.store))

    def action_help(self) -> None:
        self.app.push_screen(HelpScreen())

    def action_search(self) -> None:
        self.app.push_screen(CourseSearchScreen(self.store))

    def action_bookmarks(self) -> None:
        self.app.push_screen(BookmarksScreen(self.store))

    def action_cheatsheet(self) -> None:
        self.app.push_screen(CheatSheetScreen())

    def action_libraries(self) -> None:
        self.app.push_screen(LibraryReferenceScreen())

    def action_toggle_exam(self) -> None:
        app = self.app
        if hasattr(app, "toggle_exam_mode"):
            enabled = app.toggle_exam_mode()
            if enabled:
                self.app.notify(
                    t("exam_mode_enabled"), title=t("exam_mode_title"), severity="warning"
                )
            else:
                self.app.notify(
                    t("exam_mode_disabled"), title=t("exam_mode_title"), severity="information"
                )
            self.refresh_all()

    def action_support(self) -> None:
        self.app.push_screen(SupportScreen(self.store))

    def action_ai_chat(self) -> None:
        if getattr(self.app, "exam_mode", False):
            self.app.notify(t("exam_mode_blocked"), title=t("exam_mode_title"), severity="warning")
            return
        self.app.push_screen(AIChatScreen(self.store))

    def action_music(self) -> None:
        """Открыть экран «Музыка и радио» (фоновое прослушивание)."""
        self.app.push_screen(MusicScreen(self.store))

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
        Binding("ctrl+q", "quit", "binding_quit", id="binding_quit"),
        Binding("ctrl+t", "themes", "binding_themes", id="binding_themes"),
        # Shift+Ctrl+A: выделить весь текстовый блок под курсором мыши
        # (условие задачи, вывод программы и т.д.); копируется контекстным
        # меню («Копировать выделенное») или Ctrl+C.
        Binding(
            "ctrl+shift+a",
            "select_all_under_mouse",
            "binding_select_all_under_mouse",
            show=False,
            id="binding_select_all_under_mouse",
        ),
    ]

    def __init__(
        self,
        store: Optional[ProgressStore] = None,
        theme: Optional[str] = None,
        theme_mode: Optional[str] = None,
        theme_schedule: Optional[str] = None,
        no_color: bool = False,
        language: Optional[str] = None,
        no_update_check: bool = False,
        exam_mode: bool = False,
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
        self._requested_mode = theme_mode
        self._requested_schedule = theme_schedule
        self._requested_language = language
        self._no_update_check = no_update_check
        self.exam_mode = exam_mode
        #: Общий проигрыватель на всё приложение: музыка продолжает играть
        #: в фоне при переходах между экранами и останавливается при выходе.
        self.music_player = MusicPlayer()

    def on_unmount(self) -> None:
        """Остановить фоновую музыку при закрытии тренажёра."""
        try:
            self.music_player.shutdown()
        except Exception:
            pass

    def toggle_exam_mode(self) -> bool:
        """Вкл./выкл. режим экзамена на время сессии."""
        self.exam_mode = not self.exam_mode
        return self.exam_mode

    async def on_context_menu_requested(self, event: ContextMenuRequested) -> None:
        """Открыть общее контекстное меню по запросу текстового поля."""
        await self._open_context_menu(event.target, event.x, event.y)

    async def on_text_copy_requested(self, event: TextCopyRequested) -> None:
        """Открыть меню копирования по правому клику на статическом тексте."""
        screen = self.screen
        menu = next(iter(screen.query(TextContextMenu)), None)
        if menu is None:
            menu = TextContextMenu()
            await screen.mount(menu)
        # Закрыть меню редактора, если открыто оба сразу.
        editor_menu = next(iter(screen.query(EditorContextMenu)), None)
        if editor_menu is not None and editor_menu.is_open():
            editor_menu.close()
        menu.open(event.target, event.x, event.y)

    async def _open_context_menu(self, target: TextInputWidget, x: int, y: int) -> None:
        """Открыть общее контекстное меню в текущем экране."""
        screen = self.screen
        menu = next(iter(screen.query(EditorContextMenu)), None)
        if menu is None:
            menu = EditorContextMenu()
            await screen.mount(menu)
        target.focus()
        menu.open(target, x, y)

    def on_click(self, event: events.Click) -> None:
        """Выполнять действия меню и закрывать его при клике вне меню."""
        if event.button != 1:
            return
        self._handle_menu_click(event)
        self._handle_text_menu_click(event)

    def _handle_menu_click(self, event: events.Click) -> None:
        """Клик по меню текстового поля (EditorContextMenu)."""
        menu = next(iter(self.screen.query(EditorContextMenu)), None)
        if menu is None or not menu.is_open():
            return
        widget = event.widget
        # Условие вынесено в переменную: mypy теряет сужение menu по not-None,
        # если сравнение с menu стоит прямо в заголовке if (mypy 1.x, probe12).
        is_menu_item = widget is not menu and getattr(widget, "parent", None) is menu
        if is_menu_item:
            actions = {
                "mi_select_all": "select_all",
                "mi_cut": "cut",
                "mi_copy": "copy",
                "mi_paste": "paste",
            }
            action = actions.get(getattr(widget, "id", ""))
            if action:
                menu.perform_action(action)
            menu.close()
            event.stop()
            event.prevent_default()
        else:
            menu.close()

    def _handle_text_menu_click(self, event: events.Click) -> None:
        """Клик по меню копирования статического текста (TextContextMenu)."""
        menu = next(iter(self.screen.query(TextContextMenu)), None)
        if menu is None or not menu.is_open():
            return
        widget = event.widget
        is_menu_item = widget is not menu and getattr(widget, "parent", None) is menu
        if is_menu_item:
            actions = {
                "ti_copy_selection": "copy_selection",
                "ti_copy_all": "copy_all",
            }
            action = actions.get(getattr(widget, "id", ""))
            if action:
                menu.perform_action(action)
            menu.close()
            event.stop()
            event.prevent_default()
        else:
            menu.close()

    def action_select_all_under_mouse(self) -> None:
        """Shift+Ctrl+A: выделить весь текстовый блок под курсором мыши.

        Работает для копируемых блоков (условие задачи, вывод, заголовки) и
        полей ввода; экранные биндинги (достижения) не задействуются, потому
        что shift-вариант уникален.
        """
        from .ui_widgets import CopyableStatic, widget_full_text

        screen = self.screen
        try:
            widget, _region = screen.get_widget_at(*self.mouse_position)
        except Exception:
            return
        # Блок может быть обёрнут в контейнер: проверяем сам виджет и родителей.
        node: Any = widget
        while node is not None:
            if isinstance(node, (CopyableStatic, Markdown)):
                if widget_full_text(node).strip():
                    screen._select_all_in_widget(node)
                return
            node = node.parent
        return

    def on_mount(self) -> None:
        register_themes(self)
        # Применяем язык интерфейса: флаг CLI, затем сохранённый выбор,
        # а при первом запуске — автоопределение по локали ОС.
        stored = self.store.ensure_language()
        set_language(self._requested_language or stored)
        self.theme = self._initial_theme()
        self.push_screen(MainMenuScreen(self.store, check_updates=not self._no_update_check))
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
    language: Optional[str] = None,
    no_update_check: bool = False,
    exam_mode: bool = False,
) -> None:
    """Запустить тренажёр в интерактивном режиме."""
    CoachApp(
        store=store,
        theme=theme,
        theme_mode=theme_mode,
        theme_schedule=theme_schedule,
        no_color=no_color,
        language=language,
        no_update_check=no_update_check,
        exam_mode=exam_mode,
    ).run()
