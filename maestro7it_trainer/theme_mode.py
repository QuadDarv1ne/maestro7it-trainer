"""Режимы темы оформления тренажёра: ручной, системный, по расписанию.

Три режима темы:

* ``manual``   — тема выбирается пользователем и хранится в прогрессе;
* ``system``   — тема следует за оформлением операционной системы
  (тёмная/светлая) с автопереключением на лету;
* ``schedule`` — тёмная тема ночью и светлая днём по интервалу времени
  (по умолчанию 19:00–07:00 — тёмная).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import re
import sys
from datetime import datetime, time
from typing import List, Optional, Tuple

#: Режимы темы.
MODE_MANUAL = "manual"
MODE_SYSTEM = "system"
MODE_SCHEDULE = "schedule"
THEME_MODES: List[str] = [MODE_MANUAL, MODE_SYSTEM, MODE_SCHEDULE]

#: Пары (id темы, псевдоним) для системного режима.
DARK_THEME_ID = "m7t-dark"
LIGHT_THEME_ID = "m7t-light"

#: Расписание по умолчанию: тёмная с 19:00 до 07:00.
DEFAULT_DARK_FROM = time(19, 0)
DEFAULT_DARK_TO = time(7, 0)

#: Раз в сколько секунд приложение проверяет системную тему и расписание.
THEME_CHECK_INTERVAL = 30.0

_TIME_RE = re.compile(r"^([0-1]?[0-9]|2[0-3]):([0-5][0-9])$")


# --------------------------------------------------------------- расписание
def parse_time(value: str) -> Optional[time]:
    """Разобрать время "ЧЧ:ММ"; вернуть None при неверном формате."""
    match = _TIME_RE.match(value.strip())
    if not match:
        return None
    return time(int(match.group(1)), int(match.group(2)))


def parse_schedule(value: str) -> Optional[Tuple[time, time]]:
    """Разобрать интервал "ЧЧ:ММ-ЧЧ:ММ" (тёмная тема внутри интервала)."""
    parts = value.strip().split("-")
    if len(parts) != 2:
        return None
    start = parse_time(parts[0])
    end = parse_time(parts[1])
    if start is None or end is None:
        return None
    return start, end


def format_schedule(dark_from: time, dark_to: time) -> str:
    """Интервал расписания в виде "ЧЧ:ММ-ЧЧ:ММ"."""
    return f"{dark_from.strftime('%H:%M')}-{dark_to.strftime('%H:%M')}"


def is_dark_time(now: datetime, dark_from: time, dark_to: time) -> bool:
    """Истинно, если момент now попадает в интервал тёмной темы.

    Интервал может пересекать полночь (как по умолчанию 19:00-07:00).
    """
    if dark_from == dark_to:
        return False
    if dark_from < dark_to:
        return dark_from <= now.time() < dark_to
    # Интервал через полночь: [dark_from, 24:00) + [00:00, dark_to)
    return now.time() >= dark_from or now.time() < dark_to


def theme_for_time(
    now: datetime,
    dark_from: time = DEFAULT_DARK_FROM,
    dark_to: time = DEFAULT_DARK_TO,
) -> str:
    """Идентификатор темы по времени суток (dark или light)."""
    if is_dark_time(now, dark_from, dark_to):
        return DARK_THEME_ID
    return LIGHT_THEME_ID


# ----------------------------------------------------------- системная тема
def detect_system_theme() -> str:
    """Определить тёмную/светлую тему операционной системы.

    Windows — реестр (AppsUseLightTheme), macOS — defaults,
    Linux — gsettings (GNOME, freedesktop `appearance`), gtk-theme,
    XFCE (`xfconf-query`), KDE (`kdeglobals`). При неудаче — тёмная.
    Возвращаемое значение — id темы: m7t-dark или m7t-light.
    """
    try:
        if sys.platform == "win32":
            return _windows_theme()
        if sys.platform == "darwin":
            return _macos_theme()
        return _linux_theme()
    except Exception:
        # Любая ошибка определения не должна ломать запуск тренажёра
        return DARK_THEME_ID


def _windows_theme() -> str:
    try:
        import winreg
    except ImportError:
        return DARK_THEME_ID

    try:
        key_path = r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path) as key:
            value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
        return LIGHT_THEME_ID if int(value) == 1 else DARK_THEME_ID
    except OSError:
        return DARK_THEME_ID


def _macos_theme() -> str:
    import shutil
    import subprocess

    defaults = shutil.which("defaults")
    if not defaults:
        return DARK_THEME_ID
    for cmd in (
        [defaults, "read", "-g", "AppleInterfaceStyle"],
        [defaults, "-currentHost", "read", "-globalDomain", "AppleInterfaceStyle"],
    ):
        try:
            output = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=2,
                check=False,
            )
        except (OSError, subprocess.SubprocessError):
            continue
        if output.returncode == 0 and "Dark" in output.stdout:
            return DARK_THEME_ID
        if output.returncode == 0 and "Light" in output.stdout:
            return LIGHT_THEME_ID
        if output.returncode != 0:
            return LIGHT_THEME_ID
    return DARK_THEME_ID


def _gnome_color_scheme_theme(stdout: str) -> Optional[str]:
    """Разобрать вывод ``gsettings … color-scheme`` (GNOME 42+)."""
    text = stdout.strip().strip("'").lower()
    if "prefer-dark" in text or text in {"dark"}:
        return DARK_THEME_ID
    if "prefer-light" in text or text in {"light"}:
        return LIGHT_THEME_ID
    return None


def _gnome_gtk_theme(stdout: str) -> Optional[str]:
    """Разобрать ``gtk-theme`` для GNOME/Cinnamon без color-scheme."""
    text = stdout.strip().strip("'").lower()
    if not text:
        return None
    if "dark" in text:
        return DARK_THEME_ID
    if "light" in text:
        return LIGHT_THEME_ID
    return None


def _kde_color_scheme_theme(stdout: str) -> str:
    """Имя схемы KDE: *Light* → светлая, иначе тёмная."""
    if "light" in stdout.lower():
        return LIGHT_THEME_ID
    return DARK_THEME_ID


def _gsettings_get(gsettings: str, schema: str, key: str) -> Optional[str]:
    import subprocess

    try:
        output = subprocess.run(
            [gsettings, "get", schema, key],
            capture_output=True,
            text=True,
            timeout=2,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if output.returncode == 0:
        return output.stdout
    return None


def _linux_theme() -> str:
    import shutil
    import subprocess

    gsettings = shutil.which("gsettings")
    if gsettings:
        for schema, key in (
            ("org.gnome.desktop.interface", "color-scheme"),
            ("org.freedesktop.appearance", "color-scheme"),
        ):
            raw = _gsettings_get(gsettings, schema, key)
            if raw:
                theme = _gnome_color_scheme_theme(raw)
                if theme is not None:
                    return theme
        for schema in (
            "org.gnome.desktop.interface",
            "org.mate.interface",
            "org.cinnamon.desktop.interface",
            "org.deepin.dde.interface",
            "org.ukui.style",
        ):
            raw = _gsettings_get(gsettings, schema, "gtk-theme")
            if raw:
                theme = _gnome_gtk_theme(raw)
                if theme is not None:
                    return theme

    xfconf = shutil.which("xfconf-query")
    if xfconf:
        try:
            output = subprocess.run(
                [xfconf, "-c", "xsettings", "-p", "/Net/ThemeName"],
                capture_output=True,
                text=True,
                timeout=2,
                check=False,
            )
        except (OSError, subprocess.SubprocessError):
            output = None
        if output is not None and output.returncode == 0 and output.stdout.strip():
            theme = _gnome_gtk_theme(output.stdout)
            if theme is not None:
                return theme

    kde = shutil.which("kreadconfig6") or shutil.which("kreadconfig5")
    if kde:
        cmd = [kde, "--file", "kdeglobals", "--group", "General", "--key", "ColorScheme"]
        try:
            output = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=2,
                check=False,
            )
        except (OSError, subprocess.SubprocessError):
            output = None
        if output is not None and output.returncode == 0 and output.stdout.strip():
            return _kde_color_scheme_theme(output.stdout)

    return DARK_THEME_ID


__all__ = [
    "DARK_THEME_ID",
    "DEFAULT_DARK_FROM",
    "DEFAULT_DARK_TO",
    "LIGHT_THEME_ID",
    "MODE_MANUAL",
    "MODE_SCHEDULE",
    "MODE_SYSTEM",
    "THEME_CHECK_INTERVAL",
    "THEME_MODES",
    "detect_system_theme",
    "format_schedule",
    "is_dark_time",
    "parse_schedule",
    "parse_time",
    "theme_for_time",
]
