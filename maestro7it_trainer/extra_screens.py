"""Экраны: выбор языка, достижения, справка.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import ClassVar, Optional

from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import Screen
from textual.widgets import Header, Input, ListItem, ListView, Static

from .achievements import (
    ACHIEVEMENTS,
    ACHIEVEMENTS_TOTAL,
    achievement_description,
    achievement_title,
)
from .content import LESSONS, task_by_id
from .content.localized import task_title
from .course_search import SearchHit, search_course
from .i18n import (
    LANGUAGES,
    apply_app_binding_translations,
    apply_binding_translations,
    get_language,
    language_name,
    set_language,
    t,
)
from .library_reference import reference_markdown
from .progress import ProgressStore
from .python_cheatsheet import cheatsheet_markdown
from .ui_widgets import CopyableMarkdown, M7TFooter, NonWrappingListView, escape_markup

# -------------------------------------------------------------------
# QR-код СБП (мерчант Т-Банка, ссылка tbank-online.com): матрица
# захардкожена, чтобы не тянуть зависимость qrcode и не читать PNG
# в терминале.
# -------------------------------------------------------------------
_QR_MATRIX = (
    "111111101001110101100100101111111",
    "100000100110010010011110101000001",
    "101110100010100010101011001011101",
    "101110100000110010000100101011101",
    "101110100101000101010110001011101",
    "100000100010111101001100101000001",
    "111111101010101010101010101111111",
    "000000001011001011000101100000000",
    "110110100111011101111100001000001",
    "011000001100100100101000000011101",
    "000011100011011000101001111110011",
    "001000011111101110101110001111111",
    "000001110101110110010001111111101",
    "011011000000010110110011001101111",
    "001001100101100011010001100001000",
    "100101000101000000010001000110110",
    "100101100100000110101001010110011",
    "010001010111100011111011101101100",
    "110111100001001011001000101100010",
    "100101000000100111100101010000010",
    "111110101110110111110100111000000",
    "111000000110001010110000010110111",
    "101010110000111010011000101011001",
    "100110011010011100101110001110000",
    "110001100000011111111001111110001",
    "000000001000111110101010100010111",
    "111111100000000111010001101010000",
    "100000100000110001000001100011000",
    "101110101011101101100000111110000",
    "101110101001001011001011011100110",
    "101110100110111011011100101010011",
    "100000101111011011100111001111100",
    "111111101101110110111001011011000",
)


def _qr_rich() -> str:
    """QR как Rich-разметка: полные блоки █, каждые 2 строки матрицы — 1 строка.

    При нечётном числе строк матрицы последняя строка отображается верхней
    половиной блока (▀/пробел), нижняя половина остаётся пустой.
    """
    lines = []
    row_index = 0
    while row_index < len(_QR_MATRIX):
        row_top = _QR_MATRIX[row_index]
        row_bot = _QR_MATRIX[row_index + 1] if row_index + 1 < len(_QR_MATRIX) else ""
        line = []
        for col in range(len(row_top)):
            upper = row_top[col] == "1"
            lower = col < len(row_bot) and row_bot[col] == "1"
            if upper and lower:
                line.append("█")
            elif upper:
                line.append("▀")
            elif lower:
                line.append("▄")
            else:
                line.append(" ")
        lines.append("".join(line))
        row_index += 2
    return "\n".join(lines)


# -------------------------------------------------------------------
# Экран выбора языка
# -------------------------------------------------------------------


class LanguageScreen(Screen):
    """Список языков интерфейса: стрелки — выбор, Enter — применить."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "cancel", "binding_cancel", id="binding_cancel"),
    ]

    DEFAULT_CSS = """
    #lang_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #lang_list {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
    }
    #lang_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    """

    def __init__(self, store: ProgressStore) -> None:
        super().__init__()
        self.store = store

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="lang_header")
            yield NonWrappingListView(id="lang_list")
            yield Static(id="lang_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("language_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self._refresh_header()
        lang_list = self.query_one("#lang_list", NonWrappingListView)
        current = get_language()
        for code, name in LANGUAGES.items():
            mark = "●" if code == current else "○"
            label = f"[b]{mark} {name}[/]  [dim]({code})[/]"
            item = ListItem(Static(label, markup=True))
            item.code = code  # type: ignore[attr-defined]
            lang_list.append(item)
        if lang_list.children:
            for index, child in enumerate(lang_list.children):
                if getattr(child, "code", "") == current:
                    lang_list.index = index
                    break
            if lang_list.index is None:
                lang_list.index = 0

    def _refresh_header(self) -> None:
        header = self.query_one("#lang_header", Static)
        current = get_language()
        header.update(
            f"[b]{t('language_title')}[/]  [dim]{t('language_content_note')}[/]\n"
            f"[dim]{t('language_current')}: {language_name(current)}[/]"
        )

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        code = getattr(event.item, "code", None)
        if code is None:
            return
        set_language(code)
        try:
            self.store.save_language(code)
        except OSError:
            pass
        self.app.notify(
            t("language_saved", name=LANGUAGES.get(code, code)),
            title=t("language_title"),
            severity="information",
        )
        self.app.pop_screen()

    def action_cancel(self) -> None:
        self.app.pop_screen()


# -------------------------------------------------------------------
# Экран достижений
# -------------------------------------------------------------------


class AchievementsScreen(Screen):
    """Список всех достижений с иконками и статусами."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "back", "binding_esc", id="binding_esc"),
    ]

    DEFAULT_CSS = """
    #ach_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #ach_list {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
    }
    """

    def __init__(self, store: ProgressStore) -> None:
        super().__init__()
        self.store = store

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="ach_header")
            yield NonWrappingListView(id="ach_list")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("achievements_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self._refresh()

    def on_screen_resume(self) -> None:
        self._refresh()

    def _refresh(self) -> None:
        progress = self.store.load()
        unlocked_ids = set(progress.achievements.keys())
        unlocked_count = sum(1 for a in ACHIEVEMENTS if a["id"] in unlocked_ids)
        header = self.query_one("#ach_header", Static)
        header.update(
            f"[b]{t('achievements_title')}[/]  "
            f"[dim]{t('achievements_progress', unlocked=unlocked_count, total=ACHIEVEMENTS_TOTAL)}[/]"
        )
        ach_list = self.query_one("#ach_list", NonWrappingListView)
        ach_list.clear()
        for ach in ACHIEVEMENTS:
            is_unlocked = ach["id"] in unlocked_ids
            icon = ach["icon"]
            title = achievement_title(ach)
            desc = achievement_description(ach)
            status = "" if is_unlocked else f"  [dim]({t('achievement_locked')})[/]"
            color = "green" if is_unlocked else "dim"
            label = (
                f"[{color}]{icon} {escape_markup(title)}[/]  [dim]{escape_markup(desc)}{status}[/]"
            )
            item = ListItem(Static(label, markup=True))
            item.ach_id = ach["id"]  # type: ignore[attr-defined]
            ach_list.append(item)

    def action_back(self) -> None:
        self.app.pop_screen()


# -------------------------------------------------------------------
# Экран справки
# -------------------------------------------------------------------


class HelpScreen(Screen):
    """Справка по клавишам и команде."""

    DEFAULT_CSS = """
    #help_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #help_scroll {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
    }
    #help_keys {
        height: auto;
        width: 100%;
        padding: 1 2;
    }
    #help_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    .scroll_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    """

    BINDINGS: ClassVar[list] = [
        Binding("escape", "back", "binding_esc", id="binding_esc"),
    ]

    def __init__(self) -> None:
        super().__init__()

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="help_header")
            with VerticalScroll(id="help_scroll"):
                yield Static(id="help_keys", markup=True)
            yield Static(t("scroll_hint"), classes="scroll_hint")
            yield Static(id="help_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("help_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self._refresh()

    def _refresh(self) -> None:
        from . import __author__, __email__, __school__, __site__, __title__, __version__
        from .checker import TIME_LIMIT
        from .student_packages import student_python_executable

        header = self.query_one("#help_header", Static)
        header.update(
            f"[b]{t('help_title')}[/]  "
            f"[dim]{__title__} {__version__} · {__author__} · {__school__} · {__site__}[/]"
        )
        keys = self.query_one("#help_keys", Static)
        t_run = t("binding_run")
        t_check = t("binding_check")
        t_hint = t("binding_hint")
        t_themes = t("binding_themes")
        t_back = t("binding_back_tasks")
        t_achievements = t("binding_achievements")
        t_language = t("binding_language")
        t_support = t("binding_support")
        t_random = t("binding_random")
        t_continue = t("binding_continue")
        t_reset_code = t("binding_reset_code")
        t_ai_chat = t("binding_ai_chat")
        t_ask_mentor = t("binding_ask_mentor")
        t_previous = t("binding_previous")
        t_next = t("binding_next")
        t_quit = t("binding_quit")
        t_select_block = t("binding_select_all_under_mouse")
        t_help = t("help_help")
        keys.update(
            f"[b]{t('help_keys_header')}[/]\n\n"
            f"  [b]Ctrl+R[/]  {escape_markup(t_run)}\n"
            f"  [b]Ctrl+S[/]  {escape_markup(t_check)}\n"
            f"  [b]Ctrl+H[/]  {escape_markup(t_hint)}\n"
            f"  [b]Ctrl+O[/]  {escape_markup(t_reset_code)}\n"
            f"  [b]Alt+←[/]   {escape_markup(t_previous)}\n"
            f"  [b]Alt+→[/]   {escape_markup(t_next)}\n"
            f"  [b]Ctrl+P[/]  {escape_markup(t_random)}\n"
            f"  [b]Ctrl+U[/]  {escape_markup(t_continue)}\n"
            f"  [b]Ctrl+F[/]  {escape_markup(t('binding_search'))}\n"
            f"  [b]Ctrl+B[/]  {escape_markup(t('binding_bookmarks'))} / "
            f"{escape_markup(t('binding_toggle_bookmark'))}\n"
            f"  [b]Ctrl+K[/]  {escape_markup(t('binding_cheatsheet'))}\n"
            f"  [b]Shift+Ctrl+S[/]  {escape_markup(t('binding_export_code'))}\n"
            f"  [b]Ctrl+G[/]  {escape_markup(t_ai_chat)} ({escape_markup(t_ask_mentor)})\n"
            f"  [b]Ctrl+N[/]  {escape_markup(t('binding_music'))}"
            f"  [dim]({escape_markup(t('binding_music_sleep'))}: S · "
            f"{escape_markup(t('binding_music_favorite'))}: F)[/]\n"
            f"  [b]Ctrl+T[/]  {escape_markup(t_themes)}\n"
            f"  [b]Ctrl+L[/]  {escape_markup(t_language)}\n"
            f"  [b]Ctrl+A[/]  {escape_markup(t_achievements)}\n"
            f"  [b]Shift+Ctrl+A[/]  {escape_markup(t_select_block)}\n"
            f"  [b]Ctrl+D[/]  {escape_markup(t_support)}\n"
            f"  [b]Ctrl+?[/]  {escape_markup(t_help)}\n"
            f"  [b]F1[/]       {escape_markup(t_help)}\n"
            f"  [b]Esc[/]     {escape_markup(t_back)}\n"
            f"  [b]Ctrl+Q[/]   {escape_markup(t_quit)}\n\n"
            f"[b]{t('help_about_header')}[/]\n"
            f"  {escape_markup(__title__)} v{__version__}\n"
            f"  {t('help_author')}: {escape_markup(__author__)} · {escape_markup(__school__)}\n"
            f"  {escape_markup(__site__)} · {escape_markup(__email__)}\n"
            f"  {escape_markup(t('help_time_limit', limit=TIME_LIMIT))}\n"
            f"  {escape_markup(t('help_pip_libs', python=student_python_executable()))}\n"
            f"  {escape_markup(t('help_cli_offline'))}"
        )
        hint = self.query_one("#help_hint", Static)
        hint.update(t("help_esc"))
        self.query_one("#help_scroll", VerticalScroll).focus(scroll_visible=False)

    def action_back(self) -> None:
        self.app.pop_screen()


# -------------------------------------------------------------------
# Поиск по курсу и закладки
# -------------------------------------------------------------------


def _open_search_hit(app: App, store: ProgressStore, hit: SearchHit) -> None:
    from .screens import LessonScreen, TaskScreen

    if hit.task_index is None:
        app.push_screen(LessonScreen(store, hit.lesson_index))
    else:
        app.push_screen(TaskScreen(store, hit.lesson_index, hit.task_index))


def _indices_for_task(task_id: str) -> Optional[tuple[int, int]]:
    for lesson_index, lesson in enumerate(LESSONS):
        for task_index, task in enumerate(lesson["tasks"]):
            if task["id"] == task_id:
                return lesson_index, task_index
    return None


class CourseSearchScreen(Screen):
    """Поиск задач и уроков по названию, id или фрагменту теории."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "cancel", "binding_cancel", id="binding_cancel"),
    ]

    DEFAULT_CSS = """
    #search_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #search_query {
        margin: 0 1;
    }
    #search_results {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
        overflow-y: auto;
    }
    #search_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    """

    def __init__(self, store: ProgressStore, initial_query: str = "") -> None:
        super().__init__()
        self.store = store
        self._initial_query = initial_query

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="search_header")
            yield Input(placeholder="", id="search_query")
            yield NonWrappingListView(id="search_results")
            yield Static(id="search_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("search_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self.query_one("#search_header", Static).update(f"[b]{t('search_title')}[/]")
        self.query_one("#search_hint", Static).update(t("search_hint"))
        query = self.query_one("#search_query", Input)
        query.placeholder = t("search_placeholder")
        if self._initial_query:
            query.value = self._initial_query
        self._refresh_results(query.value)
        query.focus()

    def on_input_changed(self, event: Input.Changed) -> None:
        if event.input.id != "search_query":
            return
        self._refresh_results(event.value)

    def _refresh_results(self, query: str) -> None:
        results = self.query_one("#search_results", NonWrappingListView)
        results.clear()
        hits = search_course(query)
        if not query.strip():
            empty = ListItem(Static(t("search_type_query"), markup=True))
            results.append(empty)
        elif not hits:
            empty = ListItem(Static(t("search_no_hits"), markup=True))
            results.append(empty)
        else:
            for hit in hits:
                item = ListItem(Static(hit.label, markup=True))
                item.search_hit = hit  # type: ignore[attr-defined]
                results.append(item)
        if results.children:
            results.index = 0

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        hit = getattr(event.item, "search_hit", None)
        if not isinstance(hit, SearchHit):
            return
        self.app.pop_screen()
        _open_search_hit(self.app, self.store, hit)

    def action_cancel(self) -> None:
        self.app.pop_screen()


class LibraryReferenceScreen(Screen):
    """Справочник библиотек: stdlib и популярные pip-пакеты."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "cancel", "binding_cancel", id="binding_cancel"),
    ]

    DEFAULT_CSS = """
    #libref_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #libref_scroll {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
    }
    #libref_body {
        height: auto;
        width: 100%;
        padding: 0 2;
        background: transparent;
    }
    """

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="libref_header")
            with VerticalScroll(id="libref_scroll"):
                yield CopyableMarkdown("", id="libref_body")
            yield Static(t("scroll_hint"), classes="scroll_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("libref_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self.query_one("#libref_header", Static).update(f"[b]{t('libref_title')}[/]")
        self.query_one("#libref_body", CopyableMarkdown).update(reference_markdown())
        self.query_one("#libref_scroll", VerticalScroll).focus(scroll_visible=False)

    def on_screen_resume(self) -> None:
        self.query_one("#libref_body", CopyableMarkdown).update(reference_markdown())

    def action_cancel(self) -> None:
        self.app.pop_screen()


class CheatSheetScreen(Screen):
    """Краткая шпаргалка по синтаксису Python."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "cancel", "binding_cancel", id="binding_cancel"),
    ]

    DEFAULT_CSS = """
    #cheat_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #cheat_scroll {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
    }
    #cheat_body {
        height: auto;
        width: 100%;
        padding: 0 2;
        background: transparent;
    }
    """

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="cheat_header")
            with VerticalScroll(id="cheat_scroll"):
                yield CopyableMarkdown("", id="cheat_body")
            yield Static(t("scroll_hint"), classes="scroll_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("cheatsheet_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self.query_one("#cheat_header", Static).update(f"[b]{t('cheatsheet_title')}[/]")
        self.query_one("#cheat_body", CopyableMarkdown).update(cheatsheet_markdown())
        self.query_one("#cheat_scroll", VerticalScroll).focus(scroll_visible=False)

    def on_screen_resume(self) -> None:
        self.query_one("#cheat_body", CopyableMarkdown).update(cheatsheet_markdown())

    def action_cancel(self) -> None:
        self.app.pop_screen()


class BookmarksScreen(Screen):
    """Список задач, отмеченных закладкой."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "cancel", "binding_cancel", id="binding_cancel"),
    ]

    DEFAULT_CSS = """
    #bm_header {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #bm_list {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
        overflow-y: auto;
    }
    #bm_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    """

    def __init__(self, store: ProgressStore) -> None:
        super().__init__()
        self.store = store

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="bm_header")
            yield NonWrappingListView(id="bm_list")
            yield Static(id="bm_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("bookmarks_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self._refresh()

    def on_screen_resume(self) -> None:
        self._refresh()

    def _refresh(self) -> None:
        progress = self.store.load()
        self.query_one("#bm_header", Static).update(
            f"[b]{t('bookmarks_title')}[/]  [dim]({len(progress.bookmarks)})[/]"
        )
        self.query_one("#bm_hint", Static).update(t("bookmarks_hint"))
        bm_list = self.query_one("#bm_list", NonWrappingListView)
        bm_list.clear()
        if not progress.bookmarks:
            bm_list.append(ListItem(Static(t("bookmarks_empty"), markup=True)))
        else:
            for task_id in progress.bookmarks:
                task = task_by_id(task_id)
                indices = _indices_for_task(task_id)
                if task is None or indices is None:
                    label = f"[dim]{escape_markup(task_id)}[/]"
                    lesson_index, task_index = None, None
                else:
                    lesson_index, task_index = indices
                    label = (
                        f"★ {lesson_index + 1}.{task_index + 1} "
                        f"{escape_markup(task_title(task))}  "
                        f"[dim]{task_id}[/]"
                    )
                item = ListItem(Static(label, markup=True))
                item.lesson_index = lesson_index  # type: ignore[attr-defined]
                item.task_index = task_index  # type: ignore[attr-defined]
                bm_list.append(item)
        if bm_list.children:
            bm_list.index = 0

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        lesson_index = getattr(event.item, "lesson_index", None)
        task_index = getattr(event.item, "task_index", None)
        if lesson_index is None or task_index is None:
            return
        from .screens import TaskScreen

        self.app.pop_screen()
        self.app.push_screen(TaskScreen(self.store, lesson_index, task_index))

    def action_cancel(self) -> None:
        self.app.pop_screen()


# -------------------------------------------------------------------
# Экран поддержки автора
# -------------------------------------------------------------------


# -------------------------------------------------------------------
# Ссылки автора в сети (синхронизированы с секцией "Контакты" README).
# -------------------------------------------------------------------
AUTHOR_LINKS = (
    ("Rutube", "https://rutube.ru/channel/83050882/"),
    ("GitHub", "https://github.com/QuadDarv1ne"),
    ("VK", "https://vk.com/maestro7it"),
    ("VK Video", "https://live.vkvideo.ru/quadd4rv1n7"),
    ("ORCID", "https://orcid.org/0009-0007-7605-539X"),
    ("Stepik", "https://stepik.org/users/150943726/teach"),
    ("Chess", "https://worldchess.com/profile/1094367"),
)


class SupportScreen(Screen):
    """Как поддержать автора: СБП по телефону, QR-код, реквизиты."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "back", "binding_esc", id="binding_esc"),
    ]

    DEFAULT_CSS = """
    #support_body {
        height: auto;
        padding: 1 2;
        margin: 1 2 0 2;
        border: round $primary;
        background: $panel;
    }
    #support_layout {
        height: 1fr;
    }
    #support_qr {
        width: 1fr;
        padding: 1 2;
        content-align: center middle;
    }
    #support_details {
        width: 1fr;
        height: 1fr;
        padding: 1 2;
        border-left: round $accent;
        overflow-y: auto;
    }
    #support_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    """

    def __init__(self, store: ProgressStore) -> None:
        super().__init__()
        self.store = store

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="support_body", markup=True)
            with Horizontal(id="support_layout"):
                yield Static(_qr_rich(), id="support_qr", markup=True)
                yield Static(id="support_details", markup=True)
            yield Static(id="support_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("support_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self._refresh()

    def on_screen_resume(self) -> None:
        self._refresh()

    def _refresh(self) -> None:
        body = self.query_one("#support_body", Static)
        body.update(
            f"[b]{t('support_title')}[/]\n"
            f"{escape_markup(t('support_intro'))}\n"
            f"[b]{escape_markup(t('support_sbp_phone'))}[/]"
        )
        details = self.query_one("#support_details", Static)
        # URL в link= обязательно в кавычках: парсер разметки Textual
        # ломается на "://" в значении без кавычек.
        links = "\n".join(f'  [blue link="{url}"]{name}[/]' for name, url in AUTHOR_LINKS)
        details.update(
            f"[b]{t('support_details_header')}[/]\n"
            f"{t('support_recipient')}: Дуплей Максим Игоревич\n"
            f'{t("support_bank")}: АО "ТБанк"\n'
            f"{t('support_account')}: 40817810500019082167\n"
            f"{t('support_bik')}: 044525974\n"
            f"{t('support_invoice_note')}\n\n"
            f"[b]{t('support_links_header')}[/]\n{links}"
        )
        hint = self.query_one("#support_hint", Static)
        hint.update(t("support_hint_line"))

    def action_back(self) -> None:
        self.app.pop_screen()
