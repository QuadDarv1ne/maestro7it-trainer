"""Тесты мультиязычности: словари i18n, язык в прогрессе, локализация вывода.

Проверяются: полнота словарей (ключи RU/EN/ZH совпадают), переключение
языка, t() с плейсхолдерами, сохранение языка в прогрессе, локализованные
уровни и достижения, CLI --language.
"""

import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer import cli
from maestro7it_trainer.achievements import (
    ACHIEVEMENTS,
    achievement_description,
    achievement_title,
)
from maestro7it_trainer.i18n import (
    DEFAULT_LANGUAGE,
    LANGUAGES,
    get_language,
    language_name,
    set_language,
    t,
)
from maestro7it_trainer.progress import (
    LEVELS,
    ProgressStore,
    level_for_xp,
    level_key_for_xp,
)


# ---------------------------------------------------------------- i18n
def teardown_function(_):
    """После каждого теста возвращаем русский язык."""
    set_language(DEFAULT_LANGUAGE)


def test_languages_registry():
    assert set(LANGUAGES.keys()) == {"ru", "en", "zh"}
    assert LANGUAGES["ru"] == "Русский"
    assert LANGUAGES["en"] == "English"
    assert LANGUAGES["zh"] == "中文"


def test_set_language_valid_and_invalid():
    assert set_language("en") == "en"
    assert get_language() == "en"
    assert set_language("zz") == DEFAULT_LANGUAGE
    assert set_language(None) == DEFAULT_LANGUAGE
    assert get_language() == DEFAULT_LANGUAGE


def test_t_translates_by_language():
    set_language("ru")
    assert t("run") == "Запустить"
    set_language("en")
    assert t("run") == "Run"
    set_language("zh")
    assert t("run") == "运行"


def test_t_placeholders():
    set_language("ru")
    assert t("task_n_of_m", n=2, m=5) == "Задача 2 из 5"
    assert t("progress_label", solved=1, total=100, percent=1) == "1/100 задач · 1%"
    set_language("en")
    assert t("task_n_of_m", n=2, m=5) == "Task 2 of 5"


def test_t_fallback_to_russian_for_missing_key():
    # Ключ есть во всех языках — проверяем fallback на примере
    # несуществующего ключа: возвращается сам ключ
    set_language("en")
    assert t("нет_такого_ключа") == "нет_такого_ключа"


def test_t_format_error_returns_template():
    set_language("ru")
    # Неверный плейсхолдер не ломает вывод
    assert "Задача" in t("task_n_of_m", wrong=1)


def test_all_languages_have_same_keys():
    from maestro7it_trainer.i18n import _STRINGS

    ru_keys = set(_STRINGS["ru"].keys())
    assert ru_keys, "словарь русского языка не может быть пустым"
    for code in ("en", "zh"):
        missing = ru_keys - set(_STRINGS[code].keys())
        assert not missing, f"{code}: отсутствуют ключи {sorted(missing)[:10]}"
        extra = set(_STRINGS[code].keys()) - ru_keys
        assert not extra, f"{code}: лишние ключи {sorted(extra)[:10]}"


def test_en_zh_ui_strings_without_cyrillic():
    """Строки интерфейса en/zh не должны содержать кириллицу."""
    import unicodedata

    from maestro7it_trainer.i18n import _STRINGS

    for lang in ("en", "zh"):
        for key, value in _STRINGS[lang].items():
            cyrillic = [
                ch for ch in value if "CYRILLIC" in unicodedata.name(ch, "")
            ]
            assert not cyrillic, f"{lang}/{key}: кириллица в {value[:80]!r}"


def test_no_unfilled_placeholders():
    """Строки с {placeholders} корректно форматируются базовыми значениями."""
    samples = {
        "task_n": {"n": 1},
        "task_n_of_m": {"n": 1, "m": 3},
        "lesson_number": {"n": 1, "title": "X"},
        "lesson_done_in": {"solved": 1, "total": 3},
        "until_level": {"name": "N", "xp": 5},
        "progress_label": {"solved": 0, "total": 1, "percent": 0},
        "task_solved": {"xp": 10},
        "task_solved_notify": {"xp": 10, "level": "L"},
        "new_streak_record": {"days": 3},
        "checking_task": {"limit": 10},
        "timeout_error": {"limit": 10},
        "got_expected": {"got": "a", "expected": "b"},
        "attempts_solved": {"date": "2026-01-01"},
        "attempts_count": {"n": 2},
        "attempts_checks": {"n": 2},
        "language_saved": {"name": "Русский"},
        "achievements_progress": {"unlocked": 1, "total": 10},
        "theme_schedule_line": {"from": "19:00", "to": "07:00"},
        "theme_saved": {"name": "N"},
        "theme_mode_set": {"mode": "M"},
        "lesson_completed": {"title": "T"},
        "certificate_for_course": {"tasks": 1, "lessons": 1},
        "certificate_solved": {"solved": 1, "total": 2, "xp": 3},
        "certificate_level_streak": {"level": "L", "streak": 1, "attempts": 2},
        "certificate_dates": {"started": "s", "today": "t"},
        "cli_next_through": {"name": "N", "xp": 1},
        "cli_progress_saved": {"path": "p"},
        "cli_progress_saved_stats": {"level": 1, "xp": 2, "solved": 3},
        "cli_progress_imported": {"mode": "m", "solved": 1, "xp": 2},
        "cli_file_not_found": {"path": "p"},
        "cli_corrupted_export": {"error": "e"},
        "cli_unknown_theme": {"name": "n", "themes": "t"},
        "cli_bad_interval": {"value": "v"},
        "cli_certificate_remaining": {"solved": 1, "total": 2, "remaining": 3},
        "cli_certificate_html_saved": {"path": "p"},
        "cli_certificate_txt_saved": {"path": "p"},
        "cli_launch_failed": {"error": "e"},
        "cli_terminal_bad_term": {"term": "dumb"},
        "checker_pip_install_hint": {"module": "psutil", "command": "pip install x"},
        "help_pip_libs": {"python": "C:\\Python\\python.exe"},
        "cli_packages_python": {"python": "C:\\Python\\python.exe"},
        "cli_packages_footer": {"python": "C:\\Python\\python.exe"},
        "cli_report_lesson": {"n": 1, "title": "T", "solved": 1, "total": 2, "status": "s"},
        "cli_report_task": {"n": 1, "title": "T", "note": "n"},
        "cli_report_solved_at": {"date": "d"},
        "cli_report_attempts": {"n": 1},
        "cli_report_work_line": {
            "lesson": 1,
            "task": 2,
            "title": "T",
            "detail": "d",
        },
        "cli_class_report_row": {
            "label": "A",
            "solved": 1,
            "total": 2,
            "drafts": 0,
            "pending": 1,
            "xp": 10,
        },
        "cli_class_report_not_dir": {"path": "p"},
        "ach_course_done_desc": {"total": 100},
    }
    for lang in ("ru", "en", "zh"):
        set_language(lang)
        for key, params in samples.items():
            value = t(key, **params)
            assert "{" not in value, f"{lang}/{key}: незаполненный плейсхолдер в {value!r}"


def test_language_name():
    assert language_name("ru") == "Русский"
    assert language_name("en") == "English"
    assert language_name("zh") == "中文"
    assert language_name("xx") == "Русский"
    assert language_name(None) == "Русский"


# ------------------------------------------------------- прогресс/уровни
def test_progress_language_default_and_roundtrip():
    tmpdir = tempfile.mkdtemp(prefix="m7t_lang_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))

    assert store.load_language() == DEFAULT_LANGUAGE
    store.save_language("en")
    assert store.load_language() == "en"
    store.save_language("zz")  # неизвестный — откат к дефолту
    assert store.load_language() == DEFAULT_LANGUAGE


def test_progress_language_in_json_and_import():
    tmpdir = tempfile.mkdtemp(prefix="m7t_lang2_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
    store.save_language("zh")

    progress = store.load()
    assert progress.language == "zh"

    export_path = os.path.join(tmpdir, "export.json")
    store.export_progress(export_path)
    store2 = ProgressStore(path=os.path.join(tmpdir, "other.json"))
    store2.import_progress(export_path)
    assert store2.load_language() == "zh"


def test_levels_are_localized():
    keys = [key for _, key in LEVELS]
    assert len(keys) == 9
    assert keys[0] == "level_novice"
    assert keys[-1] == "level_maestro"

    set_language("ru")
    assert level_for_xp(0) == (1, "Новичок")
    assert level_for_xp(2500) == (9, "Маэстро")
    set_language("en")
    assert level_for_xp(0) == (1, "Novice")
    assert level_for_xp(700) == (5, "Engineer")
    set_language("zh")
    assert level_for_xp(700)[1] == "工程师"

    set_language("ru")
    assert level_key_for_xp(700) == "level_engineer"


def test_achievements_localized():
    set_language("ru")
    assert achievement_title(ACHIEVEMENTS[0]) == "Первый шаг"
    set_language("en")
    assert achievement_title(ACHIEVEMENTS[0]) == "First step"
    set_language("zh")
    assert achievement_title(ACHIEVEMENTS[0]) == "第一步"
    assert achievement_description(ACHIEVEMENTS[0])
    set_language("ru")


# ------------------------------------------------------------------- CLI
def test_cli_language_flag_changes_output():
    set_language(DEFAULT_LANGUAGE)
    out_en = cli.main(["--stats", "--language", "en"])  # запишет в stdout
    # Проверим через перехват stdout
    import io
    from contextlib import redirect_stdout

    tmpdir = tempfile.mkdtemp(prefix="m7t_lang3_")
    store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        cli.main(["--lessons", "--language", "en"])
    text_en = buffer.getvalue()
    assert "Lessons: 42" in text_en

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        cli.main(["--lessons", "--language", "ru"])
    text_ru = buffer.getvalue()
    assert "Уроков: 42" in text_ru

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        cli.main(["--lessons", "--language", "zh"])
    text_zh = buffer.getvalue()
    assert "课程" in text_zh

    set_language(DEFAULT_LANGUAGE)
    _ = out_en, store


def test_cli_unknown_language_rejected():
    import io
    from contextlib import redirect_stderr

    buffer = io.StringIO()
    with redirect_stderr(buffer):
        try:
            cli.main(["--stats", "--language", "de"])
        except SystemExit as exc:
            assert exc.code == 2
    assert "invalid choice" in buffer.getvalue()


# ------------------------------------------------- определение языка ОС
def test_locale_to_language_formats():
    from maestro7it_trainer.i18n import _locale_to_language

    assert _locale_to_language("ru_RU.UTF-8") == "ru"
    assert _locale_to_language("en_US") == "en"
    assert _locale_to_language("zh_CN") == "zh"
    assert _locale_to_language("zh-Hans") == "zh"
    assert _locale_to_language("ru:en") == "ru"
    assert _locale_to_language("Russian_Russia") == "ru"
    assert _locale_to_language("English_United States") == "en"
    assert _locale_to_language("Chinese_China") == "zh"
    assert _locale_to_language("de_DE.UTF-8") is None
    assert _locale_to_language("") is None
    assert _locale_to_language(None) is None


def test_detect_system_language_from_env(monkeypatch):
    import locale as locale_mod

    from maestro7it_trainer import i18n

    monkeypatch.setattr(os, "environ", {"LANG": "en_US.UTF-8"}, raising=False)
    monkeypatch.setattr(locale_mod, "getlocale", lambda: (None, None))
    assert i18n.detect_system_language() == "en"

    monkeypatch.setattr(os, "environ", {"LC_ALL": "zh_CN.UTF-8"}, raising=False)
    assert i18n.detect_system_language() == "zh"


def test_detect_system_language_from_locale(monkeypatch):
    import locale as locale_mod

    from maestro7it_trainer import i18n

    monkeypatch.setattr(os, "environ", {}, raising=False)
    monkeypatch.setattr(locale_mod, "getlocale", lambda: ("Russian_Russia", "1251"))
    assert i18n.detect_system_language() == "ru"


def test_detect_system_language_unknown_falls_back(monkeypatch):
    import locale as locale_mod

    from maestro7it_trainer import i18n

    monkeypatch.setattr(os, "environ", {}, raising=False)
    monkeypatch.setattr(locale_mod, "getlocale", lambda: (None, None))
    assert i18n.detect_system_language() == DEFAULT_LANGUAGE


def test_ensure_language_autodetects_on_first_run(monkeypatch, tmp_path):
    from maestro7it_trainer import progress as progress_mod

    monkeypatch.setattr(progress_mod, "detect_system_language", lambda: "en")
    store = ProgressStore(str(tmp_path / "nope" / "progress.json"))
    assert store.ensure_language() == "en"


def test_ensure_language_uses_saved_when_file_exists(monkeypatch, tmp_path):
    from maestro7it_trainer import progress as progress_mod

    monkeypatch.setattr(progress_mod, "detect_system_language", lambda: "en")
    store = ProgressStore(str(tmp_path / "progress.json"))
    store.save_language("zh")
    # Файл есть — автоопределение не зовём, берём сохранённый выбор.
    assert store.ensure_language() == "zh"
