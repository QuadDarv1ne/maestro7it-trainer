"""Уроки 26-28: базы данных SQLite из стандартной библиотеки Python.

Дополнительный модуль "SQL": создание таблиц, вставка записей,
запросы SELECT с WHERE, сортировка ORDER BY, агрегаты COUNT и AVG,
изменение данных через UPDATE и DELETE.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

LESSONS_26_28 = [
    {
        "id": "l26",
        "title": "База данных: первые таблицы",
        "intro": (
            "SQL — язык общения с базами данных. База данных хранит\n"
            "записи в таблицах, похожих на листы Excel: строка — запись,\n"
            "столбец — поле (например, имя или оценка).\n\n"
            "В Python есть модуль `sqlite3` — целая база данных внутри\n"
            "программы, без установки серверов:\n\n"
            "```python\n"
            "import sqlite3\n"
            "\n"
            'conn = sqlite3.connect(":memory:")  # база прямо в памяти\n'
            'cur = conn.cursor()                 # "руки" для команд SQL\n'
            'cur.execute("CREATE TABLE students (name TEXT, grade INTEGER)")\n'
            'cur.execute("INSERT INTO students VALUES (?, ?)", ("Юлия", 5))\n'
            "conn.commit()                       # сохранить изменения\n"
            "```\n\n"
            "Знаки `?` — подстановка значений: база сама подставит данные\n"
            "безопасно, без склейки строк. База `:memory:` живёт до конца\n"
            "работы функции, поэтому каждый вызов начинается с чистой\n"
            "таблицы."
        ),
        "tasks": [
            {
                "id": "l26t1",
                "title": "Создаём таблицу",
                "statement": (
                    "Реализуйте функцию `create_table(rows)`, которая:\n\n"
                    "- создаёт базу в памяти и таблицу\n"
                    "  `students (name TEXT, grade INTEGER)`;\n"
                    "- вставляет все записи из списка `rows` (пары\n"
                    '  "имя, оценка");\n'
                    "- возвращает количество записей в таблице.\n\n"
                    "```python\n"
                    'create_table([("Юлия", 5), ("Михаил", 4)])  # 2\n'
                    "create_table([])                           # 0\n"
                    "```\n\n"
                    "Число записей удобно узнать запросом\n"
                    "`SELECT COUNT(*) FROM students`."
                ),
                "kind": "func",
                "target": "create_table",
                "xp": 30,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def create_table(rows):\n"
                    "    # создайте базу в памяти, таблицу students,\n"
                    "    # вставьте записи и верните их количество\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[["Юлия", 5], ["Михаил", 4]]], "expected": 2},
                    {"args": [[]], "expected": 0},
                    {"args": [[["Света", 5], ["Сергей", 3], ["Ксения", 4]]], "expected": 3},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def create_table(rows):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    '    cur.execute("SELECT COUNT(*) FROM students")\n'
                    "    return cur.fetchone()[0]\n"
                ),
            },
            {
                "id": "l26t2",
                "title": "Ищем оценку через WHERE",
                "statement": (
                    "Реализуйте функцию `find_grade(rows, name)`: создайте\n"
                    "таблицу `students (name TEXT, grade INTEGER)`, вставьте\n"
                    "записи из `rows` и верните оценку ученика с именем `name`.\n"
                    "Если такого имени в таблице нет — верните `None`.\n\n"
                    "```python\n"
                    'find_grade([("Юлия", 5), ("Михаил", 4)], "Михаил")  # 4\n'
                    'find_grade([("Юлия", 5)], "Ольга")                  # None\n'
                    "```\n\n"
                    "Пригодятся `WHERE name = ?` и метод `fetchone()`, который\n"
                    "возвращает первую найденную строку или `None`."
                ),
                "kind": "func",
                "target": "find_grade",
                "xp": 30,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def find_grade(rows, name):\n"
                    "    # вставьте записи, найдите оценку через WHERE,\n"
                    "    # а если имени нет — верните None\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[["Юлия", 5], ["Михаил", 4]], "Михаил"], "expected": 4},
                    {"args": [[["Юлия", 5]], "Ольга"], "expected": None},
                    {"args": [[["Ксения", 3]], "Ксения"], "expected": 3},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def find_grade(rows, name):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT grade FROM students WHERE name = ?", (name,)\n'
                    "    )\n"
                    "    row = cur.fetchone()\n"
                    "    return row[0] if row else None\n"
                ),
            },
            {
                "id": "l26t3",
                "title": "Имена на букву А",
                "statement": (
                    "Реализуйте функцию `names_starting(rows, letter)`: создайте\n"
                    "таблицу `students (name TEXT, grade INTEGER)`, вставьте\n"
                    "записи и верните список имён, начинающихся на букву\n"
                    "`letter`, отсортированный по алфавиту.\n\n"
                    "```python\n"
                    'names_starting([("Анна", 5), ("Михаил", 4), ("Александр", 3)], "А")\n'
                    "# ['Александр', 'Анна']\n"
                    "```\n\n"
                    "Шаблон для `LIKE` соберите из буквы и процента:\n"
                    '`letter + "%"` означает "начинается на эту букву". Порядок\n'
                    "задаёт `ORDER BY name`."
                ),
                "kind": "func",
                "target": "names_starting",
                "xp": 30,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def names_starting(rows, letter):\n"
                    "    # найдите имена через LIKE и отсортируйте ORDER BY name\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Анна", 5], ["Михаил", 4], ["Александр", 3]], "А"],
                        "expected": ["Александр", "Анна"],
                    },
                    {"args": [[["Анна", 5], ["Михаил", 4]], "М"], "expected": ["Михаил"]},
                    {"args": [[["Анна", 5]], "В"], "expected": []},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def names_starting(rows, letter):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT name FROM students WHERE name LIKE ? ORDER BY name",\n'
                    '        (letter + "%",),\n'
                    "    )\n"
                    "    return [row[0] for row in cur.fetchall()]\n"
                ),
            },
            {
                "id": "l26t4",
                "title": "Самая частая буква оценок",
                "statement": (
                    "Реализуйте функцию `most_common_grade(rows)`: создайте\n"
                    "таблицу `students (name TEXT, grade INTEGER)`, вставьте\n"
                    "записи и верните оценку, которая встречается чаще всего.\n"
                    "При равенстве частот верните меньшую оценку.\n\n"
                    "```python\n"
                    'most_common_grade([("Юлия", 5), ("Михаил", 4), ("Света", 5)])  # 5\n'
                    'most_common_grade([("Юлия", 3), ("Михаил", 4)])                # 3\n'
                    "```\n\n"
                    "Сгруппируйте строки по оценке: `GROUP BY grade`, посчитайте\n"
                    "каждую группу через `COUNT(*)`, отсортируйте по частоте\n"
                    "по убыванию и по самой оценке по возрастанию, затем\n"
                    "возьмите первую строку (`LIMIT 1`)."
                ),
                "kind": "func",
                "target": "most_common_grade",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def most_common_grade(rows):\n"
                    "    # сгруппируйте по grade, посчитайте COUNT(*),\n"
                    "    # отсортируйте и возьмите первую строку\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 5], ["Михаил", 4], ["Света", 5]]],
                        "expected": 5,
                    },
                    {"args": [[["Юлия", 3], ["Михаил", 4]]], "expected": 3},
                    {
                        "args": [[["Юлия", 4], ["Михаил", 3], ["Света", 4], ["Сергей", 3]]],
                        "expected": 3,
                    },
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def most_common_grade(rows):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT grade FROM students "\n'
                    '        "GROUP BY grade ORDER BY COUNT(*) DESC, grade ASC LIMIT 1"\n'
                    "    )\n"
                    "    return cur.fetchone()[0]\n"
                ),
            },
            {
                "id": "l26t5",
                "title": "Сумма оценок через SUM",
                "statement": (
                    "Реализуйте функцию `sum_grades(rows)`: создайте таблицу\n"
                    "`students (name TEXT, grade INTEGER)`, вставьте записи и\n"
                    "верните сумму всех оценок.\n\n"
                    "```python\n"
                    'sum_grades([("Юлия", 5), ("Михаил", 4)])  # 9\n'
                    "sum_grades([])                           # 0\n"
                    "```\n\n"
                    "Агрегат `SUM(grade)` складывает все значения столбца. По\n"
                    "пустой таблице он возвращает `NULL` (`None` в Python) —\n"
                    "этот случай верните как `0`."
                ),
                "kind": "func",
                "target": "sum_grades",
                "xp": 30,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def sum_grades(rows):\n"
                    "    # посчитайте сумму оценок через SUM(grade),\n"
                    "    # для пустой таблицы верните 0\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[["Юлия", 5], ["Михаил", 4]]], "expected": 9},
                    {"args": [[["Юлия", 5], ["Михаил", 4], ["Света", 3]]], "expected": 12},
                    {"args": [[]], "expected": 0},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def sum_grades(rows):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    '    cur.execute("SELECT SUM(grade) FROM students")\n'
                    "    value = cur.fetchone()[0]\n"
                    "    if value is None:\n"
                    "        return 0\n"
                    "    return value\n"
                ),
            },
            {
                "id": "l26t6",
                "title": "Сколько имён на букву",
                "statement": (
                    "Реализуйте функцию `count_names(rows, letter)`: создайте\n"
                    "таблицу `students (name TEXT, grade INTEGER)`, вставьте\n"
                    "записи и верните количество имён, начинающихся на букву\n"
                    "`letter`.\n\n"
                    "```python\n"
                    'count_names([("Юлия", 5), ("Михаил", 4), ("Александр", 3)], "А")\n'
                    "# 1\n"
                    'count_names([("Юлия", 5)], "Б")  # 0\n'
                    "```\n\n"
                    'Шаблон `letter + "%"` подставляется в `LIKE ?`, а посчитать\n'
                    "подходящие строки поможет `COUNT(*)`."
                ),
                "kind": "func",
                "target": "count_names",
                "xp": 30,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def count_names(rows, letter):\n"
                    "    # посчитайте имена через WHERE name LIKE ? и COUNT(*)\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 5], ["Михаил", 4], ["Александр", 3]], "А"],
                        "expected": 1,
                    },
                    {"args": [[["Юлия", 5]], "Б"], "expected": 0},
                    {"args": [[["Михаил", 3], ["Света", 4]], "М"], "expected": 1},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def count_names(rows, letter):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT COUNT(*) FROM students WHERE name LIKE ?",\n'
                    '        (letter + "%",),\n'
                    "    )\n"
                    "    return cur.fetchone()[0]\n"
                ),
            },
        ],
    },
    {
        "id": "l27",
        "title": "Запросы: сортировка и агрегаты",
        "intro": (
            'Данные из таблицы можно не только доставать "как лежат", но и\n'
            "обрабатывать прямо в запросе:\n\n"
            "- `ORDER BY grade DESC` — сортировка по убыванию (`ASC` —\n"
            "  по возрастанию);\n"
            "- `LIMIT 5` — взять только первые 5 строк результата;\n"
            "- `COUNT(*)` — посчитать строки;\n"
            "- `AVG(grade)` — среднее значение столбца.\n\n"
            "```python\n"
            "cur.execute(\n"
            '    "SELECT name FROM students ORDER BY grade DESC LIMIT 3"\n'
            ")\n"
            "top3 = cur.fetchall()  # три лучших ученика\n"
            "```\n\n"
            "Такие расчёты выполняет сама база — это быстрее и короче,\n"
            "чем считать в Python."
        ),
        "tasks": [
            {
                "id": "l27t1",
                "title": "Лучшие ученики",
                "statement": (
                    "Реализуйте функцию `top_names(rows, n)`: создайте таблицу\n"
                    "`students (name TEXT, grade INTEGER)`, вставьте записи и\n"
                    "верните список имён `n` лучших учеников — от большего балла\n"
                    "к меньшему. Если учеников меньше `n`, верните всех.\n\n"
                    "```python\n"
                    'top_names([("Юлия", 4), ("Михаил", 5), ("Света", 3)], 2)\n'
                    "# ['Михаил', 'Юлия']\n"
                    "```\n\n"
                    "Нужны `ORDER BY grade DESC` и `LIMIT ?`."
                ),
                "kind": "func",
                "target": "top_names",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def top_names(rows, n):\n"
                    "    # отсортируйте по баллу убыванию и возьмите LIMIT ?\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 4], ["Михаил", 5], ["Света", 3]], 2],
                        "expected": ["Михаил", "Юлия"],
                    },
                    {"args": [[["Юлия", 5]], 3], "expected": ["Юлия"]},
                    {"args": [[["Юлия", 4], ["Михаил", 5]], 0], "expected": []},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def top_names(rows, n):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT name FROM students ORDER BY grade DESC LIMIT ?",\n'
                    "        (n,),\n"
                    "    )\n"
                    "    return [row[0] for row in cur.fetchall()]\n"
                ),
            },
            {
                "id": "l27t2",
                "title": "Средний балл через AVG",
                "statement": (
                    "Реализуйте функцию `average_grade(rows)`: создайте таблицу\n"
                    "`students (name TEXT, grade INTEGER)`, вставьте записи и\n"
                    "верните средний балл класса, округлённый до одного знака\n"
                    "(`round(x, 1)`). Если таблица пуста — верните `0`.\n\n"
                    "```python\n"
                    'average_grade([("Юлия", 5), ("Михаил", 4)])  # 4.5\n'
                    "average_grade([])                           # 0\n"
                    "```\n\n"
                    "Обратите внимание: `AVG` по пустой таблице возвращает\n"
                    "`NULL`, который в Python превращается в `None`, — этот\n"
                    "случай нужно обработать."
                ),
                "kind": "func",
                "target": "average_grade",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def average_grade(rows):\n"
                    "    # посчитайте среднее через AVG(grade),\n"
                    "    # для пустой таблицы верните 0\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[["Юлия", 5], ["Михаил", 4]]], "expected": 4.5},
                    {"args": [[["Юлия", 5], ["Михаил", 4], ["Света", 5]]], "expected": 4.7},
                    {"args": [[]], "expected": 0},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def average_grade(rows):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    '    cur.execute("SELECT AVG(grade) FROM students")\n'
                    "    value = cur.fetchone()[0]\n"
                    "    if value is None:\n"
                    "        return 0\n"
                    "    return round(value, 1)\n"
                ),
            },
            {
                "id": "l27t3",
                "title": "Считаем отличников",
                "statement": (
                    "Реализуйте функцию `count_above(rows, min_grade)`: создайте\n"
                    "таблицу `students (name TEXT, grade INTEGER)`, вставьте\n"
                    "записи и верните число учеников, у которых балл не меньше\n"
                    "`min_grade`.\n\n"
                    "```python\n"
                    'count_above([("Юлия", 5), ("Михаил", 4), ("Света", 3)], 4)  # 2\n'
                    'count_above([("Юлия", 2)], 5)                              # 0\n'
                    "```\n\n"
                    'Условие "не меньше" в SQL пишется как `>=`, а посчитать\n'
                    "строки поможет `COUNT(*)`."
                ),
                "kind": "func",
                "target": "count_above",
                "xp": 30,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def count_above(rows, min_grade):\n"
                    "    # посчитайте строки с grade >= min_grade через COUNT(*)\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 5], ["Михаил", 4], ["Света", 3]], 4],
                        "expected": 2,
                    },
                    {"args": [[["Юлия", 2]], 5], "expected": 0},
                    {"args": [[["Юлия", 5], ["Михаил", 5]], 5], "expected": 2},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def count_above(rows, min_grade):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT COUNT(*) FROM students WHERE grade >= ?",\n'
                    "        (min_grade,),\n"
                    "    )\n"
                    "    return cur.fetchone()[0]\n"
                ),
            },
            {
                "id": "l27t4",
                "title": "Лучший и худший результат",
                "statement": (
                    "Реализуйте функцию `grade_range(rows)`: создайте таблицу\n"
                    "`students (name TEXT, grade INTEGER)`, вставьте записи и\n"
                    "верните кортеж `(минимальная оценка, максимальная оценка)`.\n\n"
                    "```python\n"
                    'grade_range([("Юлия", 4), ("Михаил", 5), ("Света", 3)])  # (3, 5)\n'
                    'grade_range([("Юлия", 4)])                              # (4, 4)\n'
                    "```\n\n"
                    "Оба значения можно получить одним запросом:\n"
                    "`SELECT MIN(grade), MAX(grade) FROM students` вернёт строку\n"
                    "из двух чисел сразу."
                ),
                "kind": "func",
                "target": "grade_range",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def grade_range(rows):\n"
                    "    # одним запросом получите MIN(grade) и MAX(grade)\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 4], ["Михаил", 5], ["Света", 3]]],
                        "expected": (3, 5),
                    },
                    {"args": [[["Юлия", 4]]], "expected": (4, 4)},
                    {
                        "args": [[["Юлия", 2], ["Михаил", 2]]],
                        "expected": (2, 2),
                    },
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def grade_range(rows):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT MIN(grade), MAX(grade) FROM students"\n'
                    "    )\n"
                    "    row = cur.fetchone()\n"
                    "    return (row[0], row[1])\n"
                ),
            },
            {
                "id": "l27t5",
                "title": "Оценки в порядке убывания",
                "statement": (
                    "Реализуйте функцию `unique_grades(rows)`: создайте таблицу\n"
                    "`students (name TEXT, grade INTEGER)`, вставьте записи и\n"
                    "верните список различных оценок — от большей к меньшей.\n\n"
                    "```python\n"
                    'unique_grades([("Юлия", 5), ("Михаил", 4), ("Света", 5)])\n'
                    "# [5, 4]\n"
                    'unique_grades([("Юлия", 3)])  # [3]\n'
                    "```\n\n"
                    "Дубликаты убирает `DISTINCT`: запрос\n"
                    "`SELECT DISTINCT grade FROM students ORDER BY grade DESC`\n"
                    "вернёт каждое значение один раз."
                ),
                "kind": "func",
                "target": "unique_grades",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def unique_grades(rows):\n"
                    "    # выберите различные оценки через DISTINCT\n"
                    "    # и отсортируйте их по убыванию\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 5], ["Михаил", 4], ["Света", 5]]],
                        "expected": [5, 4],
                    },
                    {"args": [[["Юлия", 3]]], "expected": [3]},
                    {
                        "args": [[["Юлия", 4], ["Михаил", 3], ["Света", 4], ["Сергей", 5]]],
                        "expected": [5, 4, 3],
                    },
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def unique_grades(rows):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT DISTINCT grade FROM students ORDER BY grade DESC"\n'
                    "    )\n"
                    "    return [row[0] for row in cur.fetchall()]\n"
                ),
            },
            {
                "id": "l27t6",
                "title": "Средний балл по группе",
                "statement": (
                    "Реализуйте функцию `grades_above_avg(rows)`: создайте таблицу\n"
                    "`students (name TEXT, grade INTEGER)`, вставьте записи и\n"
                    "верните количество учеников, чья оценка строго больше\n"
                    "среднего балла класса.\n\n"
                    "```python\n"
                    'grades_above_avg([("Юлия", 5), ("Михаил", 4), ("Света", 3)])  # 1\n'
                    'grades_above_avg([("Юлия", 4), ("Михаил", 4)])                # 0\n'
                    "```\n\n"
                    "Среднее можно считать прямо в условии: подзапрос\n"
                    "`WHERE grade > (SELECT AVG(grade) FROM students)` сравнит\n"
                    "каждую строку со средним значением."
                ),
                "kind": "func",
                "target": "grades_above_avg",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def grades_above_avg(rows):\n"
                    "    # сравните каждую оценку со средней через подзапрос\n"
                    "    # WHERE grade > (SELECT AVG(grade) ...) и посчитайте COUNT(*)\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 5], ["Михаил", 4], ["Света", 3]]],
                        "expected": 1,
                    },
                    {"args": [[["Юлия", 4], ["Михаил", 4]]], "expected": 0},
                    {
                        "args": [[["Юлия", 5], ["Михаил", 3], ["Света", 3], ["Сергей", 5]]],
                        "expected": 2,
                    },
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def grades_above_avg(rows):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students VALUES (?, ?)", rows\n'
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT COUNT(*) FROM students "\n'
                    '        "WHERE grade > (SELECT AVG(grade) FROM students)"\n'
                    "    )\n"
                    "    return cur.fetchone()[0]\n"
                ),
            },
        ],
    },
    {
        "id": "l28",
        "title": "Изменение данных: UPDATE и DELETE",
        "intro": (
            "Данные в базе не только добавляют, но и изменяют:\n\n"
            '- `UPDATE students SET grade = 5 WHERE name = "Юлия"` —\n'
            "  изменить поля у строк, подходящих под условие;\n"
            "- `DELETE FROM students WHERE grade < 3` — удалить строки.\n\n"
            "```python\n"
            "cur.execute(\n"
            '    "UPDATE students SET grade = grade + ? WHERE name = ?",\n'
            '    (1, "Юлия"),\n'
            ")\n"
            "conn.commit()  # изменения фиксируются только после commit\n"
            "```\n\n"
            "В этом уроке у таблицы будет третий столбец —\n"
            "`id INTEGER PRIMARY KEY`. Он заполняется сам и хранит номер\n"
            "записи, поэтому `ORDER BY id` возвращает строки в порядке\n"
            "вставки."
        ),
        "tasks": [
            {
                "id": "l28t1",
                "title": "Повышаем оценку",
                "statement": (
                    "Реализуйте функцию `give_bonus(rows, name, bonus)`: создайте\n"
                    "таблицу `students (id INTEGER PRIMARY KEY, name TEXT,\n"
                    "grade INTEGER)`, вставьте записи, прибавьте `bonus` к оценке\n"
                    "ученика с именем `name` (запись через `UPDATE`) и верните\n"
                    "список оценок в порядке вставки (`ORDER BY id`).\n\n"
                    "```python\n"
                    'give_bonus([("Юлия", 4), ("Михаил", 5)], "Юлия", 1)\n'
                    "# [5, 5]\n"
                    "```\n\n"
                    "Если имени в таблице нет, `UPDATE` не изменит ни одной\n"
                    "строки — ошибки это не вызывает."
                ),
                "kind": "func",
                "target": "give_bonus",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def give_bonus(rows, name, bonus):\n"
                    "    # таблица с PRIMARY KEY id; обновите оценку через UPDATE\n"
                    "    # и верните список оценок по ORDER BY id\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 4], ["Михаил", 5]], "Юлия", 1],
                        "expected": [5, 5],
                    },
                    {
                        "args": [[["Юлия", 4], ["Михаил", 4]], "Лиза", 2],
                        "expected": [4, 4],
                    },
                    {"args": [[["Юлия", 3]], "Юлия", 2], "expected": [5]},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def give_bonus(rows, name, bonus):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
                    '        "name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
                    "        rows,\n"
                    "    )\n"
                    "    cur.execute(\n"
                    '        "UPDATE students SET grade = grade + ? WHERE name = ?",\n'
                    "        (bonus, name),\n"
                    "    )\n"
                    "    conn.commit()\n"
                    '    cur.execute("SELECT grade FROM students ORDER BY id")\n'
                    "    return [row[0] for row in cur.fetchall()]\n"
                ),
            },
            {
                "id": "l28t2",
                "title": "Отчисляем неуспевающих",
                "statement": (
                    "Реализуйте функцию `remove_weak(rows, min_grade)`: создайте\n"
                    "таблицу `students (id INTEGER PRIMARY KEY, name TEXT,\n"
                    "grade INTEGER)`, вставьте записи, удалите учеников с баллом\n"
                    "меньше `min_grade` (запись через `DELETE`) и верните список\n"
                    "имён оставшихся в порядке вставки.\n\n"
                    "```python\n"
                    'remove_weak([("Юлия", 5), ("Михаил", 3), ("Света", 4)], 4)\n'
                    "# ['Юлия', 'Света']\n"
                    "```"
                ),
                "kind": "func",
                "target": "remove_weak",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def remove_weak(rows, min_grade):\n"
                    "    # удалите слабые строки через DELETE WHERE grade < ?\n"
                    "    # и верните имена оставшихся по ORDER BY id\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 5], ["Михаил", 3], ["Света", 4]], 4],
                        "expected": ["Юлия", "Света"],
                    },
                    {"args": [[["Юлия", 2], ["Михаил", 1]], 5], "expected": []},
                    {"args": [[["Юлия", 5]], 1], "expected": ["Юлия"]},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def remove_weak(rows, min_grade):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
                    '        "name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
                    "        rows,\n"
                    "    )\n"
                    "    cur.execute(\n"
                    '        "DELETE FROM students WHERE grade < ?", (min_grade,)\n'
                    "    )\n"
                    "    conn.commit()\n"
                    '    cur.execute("SELECT name FROM students ORDER BY id")\n'
                    "    return [row[0] for row in cur.fetchall()]\n"
                ),
            },
            {
                "id": "l28t3",
                "title": "Исправляем оценку",
                "statement": (
                    "Реализуйте функцию `fix_grade(rows, name, new_grade)`:\n"
                    "создайте таблицу `students (id INTEGER PRIMARY KEY,\n"
                    "name TEXT, grade INTEGER)`, вставьте записи, установите\n"
                    "ученику `name` оценку `new_grade` и верните полный список\n"
                    'пар "имя, оценка" в порядке вставки.\n\n'
                    "```python\n"
                    'fix_grade([("Юлия", 4), ("Михаил", 5)], "Юлия", 5)\n'
                    "# [('Юлия', 5), ('Михаил', 5)]\n"
                    "```\n\n"
                    "Чтобы получить сразу два столбца, перечислите их в\n"
                    "`SELECT name, grade FROM ...`."
                ),
                "kind": "func",
                "target": "fix_grade",
                "xp": 30,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def fix_grade(rows, name, new_grade):\n"
                    "    # обновите оценку через UPDATE SET grade = ?\n"
                    "    # и верните пары (имя, оценка) по ORDER BY id\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 4], ["Михаил", 5]], "Юлия", 5],
                        "expected": [("Юлия", 5), ("Михаил", 5)],
                    },
                    {"args": [[["Юлия", 4]], "Ольга", 3], "expected": [("Юлия", 4)]},
                    {
                        "args": [[["Юлия", 3], ["Михаил", 2]], "Михаил", 4],
                        "expected": [("Юлия", 3), ("Михаил", 4)],
                    },
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def fix_grade(rows, name, new_grade):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
                    '        "name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
                    "        rows,\n"
                    "    )\n"
                    "    cur.execute(\n"
                    '        "UPDATE students SET grade = ? WHERE name = ?",\n'
                    "        (new_grade, name),\n"
                    "    )\n"
                    "    conn.commit()\n"
                    "    cur.execute(\n"
                    '        "SELECT name, grade FROM students ORDER BY id"\n'
                    "    )\n"
                    "    return cur.fetchall()\n"
                ),
            },
            {
                "id": "l28t4",
                "title": "Все на пересдачу",
                "statement": (
                    "Реализуйте функцию `curve_grades(rows, add)`: создайте\n"
                    "таблицу `students (id INTEGER PRIMARY KEY, name TEXT,\n"
                    "grade INTEGER)`, вставьте записи и прибавьте `add` ко всем\n"
                    "оценкам сразу (один `UPDATE` без `WHERE`), но не выше 5:\n"
                    "оценка 5 должна остаться 5. Верните список оценок в порядке\n"
                    "вставки.\n\n"
                    "```python\n"
                    'curve_grades([("Юлия", 4), ("Михаил", 5)], 1)  # [5, 5]\n'
                    'curve_grades([("Юлия", 3)], 2)                 # [5]\n'
                    "```\n\n"
                    "Ограничение сверху даёт SQL-функция `MIN`: запись\n"
                    "`SET grade = MIN(grade + ?, 5)` вернёт меньшее из двух\n"
                    "значений. `UPDATE` без `WHERE` меняет все строки таблицы."
                ),
                "kind": "func",
                "target": "curve_grades",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def curve_grades(rows, add):\n"
                    "    # один UPDATE без WHERE с MIN(grade + ?, 5),\n"
                    "    # затем верните оценки по ORDER BY id\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 4], ["Михаил", 5]], 1],
                        "expected": [5, 5],
                    },
                    {"args": [[["Юлия", 3]], 2], "expected": [5]},
                    {
                        "args": [[["Юлия", 2], ["Михаил", 3], ["Света", 4]], 1],
                        "expected": [3, 4, 5],
                    },
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def curve_grades(rows, add):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
                    '        "name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
                    "        rows,\n"
                    "    )\n"
                    "    cur.execute(\n"
                    '        "UPDATE students SET grade = MIN(grade + ?, 5)",\n'
                    "        (add,),\n"
                    "    )\n"
                    "    conn.commit()\n"
                    '    cur.execute("SELECT grade FROM students ORDER BY id")\n'
                    "    return [row[0] for row in cur.fetchall()]\n"
                ),
            },
            {
                "id": "l28t5",
                "title": "Переименовываем ученика",
                "statement": (
                    "Реализуйте функцию `rename_student(rows, old, new)`:\n"
                    "создайте таблицу `students (id INTEGER PRIMARY KEY,\n"
                    "name TEXT, grade INTEGER)`, вставьте записи, замените имя\n"
                    "`old` на `new` и верните список имён в порядке вставки.\n\n"
                    "```python\n"
                    'rename_student([("Юлия", 4), ("Михаил", 5)], "Юлия", "Анна")\n'
                    "# ['Анна', 'Михаил']\n"
                    'rename_student([("Юлия", 4)], "Ольга", "Оксана")  # [\'Юлия\']\n'
                    "```\n\n"
                    "Если имени `old` в таблице нет, `UPDATE` не изменит ни\n"
                    "одной строки — ошибки это не вызывает."
                ),
                "kind": "func",
                "target": "rename_student",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def rename_student(rows, old, new):\n"
                    "    # обновите имя через UPDATE SET name = ? WHERE name = ?\n"
                    "    # и верните список имён по ORDER BY id\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 4], ["Михаил", 5]], "Юлия", "Анна"],
                        "expected": ["Анна", "Михаил"],
                    },
                    {"args": [[["Юлия", 4]], "Ольга", "Оксана"], "expected": ["Юлия"]},
                    {
                        "args": [[["Юлия", 3], ["Михаил", 2]], "Михаил", "Юрий"],
                        "expected": ["Юлия", "Юрий"],
                    },
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def rename_student(rows, old, new):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
                    '        "name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
                    "        rows,\n"
                    "    )\n"
                    "    cur.execute(\n"
                    '        "UPDATE students SET name = ? WHERE name = ?",\n'
                    "        (new, old),\n"
                    "    )\n"
                    "    conn.commit()\n"
                    '    cur.execute("SELECT name FROM students ORDER BY id")\n'
                    "    return [row[0] for row in cur.fetchall()]\n"
                ),
            },
            {
                "id": "l28t6",
                "title": "Удаляем по именам",
                "statement": (
                    "Реализуйте функцию `remove_named(rows, names)`: создайте\n"
                    "таблицу `students (id INTEGER PRIMARY KEY, name TEXT,\n"
                    "grade INTEGER)`, вставьте записи и удалите всех учеников,\n"
                    "чьё имя входит в список `names`. Верните имена оставшихся\n"
                    "в порядке вставки.\n\n"
                    "```python\n"
                    'remove_named([("Юлия", 5), ("Михаил", 3), ("Света", 4)],\n'
                    "             [\"Михаил\"])  # ['Юлия', 'Света']\n"
                    "```\n\n"
                    'Условие "имя в списке" в SQL — это `IN`: запрос\n'
                    "`DELETE FROM students WHERE name IN (?, ?)` удалит обе\n"
                    "строки. Список плейсхолдеров соберите так:\n"
                    '`",".join("?" for _ in names)` — не склеивайте значения строкой,\n'
                    "только знаки `?`."
                ),
                "kind": "func",
                "target": "remove_named",
                "xp": 40,
                "starter": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def remove_named(rows, names):\n"
                    '    # соберите плейсхолдеры "?, ?, ..." по len(names),\n'
                    "    # удалите строки через DELETE ... WHERE name IN (...) и\n"
                    "    # верните имена оставшихся по ORDER BY id\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Юлия", 5], ["Михаил", 3], ["Света", 4]], ["Михаил"]],
                        "expected": ["Юлия", "Света"],
                    },
                    {
                        "args": [[["Юлия", 5], ["Михаил", 3], ["Света", 4]], ["Юлия", "Света"]],
                        "expected": ["Михаил"],
                    },
                    {"args": [[["Юлия", 5]], ["Ольга"]], "expected": ["Юлия"]},
                ],
                "solution": (
                    "import sqlite3\n"
                    "\n"
                    "\n"
                    "def remove_named(rows, names):\n"
                    '    conn = sqlite3.connect(":memory:")\n'
                    "    cur = conn.cursor()\n"
                    "    cur.execute(\n"
                    '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
                    '        "name TEXT, grade INTEGER)"\n'
                    "    )\n"
                    "    cur.executemany(\n"
                    '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
                    "        rows,\n"
                    "    )\n"
                    '    placeholders = ",".join("?" for _ in names)\n'
                    "    cur.execute(\n"
                    '        "DELETE FROM students WHERE name IN ("\n'
                    '        + placeholders + ")",\n'
                    "        names,\n"
                    "    )\n"
                    "    conn.commit()\n"
                    '    cur.execute("SELECT name FROM students ORDER BY id")\n'
                    "    return [row[0] for row in cur.fetchall()]\n"
                ),
            },
        ],
    },
]
