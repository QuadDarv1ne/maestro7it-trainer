"""Экспорт кода ученика в файл."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.code_export import export_task_code


def test_export_task_code(tmp_path, monkeypatch):
    monkeypatch.setenv("M7T_EXPORT_DIR", str(tmp_path))
    path = export_task_code("l01t1", "print('hi')\n", title="Hello")
    assert path.is_file()
    text = path.read_text(encoding="utf-8")
    assert "l01t1" in text
    assert "print('hi')" in text
