"""Путь повторения после core-курса."""

from __future__ import annotations

import json
from pathlib import Path

from maestro7it_trainer.content import BONUS_TASK_IDS
from maestro7it_trainer.progress import Progress, ProgressStore
from maestro7it_trainer.repetition_path import (
    DEFAULT_REPETITION_PATH,
    advance_repetition_path,
    load_path_task_ids,
    path_available,
    path_location,
)


def test_default_path_has_core_tasks():
    from maestro7it_trainer.content import task_by_id

    assert 10 <= len(DEFAULT_REPETITION_PATH) <= 15
    for task_id in DEFAULT_REPETITION_PATH:
        assert task_id not in BONUS_TASK_IDS
        assert task_by_id(task_id) is not None


def test_custom_path_json(tmp_path: Path, monkeypatch):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    monkeypatch.setenv("M7T_HOME", str(data_dir))
    config = data_dir / "repetition_path.json"
    config.write_text(
        json.dumps({"task_ids": ["l01t1", "l99t9", "l02t1"]}),
        encoding="utf-8",
    )
    ids = load_path_task_ids()
    assert ids == ["l01t1", "l02t1"]


def test_advance_path(tmp_path: Path, monkeypatch):
    store = ProgressStore(str(tmp_path / "progress.json"))
    solved = {tid: "2026-01-01" for tid in DEFAULT_REPETITION_PATH}
    # Имитируем 100 % core: все core-задачи в solved
    from maestro7it_trainer.content import LESSONS

    for lesson in LESSONS:
        for task in lesson["tasks"]:
            if task["id"] not in BONUS_TASK_IDS:
                solved.setdefault(task["id"], "2026-01-01")
    progress = Progress(solved=solved, repetition_path_index=0)
    store.save(progress)
    assert path_available(list(solved.keys()))
    first = DEFAULT_REPETITION_PATH[0]
    advance_repetition_path(store, first)
    reloaded = store.load()
    assert reloaded.repetition_path_index == 1
    loc = path_location(reloaded)
    assert loc is not None
