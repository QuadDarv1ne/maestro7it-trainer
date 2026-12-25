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
    assert store.copy_export_sidecars(export_path) == []

    with open(export_path, encoding="utf-8") as fh:
        raw = json.load(fh)
    assert raw["format"] == "maestro7it-trainer-progress"
    assert raw["version"] == 1
    assert raw["data"]["xp"] > 0
    assert "l01t1" in raw["data"]["solved"]
    assert raw["data"]["attempts"]["l01t2"] == 1


def test_export_import_bundle_roundtrip(tmp_path):
    data_dir = tmp_path / "from"
    source = ProgressStore(path=str(data_dir / "progress.json"))
    source.solve("l01t1", 20)
    (data_dir / "music.json").write_text('{"volume": 55, "favorites": []}', encoding="utf-8")
    bundle = tmp_path / "bundle"
    main_path, copied = source.export_bundle(str(bundle))
    assert main_path == str(bundle / "progress.export.json")
    assert len(copied) == 1
    assert json.loads((bundle / "music.json").read_text(encoding="utf-8"))["volume"] == 55

    target = ProgressStore(path=str(tmp_path / "to" / "progress.json"))
    result, restored = target.import_bundle(str(bundle))
    assert result["solved"] == 1
    assert len(restored) == 1
    assert json.loads((tmp_path / "to" / "music.json").read_text(encoding="utf-8"))["volume"] == 55
    assert (bundle / ProgressStore.BUNDLE_README_FILENAME).is_file()
    readme = (bundle / ProgressStore.BUNDLE_README_FILENAME).read_text(encoding="utf-8")
    assert "--import-bundle" in readme


def test_import_bundle_missing_progress_raises(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    empty = tmp_path / "empty_bundle"
    empty.mkdir()
    try:
        store.import_bundle(str(empty))
    except FileNotFoundError as exc:
        assert "progress.export.json" in str(exc)
    else:
        raise AssertionError("expected FileNotFoundError")


def test_cli_export_import_bundle(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.solve("l01t1", 20)
    bundle = tmp_path / "class_backup"
    assert main(["--export-bundle", str(bundle)]) == 0
    assert (bundle / "progress.export.json").is_file()
    store.solve("l01t2", 20)
    assert main(["--import-bundle", str(bundle)]) == 0
    stats = store.stats()
    assert stats["solved"] == 1


def test_export_copies_music_and_ai_sidecars(tmp_path):
    store_path = tmp_path / "progress.json"
    store = ProgressStore(path=str(store_path))
    (tmp_path / "music.json").write_text('{"volume": 55}', encoding="utf-8")
    (tmp_path / "ai_config.json").write_text("{}", encoding="utf-8")
    export_path = tmp_path / "backup.json"
    store.export_progress(str(export_path))
    copied = store.copy_export_sidecars(str(export_path))
    assert len(copied) == 2
    assert (tmp_path / "backup.music.json").read_text(encoding="utf-8") == '{"volume": 55}'
    assert (tmp_path / "backup.ai_config.json").is_file()


def test_import_restores_sidecars_from_export_bundle(tmp_path):
    pack = tmp_path / "pack.json"
    source = ProgressStore(path=str(tmp_path / "from" / "progress.json"))
    source.solve("l01t1", 20)
    source.export_progress(str(pack))
    (tmp_path / "pack.music.json").write_text('{"volume": 42, "favorites": []}', encoding="utf-8")

    target = ProgressStore(path=str(tmp_path / "to" / "progress.json"))
    target.import_progress(str(pack))
    restored = target.restore_import_sidecars(str(pack))
    assert len(restored) == 1
    music_path = tmp_path / "to" / "music.json"
    assert music_path.is_file()
    assert json.loads(music_path.read_text(encoding="utf-8"))["volume"] == 42


def test_cli_import_merge_still_restores_sidecars(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    pack = tmp_path / "pack.json"
    donor = ProgressStore(path=str(tmp_path / "donor.json"))
    donor.solve("l01t1", 20)
    donor.export_progress(str(pack))
    (tmp_path / "pack.music.json").write_text('{"volume": 33, "favorites": []}', encoding="utf-8")
    local = ProgressStore(path=str(tmp_path / "progress.json"))
    local.solve("l01t2", 20)
    assert main(["--import", str(pack), "--merge"]) == 0
    assert json.loads((tmp_path / "music.json").read_text(encoding="utf-8"))["volume"] == 33


def test_cli_import_restores_sidecars(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    pack = tmp_path / "pack.json"
    donor = ProgressStore(path=str(tmp_path / "donor.json"))
    donor.solve("l01t1", 20)
    donor.export_progress(str(pack))
    (tmp_path / "pack.music.json").write_text("{}", encoding="utf-8")
    assert main(["--import", str(pack)]) == 0
    out = capsys.readouterr().out
    assert "music.json" in out
    assert (tmp_path / "music.json").is_file()


def test_cli_export_prints_sidecar_names(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.solve("l01t1", 20)
    (tmp_path / "music.json").write_text("{}", encoding="utf-8")
    target = tmp_path / "pack.json"
    assert main(["--export", str(target)]) == 0
    out = capsys.readouterr().out
    assert "pack.music.json" in out
    assert (tmp_path / "pack.music.json").is_file()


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


def test_cli_radio_list(capsys):
    from maestro7it_trainer.music import RADIO_STATIONS

    assert main(["--radio", "--language", "en"]) == 0
    out = capsys.readouterr().out
    assert "26 stations in catalog" in out
    for station in RADIO_STATIONS:
        assert station.id in out
        assert station.url in out
    assert "Ctrl+N" in out


def test_build_parser_radio_flag():
    from maestro7it_trainer.cli import build_parser

    args = build_parser().parse_args(["--radio"])
    assert args.radio is True
    assert args.libraries is False


def test_build_parser_export_bundle_flag():
    from maestro7it_trainer.cli import build_parser

    args = build_parser().parse_args(["--export-bundle", "./bak"])
    assert args.export_bundle == "./bak"
    assert args.import_bundle is None


def test_cli_conflicting_export_modes(capsys):
    assert main(["--export", "a.json", "--export-bundle", "dir"]) == 2
    err = capsys.readouterr().err
    assert "--export" in err or "export" in err.lower()


def test_cli_conflicting_import_modes(capsys):
    assert main(["--import", "a.json", "--import-bundle", "dir"]) == 2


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
