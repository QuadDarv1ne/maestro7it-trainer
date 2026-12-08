"""Тесты локализации контента: полнота перевода и согласованность решений."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.checker import check_task
from maestro7it_trainer.content import LESSONS
from maestro7it_trainer.content.localized import (
    coverage,
    hint_text,
    lesson_intro,
    lesson_title,
    task_solution,
    task_starter,
    task_statement,
    task_tests,
    task_title,
)

#: Задачи, у которых английский заголовок совпадает с русским (не ошибка).
_SAME_TITLES_EN = {"l24t3"}  # FizzBuzz

#: Задачи, у которых подсказка - чистый код и совпадает в ru/en (не ошибка).
_SAME_HINTS_EN = {
    "l25t1",
    "l27t3",
    "l33t1",
    "l33t2",
    "l33t4",
    "l39t4",
}  # round(...), SQL, разбор строк, генератор-срезы


def test_en_content_is_complete():
    """Английский перевод покрывает все уроки, задачи и подсказки курса."""
    cov = coverage()["en"]
    assert cov["lessons"] == cov["lessons_total"], "не все уроки переведены"
    assert cov["tasks"] == cov["tasks_total"], "не все задачи переведены"
    assert cov["hints"] == cov["tasks_total"], "не все подсказки переведены"


def test_en_entries_have_translated_text():
    """Каждая en-запись содержит непустой перевод (не пустые строки)."""
    from maestro7it_trainer.content.en import TRANSLATIONS

    for key, entry in TRANSLATIONS.items():
        if key.startswith("hint."):
            assert entry.strip(), f"пустая подсказка: {key}"
        else:
            assert isinstance(entry, dict), f"не словарь: {key}"
            for field in ("title", "statement") if key.startswith("task.") else ("title", "intro"):
                value = entry.get(field)
                assert value and str(value).strip(), f"пустое поле {field}: {key}"


def test_en_solutions_pass_translated_tests():
    """Эталонные решения проходят переведённые тест-кейсы (en)."""
    from maestro7it_trainer.i18n import set_language

    set_language("en")
    try:
        for lesson in LESSONS:
            for task in lesson["tasks"]:
                snapshot = dict(task, tests=task_tests(task), code=task_solution(task))
                result = check_task(snapshot)
                assert result.ok, f"{task['id']}: решение не проходит переведённые тесты"
    finally:
        set_language("ru")


def test_zh_solutions_pass_translated_tests():
    """Эталонные решения проходят переведённые тест-кейсы (zh).

    Регрессия на zh-специфичные баги: l18t3 ("大师" не проходил фильтр
    длины) и l31t5 ("shalash" — не палиндром).
    """
    from maestro7it_trainer.i18n import set_language

    set_language("zh")
    try:
        for lesson in LESSONS:
            for task in lesson["tasks"]:
                snapshot = dict(task, tests=task_tests(task), code=task_solution(task))
                result = check_task(snapshot)
                assert result.ok, f"{task['id']}: решение не проходит переведённые тесты"
    finally:
        set_language("ru")


def test_no_cyrillic_in_en_and_zh_translations():
    """В en/zh-переводах нет кириллицы (включая тесты и решения задач)."""
    import unicodedata

    from maestro7it_trainer.content.en import TRANSLATIONS as EN
    from maestro7it_trainer.content.zh import TRANSLATIONS as ZH

    for name, table in (("en", EN), ("zh", ZH)):
        for key, entry in table.items():
            texts = [entry] if isinstance(entry, str) else [str(v) for v in entry.values()]
            for text in texts:
                cyrillic = [ch for ch in text if "CYRILLIC" in unicodedata.name(ch, "")]
                assert not cyrillic, f"{name}/{key}: кириллица {cyrillic[:5]} в {text[:60]!r}"


def test_en_titles_and_statements_differ_from_ru():
    """Тексты en-версии отличаются от русского оригинала (перевод, не копия)."""
    from maestro7it_trainer.i18n import set_language

    set_language("en")
    try:
        for lesson in LESSONS:
            assert lesson_title(lesson) != lesson["title"], lesson["id"]
            assert lesson_intro(lesson) != lesson["intro"], lesson["id"]
            for task in lesson["tasks"]:
                if task["id"] in _SAME_TITLES_EN:
                    continue
                assert task_title(task) != task["title"], task["id"]
                assert task_statement(task) != task["statement"], task["id"]
                hint = hint_text(task["id"])
                from maestro7it_trainer.content.hints import HINTS

                if task["id"] not in _SAME_HINTS_EN:
                    assert hint != HINTS[task["id"]], task["id"]
    finally:
        set_language("ru")


@pytest.mark.parametrize("language", ["en", "zh"])
def test_translation_keys_match_course(language):
    """Ключи переводов соответствуют задачам курса: без лишних и битых."""
    from importlib import import_module

    module = import_module(f"maestro7it_trainer.content.{language}")
    table = module.TRANSLATIONS

    course_lessons = {lesson["id"] for lesson in LESSONS}
    course_tasks = {task["id"] for lesson in LESSONS for task in lesson["tasks"]}
    for key in table:
        kind, _, obj_id = key.partition(".")
        if kind == "lesson":
            assert obj_id in course_lessons, f"{language}: лишний урок {key}"
        elif kind in ("task", "hint"):
            assert obj_id in course_tasks, f"{language}: лишняя задача {key}"
        else:
            pytest.fail(f"{language}: неизвестный тип ключа {key}")


@pytest.mark.parametrize(
    ("module_name", "label"),
    [
        ("maestro7it_trainer.content.en", "en"),
        ("maestro7it_trainer.content.zh_a", "zh_a"),
        ("maestro7it_trainer.content.zh_b", "zh_b"),
        ("maestro7it_trainer.content.hints", "hints"),
        ("maestro7it_trainer.i18n", "i18n"),
    ],
)
def test_no_duplicate_dict_keys(module_name, label):
    """В dict-литералах нет дублирующихся строковых ключей.

    Python молча перезаписывает дубликаты ключей в словаре, поэтому
    повтор вида {"key": v1, ..., "key": v2} незаметно теряет данные.
    Проверка идёт по AST (по всем dict-литералам модуля).
    """
    import ast
    from importlib import import_module
    from pathlib import Path

    module = import_module(module_name)
    tree = ast.parse(Path(module.__file__).read_text(encoding="utf-8"))

    dups = []

    class _Visitor(ast.NodeVisitor):
        def visit_Dict(self, node):
            seen = {}
            for key_node in node.keys:
                if isinstance(key_node, ast.Constant) and isinstance(key_node.value, str):
                    name = key_node.value
                    if name in seen:
                        dups.append((name, seen[name], key_node.lineno))
                    seen[name] = key_node.lineno
            self.generic_visit(node)

    _Visitor().visit(tree)
    assert not dups, f"{label}: дубликаты ключей {dups}"


@pytest.mark.parametrize("language", ["en", "zh"])
def test_missing_language_falls_back_to_ru(language):
    """Частичный перевод: недостающие записи берутся из русского оригинала."""
    from maestro7it_trainer.i18n import set_language

    set_language(language)
    try:
        cov = coverage()[language]
        if cov["tasks"] == cov["tasks_total"]:
            pytest.skip(f"{language}: перевод полный, fallback не требуется")
        task = LESSONS[0]["tasks"][0]
        assert task_title(task) == task["title"]
        assert task_statement(task) == task["statement"]
        assert task_tests(task) == task["tests"]
        assert task_solution(task) == task["solution"]
        assert task_starter(task) == task.get("starter", "")
    finally:
        set_language("ru")


def test_unknown_language_uses_ru_content():
    """Неизвестный язык интерфейса не ломает контент курса."""
    from maestro7it_trainer.i18n import set_language

    set_language("de")
    try:
        task = LESSONS[0]["tasks"][0]
        assert task_title(task) == task["title"]
        assert task_tests(task) == task["tests"]
    finally:
        set_language("ru")
