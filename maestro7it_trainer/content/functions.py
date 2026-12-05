"""Уроки 16-21: функции, аргументы, лямбда, модули, ошибки, файлы.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

LESSONS_16_21 = [
    {
        "id": "l16",
        "title": "Функции",
        "intro": (
            "Функция — блок кода с именем, который можно вызывать многократно.\n"
            "Команда `return` возвращает результат:\n\n"
            "```python\n"
            "def double(x):\n"
            "    return x * 2\n"
            "\n"
            "print(double(5))  # 10\n"
            "```\n\n"
            "В задачах этого урока автотесты сами вызывают вашу функцию —\n"
            "команду `print` внутри писать не нужно."
        ),
        "tasks": [
            {
                "id": "l16t1",
                "title": "Функция приветствия",
                "statement": (
                    "Реализуйте функцию `greet(name)`, которая возвращает строку\n"
                    "приветствия:\n\n"
                    "```python\n"
                    "greet(\"Макс\")   # \"Привет, Макс!\"\n"
                    "greet(\"Анна\")   # \"Привет, Анна!\"\n"
                    "```"
                ),
                "kind": "func",
                "target": "greet",
                "xp": 20,
                "starter": (
                    "def greet(name):\n"
                    "    # верните строку вида: Привет, <имя>!\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["Макс"], "expected": "Привет, Макс!"},
                    {"args": ["Анна"], "expected": "Привет, Анна!"},
                ],
                "solution": (
                    "def greet(name):\n"
                    "    return f\"Привет, {name}!\"\n"
                ),
            },
            {
                "id": "l16t2",
                "title": "Площадь прямоугольника",
                "statement": (
                    "Реализуйте функцию `area(width, height)`, которая возвращает\n"
                    "площадь прямоугольника.\n\n"
                    "```python\n"
                    "area(3, 4)   # 12\n"
                    "area(5, 5)   # 25\n"
                    "```"
                ),
                "kind": "func",
                "target": "area",
                "xp": 20,
                "starter": (
                    "def area(width, height):\n"
                    "    # верните произведение сторон\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [3, 4], "expected": 12},
                    {"args": [5, 5], "expected": 25},
                    {"args": [2, 10], "expected": 20},
                ],
                "solution": (
                    "def area(width, height):\n"
                    "    return width * height\n"
                ),
            },
            {
                "id": "l16t3",
                "title": "Чётное число?",
                "statement": (
                    "Реализуйте функцию `is_even(n)`, которая возвращает `True`, если\n"
                    "число чётное, и `False` — если нет.\n\n"
                    "```python\n"
                    "is_even(4)  # True\n"
                    "is_even(7)  # False\n"
                    "```"
                ),
                "kind": "func",
                "target": "is_even",
                "xp": 20,
                "starter": (
                    "def is_even(n):\n"
                    "    # верните True или False\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [4], "expected": True},
                    {"args": [7], "expected": False},
                    {"args": [0], "expected": True},
                ],
                "solution": (
                    "def is_even(n):\n"
                    "    return n % 2 == 0\n"
                ),
            },
        ],
    },
    {
        "id": "l17",
        "title": "Аргументы и return",
        "intro": (
            "Аргументу можно задать значение по умолчанию — тогда при вызове\n"
            "его можно не передавать:\n\n"
            "```python\n"
            "def power(n, p=2):\n"
            "    return n ** p\n"
            "\n"
            "power(3)      # 9\n"
            "power(3, 3)   # 27\n"
            "```\n\n"
            "Функция без `return` возвращает `None`. Хорошая функция решает\n"
            "одну задачу и возвращает результат через `return`."
        ),
        "tasks": [
            {
                "id": "l17t1",
                "title": "Степень по умолчанию",
                "statement": (
                    "Реализуйте функцию `power(n, p=2)`, которая возвращает `n`\n"
                    "в степени `p`. Если степень не передана — возводим в квадрат.\n\n"
                    "```python\n"
                    "power(3)      # 9\n"
                    "power(3, 3)   # 27\n"
                    "```"
                ),
                "kind": "func",
                "target": "power",
                "xp": 30,
                "starter": (
                    "def power(n, p=2):\n"
                    "    # верните n в степени p\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [3], "expected": 9},
                    {"args": [3, 3], "expected": 27},
                    {"args": [5], "expected": 25},
                ],
                "solution": (
                    "def power(n, p=2):\n"
                    "    return n ** p\n"
                ),
            },
            {
                "id": "l17t2",
                "title": "Средний балл",
                "statement": (
                    "Реализуйте функцию `average(grades)`, которая возвращает среднее\n"
                    "арифметическое чисел списка. Для пустого списка верните `0`.\n\n"
                    "```python\n"
                    "average([5, 4, 5])  # 4.666...\n"
                    "average([])         # 0\n"
                    "```"
                ),
                "kind": "func",
                "target": "average",
                "xp": 30,
                "starter": (
                    "def average(grades):\n"
                    "    # не забудьте случай пустого списка\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[5, 4, 5]], "expected": 4.666666666666667},
                    {"args": [[4]], "expected": 4.0},
                    {"args": [[]], "expected": 0},
                ],
                "solution": (
                    "def average(grades):\n"
                    "    if not grades:\n"
                    "        return 0\n"
                    "    return sum(grades) / len(grades)\n"
                ),
            },
            {
                "id": "l17t3",
                "title": "Наибольшее без max",
                "statement": (
                    "Реализуйте функцию `biggest(nums)`, которая возвращает наибольшее\n"
                    "число списка **без использования** встроенной функции `max`.\n"
                    "Для пустого списка верните `None`.\n\n"
                    "```python\n"
                    "biggest([3, 9, 5])  # 9\n"
                    "biggest([])         # None\n"
                    "```"
                ),
                "kind": "func",
                "target": "biggest",
                "xp": 30,
                "starter": (
                    "def biggest(nums):\n"
                    "    # переберите список в цикле\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[3, 9, 5]], "expected": 9},
                    {"args": [[-1, -7]], "expected": -1},
                    {"args": [[]], "expected": None},
                ],
                "solution": (
                    "def biggest(nums):\n"
                    "    if not nums:\n"
                    "        return None\n"
                    "    best = nums[0]\n"
                    "    for x in nums:\n"
                    "        if x > best:\n"
                    "            best = x\n"
                    "    return best\n"
                ),
            },
        ],
    },
    {
        "id": "l18",
        "title": "Лямбда и генераторы списков",
        "intro": (
            "Лямбда — короткая функция в одну строку. Её часто передают в\n"
            "`sorted` как параметр `key`:\n\n"
            "```python\n"
            "words = [\"bb\", \"a\", \"ccc\"]\n"
            "print(sorted(words, key=len))  # ['a', 'bb', 'ccc']\n"
            "```\n\n"
            "Генератор списка создаёт новый список из элементов другого:\n\n"
            "```python\n"
            "squares = [x ** 2 for x in range(3)]  # [0, 1, 4]\n"
            "```"
        ),
        "tasks": [
            {
                "id": "l18t1",
                "title": "Сортировка по длине",
                "statement": (
                    "Реализуйте функцию `sort_by_len(words)`, которая возвращает новый\n"
                    "список слов от короткого к длинному. Слова одинаковой длины\n"
                    "остаются в исходном порядке.\n\n"
                    "```python\n"
                    "sort_by_len([\"js\", \"python\", \"c\", \"go\"])\n"
                    "# ['c', 'js', 'go', 'python']\n"
                    "```"
                ),
                "kind": "func",
                "target": "sort_by_len",
                "xp": 30,
                "starter": (
                    "def sort_by_len(words):\n"
                    "    # используйте sorted с key=len\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [["js", "python", "c", "go"]],
                        "expected": ["c", "js", "go", "python"],
                    },
                    {"args": [["abc", "de"]], "expected": ["de", "abc"]},
                ],
                "solution": (
                    "def sort_by_len(words):\n"
                    "    return sorted(words, key=len)\n"
                ),
            },
            {
                "id": "l18t2",
                "title": "Квадраты чисел",
                "statement": (
                    "Реализуйте функцию `squares(nums)`, которая возвращает список\n"
                    "квадратов чисел исходного списка.\n\n"
                    "```python\n"
                    "squares([1, 2, 3])  # [1, 4, 9]\n"
                    "squares([])         # []\n"
                    "```"
                ),
                "kind": "func",
                "target": "squares",
                "xp": 20,
                "starter": (
                    "def squares(nums):\n"
                    "    # используйте генератор списка\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[1, 2, 3]], "expected": [1, 4, 9]},
                    {"args": [[]], "expected": []},
                    {"args": [[-2, 5]], "expected": [4, 25]},
                ],
                "solution": (
                    "def squares(nums):\n"
                    "    return [x ** 2 for x in nums]\n"
                ),
            },
            {
                "id": "l18t3",
                "title": "Длинные слова",
                "statement": (
                    "Реализуйте функцию `long_words(words, n)`, которая возвращает\n"
                    "список слов, длина которых **строго больше** `n`. Порядок\n"
                    "сохраняется.\n\n"
                    "```python\n"
                    "long_words([\"py\", \"code\", \"маэстро\"], 3)\n"
                    "# ['code', 'маэстро']\n"
                    "```"
                ),
                "kind": "func",
                "target": "long_words",
                "xp": 30,
                "starter": (
                    "def long_words(words, n):\n"
                    "    # отфильтруйте слова с условием\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [["py", "code", "маэстро"], 3],
                        "expected": ["code", "маэстро"],
                    },
                    {"args": [["a"], 0], "expected": ["a"]},
                    {"args": [[], 1], "expected": []},
                ],
                "solution": (
                    "def long_words(words, n):\n"
                    "    return [w for w in words if len(w) > n]\n"
                ),
            },
        ],
    },
    {
        "id": "l19",
        "title": "Модули и import",
        "intro": (
            "Модуль — библиотека готовых функций. Подключается командой `import`:\n\n"
            "```python\n"
            "import math\n"
            "print(math.sqrt(9))  # 3.0\n"
            "print(math.pi)       # 3.14159...\n"
            "```\n\n"
            "Модуль `random` умеет генерировать случайные числа. Функция\n"
            "`random.seed(n)` включает режим «предсказуемой случайности»: после\n"
            "него `random.randint(a, b)` всегда даёт одно и то же число для\n"
            "одинакового `n` — удобно для тестов."
        ),
        "tasks": [
            {
                "id": "l19t1",
                "title": "Гипотенуза",
                "statement": (
                    "Реализуйте функцию `hypotenuse(a, b)`, которая возвращает длину\n"
                    "гипотенузы по теореме Пифагора. Используйте `math.sqrt`.\n\n"
                    "```python\n"
                    "hypotenuse(3, 4)  # 5.0\n"
                    "```"
                ),
                "kind": "func",
                "target": "hypotenuse",
                "xp": 30,
                "starter": (
                    "import math\n"
                    "\n"
                    "\n"
                    "def hypotenuse(a, b):\n"
                    "    # возведите в квадрат, сложите и извлеките корень\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [3, 4], "expected": 5.0},
                    {"args": [6, 8], "expected": 10.0},
                    {"args": [1, 1], "expected": 1.4142135623730951},
                ],
                "solution": (
                    "import math\n"
                    "\n"
                    "\n"
                    "def hypotenuse(a, b):\n"
                    "    return math.sqrt(a ** 2 + b ** 2)\n"
                ),
            },
            {
                "id": "l19t2",
                "title": "Площадь круга",
                "statement": (
                    "Реализуйте функцию `circle_area(r)`, которая возвращает площадь\n"
                    "круга радиуса `r` по формуле `pi * r ** 2`. Используйте `math.pi`.\n\n"
                    "```python\n"
                    "circle_area(1)  # 3.14159...\n"
                    "```"
                ),
                "kind": "func",
                "target": "circle_area",
                "xp": 30,
                "starter": (
                    "import math\n"
                    "\n"
                    "\n"
                    "def circle_area(r):\n"
                    "    # умножьте pi на r в квадрате\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [1], "expected": 3.141592653589793},
                    {"args": [2], "expected": 12.566370614359172},
                    {"args": [0], "expected": 0.0},
                ],
                "solution": (
                    "import math\n"
                    "\n"
                    "\n"
                    "def circle_area(r):\n"
                    "    return math.pi * r ** 2\n"
                ),
            },
            {
                "id": "l19t3",
                "title": "Предсказуемый кубик",
                "statement": (
                    "Реализуйте функцию `roll(seed)`, которая «бросает кубик»:\n"
                    "сначала задаёт зерно через `random.seed(seed)`, затем возвращает\n"
                    "`random.randint(1, 6)`.\n\n"
                    "```python\n"
                    "roll(1)  # 2 — всегда одно и то же\n"
                    "```"
                ),
                "kind": "func",
                "target": "roll",
                "xp": 30,
                "starter": (
                    "import random\n"
                    "\n"
                    "\n"
                    "def roll(seed):\n"
                    "    # задайте seed и верните randint(1, 6)\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [1], "expected": 2},
                    {"args": [42], "expected": 6},
                    {"args": [7], "expected": 3},
                ],
                "solution": (
                    "import random\n"
                    "\n"
                    "\n"
                    "def roll(seed):\n"
                    "    random.seed(seed)\n"
                    "    return random.randint(1, 6)\n"
                ),
            },
        ],
    },
    {
        "id": "l20",
        "title": "Обработка ошибок: try / except",
        "intro": (
            "Ошибки во время выполнения можно перехватывать, чтобы программа\n"
            "не падала:\n\n"
            "```python\n"
            "try:\n"
            "    x = 10 / 0\n"
            "except ZeroDivisionError:\n"
            "    print(\"На ноль делить нельзя\")\n"
            "```\n\n"
            "Типичные ошибки: `ZeroDivisionError` — деление на ноль,\n"
            "`ValueError` — неверное значение, `IndexError` — индекс вне списка,\n"
            "`FileNotFoundError` — файл не найден."
        ),
        "tasks": [
            {
                "id": "l20t1",
                "title": "Безопасное деление",
                "statement": (
                    "Реализуйте функцию `safe_divide(a, b)`, которая возвращает\n"
                    "`a / b`, а при делении на ноль возвращает `None` (не падая).\n\n"
                    "```python\n"
                    "safe_divide(10, 2)  # 5.0\n"
                    "safe_divide(1, 0)   # None\n"
                    "```"
                ),
                "kind": "func",
                "target": "safe_divide",
                "xp": 30,
                "starter": (
                    "def safe_divide(a, b):\n"
                    "    # перехватите ZeroDivisionError\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [10, 2], "expected": 5.0},
                    {"args": [1, 0], "expected": None},
                    {"args": [-9, 3], "expected": -3.0},
                ],
                "solution": (
                    "def safe_divide(a, b):\n"
                    "    try:\n"
                    "        return a / b\n"
                    "    except ZeroDivisionError:\n"
                    "        return None\n"
                ),
            },
            {
                "id": "l20t2",
                "title": "Строка в число",
                "statement": (
                    "Реализуйте функцию `to_int(text)`, которая возвращает число из\n"
                    "строки, а для текста, который нельзя превратить в целое число,\n"
                    "возвращает `None`.\n\n"
                    "```python\n"
                    "to_int(\"42\")    # 42\n"
                    "to_int(\"abc\")   # None\n"
                    "to_int(\"3.14\")  # None\n"
                    "```"
                ),
                "kind": "func",
                "target": "to_int",
                "xp": 30,
                "starter": (
                    "def to_int(text):\n"
                    "    # перехватите ValueError\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["42"], "expected": 42},
                    {"args": ["abc"], "expected": None},
                    {"args": ["3.14"], "expected": None},
                ],
                "solution": (
                    "def to_int(text):\n"
                    "    try:\n"
                    "        return int(text)\n"
                    "    except ValueError:\n"
                    "        return None\n"
                ),
            },
            {
                "id": "l20t3",
                "title": "Достаём по индексу",
                "statement": (
                    "Реализуйте функцию `get_item(items, index)`, которая возвращает\n"
                    "элемент списка по индексу, а для неверного индекса возвращает\n"
                    "`None`.\n\n"
                    "```python\n"
                    "get_item([1, 2, 3], 1)   # 2\n"
                    "get_item([1, 2, 3], 10)  # None\n"
                    "```"
                ),
                "kind": "func",
                "target": "get_item",
                "xp": 30,
                "starter": (
                    "def get_item(items, index):\n"
                    "    # перехватите IndexError\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[1, 2, 3], 1], "expected": 2},
                    {"args": [[1, 2, 3], 10], "expected": None},
                    {"args": [[], 0], "expected": None},
                ],
                "solution": (
                    "def get_item(items, index):\n"
                    "    try:\n"
                    "        return items[index]\n"
                    "    except IndexError:\n"
                    "        return None\n"
                ),
            },
        ],
    },
    {
        "id": "l21",
        "title": "Файлы",
        "intro": (
            "Работа с файлом строится вокруг команды `open`. Конструкция `with`\n"
            "закрывает файл автоматически:\n\n"
            "```python\n"
            "with open(\"notes.txt\", \"w\", encoding=\"utf-8\") as f:\n"
            "    f.write(\"первая строка\\n\")\n"
            "\n"
            "with open(\"notes.txt\", \"r\", encoding=\"utf-8\") as f:\n"
            "    content = f.read()\n"
            "```\n\n"
            "Режимы: `\"w\"` — записать (с нуля), `\"r\"` — прочитать, `\"a\"` —\n"
            "дописать в конец. Всегда указывайте `encoding=\"utf-8\"` — так\n"
            "русский текст будет корректным на любом компьютере."
        ),
        "tasks": [
            {
                "id": "l21t1",
                "title": "Записная книжка",
                "statement": (
                    "Реализуйте функцию `save_notes(path, lines)`, которая записывает\n"
                    "список строк в файл (каждая строка — с новой строки, то есть\n"
                    "с символом `\\n` в конце), а затем возвращает содержимое файла\n"
                    "строкой.\n\n"
                    "```python\n"
                    "save_notes(\"notes.txt\", [\"первая\", \"вторая\"])\n"
                    "# 'первая\\nвторая\\n'\n"
                    "save_notes(\"empty.txt\", [])\n"
                    "# ''\n"
                    "```"
                ),
                "kind": "func",
                "target": "save_notes",
                "xp": 30,
                "starter": (
                    "def save_notes(path, lines):\n"
                    "    # запишите строки в файл и верните содержимое\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": ["notes.txt", ["первая", "вторая"]],
                        "expected": "первая\nвторая\n",
                    },
                    {"args": ["empty.txt", []], "expected": ""},
                ],
                "solution": (
                    "def save_notes(path, lines):\n"
                    "    with open(path, \"w\", encoding=\"utf-8\") as f:\n"
                    "        for line in lines:\n"
                    "            f.write(line + \"\\n\")\n"
                    "    with open(path, \"r\", encoding=\"utf-8\") as f:\n"
                    "        return f.read()\n"
                ),
            },
            {
                "id": "l21t2",
                "title": "Чтение файла",
                "statement": (
                    "Реализуйте функцию `read_all(path)`, которая возвращает содержимое\n"
                    "файла строкой, а если файла не существует — `None` (перехватите\n"
                    "`FileNotFoundError`).\n\n"
                    "```python\n"
                    "read_all(\"note.txt\")      # 'Привет\\n'\n"
                    "read_all(\"no-such.txt\")   # None\n"
                    "```\n\n"
                    "Тесты сами создадут файл `note.txt` перед проверкой."
                ),
                "kind": "func",
                "target": "read_all",
                "xp": 30,
                "starter": (
                    "def read_all(path):\n"
                    "    # перехватите FileNotFoundError\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "setup_write": ["note.txt", "Привет\n"],
                        "args": ["note.txt"],
                        "expected": "Привет\n",
                    },
                    {"args": ["no-such.txt"], "expected": None},
                ],
                "solution": (
                    "def read_all(path):\n"
                    "    try:\n"
                    "        with open(path, \"r\", encoding=\"utf-8\") as f:\n"
                    "            return f.read()\n"
                    "    except FileNotFoundError:\n"
                    "        return None\n"
                ),
            },
            {
                "id": "l21t3",
                "title": "Счётчик строк",
                "statement": (
                    "Реализуйте функцию `count_lines(path)`, которая возвращает\n"
                    "количество **непустых** строк в файле (строка непустая, если в ней\n"
                    "есть символы, отличные от пробелов). Если файла нет — верните `0`.\n\n"
                    "```python\n"
                    "count_lines(\"data.txt\")    # 3\n"
                    "count_lines(\"empty.txt\")   # 0\n"
                    "count_lines(\"no-such.txt\") # 0\n"
                    "```"
                ),
                "kind": "func",
                "target": "count_lines",
                "xp": 40,
                "starter": (
                    "def count_lines(path):\n"
                    "    # учтите и пустые строки, и отсутствие файла\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "setup_write": ["data.txt", "a\nb\nc\n"],
                        "args": ["data.txt"],
                        "expected": 3,
                    },
                    {
                        "setup_write": ["empty.txt", "\n \n\n"],
                        "args": ["empty.txt"],
                        "expected": 0,
                    },
                    {"args": ["no-such.txt"], "expected": 0},
                ],
                "solution": (
                    "def count_lines(path):\n"
                    "    try:\n"
                    "        with open(path, \"r\", encoding=\"utf-8\") as f:\n"
                    "            return len(\n"
                    "                [l for l in f.read().splitlines() if l.strip()]\n"
                    "            )\n"
                    "    except FileNotFoundError:\n"
                    "        return 0\n"
                ),
            },
        ],
    },
]
