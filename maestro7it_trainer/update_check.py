"""Проверка новой версии на PyPI (раз в сутки, без обязательного интернета).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from datetime import date
from typing import Optional, Tuple

PYPI_JSON_URL = "https://pypi.org/pypi/maestro7it-trainer/json"
USER_AGENT = "maestro7it-trainer-update-check"
FETCH_TIMEOUT = 4.0


def version_tuple(version: str) -> Tuple[int, ...]:
    """Сравнимый кортеж из строки версии (PEP 440 упрощённо).

    Суффиксы предвыпуска отбрасываются: ``2.0.0rc1`` → ``(2, 0, 0)``,
    префикс ``v`` допускается: ``v1.7.10`` → ``(1, 7, 10)``.
    """
    base = version.strip().lstrip("vV").split("-", 1)[0]
    parts: list[int] = []
    for chunk in re.split(r"[.+]", base):
        match = re.match(r"\d+", chunk)
        if match:
            parts.append(int(match.group(0)))
        elif parts:
            break
    return tuple(parts) if parts else (0,)


def is_newer_version(latest: str, current: str) -> bool:
    """``True``, если ``latest`` новее ``current``."""
    return version_tuple(latest) > version_tuple(current)


def update_checks_disabled() -> bool:
    """Отключено переменной ``M7T_NO_UPDATE_CHECK`` или флагом CLI."""
    value = os.environ.get("M7T_NO_UPDATE_CHECK", "").strip().lower()
    return value in ("1", "true", "yes", "on")


def fetch_pypi_latest_version(timeout: float = FETCH_TIMEOUT) -> Optional[str]:
    """Версия с PyPI или ``None`` при ошибке сети/разбора."""
    request = urllib.request.Request(
        PYPI_JSON_URL,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError, OSError):
        return None
    info = payload.get("info")
    if not isinstance(info, dict):
        return None
    version = info.get("version")
    return version if isinstance(version, str) and version.strip() else None


def should_check_today(last_check_date: Optional[str]) -> bool:
    """Нужна ли проверка сегодня (ISO-дата в прогрессе)."""
    if not last_check_date:
        return True
    return last_check_date != date.today().isoformat()
