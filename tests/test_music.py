"""Тесты фонового музыкального проигрывателя и экрана «Музыка и радио»."""

import asyncio
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from textual.widgets import Input, ListView, Static

from maestro7it_trainer import __title__
from maestro7it_trainer.app import CoachApp
from maestro7it_trainer.music import (
    MAX_VOLUME,
    MIN_VOLUME,
    RADIO_STATIONS,
    VOLUME_STEP,
    MusicPlayer,
    MusicStore,
    _player_command,
    find_player,
    format_source_label,
    is_stream_url,
    normalize_favorites,
    ordered_radio_stations,
    player_install_hint,
    radio_stations_text,
    scan_audio_folder,
)
from maestro7it_trainer.music_screen import MusicScreen
from maestro7it_trainer.progress import ProgressStore


def test_player_command_flags():
    ffplay = _player_command("ffplay", "http://example/stream", 70)
    assert ffplay[0] == "ffplay"
    assert "-nodisp" in ffplay and "-autoexit" in ffplay
    assert ffplay[ffplay.index("-volume") + 1] == "70"
    assert ffplay[-1] == "http://example/stream"

    mpv = _player_command("mpv", "/music/track.mp3", 150)
    assert mpv[0] == "mpv" and "--no-video" in mpv
    assert "--volume=100" in mpv  # громкость ограничена сверху

    afplay = _player_command("afplay", "/music/track.mp3", 0)
    assert afplay[0] == "afplay" and afplay[2] == "0.00"

    mplayer = _player_command("mplayer", "http://example/stream", 40)
    assert mplayer[:2] == ["mplayer", "-really-quiet"]
    assert mplayer[-1] == "http://example/stream"

    cvlc = _player_command("cvlc", "/music/track.mp3", 50)
    assert cvlc[0] == "cvlc" and "--play-and-exit" in cvlc


def test_find_player_and_install_hint(monkeypatch):
    monkeypatch.setattr("maestro7it_trainer.music.shutil.which", lambda name: "mpv" if name == "mpv" else None)
    assert find_player() == "mpv"

    monkeypatch.setattr("maestro7it_trainer.music.sys.platform", "darwin", raising=False)
    assert "brew" in player_install_hint()


def test_is_stream_url_and_labels():
    assert is_stream_url("https://stream.radioparadise.com/mp3-192")
    assert not is_stream_url("C:/music/track.mp3")
    assert format_source_label("C:/music/track.mp3") == "track.mp3"
    assert format_source_label("https://a.example/x") == "https://a.example/x"


def test_radio_stations_text_lists_all():
    text = radio_stations_text(__title__)
    assert "26" in text
    for station in RADIO_STATIONS:
        assert station.id in text
        assert station.url in text


def test_radio_stations_include_new_genres():
    genres = {station.genre_key for station in RADIO_STATIONS}
    for key in (
        "radio_genre_jazz",
        "radio_genre_chill",
        "radio_genre_dance",
        "radio_genre_classical",
    ):
        assert key in genres
    assert len(RADIO_STATIONS) == 26
    assert len({station.id for station in RADIO_STATIONS}) == 26
    assert any(station.id == "nashe" for station in RADIO_STATIONS)


def test_ordered_radio_stations_respects_favorite_order():
    # chanson идёт в каталоге после rp_main — в избранном порядок обратный.
    favorites = ["chanson", "rp_main"]
    ordered = ordered_radio_stations(favorites)
    assert [station.id for station in ordered[:2]] == favorites
    assert len(ordered) == len(RADIO_STATIONS)


def test_scan_audio_folder(tmp_path):
    (tmp_path / "sub").mkdir()
    (tmp_path / "a.mp3").write_bytes(b"")
    (tmp_path / "sub" / "b.ogg").write_bytes(b"")
    (tmp_path / "notes.txt").write_text("x", encoding="utf-8")
    found = scan_audio_folder(str(tmp_path))
    assert [os.path.basename(p) for p in found] == ["a.mp3", "b.ogg"]
    assert scan_audio_folder(str(tmp_path / "missing")) == []


def test_music_store_roundtrip_and_defaults(tmp_path):
    path = str(tmp_path / "music.json")
    store = MusicStore(path)
    assert store.load() == {
        "volume": 60,
        "last_source": None,
        "folder": None,
        "favorites": [],
    }
    store.save(999, "https://stream", "/music", favorites=["vera", "romantika"])
    data = store.load()
    assert data["volume"] == MAX_VOLUME
    assert data["last_source"] == "https://stream"
    assert data["folder"] == "/music"
    assert data["favorites"] == ["vera", "romantika"]
    Path(path).write_text("{битый", encoding="utf-8")
    assert store.load()["volume"] == 60
    # Мусор в favorites не роняет загрузку.
    Path(path).write_text('{"favorites": [1, null, "vera"]}', encoding="utf-8")
    assert store.load()["favorites"] == ["vera"]
    Path(path).write_text(
        '{"favorites": ["removed_station", "vera", "vera", "rp_main"]}',
        encoding="utf-8",
    )
    assert store.load()["favorites"] == ["vera", "rp_main"]
    saved = json.loads(Path(path).read_text(encoding="utf-8"))
    assert saved["favorites"] == ["vera", "rp_main"]


def test_music_store_save_keeps_favorites_when_omitted(tmp_path):
    path = str(tmp_path / "music.json")
    store = MusicStore(path)
    store.save(50, None, None, favorites=["vera"])
    store.save(70, None, None)
    data = store.load()
    assert data["volume"] == 70
    assert data["favorites"] == ["vera"]


def test_normalize_favorites_dedupes_and_unknown():
    assert normalize_favorites(["chanson", "bogus", "chanson", "rp_main"]) == [
        "chanson",
        "rp_main",
    ]


def test_player_without_backend_cannot_play(monkeypatch):
    monkeypatch.setattr("maestro7it_trainer.music.find_player", lambda: None)
    player = MusicPlayer()
    assert not player.is_available()
    assert player.play("https://stream", 50) is False
    assert player.is_playing() is False


def test_popen_kwargs_does_not_detach_player():
    """Плеер не отвязывается от терминала, иначе радио остаётся сиротой."""
    from maestro7it_trainer.music import _popen_kwargs

    kwargs = _popen_kwargs()
    assert not kwargs.get("start_new_session")
    if sys.platform.startswith("linux"):
        assert callable(kwargs.get("preexec_fn"))
    if sys.platform.startswith("win"):
        assert kwargs.get("creationflags") is not None


def test_play_assigns_windows_job(monkeypatch):
    """На Windows плеер привязывается к Job Object с KILL_ON_JOB_CLOSE."""
    called = []

    def _fake_assign(pid: int) -> bool:
        called.append(pid)
        return True

    monkeypatch.setattr(
        "maestro7it_trainer.win_process_limit.assign_pid_to_music_job",
        _fake_assign,
    )
    monkeypatch.setattr(
        "maestro7it_trainer.music._player_command",
        lambda player, source, volume: [sys.executable, "-c", "import time; time.sleep(5)"],
    )
    player = MusicPlayer()
    player.player = "ffplay"
    assert player.play("https://stream", 50) is True
    try:
        if sys.platform.startswith("win"):
            assert called, "assign_pid_to_music_job не вызван"
            assert called[0] == player._proc.pid
        else:
            assert not called
    finally:
        player.stop()


def test_player_runs_and_stops_process(monkeypatch):
    monkeypatch.setattr(
        "maestro7it_trainer.music._player_command",
        lambda player, source, volume: [sys.executable, "-c", "import time; time.sleep(5)"],
    )
    player = MusicPlayer()
    player.player = "ffplay"  # команда подменена выше
    assert player.play("https://stream", 50) is True
    assert player.is_playing() is True
    assert player.source == "https://stream"
    player.stop()
    assert player.is_playing() is False
    assert player.source is None


def test_player_detects_finished_track(monkeypatch):
    monkeypatch.setattr(
        "maestro7it_trainer.music._player_command",
        lambda player, source, volume: [sys.executable, "-c", "pass"],
    )
    player = MusicPlayer()
    player.player = "ffplay"
    assert player.play("track.mp3", 50) is True
    for _ in range(50):
        if player.finished():
            break
        import time

        time.sleep(0.05)
    assert player.finished() is True
    player.stop()


class _FakePlayer(MusicPlayer):
    """Проигрыватель-заглушка: не запускает реальный процесс."""

    def __init__(self) -> None:
        super().__init__()
        self.player = "ffplay"
        self.current = None
        self.calls = []

    def play(self, source: str, volume: int = 60) -> bool:
        self.current = source
        self.calls.append((source, volume))
        return True

    def stop(self) -> None:
        self.current = None

    def is_playing(self) -> bool:
        return self.current is not None

    @property
    def source(self):
        return self.current

    def finished(self) -> bool:
        return False


def _music_app(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    app = CoachApp(store=store, no_update_check=True)
    app.music_player = _FakePlayer()
    return app


def test_music_screen_lists_stations_and_plays(tmp_path):
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            assert isinstance(app.screen, MusicScreen)
            music_list = app.screen.query_one("#music_list", ListView)
            assert len(music_list.children) == len(RADIO_STATIONS) + 1
            music_list.focus()
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            assert app.music_player.is_playing()
            assert app.music_player.source == RADIO_STATIONS[0].url
            status = str(app.screen.query_one("#music_status", Static).render())
            assert "Radio Paradise" in status
            # Повторный Enter по той же станции — остановка.
            await pilot.press("enter")
            await pilot.pause()
            assert not app.music_player.is_playing()

    asyncio.run(_scenario())


def test_music_screen_volume_and_custom_url(tmp_path):
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, MusicScreen)
            await pilot.press("plus")
            await pilot.pause()
            assert screen._volume == 60 + VOLUME_STEP
            await pilot.press("minus")
            await pilot.press("minus")
            await pilot.pause()
            assert screen._volume == 60 - VOLUME_STEP
            url_input = screen.query_one("#music_url", Input)
            url_input.focus()
            url_input.value = "https://example.test/stream"
            await pilot.press("enter")
            await pilot.pause()
            assert app.music_player.source == "https://example.test/stream"
            saved = json.loads((tmp_path / "music.json").read_text(encoding="utf-8"))
            assert saved["volume"] == 50
            assert saved["last_source"] == "https://example.test/stream"

    asyncio.run(_scenario())


def test_music_screen_sleep_timer(tmp_path):
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, MusicScreen)
            # Станция играет, включаем таймер сна.
            music_list = screen.query_one("#music_list", ListView)
            music_list.focus()
            await pilot.press("enter")
            await pilot.pause()
            await pilot.press("s")
            await pilot.pause()
            assert screen._sleep_minutes == 15
            assert screen._sleep_deadline is not None
            status = str(screen.query_one("#music_status", Static).render())
            assert "15" in status
            # Следующее нажатие — 30 минут, затем 60, затем выключение.
            await pilot.press("s")
            await pilot.pause()
            assert screen._sleep_minutes == 30
            await pilot.press("s")
            await pilot.pause()
            assert screen._sleep_minutes == 60
            await pilot.press("s")
            await pilot.pause()
            assert screen._sleep_minutes == 0
            assert screen._sleep_deadline is None
            assert app.music_player.is_playing()

    asyncio.run(_scenario())


def test_music_screen_sleep_timer_stops_player(tmp_path):
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, MusicScreen)
            music_list = screen.query_one("#music_list", ListView)
            music_list.focus()
            await pilot.press("enter")
            await pilot.pause()
            assert app.music_player.is_playing()
            # Таймер уже наступил — тик должен остановить плеер.
            screen._sleep_deadline = time.monotonic() - 1
            screen._sleep_minutes = 15
            await pilot.pause(0.7)
            assert not app.music_player.is_playing()
            assert screen._sleep_deadline is None
            assert screen._sleep_minutes == 0

    asyncio.run(_scenario())


def test_music_screen_favorite_station(tmp_path):
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, MusicScreen)
            music_list = screen.query_one("#music_list", ListView)
            music_list.focus()
            # Переходим на 5-ю станцию (индекс 4) и добавляем в избранное.
            music_list.index = 4
            await pilot.press("f")
            await pilot.pause()
            favorite_id = RADIO_STATIONS[4].id
            assert favorite_id in screen._favorites
            # Избранная станция переехала наверх списка.
            assert music_list.children[0].station.id == favorite_id
            saved = json.loads((tmp_path / "music.json").read_text(encoding="utf-8"))
            assert saved["favorites"] == [favorite_id]
            first_item = music_list.children[0]
            label = str(first_item.children[0].render())
            assert "★" in label
            # Повторное F убирает станцию из избранного.
            music_list.index = 0
            await pilot.press("f")
            await pilot.pause()
            assert favorite_id not in screen._favorites
            saved = json.loads((tmp_path / "music.json").read_text(encoding="utf-8"))
            assert saved["favorites"] == []
            assert music_list.children[0].station.id == RADIO_STATIONS[0].id
            label = str(music_list.children[0].children[0].render())
            assert "★" not in label

    asyncio.run(_scenario())


def test_music_screen_two_favorites_order(tmp_path):
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, MusicScreen)
            music_list = screen.query_one("#music_list", ListView)
            music_list.focus()
            music_list.index = 4
            await pilot.press("f")
            await pilot.pause()
            first_id = RADIO_STATIONS[4].id
            second_id = RADIO_STATIONS[0].id
            for index, child in enumerate(music_list.children):
                station = getattr(child, "station", None)
                if station is not None and station.id == second_id:
                    music_list.index = index
                    break
            await pilot.press("f")
            await pilot.pause()
            assert screen._favorites == [first_id, second_id]
            assert music_list.children[0].station.id == first_id
            assert music_list.children[1].station.id == second_id

    asyncio.run(_scenario())


def test_music_screen_local_folder_playlist(tmp_path):
    music_dir = tmp_path / "music"
    music_dir.mkdir()
    (music_dir / "one.mp3").write_bytes(b"")
    (music_dir / "two.mp3").write_bytes(b"")
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, MusicScreen)
            folder_input = screen.query_one("#music_folder", Input)
            folder_input.focus()
            folder_input.value = str(music_dir)
            await pilot.press("enter")
            await pilot.pause()
            assert app.music_player.source == str(music_dir / "one.mp3")
            assert screen._playlist and len(screen._playlist) == 2
            # n — следующий трек плейлиста
            await pilot.press("n")
            await pilot.pause()
            assert app.music_player.source == str(music_dir / "two.mp3")

    asyncio.run(_scenario())


def test_music_screen_without_player_reports_hint(tmp_path, monkeypatch):
    monkeypatch.setattr("maestro7it_trainer.music.find_player", lambda: None)
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    app = CoachApp(store=store, no_update_check=True)

    async def _scenario() -> str:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            assert isinstance(app.screen, MusicScreen)
            return str(app.screen.query_one("#music_status", Static).render())

    text = asyncio.run(_scenario())
    assert "ffmpeg" in text or "mpv" in text


def test_volume_bounds():
    assert MIN_VOLUME == 0 and MAX_VOLUME == 100


def test_menu_music_item_opens_screen(tmp_path):
    """Пункт «Музыка и радио» в главном меню открывает MusicScreen."""
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            lesson_list = app.screen.query_one("#lesson_list", ListView)
            pos = next(
                i
                for i, child in enumerate(lesson_list.children)
                if getattr(child, "is_music", False)
            )
            lesson_list.index = pos
            lesson_list.focus()
            await pilot.pause()
            await pilot.press("enter")
            await pilot.pause()
            assert isinstance(app.screen, MusicScreen)

    asyncio.run(_scenario())


def test_music_screen_resume_refreshes_status(tmp_path):
    """После возврата на экран статус плеера обновляется."""
    app = _music_app(tmp_path)

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            # Играет станция; статус показывает «Играет».
            music_list = app.screen.query_one("#music_list", ListView)
            music_list.focus()
            await pilot.press("enter")
            await pilot.pause()
            assert app.music_player.is_playing()
            # Снимаем экран и возвращаемся: on_screen_resume обновляет статус.
            await pilot.press("escape")
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            assert isinstance(app.screen, MusicScreen)
            status = str(app.screen.query_one("#music_status", Static).render())
            assert "Radio Paradise" in status

    asyncio.run(_scenario())


def test_app_shutdown_stops_music(tmp_path):
    """Выход из приложения останавливает фоновый плеер."""
    app = _music_app(tmp_path)
    stopped = []

    def _shutdown() -> None:
        stopped.append(True)

    app.music_player.shutdown = _shutdown  # type: ignore[method-assign]

    async def _scenario() -> None:
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await pilot.press("ctrl+n")
            await pilot.pause()
            assert isinstance(app.screen, MusicScreen)

    asyncio.run(_scenario())
    assert stopped == [True]
