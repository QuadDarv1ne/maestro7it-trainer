"""Регрессионные тесты QR-кода на экране "Поддержать автора".

Защищают от двух реальных багов:
1. бесконечный цикл в _qr_rich при нечётной высоте матрицы
   (33×33 — мерчант-QR Т-Банка) — первый фикс без инкремента
   row_index += 2 вешал Python намертво;
2. случайная порча матрицы при правках extra_screens.py
   (непечатаемые символы, неверная геометрия, пустые строки).
"""

import asyncio
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.extra_screens import _QR_MATRIX, SupportScreen, _qr_rich


def test_qr_matrix_geometry():
    """Матрица квадратная, бинарная и непустая."""
    assert len(_QR_MATRIX) == 33, f"высота матрицы {len(_QR_MATRIX)}, ожидалась 33"
    for row_index, row in enumerate(_QR_MATRIX):
        assert len(row) == 33, f"строка {row_index}: длина {len(row)}, ожидалась 33"
        assert set(row) <= {"0", "1"}, f"строка {row_index}: не бинарная {row!r}"
    assert any("1" in row for row in _QR_MATRIX), "матрица пустая"


def test_qr_rich_terminates_and_dimensions():
    """_qr_rich завершается и даёт 17 линий по 33 символа (33 строки / 2)."""
    text = _qr_rich()
    lines = text.split("\n")
    assert len(lines) == 17, f"линий {len(lines)}, ожидалось 17"
    for line_index, line in enumerate(lines):
        assert len(line) == 33, f"линия {line_index}: длина {len(line)}, ожидалась 33"
        assert set(line) <= {"█", "▀", "▄", " "}, f"линия {line_index}: мусор {line!r}"


def test_qr_rich_half_blocks_on_odd_matrix():
    """При нечётной матрице последняя линия — верхние половины блоков (▀/пробел)."""
    text = _qr_rich()
    last_line = text.split("\n")[-1]
    last_row = _QR_MATRIX[-1]
    for col, bit in enumerate(last_row):
        if bit == "1":
            assert last_line[col] == "▀", f"колонка {col}: ожидалась ▀"
        else:
            assert last_line[col] == " ", f"колонка {col}: ожидался пробел"


def test_support_screen_opens_and_shows_qr():
    """Ctrl+D открывает SupportScreen, QR отрисован в виджете."""

    async def _scenario() -> dict:
        from textual.widgets import Static

        from maestro7it_trainer.app import CoachApp
        from maestro7it_trainer.progress import ProgressStore

        tmpdir = tempfile.mkdtemp(prefix="m7t_qr_")
        store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
        app = CoachApp(store=store, no_update_check=True)
        facts = {}
        async with app.run_test(size=(80, 40)) as pilot:
            await pilot.press("ctrl+d")
            await pilot.pause()
            facts["is_support"] = isinstance(app.screen, SupportScreen)
            if facts["is_support"]:
                qr = app.screen.query_one("#support_qr", Static)
                facts["qr_text"] = str(qr.render())
        return facts

    facts = asyncio.run(_scenario())
    assert facts["is_support"] is True
    qr_text = facts["qr_text"]
    assert "█" in qr_text, "QR-блоки не отрисованы"
    # 17 линий QR влезают в экран 80×40
    assert len(qr_text.split("\n")) == 17
