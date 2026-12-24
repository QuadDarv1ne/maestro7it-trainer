"""Тесты модуля прогресса: XP, уровни, серия занятий, сохранение."""

import json
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.progress import (
    FIRST_TRY_BONUS,
    ProgressStore,
    format_time_spent,
    level_for_xp,
    next_level_progress,
)


def test_level_for_xp():
    assert level_for_xp(0) == (1, "Новичок")
    assert level_for_xp(99) == (1, "Новичок")
    assert level_for_xp(100)[0] == 2
    assert level_for_xp(2500) == (9, "Маэстро")
    assert level_for_xp(10000) == (9, "Маэстро")


def test_full_course_reaches_top_level():
    """Базовых XP всего курса хватает на уровень "Маэстро"."""
    from maestro7it_trainer.content import LESSONS

    base_xp = sum(task["xp"] for lesson in LESSONS for task in lesson["tasks"])
    assert base_xp == 4970
    assert level_for_xp(base_xp)[0] == 9


def test_next_level_progress():
    assert next_level_progress(0) == ("Ученик", 100, 100)
    assert next_level_progress(50) == ("Ученик", 100, 50)
    assert next_level_progress(2400) == ("Маэстро", 2500, 100)
    assert next_level_progress(2500) is None


def test_solve_first_try_bonus(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.record_attempt("t1")
    outcome = store.solve("t1", 20)
    assert outcome["gained"] == 20 + FIRST_TRY_BONUS
    assert outcome["first_try"] is True
    assert outcome["streak"] == 1

    # Повторное решение XP не приносит
    outcome = store.solve("t1", 20)
    assert outcome["gained"] == 0

    # Вторая задача после неудачной первой попытки — без бонуса
    store.record_attempt("t2")
    store.record_attempt("t2")
    outcome = store.solve("t2", 30)
    assert outcome["gained"] == 30
    assert outcome["first_try"] is False


def test_streak_continues_and_resets(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.solve("t1", 20)
    assert store.load().streak_days == 1

    # Решение в тот же день не меняет серию
    store.solve("t2", 20)
    assert store.load().streak_days == 1

    # Решение на следующий день продлевает серию
    progress = store.load()
    progress.last_solved_date = (date.today() - timedelta(days=1)).isoformat()
    store.save(progress)
    store.solve("t3", 20)
    assert store.load().streak_days == 2

    # Пропуск двух дней сбрасывает серию
    progress = store.load()
    progress.last_solved_date = (date.today() - timedelta(days=3)).isoformat()
    store.save(progress)
    store.solve("t4", 20)
    assert store.load().streak_days == 1


def test_persistence_roundtrip(tmp_path):
    path = str(tmp_path / "progress.json")
    store = ProgressStore(path=path)
    store.record_attempt("t1")
    store.solve("t1", 40)
    reloaded = ProgressStore(path=path)
    progress = reloaded.load()
    assert progress.xp == 50
    assert progress.is_solved("t1")
    assert progress.attempts["t1"] == 1
    assert progress.streak_days == 1


def test_corrupted_file_returns_fresh(tmp_path):
    path = tmp_path / "progress.json"
    path.write_text("{битый json", encoding="utf-8")
    store = ProgressStore(path=str(path))
    assert store.load().xp == 0
    # Битый файл не удаляется молча, а откладывается в сторону.
    assert (tmp_path / "progress.json.corrupt").exists()


def test_save_creates_backup(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.solve("t1", 20)
    store.solve("t2", 30)
    backup = tmp_path / "progress.json.bak"
    assert backup.exists()
    # Резервная копия синхронна с актуальным состоянием.
    assert json.loads(backup.read_text(encoding="utf-8"))["xp"] == 70


def test_load_recovers_from_backup(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.solve("t1", 20)
    store.solve("t2", 30)
    assert (tmp_path / "progress.json.bak").exists()
    # Имитируем повреждение основного файла (сбой ОС, антивирус и т.п.)
    (tmp_path / "progress.json").write_text("{оборвано", encoding="utf-8")
    progress = store.load()
    assert progress.xp == 70
    assert progress.is_solved("t1") and progress.is_solved("t2")
    # Основной файл восстановлен и снова валиден.
    assert json.loads((tmp_path / "progress.json").read_text(encoding="utf-8"))["xp"] == 70


def test_save_leaves_no_tmp_files(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    for index in range(5):
        store.solve(f"t{index}", 20)
    leftovers = [p.name for p in tmp_path.iterdir() if p.name.endswith(".tmp")]
    assert leftovers == []


def test_reset(tmp_path):
    path = str(tmp_path / "progress.json")
    store = ProgressStore(path=path)
    store.solve("t1", 20)
    store.reset()
    assert store.load().xp == 0
    assert not store.load().is_solved("t1")


def test_stats(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.solve("t1", 20)
    stats = store.stats()
    assert stats["solved"] == 1
    assert stats["xp"] == 30
    assert stats["streak"] == 1
    assert stats["best_streak"] == 1
    assert stats["total_tasks"] == 164
    assert stats["achievements"] == 1  # "Первый шаг"
    assert stats["achievements_total"] == 13


def test_best_streak_kept_after_reset(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))

    # Серия из трёх дней: рекорд 3 (перед каждым решением "вчера")
    for day in range(3):
        progress = store.load()
        progress.last_solved_date = (date.today() - timedelta(days=1)).isoformat()
        store.save(progress)
        store.solve(f"a{day}", 20)
    assert store.load().streak_days == 3
    assert store.load().best_streak_days == 3

    # Пропуск двух дней сбрасывает серию, но рекорд сохраняется
    progress = store.load()
    progress.last_solved_date = (date.today() - timedelta(days=10)).isoformat()
    store.save(progress)
    store.solve("b1", 20)
    fresh = store.load()
    assert fresh.streak_days == 1
    assert fresh.best_streak_days == 3


def test_solve_reports_new_record(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))

    # Вторая серия короче рекорда — флага new_record нет
    store.solve("x1", 20)
    progress = store.load()
    progress.last_solved_date = (date.today() - timedelta(days=5)).isoformat()
    store.save(progress)
    outcome = store.solve("x2", 20)
    assert outcome["new_record"] is False
    assert outcome["best_streak"] == 1

    # Серия растёт до 2 — новый рекорд
    progress = store.load()
    progress.last_solved_date = (date.today() - timedelta(days=1)).isoformat()
    store.save(progress)
    outcome = store.solve("x3", 20)
    assert outcome["new_record"] is True
    assert outcome["best_streak"] == 2

    # Повторное решение не рапортует рекорд
    outcome = store.solve("x3", 20)
    assert outcome["gained"] == 0
    assert outcome["new_record"] is False


def test_solved_last_days(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    progress = store.load()
    # Решения: сегодня, 3 дня назад, 10 дней назад
    progress.solved = {
        "today": date.today().isoformat(),
        "recent": (date.today() - timedelta(days=3)).isoformat(),
        "old": (date.today() - timedelta(days=10)).isoformat(),
    }
    store.save(progress)
    assert store.load().solved_last_days(7) == 2
    assert store.load().solved_last_days(1) == 1
    assert store.load().solved_last_days(30) == 3
    assert store.stats()["solved_last_week"] == 2


def test_bookmarks_toggle_and_export(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    assert store.toggle_bookmark("l01t1") is True
    assert store.is_bookmarked("l01t1")
    assert store.toggle_bookmark("l01t1") is False
    store.toggle_bookmark("l02t3")
    export_path = str(tmp_path / "export.json")
    store.export_progress(export_path)
    other = ProgressStore(path=str(tmp_path / "other.json"))
    other.import_progress(export_path, merge=False)
    assert other.load().bookmarks == ["l02t3"]


def test_export_import_merge_best_streak(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.solve("t1", 20)
    progress = store.load()
    progress.last_solved_date = (date.today() - timedelta(days=1)).isoformat()
    store.save(progress)
    store.solve("t2", 20)
    assert store.load().best_streak_days == 2

    export_path = str(tmp_path / "export.json")
    store.export_progress(export_path)

    # Другая машина: своя серия из одного дня
    other = ProgressStore(path=str(tmp_path / "other.json"))
    other.solve("t3", 20)
    assert other.load().best_streak_days == 1

    merged = other.import_progress(export_path, merge=True)
    fresh = other.load()
    assert fresh.best_streak_days == 2
    assert merged["solved"] == 3


def test_time_spent_accumulates(tmp_path):
    """Секундомер: add_time_spent суммирует время, в stats попадает."""
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.add_time_spent(30)
    store.add_time_spent(90)
    assert store.load().time_spent_seconds == 120
    stats = store.stats()
    assert stats["time_spent_seconds"] == 120
    # Ноль и отрицательные не учитываются
    store.add_time_spent(0)
    store.add_time_spent(-5)
    assert store.load().time_spent_seconds == 120


def test_time_spent_persists_and_exports(tmp_path):
    """Время переживает сохранение/загрузку и экспорт/импорт."""
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.add_time_spent(600)
    # Перезагрузка с диска
    reloaded = ProgressStore(path=str(tmp_path / "progress.json"))
    assert reloaded.load().time_spent_seconds == 600
    # Экспорт и импорт в другую машину (замена)
    export_path = str(tmp_path / "export.json")
    store.export_progress(export_path)
    other = ProgressStore(path=str(tmp_path / "other.json"))
    other.import_progress(export_path, merge=False)
    assert other.load().time_spent_seconds == 600
    # Слияние: время суммируется (900 текущих + 600 импортированных)
    other.add_time_spent(300)
    other.import_progress(export_path, merge=True)
    assert other.load().time_spent_seconds == 1500


def test_task_draft_save_load_and_clear(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    starter = "x = 1\n"
    custom = "x = 2\nprint(x)\n"
    store.save_task_draft("l01t1", custom, starter)
    assert store.task_draft("l01t1") == custom
    reloaded = ProgressStore(path=str(tmp_path / "progress.json"))
    assert reloaded.task_draft("l01t1") == custom
    store.save_task_draft("l01t1", starter, starter)
    assert store.task_draft("l01t1") is None


def test_ai_chat_save_load_clear_and_limit(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    messages = [
        {"role": "user" if index % 2 == 0 else "assistant", "content": f"m{index}"}
        for index in range(25)
    ]
    store.save_ai_chat("l01t1", messages)
    saved = store.load_ai_chat("l01t1")
    assert len(saved) == 20
    assert saved[0]["content"] == "m5"
    assert saved[-1]["content"] == "m24"

    reloaded = ProgressStore(path=str(tmp_path / "progress.json"))
    assert reloaded.load_ai_chat("l01t1") == saved
    reloaded.clear_ai_chat("l01t1")
    assert reloaded.load_ai_chat("l01t1") == []


def test_ai_chat_export_import(tmp_path):
    source = ProgressStore(path=str(tmp_path / "source.json"))
    source.save_ai_chat(
        "l01t1",
        [
            {"role": "user", "content": "Подскажи"},
            {"role": "assistant", "content": "Подумай"},
        ],
    )
    export_path = str(tmp_path / "export.json")
    source.export_progress(export_path)

    target = ProgressStore(path=str(tmp_path / "target.json"))
    target.import_progress(export_path, merge=False)
    assert target.load_ai_chat("l01t1")[-1]["content"] == "Подумай"


def test_review_scheduled_on_solve_and_bumped(tmp_path):
    from datetime import date, timedelta

    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.solve("l01t1", 20)
    review = store.load().reviews["l01t1"]
    assert review["step"] == 0
    assert review["due"] == (date.today() + timedelta(days=1)).isoformat()
    store.record_review("l01t1")
    bumped = store.load().reviews["l01t1"]
    assert bumped["step"] == 1
    assert bumped["due"] == (date.today() + timedelta(days=3)).isoformat()


def test_practice_choice_prefers_due_review():
    from maestro7it_trainer.content import practice_choice

    solved = ["l01t1", "l01t2"]
    reviews = {"l01t1": {"due": "2000-01-01", "step": 0}}
    location, kind = practice_choice(solved, reviews, today="2026-01-01")
    assert kind == "review"
    assert location == (0, 0)
    location, kind = practice_choice(solved, {"l01t1": {"due": "2999-01-01", "step": 0}})
    assert kind == "random"


def test_last_task_id_persisted(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.record_last_task("l05t2")
    assert store.load().last_task_id == "l05t2"
    reloaded = ProgressStore(path=str(tmp_path / "progress.json"))
    assert reloaded.load().last_task_id == "l05t2"


def test_last_task_id_export_import(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.record_last_task("l10t1")
    export_path = str(tmp_path / "export.json")
    store.export_progress(export_path)
    other = ProgressStore(path=str(tmp_path / "other.json"))
    other.import_progress(export_path, merge=False)
    assert other.load().last_task_id == "l10t1"


def test_task_drafts_export_import(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.save_task_draft("l01t1", "draft\n", "starter\n")
    export_path = str(tmp_path / "export.json")
    store.export_progress(export_path)
    other = ProgressStore(path=str(tmp_path / "other.json"))
    other.import_progress(export_path, merge=False)
    assert other.task_draft("l01t1") == "draft\n"

    other.save_task_draft("l01t1", "local\n", "s\n")
    source = ProgressStore(path=str(tmp_path / "source.json"))
    source.save_task_draft("l01t1", "imported\n", "s\n")
    source.export_progress(export_path)
    other.import_progress(export_path, merge=True)
    assert other.task_draft("l01t1") == "local\n"  # текущий черновик важнее


def test_lesson_quizzes_roundtrip_and_merge(tmp_path):
    store = ProgressStore(path=str(tmp_path / "progress.json"))
    store.save_lesson_quiz_answer("l01", "q1", 2)
    raw = json.loads((tmp_path / "progress.json").read_text(encoding="utf-8"))
    assert raw["lesson_quizzes"]["l01"]["q1"] == 2

    export_path = str(tmp_path / "export.json")
    store.export_progress(export_path)
    other = ProgressStore(path=str(tmp_path / "other.json"))
    other.save_lesson_quiz_answer("l02", "q1", 0)
    other.import_progress(export_path, merge=True)
    assert other.lesson_quiz_choice("l01", "q1") == 2
    assert other.lesson_quiz_choice("l02", "q1") == 0


def test_lesson_quizzes_sanitized_on_load(tmp_path):
    path = tmp_path / "progress.json"
    path.write_text(
        json.dumps(
            {
                "xp": 0,
                "lesson_quizzes": {
                    "l01": {"q1": 1, "bad": "x"},
                    "oops": {"q1": 0},
                },
            }
        ),
        encoding="utf-8",
    )
    loaded = ProgressStore(str(path)).load()
    assert loaded.lesson_quizzes["l01"] == {"q1": 1}
    assert "bad" not in loaded.lesson_quizzes["l01"]


def test_format_time_spent():
    """Человекочитаемое время: секунды, минуты, часы с остатком."""
    assert format_time_spent(0) == "0 с"
    assert format_time_spent(45) == "45 с"
    assert format_time_spent(60) == "1 мин"
    assert format_time_spent(150) == "2 мин"
    assert format_time_spent(3600) == "1 ч"
    assert format_time_spent(5000) == "1 ч 23 мин"
