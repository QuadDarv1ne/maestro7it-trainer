"""Тесты экспорта/импорта прогресса и отчёта преподавателя."""

import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.cli import main
from maestro7it_trainer.progress import ProgressStore


def _tmp_store(prefix: str = "m7t_xport_") -> ProgressStore:
    tmpdir = tempfile.mkdtemp(prefix=prefix)
    return ProgressStore(path=os.path.join(tmpdir, "progress.json"))


# --------------------------------------------------------------- экспорт
def test_export_creates_file_with_data():
    store = _tmp_store()
    store.solve("l01t1", 20)
    store.record_attempt("l01t2")

    export_path = os.path.join(os.path.dirname(store.path), "export.json")
    result = store.export_progress(export_path)
    assert result == os.path.normpath(export_path)
    assert os.path.isfile(export_path)

    with open(export_path, encoding="utf-8") as fh:
        raw = json.load(fh)
    assert raw["format"] == "maestro7it-trainer-progress"
    assert raw["version"] == 1
    assert raw["data"]["xp"] > 0
    assert "l01t1" in raw["data"]["solved"]
    assert raw["data"]["attempts"]["l01t2"] == 1


def test_export_file_private_on_unix():
    if sys.platform == "win32":
        return
    store = _tmp_store()
    export_path = os.path.join(os.path.dirname(store.path), "export.json")
    store.export_progress(export_path)
    mode = os.stat(export_path).st_mode & 0o777
    assert mode == 0o600


# --------------------------------------------------------------- импорт
def test_import_replaces_progress():
    source = _tmp_store()
    source.solve("l01t1", 20)
    source.save_theme("m7t-ocean")
    export_path = os.path.join(tempfile.mkdtemp(prefix="m7t_imp_"), "dump.json")
    source.export_progress(export_path)

    target = _tmp_store()
    target.solve("l02t1", 25)  # локальный прогресс, который будет заменён

    result = target.import_progress(export_path)
    progress = target.load()
    assert result["solved"] == 1
    assert progress.is_solved("l01t1")
    assert not progress.is_solved("l02t1")  # заменён, а не объединён
    assert progress.theme == "m7t-ocean"  # тема переносится вместе с прогрессом


def test_import_merge_combines_progress():
    source = _tmp_store()
    source.solve("l01t1", 20)
    export_path = os.path.join(tempfile.mkdtemp(prefix="m7t_merge_"), "dump.json")
    source.export_progress(export_path)

    target = _tmp_store()
    target.solve("l02t1", 25)
    target.record_attempt("l01t1")  # попытка в целевом прогрессе

    target.import_progress(export_path, merge=True)
    progress = target.load()
    # Обе решённые задачи присутствуют
    assert progress.is_solved("l01t1")
    assert progress.is_solved("l02t1")
    # XP взяты как максимум из двух прогрессов
    assert progress.xp == max(source.load().xp, target.load().xp)


def test_import_broken_file_raises():
    store = _tmp_store()
    broken = os.path.join(tempfile.mkdtemp(prefix="m7t_broken_"), "bad.json")
    with open(broken, "w", encoding="utf-8") as fh:
        fh.write('{"not": "an export"}')
    try:
        store.import_progress(broken)
        raise AssertionError("должно быть ValueError")
    except ValueError:
        pass


# ----------------------------------------------------------- CLI-обёртки
def test_cli_export_and_import_roundtrip():
    tmpdir = tempfile.mkdtemp(prefix="m7t_cli_x_")
    export_path = os.path.join(tmpdir, "progress.json")

    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    store.solve("l01t1", 20)

    assert main(["--export", export_path]) == 0
    assert os.path.isfile(export_path)

    # Импорт в "чужой" профиль (M7T_HOME подменяем через path нельзя —
    # CLI создаёт свой store, поэтому проверяем только код возврата)
    assert main(["--import", export_path, "--merge"]) == 0


def test_cli_import_missing_file():
    assert main(["--import", "нет/такого/файла.json"]) == 2


def test_cli_import_broken_file():
    broken = os.path.join(tempfile.mkdtemp(prefix="m7t_cli_bad_"), "bad.json")
    with open(broken, "w", encoding="utf-8") as fh:
        fh.write("не json вообще")
    assert main(["--import", broken]) == 2


# --------------------------------------------------------------- отчёт
def test_cli_report_html(tmp_path, monkeypatch):
    store_path = tmp_path / "progress.json"
    store = ProgressStore(path=str(store_path))
    store.solve("l01t1", 20)
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    out = tmp_path / "report.html"
    assert main(["--report", "--report-format", "html", "--report-output", str(out)]) == 0
    text = out.read_text(encoding="utf-8")
    assert "<!DOCTYPE html>" in text


def test_cli_libraries_export(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    target = tmp_path / "libs.html"
    assert main(["--libraries-export", str(target)]) == 0
    assert target.is_file()


def test_cli_report_runs(capsys):
    store_path = os.path.join(tempfile.mkdtemp(prefix="m7t_rep_"), "progress.json")
    store = ProgressStore(path=store_path)
    store.solve("l01t1", 20)
    store.record_attempt("l01t2")

    # Отчёт читает прогресс через ProgressStore() из M7T_HOME;
    # подменяем переменную окружения для изоляции
    old_home = os.environ.get("M7T_HOME")
    os.environ["M7T_HOME"] = os.path.dirname(store_path)
    try:
        assert main(["--report"]) == 0
    finally:
        if old_home is None:
            os.environ.pop("M7T_HOME", None)
        else:
            os.environ["M7T_HOME"] = old_home

    output = capsys.readouterr().out
    assert "отчёт о прохождении" in output
    assert "решена" in output
    assert "попыток: 1" in output
    assert "Урок  1" in output
