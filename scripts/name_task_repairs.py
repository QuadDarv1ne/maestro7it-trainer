"""Правки задач после перестановки имён (логика тестов не меняется).

Вызывается из redistribute_names.py для ru / en / zh.
"""

from __future__ import annotations

import re
from typing import Callable

RepairFn = Callable[[str, str], str]


def _apply_replacements(text: str, pairs: list[tuple[str, str]]) -> str:
    for old, new in pairs:
        text = text.replace(old, new)
    return text


def repair_chunk(task_id: str, locale: str, text: str) -> str:
    """Подправить фрагмент задачи после перестановки имён."""
    fn = _REPAIRS.get(task_id, {}).get(locale)
    if fn is None:
        return text
    return fn(text)


def _l14t1_ru(t: str) -> str:
    return _apply_replacements(
        t,
        [
            (
                "Пример: ввод `Влад` — вывод `101`, ввод `Аня` — вывод",
                "Пример: ввод `Влад` — вывод `101`, ввод `Борис` — вывод",
            ),
            (
                '{"stdin": "Аня\\n", "stdout": "Нет контакта\\n"}',
                '{"stdin": "Борис\\n", "stdout": "Нет контакта\\n"}',
            ),
        ],
    )


def _l14t1_en(t: str) -> str:
    return _apply_replacements(
        t,
        [
            ("input `Olga`", "input `Boris`"),
            ("input `Anna` — output\n`No contact`", "input `Boris` — output\n`No contact`"),
            ('{"stdin": "Olga\\n"', '{"stdin": "Boris\\n"'),
            (
                '{"stdin": "Anna\\n", "stdout": "No contact\\n"}',
                '{"stdin": "Boris\\n", "stdout": "No contact\\n"}',
            ),
        ],
    )


def _l14t2_ru(t: str) -> str:
    if "Максим" in t or ("'Илья': '303'" in t and "Вера" not in t):
        return _apply_replacements(
            t,
            [
                ('"Илья"', '"Гриша"'),
                ("'Илья'", "'Гриша'"),
                (
                    "'Максим': '101', 'Анна': '202', 'Илья': '303'",
                    "'Борис': '101', 'Вера': '202', 'Гриша': '303'",
                ),
                (
                    'phones = {"Максим": "101", "Анна": "202"}',
                    'phones = {"Борис": "101", "Вера": "202"}',
                ),
                ('phones["Илья"]', 'phones["Гриша"]'),
            ],
        )
    if "Борис" in t and "Гриша" in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                "{'Борис': '101', 'Гриша': '202', 'Гриша': '303'}",
                "{'Борис': '101', 'Вера': '202', 'Гриша': '303'}",
            ),
            (
                'phones = {"Борис": "101", "Гриша": "202"}',
                'phones = {"Борис": "101", "Вера": "202"}',
            ),
        ],
    )


def _l14t2_en(t: str) -> str:
    return _apply_replacements(
        t,
        [
            ('contact `"Ilya"`', 'contact `"Grisha"`'),
            (
                "'Maxim': '101', 'Anna': '202', 'Ilya': '303'",
                "'Boris': '101', 'Vera': '202', 'Grisha': '303'",
            ),
            ('{"Maxim": "101", "Anna": "202"}', '{"Boris": "101", "Vera": "202"}'),
            ('phones["Ilya"]', 'phones["Grisha"]'),
        ],
    )


def _l15t2_ru(t: str) -> str:
    t = re.sub(
        r'group_b = \{"Влад", "Влад", "Коля"\}',
        'group_b = {"Влад", "Коля", "Борис"}',
        t,
    )
    return _apply_replacements(t, [("['Коля', 'Влад']", "['Влад', 'Коля']")])


def _l15t2_en(t: str) -> str:
    t = re.sub(
        r'group_b = \{"[^"]+", "[^"]+", "[^"]+"\}',
        'group_b = {"Vlad", "Kolya", "Boris"}',
        t,
        count=1,
    )
    return _apply_replacements(
        t, [("['Anna', 'Maxim']", "['Vlad', 'Kolya']"), ("['Maxim', 'Anna']", "['Vlad', 'Kolya']")]
    )


def _l15t2_zh(t: str) -> str:
    t = re.sub(
        r"group_b = \{[^}]+\}",
        'group_b = {"弗拉德", "科利亚", "鲍里斯"}',
        t,
        count=1,
    )
    return _apply_replacements(
        t,
        [
            ('group_a = {"科利亚", "奥莉"', 'group_a = {"科利亚", "弗拉德"'),
            ("['科利亚', '奥莉']", "['弗拉德', '科利亚']"),
            ("['奥莉', '科利亚']", "['弗拉德', '科利亚']"),
        ],
    )


def _l26t3_ru(t: str) -> str:
    if '"В"' in t and "Вера" in t:
        return t
    return _apply_replacements(
        t,
        [
            ('"Имена на букву А"', '"Имена на букву В"'),
            (
                'names_starting([("Влад", 5), ("Илья", 4), ("Илья", 3)], "А")',
                'names_starting([("Вера", 5), ("Борис", 4), ("Влад", 3)], "В")',
            ),
            ('["Влад", "Илья"]', '["Вера", "Влад"]'),
            (
                '[["Влад", 5], ["Илья", 4], ["Илья", 3]], "А"',
                '[["Вера", 5], ["Борис", 4], ["Влад", 3]], "В"',
            ),
            ('[["Влад", 5], ["Илья", 4]], "Б"', '[["Вера", 5], ["Борис", 4]], "Б"'),
            ('[["Влад", 5]], "В"', '[["Вера", 5]], "К"'),
            ('"expected": ["Илья"]', '"expected": ["Борис"]'),
            ('"expected": []', '"expected": []'),
        ],
    )


def _l26t3_en(t: str) -> str:
    if '["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V"' in t:
        return t
    return _apply_replacements(
        t,
        [
            ("letter A", "letter V"),
            (
                'names_starting([("Ann", 5), ("Boris", 4), ("Arcadius", 3)], "A")',
                'names_starting([("Vera", 5), ("Boris", 4), ("Vlad", 3)], "V")',
            ),
            (
                'names_starting([["Vlad", 5], ["Grisha", 4], ["Adam", 3]], "A")',
                'names_starting([["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V")',
            ),
            ("['Adam', 'Vlad']", "['Vera', 'Vlad']"),
            ('["Ann", "Arcadius"]', '["Vera", "Vlad"]'),
            (
                '[["Ann", 5], ["Boris", 4], ["Arcadius", 3]], "A"',
                '[["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V"',
            ),
            (
                '[["Vlad", 5], ["Grisha", 4], ["Adam", 3]], "A"',
                '[["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V"',
            ),
            ('[["Ann", 5], ["Boris", 4]], "B"', '[["Vera", 5], ["Boris", 4]], "B"'),
            ('[["Vlad", 5], ["Grisha", 4]], "B"', '[["Vera", 5], ["Boris", 4]], "B"'),
            ('[["Ann", 5]], "V"', '[["Vera", 5]], "K"'),
            ('[["Vlad", 5]], "C"', '[["Vera", 5]], "K"'),
            ('"expected": ["Adam", "Vlad"]', '"expected": ["Vera", "Vlad"]'),
            ('"expected": ["Grisha"]', '"expected": ["Boris"]'),
        ],
    )


def _l26t3_zh(t: str) -> str:
    if '["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊"' in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                'names_starting([["弗拉德", 5], ["格里沙", 4], ["亚当", 3]], "A")',
                'names_starting([["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊")',
            ),
            (
                'names_starting([["薇拉", 5], ["鲍里斯", 4], ["弗拉德", 3]], "V")',
                'names_starting([["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊")',
            ),
            ("['薇拉', '弗拉德']", "['伊利亚', '伊利亚']"),
            (
                '[["薇拉", 5], ["鲍里斯", 4], ["弗拉德", 3]], "V"',
                '[["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊"',
            ),
            (
                '[["弗拉德", 5], ["格里沙", 4], ["亚当", 3]], "A"',
                '[["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊"',
            ),
            ('[["薇拉", 5], ["鲍里斯", 4]], "B"', '[["伊利亚", 5], ["鲍里斯", 4]], "鲍"'),
            ('[["弗拉德", 5], ["格里沙", 4]], "B"', '[["伊利亚", 5], ["鲍里斯", 4]], "鲍"'),
            ('[["薇拉", 5]], "K"', '[["伊利亚", 5]], "Z"'),
        ],
    )


def _l26t6_ru(t: str) -> str:
    if 'count_names([("Вера", 5), ("Борис", 4), ("Влад", 3)], "В")' in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                'count_names([("Илья", 5), ("Борис", 4), ("Оля", 3)], "А")',
                'count_names([("Вера", 5), ("Борис", 4), ("Влад", 3)], "В")',
            ),
            (
                '[["Илья", 5], ["Борис", 4], ["Оля", 3]], "А"',
                '[["Вера", 5], ["Борис", 4], ["Влад", 3]], "В"',
            ),
            ('[["Илья", 5]], "Б"', '[["Аня", 5]], "Б"'),
            ('[["Борис", 3], ["Коля", 4]], "Б"', '[["Борис", 3], ["Вера", 4]], "Б"'),
        ],
    )


def _l26t6_en(t: str) -> str:
    if '["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V"' in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                'count_names([("Ann", 5), ("Boris", 4), ("Arcadius", 3)], "A")',
                'count_names([("Vera", 5), ("Boris", 4), ("Vlad", 3)], "V")',
            ),
            (
                'count_names([["Ilya", 5], ["Boris", 4], ["Olya", 3]], "A")',
                'count_names([["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V")',
            ),
            (
                '[["Ann", 5], ["Boris", 4], ["Arcadius", 3]], "A"',
                '[["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V"',
            ),
            (
                '[["Ilya", 5], ["Boris", 4], ["Olya", 3]], "A"',
                '[["Vera", 5], ["Boris", 4], ["Vlad", 3]], "V"',
            ),
            ('[["Ann", 5]], "B"', '[["Anna", 5]], "B"'),
            ('[["Ilya", 5]], "B"', '[["Anna", 5]], "B"'),
            ('[["Boris", 3], ["Kolya", 4]], "B"', '[["Boris", 3], ["Vera", 4]], "B"'),
        ],
    )


def _l26t6_zh(t: str) -> str:
    if '["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊"' in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                'count_names([["伊利亚", 5], ["鲍里斯", 4], ["奥莉", 3]], "安")',
                'count_names([["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊")',
            ),
            (
                'count_names([["薇拉", 5], ["鲍里斯", 4], ["弗拉德", 3]], "V")',
                'count_names([["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊")',
            ),
            (
                '[["伊利亚", 5], ["鲍里斯", 4], ["奥莉", 3]], "安"',
                '[["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊"',
            ),
            (
                '[["薇拉", 5], ["鲍里斯", 4], ["弗拉德", 3]], "V"',
                '[["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊"',
            ),
            ('[["伊利亚", 5]], "鲍"', '[["阿妮娅", 5]], "鲍"'),
            ('[["鲍里斯", 3], ["科利亚", 4]], "鲍"', '[["鲍里斯", 3], ["薇拉", 4]], "鲍"'),
        ],
    )


def _l28t6_en(t: str) -> str:
    if 'remove_named([["Anna", 5], ["Boris", 3], ["Dasha", 4]]' in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                'remove_named([["Dasha", 5], ["Dasha", 3], ["Dasha", 4]]',
                'remove_named([["Anna", 5], ["Boris", 3], ["Dasha", 4]]',
            ),
            (
                '[["Dasha", 5], ["Dasha", 3], ["Dasha", 4]], ["Dasha"]',
                '[["Anna", 5], ["Boris", 3], ["Dasha", 4]], ["Boris"]',
            ),
            (
                '[["Dasha", 5], ["Dasha", 3], ["Dasha", 4]], ["Dasha", "Dasha"]',
                '[["Anna", 5], ["Boris", 3], ["Dasha", 4]], ["Anna", "Dasha"]',
            ),
            ('"expected": ["Dasha", "Dasha"]', '"expected": ["Anna", "Dasha"]'),
            (
                '{"args": [[["Dasha", 5], ["Dasha", 3], ["Dasha", 4]], ["Dasha", "Dasha"]], "expected": ["Dasha"]}',
                '{"args": [[["Anna", 5], ["Boris", 3], ["Dasha", 4]], ["Anna", "Dasha"]], "expected": ["Boris"]}',
            ),
            (
                '{"args": [[["Dasha", 5]], ["Sonya"]], "expected": ["Dasha"]}',
                '{"args": [[["Anna", 5]], ["Sonya"]], "expected": ["Anna"]}',
            ),
        ],
    )


def _l28t6_zh(t: str) -> str:
    if 'remove_named([["阿妮娅", 5], ["鲍里斯", 3], ["达莎", 4]]' in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                'remove_named([["达莎", 5], ["达莎", 3], ["达莎", 4]]',
                'remove_named([["阿妮娅", 5], ["鲍里斯", 3], ["达莎", 4]]',
            ),
            (
                '[["达莎", 5], ["达莎", 3], ["达莎", 4]], ["达莎"]',
                '[["阿妮娅", 5], ["鲍里斯", 3], ["达莎", 4]], ["鲍里斯"]',
            ),
            (
                '[["达莎", 5], ["达莎", 3], ["达莎", 4]], ["达莎", "达莎"]',
                '[["阿妮娅", 5], ["鲍里斯", 3], ["达莎", 4]], ["阿妮娅", "达莎"]',
            ),
            ('"expected": ["达莎", "达莎"]', '"expected": ["阿妮娅", "达莎"]'),
            (
                '{"args": [[["达莎", 5], ["达莎", 3], ["达莎", 4]], ["达莎", "达莎"]], "expected": ["达莎"]}',
                '{"args": [[["阿妮娅", 5], ["鲍里斯", 3], ["达莎", 4]], ["阿妮娅", "达莎"]], "expected": ["鲍里斯"]}',
            ),
            (
                '{"args": [[["达莎", 5]], ["奥利亚"]], "expected": ["达莎"]}',
                '{"args": [[["阿妮娅", 5]], ["索妮娅"]], "expected": ["阿妮娅"]}',
            ),
        ],
    )


def _l25t3_zh(t: str) -> str:
    return _apply_replacements(
        t,
        [
            ("# ['鲍里斯: 4.5', '格里沙: 3.5']", "# ['格里沙: 3.5', '鲍里斯: 4.5']"),
            (
                '"expected": ["鲍里斯: 4.5", "格里沙: 3.5"]',
                '"expected": ["格里沙: 3.5", "鲍里斯: 4.5"]',
            ),
        ],
    )


def _l28t5_ru(t: str) -> str:
    if '("Аня", 4), ("Борис", 5)], "Аня", "Вера"' in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                'rename_student([("Илья", 4), ("Вера", 5)], "Илья", "Илья")',
                'rename_student([("Аня", 4), ("Борис", 5)], "Аня", "Вера")',
            ),
            ('["Илья", "Вера"]', '["Вера", "Борис"]'),
        ],
    )


def _l28t6_ru(t: str) -> str:
    if 'remove_named([("Аня", 5), ("Борис", 3), ("Даша", 4)]' in t:
        return t
    return _apply_replacements(
        t,
        [
            (
                'remove_named([("Вера", 5), ("Вера", 3), ("Даша", 4)]',
                'remove_named([("Аня", 5), ("Борис", 3), ("Даша", 4)]',
            ),
            (
                '[["Вера", 5], ["Вера", 3], ["Даша", 4]], ["Вера"]',
                '[["Аня", 5], ["Борис", 3], ["Даша", 4]], ["Борис"]',
            ),
            ('"expected": ["Вера", "Даша"]', '"expected": ["Аня", "Даша"]'),
            ('"expected": ["Вера"]', '"expected": ["Борис"]'),
        ],
    )


def _l25t3_ru(t: str) -> str:
    return _apply_replacements(
        t,
        [
            ("# ['Влад: 4.5', 'Борис: 3.5']", "# ['Борис: 3.5', 'Влад: 4.5']"),
            ('"expected": ["Влад: 4.5", "Борис: 3.5"]', '"expected": ["Борис: 3.5", "Влад: 4.5"]'),
        ],
    )


def _l38t2_ru(t: str) -> str:
    return _apply_replacements(
        t,
        [
            ("# 'ПРИВЕТ, ЮЛИЯ'", "# 'ПРИВЕТ, СОНЯ'"),
            ('"expected": "ПРИВЕТ, ЮЛИЯ"', '"expected": "ПРИВЕТ, СОНЯ"'),
            ("greet(\"Вера\")     # 'ПРИВЕТ, ЮЛИЯ'", "greet(\"Соня\")     # 'ПРИВЕТ, СОНЯ'"),
        ],
    )


def _l38t2_en(t: str) -> str:
    return _apply_replacements(
        t,
        [
            ("# 'HELLO, JULIA'", "# 'HELLO, SONYA'"),
            ('"expected": "HELLO, JULIA"', '"expected": "HELLO, SONYA"'),
            ('greet("Julia")', 'greet("Sonya")'),
            ("greet(\"Olya\")     # 'HELLO, ANN'", "greet(\"Sonya\")     # 'HELLO, SONYA'"),
            ('"expected": "HELLO, ANN"', '"expected": "HELLO, SONYA"'),
            ('["Olya"]', '["Sonya"]'),
        ],
    )


_REPAIRS: dict[str, dict[str, RepairFn]] = {
    "l14t1": {"ru": _l14t1_ru, "en": _l14t1_en},
    "l14t2": {"ru": _l14t2_ru, "en": _l14t2_en},
    "l15t2": {"ru": _l15t2_ru, "en": _l15t2_en, "zh": _l15t2_zh},
    "l26t3": {"ru": _l26t3_ru, "en": _l26t3_en, "zh": _l26t3_zh},
    "l26t6": {"ru": _l26t6_ru, "en": _l26t6_en, "zh": _l26t6_zh},
    "l28t5": {"ru": _l28t5_ru},
    "l28t6": {"ru": _l28t6_ru, "en": _l28t6_en, "zh": _l28t6_zh},
    "l25t3": {"ru": _l25t3_ru, "zh": _l25t3_zh},
    "l38t2": {"ru": _l38t2_ru, "en": _l38t2_en},
}
