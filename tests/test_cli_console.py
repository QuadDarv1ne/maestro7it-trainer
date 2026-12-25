"""Безопасный вывод CLI в консоли Windows с кодовой страницей cp1251/cp866."""

import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.cli import _safe_console_streams, main
from maestro7it_trainer.progress import ProgressStore


def test_safe_console_streams_replaces_unencodable():
    raw = io.BytesIO()
    stream = io.TextIOWrapper(raw, encoding="cp1251", errors="strict")
    _safe_console_streams((stream,))
    # ✓ и ★ не представимы в cp1251: без errors="replace" был бы UnicodeEncodeError
    stream.write("✓ Готово ★")
    stream.flush()
    text = raw.getvalue().decode("cp1251")
    assert "Готово" in text
    assert "?" in text


def test_safe_console_streams_skips_streams_without_reconfigure():
    class Dummy:
        pass

    _safe_console_streams((Dummy(), object()))


def test_safe_console_streams_tolerates_closed_stream():
    raw = io.BytesIO()
    stream = io.TextIOWrapper(raw, encoding="cp1251", errors="strict")
    stream.close()
    # Закрытый поток бросает ValueError из reconfigure — его нужно проглотить
    _safe_console_streams((stream,))


def _blocked_path(tmp_path: Path, name: str) -> str:
    """Путь, запись в который невозможна: родитель — обычный файл."""
    blocker = tmp_path / "blocker"
    blocker.write_text("x", encoding="utf-8")
    return str(blocker / name)


def test_cli_report_html_write_error(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    target = _blocked_path(tmp_path, "report.html")
    assert main(["--report", "--report-format", "html", "--report-output", target]) == 2
    err = capsys.readouterr().err
    assert "Не удалось записать" in err or "Could not write" in err


def test_cli_export_write_error(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    target = _blocked_path(tmp_path, "progress.json")
    assert main(["--export", target]) == 2
    err = capsys.readouterr().err
    assert "Не удалось записать" in err or "Could not write" in err


def test_main_module_exits_with_cli_code():
    import runpy
    from unittest.mock import patch

    with patch("maestro7it_trainer.cli.main", return_value=42):
        try:
            runpy.run_module("maestro7it_trainer.__main__", run_name="__main__")
        except SystemExit as exc:
            assert exc.code == 42
        else:
            raise AssertionError("expected SystemExit from __main__")


def test_cli_certificate_write_error(tmp_path, monkeypatch, capsys):
    from unittest.mock import patch

    from maestro7it_trainer import certificate

    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    ProgressStore(path=str(tmp_path / "progress.json"))
    target = _blocked_path(tmp_path, "cert.html")

    def boom(*args, **kwargs):
        raise OSError("disk full")

    with (
        patch.object(certificate, "course_completed", lambda progress: True),
        patch.object(certificate, "issue_certificate", boom),
    ):
        assert main(["--certificate", target]) == 2
    err = capsys.readouterr().err
    assert "Не удалось записать" in err or "Could not write" in err


def test_cli_libraries_export_write_error(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    target = _blocked_path(tmp_path, "libs.md")
    assert main(["--libraries-export", target]) == 2
    err = capsys.readouterr().err
    assert "Не удалось записать" in err or "Could not write" in err
