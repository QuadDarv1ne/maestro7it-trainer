"""Тесты достижений: условия, открытие, повторная оценка, сохранение."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.achievements import (
    ACHIEVEMENTS,
    ACHIEVEMENTS_TOTAL,
    achievement_description,
    achievement_title,
    evaluate_achievements,
    new_achievements,
)
from maestro7it_trainer.progress import ProgressStore

SQL_IDS = [
    "l26t1",
    "l26t2",
    "l26t3",
    "l26t4",
    "l26t5",
    "l26t6",
    "l27t1",
    "l27t2",
    "l27t3",
    "l27t4",
    "l27t5",
    "l27t6",
    "l28t1",
    "l28t2",
    "l28t3",
    "l28t4",
    "l28t5",
    "l28t6",
]
ALGO_IDS = [
    "l29t1",
    "l29t2",
    "l29t3",
    "l29t4",
    "l30t1",
    "l30t2",
    "l30t3",
    "l30t4",
    "l31t1",
    "l31t2",
    "l31t3",
    "l31t4",
    "l31t5",
]
NETWORK_IDS = [
    "l32t1",
    "l32t2",
    "l32t3",
    "l32t4",
    "l33t1",
    "l33t2",
    "l33t3",
    "l33t4",
    "l34t1",
    "l34t2",
    "l34t3",
    "l34t4",
]
FILES_IDS = [
    "l35t1",
    "l35t2",
    "l35t3",
    "l35t4",
    "l36t1",
    "l36t2",
    "l36t3",
    "l36t4",
    "l37t1",
    "l37t2",
    "l37t3",
    "l37t4",
]
ADVANCED_IDS = [
    "l38t1",
    "l38t2",
    "l38t3",
    "l38t4",
    "l39t1",
    "l39t2",
    "l39t3",
    "l39t4",
    "l40t1",
    "l40t2",
    "l40t3",
    "l40t4",
]


def _ids(achievements):
    return {a["id"] for a in achievements}


def test_achievements_registry():
    assert ACHIEVEMENTS_TOTAL == 13
    ids = {a["id"] for a in ACHIEVEMENTS}
    assert len(ids) == ACHIEVEMENTS_TOTAL
    for achievement in ACHIEVEMENTS:
        assert achievement["icon"]
        assert achievement["title_key"]
        assert achievement["description_key"]
        assert achievement_title(achievement)
        assert achievement_description(achievement)
        assert callable(achievement["check"])


def test_first_task_unlocks():
    unlocked = evaluate_achievements(["l01t1"], 20, 1)
    assert "first_task" in _ids(unlocked)
    assert "ten_tasks" not in _ids(unlocked)


def test_first_lesson_requires_all_three():
    two = evaluate_achievements(["l01t1", "l01t2"], 60, 1)
    assert "first_lesson" not in _ids(two)
    three = evaluate_achievements(["l01t1", "l01t2", "l01t3"], 70, 1)
    assert "first_lesson" in _ids(three)


def test_streak_and_engineer():
    unlocked = evaluate_achievements([], 0, 3)
    assert "streak_3" in _ids(unlocked)
    assert "streak_7" not in _ids(unlocked)
    unlocked = evaluate_achievements([], 700, 0)
    assert "engineer" in _ids(unlocked)


def test_module_achievements():
    all_modules = evaluate_achievements(
        SQL_IDS + ALGO_IDS + NETWORK_IDS + FILES_IDS + ADVANCED_IDS, 0, 0
    )
    ids = _ids(all_modules)
    assert "sql_master" in ids
    assert "algo_master" in ids
    assert "network_master" in ids
    assert "files_master" in ids
    assert "advanced_master" in ids
    only_sql = evaluate_achievements(SQL_IDS, 0, 0)
    assert "sql_master" in _ids(only_sql)
    assert "algo_master" not in _ids(only_sql)
    assert "network_master" not in _ids(only_sql)
    assert "files_master" not in _ids(only_sql)
    assert "advanced_master" not in _ids(only_sql)
    only_network = evaluate_achievements(NETWORK_IDS, 0, 0)
    assert "network_master" in _ids(only_network)
    assert "sql_master" not in _ids(only_network)
    assert "files_master" not in _ids(only_network)
    assert "advanced_master" not in _ids(only_network)
    only_files = evaluate_achievements(FILES_IDS, 0, 0)
    assert "files_master" in _ids(only_files)
    assert "network_master" not in _ids(only_files)
    assert "advanced_master" not in _ids(only_files)
    only_advanced = evaluate_achievements(ADVANCED_IDS, 0, 0)
    assert "advanced_master" in _ids(only_advanced)
    assert "files_master" not in _ids(only_advanced)


def test_store_unlocks_and_persists(tmp_path):
    store = ProgressStore(path=str(tmp_path / "p.json"))
    outcome = store.solve("l01t1", 20)
    ids = {a["id"] for a in outcome["new_achievements"]}
    assert "first_task" in ids
    assert store.load().achievements["first_task"]

    # Повторное решение не открывает достижения заново
    outcome = store.solve("l01t1", 20)
    assert outcome["new_achievements"] == []

    # Уже открытые не попадают в список снова
    outcome = store.solve("l01t2", 20)
    assert "first_task" not in {a["id"] for a in outcome["new_achievements"]}


def test_new_achievements_skips_known(tmp_path):
    store = ProgressStore(path=str(tmp_path / "p.json"))
    store.solve("l01t1", 20)
    progress = store.load()
    pending = new_achievements(progress)
    assert "first_task" not in {a["id"] for a in pending}
