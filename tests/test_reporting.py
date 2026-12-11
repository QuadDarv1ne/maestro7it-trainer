"""Отчёты преподавателя: черновики и сводка по классу."""

import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.cli import main
from maestro7it_trainer.progress import ProgressStore
from maestro7it_trainer.reporting import count_open_drafts, tasks_in_progress


def test_tasks_in_progress_draft_and_attempts(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.save_task_draft("l01t2", "x = 1\n", "starter\n")
    store.record_attempt("l01t3")
    progress = store.load()
    rows = tasks_in_progress(progress)
    ids = {r.task_id for r in rows}
    assert "l01t2" in ids
    assert "l01t3" in ids
    assert count_open_drafts(progress) == 1
    store.solve("l01t2", 20)
    progress = store.load()
    assert count_open_drafts(progress) == 0


def test_cli_report_shows_draft_section(capsys, tmp_path):
    store_path = tmp_path / "progress.json"
    store = ProgressStore(path=str(store_path))
    store.save_task_draft("l01t2", "draft\n", "s\n")
    store.record_attempt("l01t2")

    old_home = os.environ.get("M7T_HOME")
    os.environ["M7T_HOME"] = str(tmp_path)
    try:
        assert main(["--report"]) == 0
    finally:
        if old_home is None:
            os.environ.pop("M7T_HOME", None)
        else:
            os.environ["M7T_HOME"] = old_home

    out = capsys.readouterr().out
    assert "черновик" in out
    assert "Задачи в работе" in out


def test_cli_class_report(tmp_path, capsys):
    class_dir = tmp_path / "class"
    class_dir.mkdir()
    for name, solved, draft_task in (
        ("alice.json", ["l01t1"], "l01t2"),
        ("bob.json", [], None),
    ):
        path = class_dir / name
        store = ProgressStore(path=str(path))
        for tid in solved:
            store.solve(tid, 20)
        if draft_task:
            store.save_task_draft(draft_task, "c\n", "s\n")
        progress = store.load()
        progress.student_name = name.replace(".json", "")
        store.save(progress)

    assert main(["--class-report", str(class_dir)]) == 0
    out = capsys.readouterr().out
    assert "сводка по классу" in out
    assert "alice" in out
    assert "bob" in out


def test_cli_class_report_skips_missing_dir(capsys):
    assert main(["--class-report", "/nonexistent/path/xyz"]) == 2
    assert capsys.readouterr().err