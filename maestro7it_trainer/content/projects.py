"""Бонусный урок: мини-проекты — склейка словарей, списков и простого CSV.

Открыт сразу: не нужно доходить до урока l40. Для сертификата не обязателен.
"""

LESSONS_41 = [
    {
        "id": "l41",
        "title": "Мини-проекты",
        "intro": (
            "Пять коротких заданий, похожих на мини-проекты: вы собираете\n"
            "несколько приёмов в одну функцию — словари, сортировку, строки,\n"
            "средний балл, экспорт и импорт CSV.\n"
            "Имена учеников такие же, как в остальном курсе.\n\n"
            "Это **бонусный** урок: он открыт сразу и не обязателен для сертификата."
        ),
        "tasks": [
            {
                "id": "l41t1",
                "title": "Классный журнал",
                "statement": (
                    "Реализуйте функцию `class_journal(records)`, где `records` —\n"
                    "список кортежей `(имя, оценка)`. Верните словарь: имя →\n"
                    "список всех оценок этого ученика (в порядке появления).\n\n"
                    "```python\n"
                    'class_journal([("Аня", 5), ("Борис", 4), ("Аня", 3)])\n'
                    '# {"Аня": [5, 3], "Борис": [4]}\n'
                    "```"
                ),
                "kind": "func",
                "target": "class_journal",
                "xp": 30,
                "starter": (
                    "def class_journal(records):\n"
                    "    # накопите оценки в словаре списков\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[("Аня", 5), ("Борис", 4), ("Аня", 3)]],
                        "expected": {"Аня": [5, 3], "Борис": [4]},
                    },
                    {"args": [[("Влад", 5)]], "expected": {"Влад": [5]}},
                    {"args": [[]], "expected": {}},
                ],
                "solution": (
                    "def class_journal(records):\n"
                    "    journal = {}\n"
                    "    for name, grade in records:\n"
                    "        journal.setdefault(name, []).append(grade)\n"
                    "    return journal\n"
                ),
            },
            {
                "id": "l41t2",
                "title": "Отличники",
                "statement": (
                    "Реализуйте функцию `honor_roll(records, min_grade)`: на входе\n"
                    "список `(имя, оценка)`, верните **отсортированный** список имён\n"
                    "учеников с оценкой **не ниже** `min_grade` (каждое имя не более\n"
                    "одного раза).\n\n"
                    "```python\n"
                    'honor_roll([("Даша", 5), ("Коля", 3), ("Даша", 4)], 4)\n'
                    "# ['Даша']\n"
                    "honor_roll([(\"Оля\", 4), (\"Гриша\", 5)], 4)  # ['Гриша', 'Оля']\n"
                    "```"
                ),
                "kind": "func",
                "target": "honor_roll",
                "xp": 30,
                "starter": (
                    "def honor_roll(records, min_grade):\n"
                    "    # множество имён, подходящих по порогу, потом sorted()\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[("Даша", 5), ("Коля", 3), ("Даша", 4)], 4],
                        "expected": ["Даша"],
                    },
                    {
                        "args": [[("Оля", 4), ("Гриша", 5)], 4],
                        "expected": ["Гриша", "Оля"],
                    },
                    {"args": [[("Соня", 2)], 5], "expected": []},
                ],
                "solution": (
                    "def honor_roll(records, min_grade):\n"
                    "    names = {name for name, grade in records if grade >= min_grade}\n"
                    "    return sorted(names)\n"
                ),
            },
            {
                "id": "l41t3",
                "title": "Экспорт в CSV",
                "statement": (
                    "Реализуйте функцию `export_grades(records)`: список кортежей\n"
                    "`(имя, оценка)` превратите в одну строку CSV **без заголовка**:\n"
                    "строки `имя,оценка`, разделённые переводом строки `\\n`.\n"
                    "Имена идут в порядке первого появления в `records`.\n\n"
                    "```python\n"
                    'export_grades([("Илья", 5), ("Вера", 4)])\n'
                    "# 'Илья,5\\nВера,4\\n'\n"
                    "```"
                ),
                "kind": "func",
                "target": "export_grades",
                "xp": 40,
                "starter": (
                    "def export_grades(records):\n"
                    "    # соберите строки name + ',' + str(grade)\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[("Илья", 5), ("Вера", 4)]],
                        "expected": "Илья,5\nВера,4\n",
                    },
                    {"args": [[("Аня", 3)]], "expected": "Аня,3\n"},
                    {"args": [[]], "expected": ""},
                ],
                "solution": (
                    "def export_grades(records):\n"
                    '    lines = [f"{name},{grade}" for name, grade in records]\n'
                    '    return "\\n".join(lines) + ("\\n" if lines else "")\n'
                ),
            },
            {
                "id": "l41t4",
                "title": "Лучший по среднему баллу",
                "statement": (
                    "Реализуйте `top_student(records)`: по списку `(имя, оценка)`\n"
                    "найдите ученика с наибольшим **средним** баллом. При равенстве\n"
                    "средних верните имя, которое идёт раньше в алфавитном\n"
                    "порядке (`sorted`). Пустой список — `None`.\n\n"
                    "```python\n"
                    'top_student([("Аня", 5), ("Борис", 4), ("Аня", 3)])\n'
                    "# 'Аня'  (у обоих среднее 4.0 — побеждает раньше по алфавиту)\n"
                    'top_student([("Борис", 4), ("Аня", 4)])  # \'Аня\'\n'
                    'top_student([("Борис", 5), ("Аня", 4)])  # \'Борис\'\n'
                    "top_student([])  # None\n"
                    "```"
                ),
                "kind": "func",
                "target": "top_student",
                "xp": 40,
                "starter": (
                    "def top_student(records):\n"
                    '    """Имя с наибольшим средним баллом; пустой список — None."""\n'
                    "    # сумма и число оценок по имени; при ничьей — min по алфавиту\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[("Аня", 5), ("Борис", 4), ("Аня", 3)]],
                        "expected": "Аня",
                    },
                    {"args": [[("Борис", 4), ("Аня", 4)]], "expected": "Аня"},
                    {"args": [[("Борис", 5), ("Аня", 4)]], "expected": "Борис"},
                    {"args": [[]], "expected": None},
                ],
                "solution": (
                    "def top_student(records):\n"
                    "    if not records:\n"
                    "        return None\n"
                    "    totals = {}\n"
                    "    counts = {}\n"
                    "    for name, grade in records:\n"
                    "        totals[name] = totals.get(name, 0) + grade\n"
                    "        counts[name] = counts.get(name, 0) + 1\n"
                    "    return min(\n"
                    "        totals,\n"
                    "        key=lambda name: (-totals[name] / counts[name], name),\n"
                    "    )\n"
                ),
            },
            {
                "id": "l41t5",
                "title": "Импорт из CSV",
                "statement": (
                    "Реализуйте `parse_grades_csv(text)` — обратную операцию к\n"
                    "`export_grades`: текст без заголовка, в каждой строке ровно\n"
                    "одна запятая (`имя,оценка`; в имени запятых нет). На выходе —\n"
                    "список кортежей `(имя, оценка)` в том же порядке строк.\n"
                    "Строки из одних пробелов пропускайте. Пустой ввод или строка\n"
                    "из одних пробелов — пустой список.\n\n"
                    "```python\n"
                    'parse_grades_csv("Аня,5\\nБорис,4\\n")\n'
                    "# [('Аня', 5), ('Борис', 4)]\n"
                    'parse_grades_csv("")      # []\n'
                    'parse_grades_csv(" \\n ")  # []  (только пробелы)\n'
                    'parse_grades_csv("   ")   # []\n'
                    "```\n\n"
                    "**Библиотеки:** достаточно стандартного Python (`str.split`).\n"
                ),
                "kind": "func",
                "target": "parse_grades_csv",
                "xp": 30,
                "starter": (
                    "def parse_grades_csv(text):\n"
                    '    """Разобрать текст export_grades в список пар (имя, оценка)."""\n'
                    "    # if not text.strip(): [] ; splitlines; split(',', 1); int()\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": ["Аня,5\nБорис,4\n"],
                        "expected": [("Аня", 5), ("Борис", 4)],
                    },
                    {"args": ["Вера,3\n"], "expected": [("Вера", 3)]},
                    {"args": ["Аня,5\n\nБорис,4\n"], "expected": [("Аня", 5), ("Борис", 4)]},
                    {"args": [" \n \n"], "expected": []},
                    {"args": ["   "], "expected": []},
                    {"args": [""], "expected": []},
                ],
                "solution": (
                    "def parse_grades_csv(text):\n"
                    "    if not text or not text.strip():\n"
                    "        return []\n"
                    "    records = []\n"
                    "    for line in text.splitlines():\n"
                    "        if not line.strip():\n"
                    "            continue\n"
                    "        name, grade_text = line.split(',', 1)\n"
                    "        records.append((name, int(grade_text)))\n"
                    "    return records\n"
                ),
            },
        ],
    },
]

__all__ = ["LESSONS_41"]
