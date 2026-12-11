"""Уроки 35-37: файлы данных — JSON и CSV.

Модуль "Файлы и данные": текстовые форматы обмена данными. JSON
(json.dumps/loads/dump/load) — формат настроек и API, CSV
(csv.reader/writer/DictReader) — формат таблиц и выгрузок. Задачи
работают со строками данных так же, как их читают из файлов, поэтому
реальные файлы не нужны: func-задачи на разбор и сборку данных.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

LESSONS_35_37 = [
    {
        "id": "l35",
        "title": "JSON: словарь в строку и обратно",
        "intro": (
            "JSON — текстовый формат обмена данными: так программы передают\n"
            "друг другу словари, списки, числа и строки. Почти у любого\n"
            "веб-сервиса API отвечает JSON-ом. В Python им занимается\n"
            "модуль `json`:\n\n"
            "```python\n"
            "import json\n"
            "\n"
            'text = json.dumps({"name": "Гриша", "age": 13})\n'
            '# \'{"name": "Гриша", "age": 13}\'\n'
            "data = json.loads(text)   # словарь снова\n"
            "```\n\n"
            "`dumps` («dump string») превращает объект Python в строку,\n"
            "`loads` — строку обратно в объект. Между ними данные\n"
            "«путешествуют» по сети или хранятся в файлах. Для красивого\n"
            "человекочитаемого вида есть `indent`:\n"
            "`json.dumps(data, indent=2, ensure_ascii=False)` — отступы и\n"
            "настоящие буквы вместо `\\uXXXX`.\n\n"
            "В задачах урока файлы не нужны: те же строки просто пишут\n"
            "в файл через `f.write(...)`, а читают через `json.load(f)`."
        ),
        "tasks": [
            {
                "id": "l35t1",
                "title": "Сериализация настроек",
                "statement": (
                    "Реализуйте функцию `to_json(data)`, которая превращает объект\n"
                    "`data` (словарь или список) в JSON-строку без пробелов:\n"
                    'ключи и значения разделяются `": "` и `", "` — то есть\n'
                    "стандартный вывод `json.dumps` с разделителями по умолчанию.\n\n"
                    "```python\n"
                    'to_json({"a": 1})         # \'{"a": 1}\'\n'
                    "to_json([1, 2])           # '[1, 2]'\n"
                    'to_json({"b": 2, "a": 1}) # \'{"b": 2, "a": 1}\' (порядок как в словаре)\n'
                    "```\n\n"
                    'Пустой словарь — `"{}"`, пустой список — `"[]"`.'
                ),
                "kind": "func",
                "target": "to_json",
                "xp": 20,
                "starter": (
                    "import json\n\n\ndef to_json(data):\n    # объект -> строка JSON\n    pass\n"
                ),
                "tests": [
                    {"args": [{"a": 1}], "expected": '{"a": 1}'},
                    {"args": [[1, 2]], "expected": "[1, 2]"},
                    {"args": [{"b": 2, "a": 1}], "expected": '{"b": 2, "a": 1}'},
                    {"args": [{}], "expected": "{}"},
                    {"args": [[]], "expected": "[]"},
                ],
                "solution": ("import json\n\n\ndef to_json(data):\n    return json.dumps(data)\n"),
            },
            {
                "id": "l35t2",
                "title": "Читаем данные из JSON",
                "statement": (
                    "Реализуйте функцию `from_json(text)`, которая разбирает\n"
                    "JSON-строку в объект Python. Если строка битая (разобрать\n"
                    "нельзя) — верните `None`: поймайте `json.JSONDecodeError`.\n\n"
                    "```python\n"
                    'from_json("[1, 2, 3]")        # [1, 2, 3]\n'
                    'from_json(\'{"x": "y"}\')      # {"x": "y"}\n'
                    'from_json("{битая строка}")   # None\n'
                    'from_json("")                 # None\n'
                    "```\n\n"
                    "`json.loads` поднимает и `ValueError` (родителя\n"
                    "`JSONDecodeError`) — ловите `ValueError`, это надёжнее."
                ),
                "kind": "func",
                "target": "from_json",
                "xp": 20,
                "starter": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def from_json(text):\n"
                    "    # строка -> объект, битая строка -> None\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["[1, 2, 3]"], "expected": [1, 2, 3]},
                    {"args": ['{"x": "y"}'], "expected": {"x": "y"}},
                    {
                        "args": ['{"n": [1, {"deep": true}]}'],
                        "expected": {"n": [1, {"deep": True}]},
                    },
                    {"args": ["{oops}"], "expected": None},
                    {"args": [""], "expected": None},
                ],
                "solution": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def from_json(text):\n"
                    "    try:\n"
                    "        return json.loads(text)\n"
                    "    except ValueError:\n"
                    "        return None\n"
                ),
            },
            {
                "id": "l35t3",
                "title": "Красивая печать JSON",
                "statement": (
                    "Реализуйте функцию `pretty_json(data)`, которая возвращает\n"
                    "JSON с отступами в 2 пробела (`indent=2`) и настоящими\n"
                    "буквами вместо `\\uXXXX` (`ensure_ascii=False`).\n\n"
                    "```python\n"
                    'pretty_json({"a": 1})\n'
                    "# '{\\n  \"a\": 1\\n}'\n"
                    "```\n\n"
                    "Такой вид удобно печатать в лог и хранить в конфигах:\n"
                    "человек читает его без инструментов."
                ),
                "kind": "func",
                "target": "pretty_json",
                "xp": 30,
                "starter": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def pretty_json(data):\n"
                    "    # indent=2 и ensure_ascii=False\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [{"a": 1}], "expected": '{\n  "a": 1\n}'},
                    {
                        "args": [{"a": 1, "b": [1, 2]}],
                        "expected": '{\n  "a": 1,\n  "b": [\n    1,\n    2\n  ]\n}',
                    },
                ],
                "solution": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def pretty_json(data):\n"
                    "    return json.dumps(data, indent=2, ensure_ascii=False)\n"
                ),
            },
            {
                "id": "l35t4",
                "title": "Кругосветка данных",
                "statement": (
                    "Проверим, что данные не теряются при упаковке: реализуйте\n"
                    "функцию `roundtrip(data)`, которая сериализует `data` в JSON\n"
                    "и тут же разбирает обратно. Верните `True`, если результат\n"
                    "равен исходным данным, иначе `False`.\n\n"
                    "```python\n"
                    'roundtrip({"a": [1, 2]})    # True\n'
                    'roundtrip({"t": True})      # True\n'
                    "```\n\n"
                    "Функция должна работать и с битыми данными? Нет: `data` —\n"
                    "всегда корректный объект Python, сериализация не падает."
                ),
                "kind": "func",
                "target": "roundtrip",
                "xp": 30,
                "starter": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def roundtrip(data):\n"
                    "    # dumps -> loads -> сравнение с исходным\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [{"a": [1, 2]}], "expected": True},
                    {"args": [{"t": True}], "expected": True},
                    {"args": [[1, "два", None]], "expected": True},
                    {"args": [{"n": 3.5}], "expected": True},
                    {"args": [{}], "expected": True},
                ],
                "solution": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def roundtrip(data):\n"
                    "    return json.loads(json.dumps(data)) == data\n"
                ),
            },
        ],
    },
    {
        "id": "l36",
        "title": "JSON: файлы настроек и данные API",
        "intro": (
            "Настройки программы хранят в JSON-файле, а ответы API — тоже\n"
            "JSON. У модуля `json` есть файловые версии команд:\n\n"
            "```python\n"
            "import json\n"
            "\n"
            'with open("config.json", "w", encoding="utf-8") as f:\n'
            "    json.dump(settings, f, indent=2, ensure_ascii=False)  # объект -> файл\n"
            "\n"
            'with open("config.json", "r", encoding="utf-8") as f:\n'
            "    settings = json.load(f)   # файл -> объект\n"
            "```\n\n"
            "Типы в JSON чуть беднее, чем в Python: есть числа, строки,\n"
            "списки, словари, `true`/`false` (в Python `True`/`False`) и\n"
            "`null` (в Python `None`). Кортежи JSON превращает в списки:\n"
            "`json.loads(json.dumps((1, 2))) == [1, 2]`.\n\n"
            "Разберём и соберём типичные данные API — записи журнала и\n"
            "опросы. Файлы опять не нужны: данные приходят строками."
        ),
        "tasks": [
            {
                "id": "l36t1",
                "title": "Индексы по записям журнала",
                "statement": (
                    "API отдаёт журнал как список словарей. Реализуйте функцию\n"
                    "`index_records(records, key)`, которая собирает словарь:\n"
                    "значение `record[key]` -> сама запись. Записи с отсутствующим\n"
                    "ключом пропустите. Если одинаковые ключи повторяются, в\n"
                    "результате остаётся последняя запись.\n\n"
                    "```python\n"
                    "index_records([{'id': 'r1', 'msg': 'a'}, {'id': 'r2', 'msg': 'b'}], 'id')\n"
                    "# {'r1': {'id': 'r1', 'msg': 'a'}, 'r2': {'id': 'r2', 'msg': 'b'}}\n"
                    "index_records([{'msg': 'a'}], 'id')   # {} (ключа id нет)\n"
                    "```"
                ),
                "kind": "func",
                "target": "index_records",
                "xp": 30,
                "starter": (
                    "def index_records(records, key):\n"
                    "    # {record[key]: record}, без записей без ключа\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [
                            [{"id": "r1", "msg": "a"}, {"id": "r2", "msg": "b"}],
                            "id",
                        ],
                        "expected": {
                            "r1": {"id": "r1", "msg": "a"},
                            "r2": {"id": "r2", "msg": "b"},
                        },
                    },
                    {"args": [[{"msg": "a"}], "id"], "expected": {}},
                    {
                        "args": [[{"id": "r1"}, {"id": "r1", "msg": "last"}], "id"],
                        "expected": {"r1": {"id": "r1", "msg": "last"}},
                    },
                    {"args": [[], "id"], "expected": {}},
                ],
                "solution": (
                    "def index_records(records, key):\n"
                    "    result = {}\n"
                    "    for record in records:\n"
                    "        if key in record:\n"
                    "            result[record[key]] = record\n"
                    "    return result\n"
                ),
            },
            {
                "id": "l36t2",
                "title": "Извлечение полей",
                "statement": (
                    "Реализуйте функцию `pluck(records, key)`, которая возвращает\n"
                    "список значений `record[key]` по всем записям, где ключ есть\n"
                    "(порядок исходный, без дублей-записей).\n\n"
                    "```python\n"
                    "pluck([{'n': 'A', 's': 1}, {'n': 'B', 's': 2}], 'n')\n"
                    "# ['A', 'B']\n"
                    "pluck([{'n': 'A'}, {}], 'n')   # ['A']\n"
                    "```"
                ),
                "kind": "func",
                "target": "pluck",
                "xp": 20,
                "starter": (
                    "def pluck(records, key):\n    # список значений record[key]\n    pass\n"
                ),
                "tests": [
                    {
                        "args": [[{"n": "A", "s": 1}, {"n": "B", "s": 2}], "n"],
                        "expected": ["A", "B"],
                    },
                    {"args": [[{"n": "A"}, {}], "n"], "expected": ["A"]},
                    {"args": [[], "n"], "expected": []},
                    {
                        "args": [[{"s": 1}], "n"],
                        "expected": [],
                    },
                ],
                "solution": (
                    "def pluck(records, key):\n"
                    "    return [record[key] for record in records if key in record]\n"
                ),
            },
            {
                "id": "l36t3",
                "title": "Средняя оценка из ответа API",
                "statement": (
                    "Сервер прислал JSON-строку со списком оценок. Реализуйте\n"
                    "функцию `average_score(text)`, которая разбирает строку\n"
                    '(`json.loads`), берёт поле `"scores"` и возвращает среднее\n'
                    "арифметическое, округлённое до 2 знаков (`round`). Список\n"
                    "пуст или строка битая — верните `0.0` (ловите `ValueError` и\n"
                    "проверяйте пустоту).\n\n"
                    "```python\n"
                    "average_score('{\"scores\": [5, 4]}')     # 4.5\n"
                    "average_score('{\"scores\": [3, 3, 4]}')  # 3.33\n"
                    "average_score('{\"scores\": []}')         # 0.0\n"
                    'average_score("битая")                   # 0.0\n'
                    "```"
                ),
                "kind": "func",
                "target": "average_score",
                "xp": 30,
                "starter": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def average_score(text):\n"
                    "    # среднее поля 'scores' или 0.0\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ['{"scores": [5, 4]}'], "expected": 4.5},
                    {"args": ['{"scores": [3, 3, 4]}'], "expected": 3.33},
                    {"args": ['{"scores": []}'], "expected": 0.0},
                    {"args": ["{oops}"], "expected": 0.0},
                    {"args": ['{"other": [1]}'], "expected": 0.0},
                ],
                "solution": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def average_score(text):\n"
                    "    try:\n"
                    "        data = json.loads(text)\n"
                    "    except ValueError:\n"
                    "        return 0.0\n"
                    '    scores = data.get("scores", [])\n'
                    "    if not scores:\n"
                    "        return 0.0\n"
                    "    return round(sum(scores) / len(scores), 2)\n"
                ),
            },
            {
                "id": "l36t4",
                "title": "Загрузка файла настроек",
                "statement": (
                    "Реализуйте функцию `load_config(path)`, которая читает JSON-файл\n"
                    "настроек (`json.load`) и возвращает словарь. Файл отсутствует или\n"
                    "битый — верните `None`: перехватывайте `FileNotFoundError` и\n"
                    "`ValueError` (у битого JSON поднимется именно он).\n\n"
                    "```python\n"
                    'load_config("cfg.json")      # {"theme": "ocean"}\n'
                    'load_config("empty.json")    # {} (внутри "{}")\n'
                    'load_config("no-such.json")  # None (файла нет)\n'
                    'load_config("broken.json")   # None (не JSON)\n'
                    "```\n\n"
                    "Запись настроек делается парной командой — `json.dump(settings,\n"
                    "f, indent=2, ensure_ascii=False)`; в этой задаче файлы уже\n"
                    "созданы тестами."
                ),
                "kind": "func",
                "target": "load_config",
                "xp": 30,
                "starter": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def load_config(path):\n"
                    "    # словарь из файла или None\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "setup_write": ["cfg.json", '{"theme": "ocean", "level": 3}'],
                        "args": ["cfg.json"],
                        "expected": {"theme": "ocean", "level": 3},
                    },
                    {"setup_write": ["empty.json", "{}"], "args": ["empty.json"], "expected": {}},
                    {"args": ["no-such.json"], "expected": None},
                    {
                        "setup_write": ["broken.json", "{oops"],
                        "args": ["broken.json"],
                        "expected": None,
                    },
                ],
                "solution": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def load_config(path):\n"
                    "    try:\n"
                    '        with open(path, "r", encoding="utf-8") as f:\n'
                    "            return json.load(f)\n"
                    "    except (FileNotFoundError, ValueError):\n"
                    "        return None\n"
                ),
            },
        ],
    },
    {
        "id": "l37",
        "title": "CSV: таблицы и выгрузки",
        "intro": (
            "CSV («comma-separated values») — текстовый формат таблиц:\n"
            "каждая строка файла — строка таблицы, значения разделены\n"
            "запятыми. Excel, Google Sheets и почти все БД умеют его\n"
            "экспортировать. В Python — модуль `csv`:\n\n"
            "```python\n"
            "import csv\n"
            "\n"
            'with open("marks.csv", "w", encoding="utf-8", newline="") as f:\n'
            "    writer = csv.writer(f)\n"
            '    writer.writerow(["Имя", "Балл"])\n'
            '    writer.writerow(["Борис", 5])\n'
            "\n"
            'with open("marks.csv", "r", encoding="utf-8", newline="") as f:\n'
            "    for row in csv.reader(f):\n"
            "        print(row)   # ['Имя', 'Балл'], ['Борис', '5']\n"
            "```\n\n"
            'Важно: у файлов CSV открывайте `newline=""`, иначе на Windows\n'
            "между строками появятся пустые. `csv.writer` пишет списки,\n"
            "`csv.reader` читает списки строк (числа приходят строками!\n"
            "превращайте `int(row[1])`). Для таблиц с заголовком удобнее\n"
            "`csv.DictReader` — строки становятся словарями\n"
            '`{"Имя": "Борис", "Балл": "5"}`.\n\n'
            "Разберём и соберём CSV-строки: тот же модуль работает и со\n"
            "строками через `io.StringIO`."
        ),
        "tasks": [
            {
                "id": "l37t1",
                "title": "Сборка CSV-строки",
                "statement": (
                    "Реализуйте функцию `to_csv_row(cells)`, которая собирает одну\n"
                    "строку CSV: значения через запятую, и возвращает её с\n"
                    "переводом строки в конце. Значения превращайте в строки\n"
                    "(`str`).\n\n"
                    "```python\n"
                    'to_csv_row(["Имя", "Балл"])   # \'Имя,Балл\\n\'\n'
                    "to_csv_row([\"Даша\", 5])        # 'Даша,5\\n'\n"
                    "to_csv_row([])                # '\\n'\n"
                    "```"
                ),
                "kind": "func",
                "target": "to_csv_row",
                "xp": 20,
                "starter": ("def to_csv_row(cells):\n    # 'значение,значение\\n'\n    pass\n"),
                "tests": [
                    {"args": [["Имя", "Балл"]], "expected": "Имя,Балл\n"},
                    {"args": [["Даша", 5]], "expected": "Даша,5\n"},
                    {"args": [[]], "expected": "\n"},
                ],
                "solution": (
                    "def to_csv_row(cells):\n"
                    '    return ",".join(str(cell) for cell in cells) + "\\n"\n'
                ),
            },
            {
                "id": "l37t2",
                "title": "Разбор CSV-строки",
                "statement": (
                    "Реализуйте функцию `parse_csv_line(line)`, которая разбирает\n"
                    "одну строку CSV (без перевода строки в конце) в список\n"
                    "значений. Разделитель — запятая; значения обрезайте пробелами\n"
                    "по краям (`strip`).\n\n"
                    "```python\n"
                    "parse_csv_line(\"Имя,Балл\")      # ['Имя', 'Балл']\n"
                    "parse_csv_line(\"Илья , 5\")       # ['Илья', '5']\n"
                    "parse_csv_line(\"\")              # ['']\n"
                    "```\n\n"
                    "Пустая строка даёт список из одного пустого значения —\n"
                    'так работает `"".split(",")`.'
                ),
                "kind": "func",
                "target": "parse_csv_line",
                "xp": 20,
                "starter": (
                    "def parse_csv_line(line):\n    # список значений строки CSV\n    pass\n"
                ),
                "tests": [
                    {"args": ["Имя,Балл"], "expected": ["Имя", "Балл"]},
                    {"args": ["Илья , 5"], "expected": ["Илья", "5"]},
                    {"args": [""], "expected": [""]},
                    {"args": ["a,b,c"], "expected": ["a", "b", "c"]},
                ],
                "solution": (
                    "def parse_csv_line(line):\n"
                    '    return [cell.strip() for cell in line.split(",")]\n'
                ),
            },
            {
                "id": "l37t3",
                "title": "Таблица в словари",
                "statement": (
                    "CSV-таблица приходит двумя строками: заголовок и строки\n"
                    "данных. Реализуйте функцию `csv_to_dicts(header, rows)`,\n"
                    "которая собирает список словарей: `header[i]` — ключ,\n"
                    "`row[i]` — значение. Если в строке меньше значений, чем в\n"
                    "заголовке, недостающие ключи получают `None` (используйте\n"
                    "`dict.zip`-подобный подход: `dict(zip(header, row))` кладёт\n"
                    "только пары, где есть оба — добор недостающих сделайте сами).\n\n"
                    "```python\n"
                    "csv_to_dicts(['n', 's'], [['A', '1'], ['B']])\n"
                    "# [{'n': 'A', 's': '1'}, {'n': 'B', 's': None}]\n"
                    "```"
                ),
                "kind": "func",
                "target": "csv_to_dicts",
                "xp": 30,
                "starter": (
                    "def csv_to_dicts(header, rows):\n"
                    "    # [{'заголовок': 'значение'}], недостающее — None\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [["n", "s"], [["A", "1"], ["B"]]],
                        "expected": [{"n": "A", "s": "1"}, {"n": "B", "s": None}],
                    },
                    {
                        "args": [["n"], [["A", "x"]]],
                        "expected": [{"n": "A"}],
                    },
                    {"args": [["n", "s"], []], "expected": []},
                ],
                "solution": (
                    "def csv_to_dicts(header, rows):\n"
                    "    result = []\n"
                    "    for row in rows:\n"
                    "        record = dict(zip(header, row))\n"
                    "        for name in header:\n"
                    "            record.setdefault(name, None)\n"
                    "        result.append(record)\n"
                    "    return result\n"
                ),
            },
            {
                "id": "l37t4",
                "title": "Сумма столбца",
                "statement": (
                    "Реализуйте функцию `column_sum(rows, index)`, которая\n"
                    "возвращает сумму чисел в столбце `index`. Значения приходят\n"
                    "строками — превращайте в числа (`float`); пустое значение —\n"
                    'пропустите; нечисловое (`"н/д"`) — тоже пропустите (ловите\n'
                    "`ValueError`).\n\n"
                    "```python\n"
                    'column_sum([["Даша", "5"], ["Гриша", "4"]], 1)   # 9.0\n'
                    'column_sum([["Даша", "5"], ["Гриша", "н/д"]], 1) # 5.0\n'
                    "column_sum([], 0)                              # 0.0\n"
                    "```"
                ),
                "kind": "func",
                "target": "column_sum",
                "xp": 30,
                "starter": (
                    "def column_sum(rows, index):\n"
                    "    # сумма чисел столбца; пустые и 'н/д' пропускаем\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[["Даша", "5"], ["Гриша", "4"]], 1],
                        "expected": 9.0,
                    },
                    {
                        "args": [[["Даша", "5"], ["Гриша", "н/д"]], 1],
                        "expected": 5.0,
                    },
                    {
                        "args": [[["Даша", ""], ["Гриша", "2.5"]], 1],
                        "expected": 2.5,
                    },
                    {"args": [[], 0], "expected": 0.0},
                ],
                "solution": (
                    "def column_sum(rows, index):\n"
                    "    total = 0.0\n"
                    "    for row in rows:\n"
                    "        if index >= len(row):\n"
                    "            continue\n"
                    "        value = row[index]\n"
                    "        if not value.strip():\n"
                    "            continue\n"
                    "        try:\n"
                    "            total += float(value)\n"
                    "        except ValueError:\n"
                    "            continue\n"
                    "    return total\n"
                ),
            },
        ],
    },
]

__all__ = ["LESSONS_35_37"]
