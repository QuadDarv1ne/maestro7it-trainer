#!/usr/bin/env python3
"""Проверка доступности URL потоков из RADIO_STATIONS (ручной запуск сопровождающим).

Не входит в CI: сеть и ответы станций нестабильны. Перед релизом при смене
потоков: ``python scripts/check_radio_streams.py`` из корня репозитория.
"""

from __future__ import annotations

import sys
import urllib.error
import urllib.request

# Корень репозитория в PYTHONPATH при запуске как файл.
_REPO_ROOT = __import__("pathlib").Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from maestro7it_trainer.music import RADIO_STATIONS  # noqa: E402

_TIMEOUT = 12
_USER_AGENT = "Maestro7IT-Trainer/radio-check"


def _probe(url: str) -> tuple[bool, str]:
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": _USER_AGENT})
    req.add_header("Range", "bytes=0-0")
    try:
        with urllib.request.urlopen(req, timeout=_TIMEOUT) as resp:
            code = resp.getcode()
            if code in (200, 206):
                return True, str(code)
            return False, f"HTTP {code}"
    except urllib.error.HTTPError as exc:
        if exc.code in (200, 206, 403, 405):
            return True, f"HTTP {exc.code}"
        return False, f"HTTP {exc.code}"
    except OSError as exc:
        return False, str(exc)


def main() -> int:
    failed = 0
    for station in RADIO_STATIONS:
        ok, detail = _probe(station.url)
        mark = "OK" if ok else "FAIL"
        print(f"{mark}\t{station.id}\t{detail}\t{station.url}")
        if not ok:
            failed += 1
    if failed:
        print(f"\n{failed} of {len(RADIO_STATIONS)} streams unreachable.", file=sys.stderr)
        return 1
    print(f"\nAll {len(RADIO_STATIONS)} streams responded.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
