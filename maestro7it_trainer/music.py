"""Фоновый музыкальный проигрыватель: локальные файлы и интернет-радио.

Внешних зависимостей нет: звук играет уже установленный в системе плеер
(ffplay, mpv, mplayer, afplay, cvlc) — мы запускаем его фоновым процессом
и управляем им. Если плеера в системе нет, экран честно об этом сообщает
и подсказывает, что установить.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import atexit
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from typing import Dict, List, Optional

#: Расширения локальных аудиофайлов, которые берём в плейлист.
AUDIO_EXTENSIONS = (
    ".mp3",
    ".ogg",
    ".oga",
    ".opus",
    ".wav",
    ".flac",
    ".m4a",
    ".aac",
    ".wma",
)

#: Предел файлов в одном плейлисте, чтобы обход папки не был бесконечным.
MAX_PLAYLIST_FILES = 500

#: Громкость по умолчанию и границы.
DEFAULT_VOLUME = 60
MIN_VOLUME = 0
MAX_VOLUME = 100
VOLUME_STEP = 10


@dataclass(frozen=True)
class RadioStation:
    """Интернет-радиостанция."""

    id: str
    name: str
    url: str
    #: Ключ i18n с описанием жанра.
    genre_key: str


#: Проверенные потоки Radio Paradise (открытые, без регистрации).
RADIO_STATIONS: List[RadioStation] = [
    RadioStation(
        "rp_main",
        "Radio Paradise · Main Mix",
        "https://stream.radioparadise.com/mp3-192",
        "radio_genre_mix",
    ),
    RadioStation(
        "rp_mellow",
        "Radio Paradise · Mellow Mix",
        "https://stream.radioparadise.com/mellow-192",
        "radio_genre_mellow",
    ),
    RadioStation(
        "rp_rock",
        "Radio Paradise · Rock Mix",
        "https://stream.radioparadise.com/rock-192",
        "radio_genre_rock",
    ),
    RadioStation(
        "rp_global",
        "Radio Paradise · Global Mix",
        "https://stream.radioparadise.com/global-192",
        "radio_genre_global",
    ),
    RadioStation(
        "rp_aac",
        "Radio Paradise · AAC 320",
        "https://stream.radioparadise.com/aac-320",
        "radio_genre_hq",
    ),
    # Спокойные и популярные российские станции (потоки проверены).
    RadioStation(
        "evropa_plus",
        "Европа Плюс",
        "https://ep128.hostingradio.ru:8030/ep128",
        "radio_genre_ru",
    ),
    RadioStation(
        "avtoradio",
        "Авторадио",
        "https://gpm.hostingradio.ru/gpm-avtoradio495.aacp",
        "radio_genre_ru",
    ),
    RadioStation(
        "romantika",
        "Радио Романтика",
        "https://gpm.hostingradio.ru/gpm-romantika495.aacp",
        "radio_genre_romance",
    ),
    RadioStation(
        "vera",
        "Радио Вера",
        "https://radiovera.hostingradio.ru:8007/radiovera_128",
        "radio_genre_christian",
    ),
    RadioStation(
        "maria",
        "Радио Мария",
        "https://radiomaria.hostingradio.ru/radiomaria192.aacp",
        "radio_genre_christian",
    ),
    RadioStation(
        "dorognoe",
        "Дорожное радио",
        "https://dorognoe.hostingradio.ru:8000/radio",
        "radio_genre_ru",
    ),
    RadioStation(
        "chanson",
        "Радио Шансон",
        "https://chanson.hostingradio.ru:8041/chanson128.mp3",
        "radio_genre_chanson",
    ),
]

#: Кандидаты в плееры по платформам: (имя команды, тип управления).
_PLAYER_CANDIDATES: Dict[str, List[str]] = {
    "win32": ["ffplay", "mpv", "mplayer"],
    "darwin": ["ffplay", "mpv", "afplay", "mplayer"],
    "linux": ["mpv", "ffplay", "mplayer", "cvlc"],
}


def find_player() -> Optional[str]:
    """Найти установленный аудиоплеер; вернуть имя команды или None."""
    platform = "win32" if sys.platform.startswith("win") else sys.platform
    candidates = _PLAYER_CANDIDATES.get(platform, ["mpv", "ffplay", "mplayer"])
    for name in candidates:
        if shutil.which(name):
            return name
    return None


def player_install_hint() -> str:
    """Подсказка, какой плеер поставить (ключ i18n по платформе)."""
    if sys.platform == "darwin":
        return "brew install ffmpeg"
    if sys.platform.startswith("win"):
        return "winget install ffmpeg  (или scoop install ffmpeg)"
    return "sudo apt install ffmpeg  (или mpv)"


def _player_command(player: str, source: str, volume: int) -> List[str]:
    """Команда запуска плеера для потока или файла."""
    volume = max(MIN_VOLUME, min(MAX_VOLUME, int(volume)))
    if player == "ffplay":
        # -nodisp: без окна видео; -autoexit: завершиться в конце файла;
        # -loglevel quiet: не засорять терминал; -volume: 0..100.
        return [
            "ffplay",
            "-nodisp",
            "-autoexit",
            "-loglevel",
            "quiet",
            "-volume",
            str(volume),
            source,
        ]
    if player == "mpv":
        return [
            "mpv",
            "--no-video",
            "--really-quiet",
            f"--volume={volume}",
            source,
        ]
    if player == "mplayer":
        return ["mplayer", "-really-quiet", "-novideo", "-volume", str(volume), source]
    if player == "afplay":
        # afplay умеет только локальные файлы; громкость 0..1 (или 0..255).
        return ["afplay", "-v", f"{volume / 100:.2f}", source]
    if player == "cvlc":
        return ["cvlc", "--intf", "dummy", "--quiet", "--play-and-exit", source]
    return [player, source]


def _popen_kwargs() -> dict:
    """Параметры запуска фонового процесса без окна и без stdin.

    Важно: процесс плеера остаётся в сессии терминала (не отвязываем его
    через ``start_new_session``). Иначе при закрытии окна терминала радио
    продолжает играть сиротой. На Windows привязка к родителю — через
    Job Object с флагом KILL_ON_JOB_CLOSE (см. ``play``).
    """
    kwargs: dict = {
        "stdin": subprocess.DEVNULL,
        "stdout": subprocess.DEVNULL,
        "stderr": subprocess.DEVNULL,
    }
    if sys.platform.startswith("win"):
        creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        kwargs["creationflags"] = creationflags
    elif sys.platform.startswith("linux"):
        # Linux: если тренажёр убит (SIGKILL, закрыли терминал) — ядро
        # пришлёт плееру SIGTERM, радио не останется играть сиротой.
        kwargs["preexec_fn"] = _set_parent_death_signal
    return kwargs


def _set_parent_death_signal() -> None:
    """В дочернем процессе (Linux): SIGTERM при смерти родителя."""
    if not sys.platform.startswith("linux"):
        return
    try:
        import ctypes
        import signal

        libc = ctypes.CDLL("libc.so.6", use_errno=True)
        PR_SET_PDEATHSIG = 1
        libc.prctl(PR_SET_PDEATHSIG, signal.SIGTERM)
    except (OSError, AttributeError):
        pass


def scan_audio_folder(folder: str) -> List[str]:
    """Собрать аудиофайлы из папки (рекурсивно, с пределом)."""
    if not folder or not os.path.isdir(folder):
        return []
    found: List[str] = []
    for root, dirs, files in os.walk(folder):
        dirs.sort()
        for name in sorted(files):
            if name.lower().endswith(AUDIO_EXTENSIONS):
                found.append(os.path.join(root, name))
                if len(found) >= MAX_PLAYLIST_FILES:
                    return found
    return found


def is_stream_url(source: str) -> bool:
    """Источник — интернет-поток, а не локальный файл."""
    return source.lower().startswith(("http://", "https://", "rtsp://", "mms://"))


class MusicPlayer:
    """Управление фоновым проигрывателем (один процесс за раз)."""

    def __init__(self) -> None:
        self.player: Optional[str] = find_player()
        self._proc: Optional[subprocess.Popen] = None
        self._source: Optional[str] = None
        # Страховка на случай выхода без on_unmount (исключение, sys.exit).
        atexit.register(self._atexit_stop)

    def _atexit_stop(self) -> None:
        try:
            self.stop()
        except Exception:
            pass

    def is_available(self) -> bool:
        return bool(self.player)

    @property
    def source(self) -> Optional[str]:
        """Что сейчас играет (URL или путь к файлу)."""
        return self._source if self.is_playing() else None

    def is_playing(self) -> bool:
        proc = self._proc
        if proc is None:
            return False
        return proc.poll() is None

    def play(self, source: str, volume: int = DEFAULT_VOLUME) -> bool:
        """Запустить источник (файл или поток). False — плеер недоступен."""
        if not self.player:
            return False
        self.stop()
        command = _player_command(self.player, source, volume)
        try:
            self._proc = subprocess.Popen(command, **_popen_kwargs())
        except OSError:
            self._proc = None
            self._source = None
            return False
        self._source = source
        if sys.platform.startswith("win"):
            # Привязать плеер к Job Object: закрыли терминал — радио умрёт.
            from .win_process_limit import assign_pid_to_music_job

            assign_pid_to_music_job(self._proc.pid)
        return True

    def stop(self) -> None:
        """Остановить воспроизведение."""
        proc = self._proc
        self._proc = None
        self._source = None
        if proc is None:
            return
        if proc.poll() is not None:
            return
        try:
            proc.terminate()
            try:
                proc.wait(timeout=1.5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=1.5)
        except (OSError, subprocess.TimeoutExpired):
            pass

    def finished(self) -> bool:
        """Процесс запущен и уже завершился (трек доиграл сам)."""
        proc = self._proc
        if proc is None:
            return False
        return proc.poll() is not None

    def shutdown(self) -> None:
        """Остановить плеер при выходе из приложения."""
        self.stop()


class MusicStore:
    """Небольшие настройки плеера: громкость, последний источник, папка, избранное."""

    def __init__(self, path: str) -> None:
        self.path = path

    def load(self) -> Dict[str, object]:
        """Прочитать настройки; при ошибке — значения по умолчанию."""
        defaults: Dict[str, object] = {
            "volume": DEFAULT_VOLUME,
            "last_source": None,
            "folder": None,
            "favorites": [],
        }
        try:
            with open(self.path, encoding="utf-8") as fh:
                raw = json.load(fh)
        except (OSError, ValueError):
            return defaults
        if not isinstance(raw, dict):
            return defaults
        volume = raw.get("volume", DEFAULT_VOLUME)
        try:
            volume = max(MIN_VOLUME, min(MAX_VOLUME, int(volume)))
        except (TypeError, ValueError):
            volume = DEFAULT_VOLUME
        last_source = raw.get("last_source")
        folder = raw.get("folder")
        raw_favorites = raw.get("favorites")
        favorites = (
            [item for item in raw_favorites if isinstance(item, str)]
            if isinstance(raw_favorites, list)
            else []
        )
        return {
            "volume": volume,
            "last_source": last_source if isinstance(last_source, str) else None,
            "folder": folder if isinstance(folder, str) else None,
            "favorites": favorites,
        }

    def save(
        self,
        volume: int,
        last_source: Optional[str],
        folder: Optional[str],
        favorites: Optional[List[str]] = None,
    ) -> None:
        """Сохранить настройки (ошибки записи не должны ронять экран)."""
        directory = os.path.dirname(self.path)
        payload: Dict[str, object] = {
            "volume": max(MIN_VOLUME, min(MAX_VOLUME, int(volume))),
            "last_source": last_source,
            "folder": folder,
        }
        if favorites is not None:
            payload["favorites"] = favorites
        try:
            if directory:
                os.makedirs(directory, exist_ok=True)
            fd, tmp_path = tempfile.mkstemp(prefix=".music-", suffix=".tmp", dir=directory or ".")
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as fh:
                    json.dump(payload, fh, ensure_ascii=False, indent=2)
                    fh.flush()
                    os.fsync(fh.fileno())
                os.replace(tmp_path, self.path)
            except OSError:
                try:
                    os.unlink(tmp_path)
                except OSError:
                    pass
        except OSError:
            pass


def format_source_label(source: str) -> str:
    """Короткая подпись источника для строки статуса."""
    if is_stream_url(source):
        return source
    return os.path.basename(source)


def now_seconds() -> float:
    """Монотонное время для интервальных проверок."""
    return time.monotonic()
