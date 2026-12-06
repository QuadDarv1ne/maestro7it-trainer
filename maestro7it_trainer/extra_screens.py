"""Экраны: выбор языка, достижения, справка.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import ClassVar

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import Screen
from textual.widgets import Footer, Header, ListItem, ListView, Static

from .achievements import (
    ACHIEVEMENTS,
    ACHIEVEMENTS_TOTAL,
    achievement_description,
    achievement_title,
)
from .i18n import (
    LANGUAGES,
    apply_binding_translations,
    get_language,
    language_name,
    set_language,
    t,
)
from .progress import ProgressStore

# -------------------------------------------------------------------
# QR-код СБП (+79150480249): матрица захардкожена, чтобы не тянуть
# зависимость qrcode и не читать PNG в терминале.
# -------------------------------------------------------------------
_QR_MATRIX = (
    "0000000000000000000000000",
    "0000000000000000000000000",
    "0011111110001010111111100",
    "0010000010100000100000100",
    "0010111010111110101110100",
    "0010111010111110101110100",
    "0010111010000010101110100",
    "0010000010001100100000100",
    "0011111110101010111111100",
    "0000000000100000000000000",
    "0010000010100101100111000",
    "0010111001111111111011000",
    "0000100110101011110101100",
    "0001010000001110101010000",
    "0011010011100111011101100",
    "0000000000101010000101100",
    "0011111110001100010011000",
    "0010000010011000101010000",
    "0010111010010100010101000",
    "0010111010000111101000000",
    "0010111010000111000111100",
    "0010000010000111110110100",
    "0011111110111010000010000",
    "0000000000000000000000000",
    "0000000000000000000000000",
)


def _qr_rich() -> str:
    """QR как Rich-разметка: полные блоки █, каждые 2 строки матрицы — 1 строка."""
    lines = []
    for top in range(0, len(_QR_MATRIX) - 1, 2):
        row_top = _QR_MATRIX[top]
        row_bot = _QR_MATRIX[top + 1]
        line = []
        for col in range(len(row_top)):
            upper = row_top[col] == "1"
            lower = row_bot[col] == "1"
            if upper and lower:
                line.append("█")
            elif upper:
                line.append("▀")
            elif lower:
                line.append("▄")
            else:
                line.append(" ")
        lines.append("".join(line))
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
            yield ListView(id="lang_list")
            yield Static(id="lang_hint")
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = t("language_title")
        apply_binding_translations(self)
        self._refresh_header()
        lang_list = self.query_one("#lang_list", ListView)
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
            yield ListView(id="ach_list")
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = t("achievements_title")
        apply_binding_translations(self)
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
        ach_list = self.query_one("#ach_list", ListView)
        ach_list.clear()
        for ach in ACHIEVEMENTS:
            is_unlocked = ach["id"] in unlocked_ids
            icon = ach["icon"]
            title = achievement_title(ach)
            desc = achievement_description(ach)
            status = "" if is_unlocked else f"  [dim]({t('achievement_locked')})[/]"
            color = "green" if is_unlocked else "dim"
            label = f"[{color}]{icon} {title}[/]  [dim]{desc}{status}[/]"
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
    #help_keys {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
        padding: 1 2;
    }
    #help_hint {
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
            yield Static(id="help_keys", markup=True)
            yield Static(id="help_hint")
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = t("help_title")
        apply_binding_translations(self)
        self._refresh()

    def _refresh(self) -> None:
        from . import __author__, __email__, __school__, __site__, __title__, __version__
        from .checker import TIME_LIMIT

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
        t_quit = t("binding_quit")
        t_help = t("help_help")
        keys.update(
            f"[b]{t('help_keys_header')}[/]\n\n"
            f"  [b]Ctrl+R[/]  {t_run}\n"
            f"  [b]Ctrl+S[/]  {t_check}\n"
            f"  [b]Ctrl+H[/]  {t_hint}\n"
            f"  [b]Ctrl+T[/]  {t_themes}\n"
            f"  [b]Ctrl+L[/]  {t_language}\n"
            f"  [b]Ctrl+A[/]  {t_achievements}\n"
            f"  [b]Ctrl+D[/]  {t_support}\n"
            f"  [b]Ctrl+?[/]  {t_help}\n"
            f"  [b]Esc[/]     {t_back}\n"
            f"  [b]Ctrl+Q[/]   {t_quit}\n\n"
            f"[b]{t('help_about_header')}[/]\n"
            f"  {__title__} v{__version__}\n"
            f"  {t('help_author')}: {__author__} · {__school__}\n"
            f"  {__site__} · {__email__}\n"
            f"  {t('help_time_limit', limit=TIME_LIMIT)}"
        )
        hint = self.query_one("#help_hint", Static)
        hint.update(t("help_esc"))

    def action_back(self) -> None:
        self.app.pop_screen()


# -------------------------------------------------------------------
# Экран поддержки автора
# -------------------------------------------------------------------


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
        padding: 1 2;
        border-left: round $accent;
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
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = t("support_title")
        apply_binding_translations(self)
        self._refresh()

    def on_screen_resume(self) -> None:
        self._refresh()

    def _refresh(self) -> None:
        body = self.query_one("#support_body", Static)
        body.update(
            f"[b]{t('support_title')}[/]\n{t('support_intro')}\n[b]{t('support_sbp_phone')}[/]"
        )
        details = self.query_one("#support_details", Static)
        details.update(
            f"[b]{t('support_details_header')}[/]\n"
            f"{t('support_recipient')}: Дуплей Максим Игоревич\n"
            f'{t("support_bank")}: АО "ТБанк"\n'
            f"{t('support_account')}: 40817810500019082167\n"
            f"БИК: 044525974\n"
            f"{t('support_invoice_note')}"
        )
        hint = self.query_one("#support_hint", Static)
        hint.update(t("support_hint_line"))

    def action_back(self) -> None:
        self.app.pop_screen()
