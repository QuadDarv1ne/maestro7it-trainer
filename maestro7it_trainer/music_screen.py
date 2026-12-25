"""Экран «Музыка и радио»: фоновое прослушивание во время программирования.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import math
import os
import time
from typing import ClassVar, List, Optional

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.screen import Screen
from textual.widgets import Header, Input, ListItem, ListView, Static

from .i18n import apply_app_binding_translations, apply_binding_translations, t
from .music import (
    MAX_VOLUME,
    MIN_VOLUME,
    RADIO_STATIONS,
    VOLUME_STEP,
    MusicPlayer,
    MusicStore,
    RadioStation,
    format_source_label,
    is_stream_url,
    ordered_radio_stations,
    player_install_hint,
    scan_audio_folder,
)
from .progress import ProgressStore
from .ui_widgets import M7TFooter, NonWrappingListView, escape_markup


class MusicScreen(Screen):
    """Плеер: интернет-радио и локальный плейлист в фоне."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "back", "binding_esc", id="binding_esc"),
        Binding("space", "toggle_play", "binding_music_toggle", id="binding_music_toggle"),
        Binding("n", "next_track", "binding_music_next", id="binding_music_next"),
        Binding("p", "prev_track", "binding_music_prev", id="binding_music_prev"),
        Binding("plus", "volume_up", "binding_music_volume_up", id="binding_music_volume_up"),
        Binding(
            "minus", "volume_down", "binding_music_volume_down", id="binding_music_volume_down"
        ),
        Binding("s", "sleep_timer", "binding_music_sleep", id="binding_music_sleep"),
        Binding("f", "favorite", "binding_music_favorite", id="binding_music_favorite"),
    ]

    #: Варианты таймера сна, минут (0 — выключен).
    SLEEP_STEPS: ClassVar[tuple] = (0, 15, 30, 60)

    DEFAULT_CSS = """
    #music_status {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #music_list {
        height: 1fr;
        margin: 0 1;
        border: round $accent;
        background: $surface;
        overflow-y: auto;
    }
    #music_url, #music_folder {
        margin: 0 1;
    }
    #music_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    """

    def __init__(self, store: ProgressStore) -> None:
        super().__init__()
        self.store = store
        self._cached_player: Optional[MusicPlayer] = None
        data_dir = os.path.dirname(os.path.abspath(store.path)) or "."
        self._music_store = MusicStore(os.path.join(data_dir, "music.json"))
        prefs = self._music_store.load()
        self._volume = int(prefs["volume"])  # type: ignore[call-overload]
        self._last_source: Optional[str] = prefs["last_source"]  # type: ignore[assignment]
        self._folder: Optional[str] = prefs["folder"]  # type: ignore[assignment]
        self._favorites: List[str] = list(prefs["favorites"])  # type: ignore[call-overload]
        self._playlist: List[str] = []
        self._index = 0
        self._station: Optional[RadioStation] = None
        self._sleep_minutes = 0
        self._sleep_deadline: Optional[float] = None

    @property
    def player(self) -> MusicPlayer:
        """Общий проигрыватель приложения (музыка играет в фоне)."""
        if self._cached_player is None:
            shared = getattr(self.app, "music_player", None)
            self._cached_player = shared if isinstance(shared, MusicPlayer) else MusicPlayer()
        return self._cached_player

    # ------------------------------------------------------------------ UI
    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="music_status")
            yield NonWrappingListView(id="music_list")
            yield Input(placeholder=t("music_url_placeholder"), id="music_url")
            yield Input(placeholder=t("music_folder_placeholder"), id="music_folder")
            yield Static(
                f"{t('music_hint')}\n{t('scroll_hint')}",
                id="music_hint",
                markup=False,
            )
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("music_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self._fill_list()
        folder_input = self.query_one("#music_folder", Input)
        if self._folder:
            folder_input.value = self._folder
        self.query_one("#music_list", ListView).focus()
        self._refresh_status()
        self.set_interval(0.5, self._tick)

    def on_screen_resume(self) -> None:
        """Вернулись на экран — показать актуальное состояние плеера."""
        self._refresh_status()

    def _fill_list(self) -> None:
        music_list = self.query_one("#music_list", ListView)
        music_list.clear()
        favorites = set(self._favorites)
        ordered = ordered_radio_stations(self._favorites)
        for station in ordered:
            star = "[yellow]★[/] " if station.id in favorites else ""
            label = (
                f"[cyan]▶[/] {star}{escape_markup(station.name)}"
                f"  [dim]{escape_markup(t(station.genre_key))}[/]"
            )
            item = ListItem(Static(label, markup=True))
            item.station = station  # type: ignore[attr-defined]
            music_list.append(item)
        local_item = ListItem(Static(f"[magenta]♪[/] {escape_markup(t('music_local_item'))}"))
        local_item.is_local = True  # type: ignore[attr-defined]
        music_list.append(local_item)
        if music_list.children:
            music_list.index = 0

    def _refresh_status(self) -> None:
        status = self.query_one("#music_status", Static)
        if not self.player.is_available():
            text = f"[red]{escape_markup(t('music_no_player', hint=player_install_hint()))}[/]"
            status.update(text)
            return
        source = self.player.source
        if source:
            playing = escape_markup(self._source_label(source))
            body = t("music_status_playing", source=playing, volume=self._volume)
        else:
            body = t("music_status_stopped", volume=self._volume)
        playlist = ""
        if self._playlist:
            playlist = "\n" + t(
                "music_playlist_info",
                index=self._index + 1,
                count=len(self._playlist),
            )
        sleep = ""
        if self._sleep_deadline is not None:
            seconds_left = self._sleep_deadline - time.monotonic()
            minutes_left = max(1, math.ceil(seconds_left / 60))
            sleep = "\n" + escape_markup(t("music_sleep_active", minutes=minutes_left))
        status.update(
            f"[b]{escape_markup(t('music_title'))}[/]\n{escape_markup(body)}{playlist}{sleep}"
        )

    @staticmethod
    def _source_label(source: str) -> str:
        if is_stream_url(source):
            for station in RADIO_STATIONS:
                if station.url == source:
                    return station.name
        return format_source_label(source)

    # ------------------------------------------------------------- события
    def on_list_view_selected(self, event: ListView.Selected) -> None:
        station = getattr(event.item, "station", None)
        if station is not None:
            self._toggle_station(station)
            return
        if getattr(event.item, "is_local", False):
            self.query_one("#music_folder", Input).focus()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        value = event.value.strip()
        if event.input.id == "music_url":
            if value:
                self._play_url(value)
                event.input.value = ""
            return
        if event.input.id == "music_folder":
            self._play_folder(value)

    def _tick(self) -> None:
        """Трек доиграл сам — включаем следующий из плейлиста."""
        if self._sleep_deadline is not None and time.monotonic() >= self._sleep_deadline:
            self._sleep_deadline = None
            self._sleep_minutes = 0
            self.player.stop()
            self._refresh_status()
            self.app.notify(t("music_sleep_done"))
            return
        if not self._playlist:
            return
        if self.player.finished():
            self._play_index(self._index + 1)

    # ------------------------------------------------------------ действия
    def _toggle_station(self, station: RadioStation) -> None:
        if self.player.source == station.url and self.player.is_playing():
            self._stop()
            return
        self._play_url(station.url, station=station)

    def _play_url(self, url: str, station: Optional[RadioStation] = None) -> None:
        self._playlist = []
        self._station = station
        if not self.player.play(url, self._volume):
            self._refresh_status()
            return
        self._last_source = url
        self._persist()
        self._refresh_status()
        # Вернуть фокус списку, чтобы N/P/+/− работали с клавиатуры.
        self.query_one("#music_list", ListView).focus()

    def _play_folder(self, folder: str) -> None:
        folder = os.path.expanduser(folder.strip().strip('"'))
        files = scan_audio_folder(folder)
        if not files:
            self.app.notify(t("music_folder_empty", folder=folder), severity="warning")
            return
        self._folder = folder
        self._playlist = files
        self._station = None
        self._index = 0
        if self.player.play(files[0], self._volume):
            self._last_source = files[0]
            self._persist()
            self.app.notify(t("music_playlist_started", count=len(files)))
        self._refresh_status()
        self.query_one("#music_list", ListView).focus()

    def _play_index(self, index: int) -> None:
        if not self._playlist:
            return
        self._index = index % len(self._playlist)
        source = self._playlist[self._index]
        if self.player.play(source, self._volume):
            self._last_source = source
            self._persist()
        self._refresh_status()

    def _stop(self) -> None:
        self.player.stop()
        self._refresh_status()

    def _persist(self) -> None:
        self._music_store.save(
            self._volume, self._last_source, self._folder, favorites=self._favorites
        )

    def action_favorite(self) -> None:
        """F — добавить/убрать станцию под курсором в избранное."""
        music_list = self.query_one("#music_list", ListView)
        index = music_list.index
        station = None
        if index is not None and 0 <= index < len(music_list.children):
            station = getattr(music_list.children[index], "station", None)
        if station is None:
            return
        if station.id in self._favorites:
            self._favorites.remove(station.id)
            self.app.notify(t("music_favorite_removed", name=station.name))
        else:
            self._favorites.append(station.id)
            self.app.notify(t("music_favorite_added", name=station.name))
        self._persist()
        previous_index = music_list.index
        self._fill_list()
        if previous_index is not None and 0 <= previous_index < len(music_list.children):
            music_list.index = previous_index
        music_list.focus()

    def action_back(self) -> None:
        # Музыка продолжает играть в фоне — останавливаем только при выходе.
        self.app.pop_screen()

    def action_toggle_play(self) -> None:
        if self.player.is_playing():
            self._stop()
            return
        if self._playlist:
            self._play_index(self._index)
            return
        if self._last_source:
            self._play_url(self._last_source)
            return
        self.app.notify(t("music_nothing_to_play"), severity="information")

    def action_next_track(self) -> None:
        if self._playlist:
            self._play_index(self._index + 1)
            return
        self._step_station(1)

    def action_prev_track(self) -> None:
        if self._playlist:
            self._play_index(self._index - 1)
            return
        self._step_station(-1)

    def _step_station(self, delta: int) -> None:
        if not self.player.is_playing():
            return
        current = 0
        for pos, station in enumerate(RADIO_STATIONS):
            if station.url == self.player.source:
                current = pos
                break
        station = RADIO_STATIONS[(current + delta) % len(RADIO_STATIONS)]
        self._play_url(station.url, station=station)

    def _change_volume(self, delta: int) -> None:
        self._volume = max(MIN_VOLUME, min(MAX_VOLUME, self._volume + delta))
        self._persist()
        # Громкость плеера задаётся при запуске: перезапускаем текущий
        # источник с новым уровнем (для радио это незаметно).
        if self.player.is_playing() and self.player.source:
            source = self.player.source
            self.player.play(source, self._volume)
        self._refresh_status()

    def action_volume_up(self) -> None:
        self._change_volume(VOLUME_STEP)

    def action_volume_down(self) -> None:
        self._change_volume(-VOLUME_STEP)

    def action_sleep_timer(self) -> None:
        """Таймер сна: выключен → 15 → 30 → 60 минут → выключен."""
        steps = self.SLEEP_STEPS
        try:
            index = steps.index(self._sleep_minutes)
        except ValueError:
            index = 0
        minutes = steps[(index + 1) % len(steps)]
        if not minutes:
            self._sleep_minutes = 0
            self._sleep_deadline = None
            self._refresh_status()
            self.app.notify(t("music_sleep_off"))
            return
        self._sleep_minutes = minutes
        self._sleep_deadline = time.monotonic() + minutes * 60
        self._refresh_status()
        self.app.notify(t("music_sleep_set", minutes=minutes))

    def on_unmount(self) -> None:
        # Экран закрыт по Esc — музыка играет дальше (фон). Останавливаем
        # плеер только когда закрывается всё приложение.
        pass
