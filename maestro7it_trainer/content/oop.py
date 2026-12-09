"""Уроки 22-25: классы, наследование, комбинированные задачи, итоговый проект.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

LESSONS_22_25 = [
    {
        "id": "l22",
        "title": "Классы и объекты",
        "intro": (
            "Класс — это шаблон, по которому создаются объекты. Внутри класса\n"
            "описывают метод `__init__` (что происходит при создании объекта)\n"
            "и обычные методы. Первый параметр каждого метода — `self`, это\n"
            "сам объект:\n\n"
            "```python\n"
            "class Counter:\n"
            "    def __init__(self, start):\n"
            "        self.value = start\n"
            "\n"
            "    def increment(self):\n"
            "        self.value += 1\n"
            "        return self.value\n"
            "\n"
            "c = Counter(5)\n"
            "print(c.increment())  # 6\n"
            "```\n\n"
            "Автотесты сами создают объекты и вызывают методы."
        ),
        "tasks": [
            {
                "id": "l22t1",
                "title": "Класс Собака",
                "statement": (
                    "Создайте класс `Dog`:\n\n"
                    "- `__init__` принимает имя и сохраняет его в атрибут `name`;\n"
                    "- метод `bark()` возвращает строку вида\n"
                    "  `Гав! Меня зовут Рекс`.\n\n"
                    "```python\n"
                    'dog = Dog("Рекс")\n'
                    "dog.bark()  # 'Гав! Меня зовут Рекс'\n"
                    "```"
                ),
                "kind": "func",
                "target": "Dog",
                "xp": 30,
                "starter": (
                    "class Dog:\n"
                    "    def __init__(self, name):\n"
                    "        # сохраните имя в атрибуте\n"
                    "        pass\n"
                    "\n"
                    "    def bark(self):\n"
                    "        # верните строку лая\n"
                    "        pass\n"
                ),
                "tests": [
                    {
                        "construct": ["Рекс"],
                        "method": "bark",
                        "args": [],
                        "expected": "Гав! Меня зовут Рекс",
                    },
                    {
                        "construct": ["Джек"],
                        "method": "bark",
                        "args": [],
                        "expected": "Гав! Меня зовут Джек",
                    },
                ],
                "solution": (
                    "class Dog:\n"
                    "    def __init__(self, name):\n"
                    "        self.name = name\n"
                    "\n"
                    "    def bark(self):\n"
                    '        return f"Гав! Меня зовут {self.name}"\n'
                ),
            },
            {
                "id": "l22t2",
                "title": "Счётчик",
                "statement": (
                    "Создайте класс `Counter`:\n\n"
                    "- `__init__` принимает стартовое значение и сохраняет его\n"
                    "  в атрибут `value`;\n"
                    "- метод `increment()` увеличивает `value` на 1 и возвращает\n"
                    "  новое значение.\n\n"
                    "```python\n"
                    "c = Counter(5)\n"
                    "c.increment()  # 6\n"
                    "```"
                ),
                "kind": "func",
                "target": "Counter",
                "xp": 30,
                "starter": (
                    "class Counter:\n"
                    "    def __init__(self, start):\n"
                    "        # сохраните стартовое значение\n"
                    "        pass\n"
                    "\n"
                    "    def increment(self):\n"
                    "        # увеличьте value и верните его\n"
                    "        pass\n"
                ),
                "tests": [
                    {"construct": [5], "method": "increment", "args": [], "expected": 6},
                    {"construct": [0], "method": "increment", "args": [], "expected": 1},
                ],
                "solution": (
                    "class Counter:\n"
                    "    def __init__(self, start):\n"
                    "        self.value = start\n"
                    "\n"
                    "    def increment(self):\n"
                    "        self.value += 1\n"
                    "        return self.value\n"
                ),
            },
            {
                "id": "l22t3",
                "title": "Прямоугольник",
                "statement": (
                    "Создайте класс `Rect` (прямоугольник):\n\n"
                    "- `__init__` принимает стороны `width` и `height`;\n"
                    "- метод `area()` возвращает площадь;\n"
                    "- метод `perimeter()` возвращает периметр.\n\n"
                    "```python\n"
                    "r = Rect(3, 4)\n"
                    "r.area()       # 12\n"
                    "r.perimeter()  # 14\n"
                    "```"
                ),
                "kind": "func",
                "target": "Rect",
                "xp": 30,
                "starter": (
                    "class Rect:\n"
                    "    def __init__(self, width, height):\n"
                    "        # сохраните стороны\n"
                    "        pass\n"
                    "\n"
                    "    def area(self):\n"
                    "        pass\n"
                    "\n"
                    "    def perimeter(self):\n"
                    "        pass\n"
                ),
                "tests": [
                    {"construct": [3, 4], "method": "area", "args": [], "expected": 12},
                    {"construct": [3, 4], "method": "perimeter", "args": [], "expected": 14},
                    {"construct": [5, 5], "method": "area", "args": [], "expected": 25},
                ],
                "solution": (
                    "class Rect:\n"
                    "    def __init__(self, width, height):\n"
                    "        self.width = width\n"
                    "        self.height = height\n"
                    "\n"
                    "    def area(self):\n"
                    "        return self.width * self.height\n"
                    "\n"
                    "    def perimeter(self):\n"
                    "        return 2 * (self.width + self.height)\n"
                ),
            },
        ],
    },
    {
        "id": "l23",
        "title": "Наследование и __str__",
        "intro": (
            "Наследование позволяет создать класс на основе другого: дочерний\n"
            "класс получает все методы родителя и может их переопределять:\n\n"
            "```python\n"
            "class Animal:\n"
            "    def speak(self):\n"
            '        return "..."\n'
            "\n"
            "class Dog(Animal):\n"
            "    def speak(self):  # переопределяем метод\n"
            '        return "Гав"\n'
            "```\n\n"
            "Метод `__str__` задаёт, как объект превращается в строку:\n"
            "`print(obj)` вызовет именно его."
        ),
        "tasks": [
            {
                "id": "l23t1",
                "title": "Животные",
                "statement": (
                    "Создайте два класса:\n\n"
                    '- `Animal` с методом `speak()`, возвращающим строку `"..."`,\n'
                    "  и методом `info()`, возвращающим строку `Я животное`;\n"
                    "- `Dog`, наследующий от `Animal`, у которого `speak()` возвращает\n"
                    "  `Гав` (а `info()` достаётся по наследству).\n\n"
                    "```python\n"
                    "Dog().speak()  # 'Гав'\n"
                    "Dog().info()   # 'Я животное'\n"
                    "```"
                ),
                "kind": "func",
                "target": "Dog",
                "xp": 40,
                "starter": (
                    "class Animal:\n"
                    "    def speak(self):\n"
                    "        pass\n"
                    "\n"
                    "    def info(self):\n"
                    "        pass\n"
                    "\n"
                    "\n"
                    "class Dog(Animal):\n"
                    "    # переопределите speak\n"
                    "    pass\n"
                ),
                "tests": [
                    {"construct": [], "method": "speak", "args": [], "expected": "Гав"},
                    {"construct": [], "method": "info", "args": [], "expected": "Я животное"},
                ],
                "solution": (
                    "class Animal:\n"
                    "    def speak(self):\n"
                    '        return "..."\n'
                    "\n"
                    "    def info(self):\n"
                    '        return "Я животное"\n'
                    "\n"
                    "\n"
                    "class Dog(Animal):\n"
                    "    def speak(self):\n"
                    '        return "Гав"\n'
                ),
            },
            {
                "id": "l23t2",
                "title": "Банковский счёт",
                "statement": (
                    "Создайте класс `Account`:\n\n"
                    "- `__init__` принимает начальный баланс `balance`;\n"
                    "- метод `deposit(amount)` добавляет сумму к балансу и возвращает\n"
                    "  новый баланс;\n"
                    "- метод `withdraw(amount)` снимает сумму, если денег хватает\n"
                    "  (возвращает `True`), иначе ничего не меняет и возвращает `False`.\n\n"
                    "```python\n"
                    "acc = Account(100)\n"
                    "acc.deposit(50)    # 150\n"
                    "acc.withdraw(150)  # False\n"
                    "```"
                ),
                "kind": "func",
                "target": "Account",
                "xp": 40,
                "starter": (
                    "class Account:\n"
                    "    def __init__(self, balance):\n"
                    "        # сохраните баланс\n"
                    "        pass\n"
                    "\n"
                    "    def deposit(self, amount):\n"
                    "        pass\n"
                    "\n"
                    "    def withdraw(self, amount):\n"
                    "        pass\n"
                ),
                "tests": [
                    {"construct": [100], "method": "deposit", "args": [50], "expected": 150},
                    {"construct": [100], "method": "withdraw", "args": [150], "expected": False},
                    {"construct": [100], "method": "withdraw", "args": [80], "expected": True},
                    {"construct": [0], "method": "withdraw", "args": [10], "expected": False},
                ],
                "solution": (
                    "class Account:\n"
                    "    def __init__(self, balance):\n"
                    "        self.balance = balance\n"
                    "\n"
                    "    def deposit(self, amount):\n"
                    "        self.balance += amount\n"
                    "        return self.balance\n"
                    "\n"
                    "    def withdraw(self, amount):\n"
                    "        if amount <= self.balance:\n"
                    "            self.balance -= amount\n"
                    "            return True\n"
                    "        return False\n"
                ),
            },
            {
                "id": "l23t3",
                "title": "Точка с __str__",
                "statement": (
                    "Создайте класс `Point`:\n\n"
                    "- `__init__` принимает координаты `x` и `y`;\n"
                    "- метод `__str__` возвращает строку вида `(3, 5)`.\n\n"
                    "```python\n"
                    "p = Point(3, 5)\n"
                    "str(p)  # '(3, 5)'\n"
                    "```"
                ),
                "kind": "func",
                "target": "Point",
                "xp": 40,
                "starter": (
                    "class Point:\n"
                    "    def __init__(self, x, y):\n"
                    "        pass\n"
                    "\n"
                    "    def __str__(self):\n"
                    "        pass\n"
                ),
                "tests": [
                    {"construct": [3, 5], "stringify": True, "expected": "(3, 5)"},
                    {"construct": [0, 0], "stringify": True, "expected": "(0, 0)"},
                ],
                "solution": (
                    "class Point:\n"
                    "    def __init__(self, x, y):\n"
                    "        self.x = x\n"
                    "        self.y = y\n"
                    "\n"
                    "    def __str__(self):\n"
                    '        return f"({self.x}, {self.y})"\n'
                ),
            },
        ],
    },
    {
        "id": "l24",
        "title": "Комбинируем знания",
        "intro": (
            "Разберём три классических задачи, где работает всё, что мы прошли:\n"
            "словари, циклы, условия и списки. В реальных программах такие\n"
            "приёмы встречаются постоянно — от подсчёта статистики до обработки\n"
            "данных. Не спешите смотреть на условия — сначала попробуйте сами."
        ),
        "tasks": [
            {
                "id": "l24t1",
                "title": "Частотный словарь",
                "statement": (
                    "Реализуйте функцию `word_counts(text)`, которая возвращает словарь:\n"
                    "слово — количество вхождений. Разделитель — пробелы, регистр\n"
                    "не важен (приведите слова к нижнему регистру).\n\n"
                    "```python\n"
                    "word_counts(\"кот пёс кот\")  # {'кот': 2, 'пёс': 1}\n"
                    'word_counts("")             # {}\n'
                    "```"
                ),
                "kind": "func",
                "target": "word_counts",
                "xp": 40,
                "starter": (
                    "def word_counts(text):\n"
                    "    # разбейте текст, приведите к нижнему регистру и посчитайте\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["кот пёс кот"], "expected": {"кот": 2, "пёс": 1}},
                    {"args": [""], "expected": {}},
                    {"args": ["Py Python py"], "expected": {"py": 2, "python": 1}},
                ],
                "solution": (
                    "def word_counts(text):\n"
                    "    counts = {}\n"
                    "    for word in text.lower().split():\n"
                    "        counts[word] = counts.get(word, 0) + 1\n"
                    "    return counts\n"
                ),
            },
            {
                "id": "l24t2",
                "title": "Уникальные в порядке",
                "statement": (
                    "Реализуйте функцию `unique_in_order(items)`, которая возвращает\n"
                    "список уникальных элементов в порядке их первого появления.\n\n"
                    "```python\n"
                    "unique_in_order([1, 2, 2, 3, 1])   # [1, 2, 3]\n"
                    'unique_in_order(["a", "a", "b"])  # [\'a\', \'b\']\n'
                    "unique_in_order([])                # []\n"
                    "```"
                ),
                "kind": "func",
                "target": "unique_in_order",
                "xp": 40,
                "starter": (
                    "def unique_in_order(items):\n"
                    "    # set теряет порядок — соберите список в цикле\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[1, 2, 2, 3, 1]], "expected": [1, 2, 3]},
                    {"args": [["a", "a", "b"]], "expected": ["a", "b"]},
                    {"args": [[]], "expected": []},
                ],
                "solution": (
                    "def unique_in_order(items):\n"
                    "    seen = []\n"
                    "    for item in items:\n"
                    "        if item not in seen:\n"
                    "            seen.append(item)\n"
                    "    return seen\n"
                ),
            },
            {
                "id": "l24t3",
                "title": "FizzBuzz",
                "statement": (
                    "Реализуйте функцию `fizzbuzz(n)`, которая возвращает список строк\n"
                    'для чисел от `1` до `n`: кратные трём — `"Fizz"`, кратные пяти —\n'
                    '`"Buzz"`, кратные и трём, и пяти — `"FizzBuzz"`, остальные — число\n'
                    "в виде строки.\n\n"
                    "```python\n"
                    "fizzbuzz(5)  # ['1', '2', 'Fizz', '4', 'Buzz']\n"
                    "```"
                ),
                "kind": "func",
                "target": "fizzbuzz",
                "xp": 40,
                "starter": (
                    "def fizzbuzz(n):\n"
                    "    # проверяйте делимость на 15, затем на 3 и на 5\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [5], "expected": ["1", "2", "Fizz", "4", "Buzz"]},
                    {
                        "args": [15],
                        "expected": [
                            "1",
                            "2",
                            "Fizz",
                            "4",
                            "Buzz",
                            "Fizz",
                            "7",
                            "8",
                            "Fizz",
                            "Buzz",
                            "11",
                            "Fizz",
                            "13",
                            "14",
                            "FizzBuzz",
                        ],
                    },
                ],
                "solution": (
                    "def fizzbuzz(n):\n"
                    "    result = []\n"
                    "    for i in range(1, n + 1):\n"
                    "        if i % 15 == 0:\n"
                    '            result.append("FizzBuzz")\n'
                    "        elif i % 3 == 0:\n"
                    '            result.append("Fizz")\n'
                    "        elif i % 5 == 0:\n"
                    '            result.append("Buzz")\n'
                    "        else:\n"
                    "            result.append(str(i))\n"
                    "    return result\n"
                ),
            },
        ],
    },
    {
        "id": "l25",
        "title": "Итоговый проект: журнал класса",
        "intro": (
            'Финальный урок — мини-проект "журнал класса". В нём встречается всё:\n'
            "словари, списки, функции, средние значения и сортировка.\n\n"
            "Журнал — это словарь вида:\n\n"
            "```python\n"
            "journal = {\n"
            '    "Юлия": [5, 4, 5],\n'
            '    "Михаил": [3, 4, 3],\n'
            "}\n"
            "```\n\n"
            "Ключ — имя ученика, значение — список его оценок."
        ),
        "tasks": [
            {
                "id": "l25t1",
                "title": "Средний балл",
                "statement": (
                    "Реализуйте функцию `average_grade(grades)`, которая возвращает\n"
                    "среднее арифметическое списка оценок, **округлённое до одного\n"
                    "знака** (`round(x, 1)`).\n\n"
                    "```python\n"
                    "average_grade([5, 4, 5])  # 4.7\n"
                    "average_grade([3, 4])     # 3.5\n"
                    "```"
                ),
                "kind": "func",
                "target": "average_grade",
                "xp": 40,
                "starter": (
                    "def average_grade(grades):\n"
                    "    # посчитайте среднее и округлите до 1 знака\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[5, 4, 5]], "expected": 4.7},
                    {"args": [[3, 4]], "expected": 3.5},
                    {"args": [[5]], "expected": 5.0},
                ],
                "solution": (
                    "def average_grade(grades):\n    return round(sum(grades) / len(grades), 1)\n"
                ),
            },
            {
                "id": "l25t2",
                "title": "Лучший ученик",
                "statement": (
                    "Реализуйте функцию `best_student(journal)`, которая возвращает имя\n"
                    "ученика с наибольшим средним баллом. При равных средних верните\n"
                    "ученика, который встречается в журнале раньше.\n\n"
                    "```python\n"
                    'best_student({"Юлия": [5, 5, 4], "Михаил": [3, 3, 4]})  # \'Юлия\'\n'
                    "```"
                ),
                "kind": "func",
                "target": "best_student",
                "xp": 40,
                "starter": (
                    "def best_student(journal):\n"
                    "    # переберите журнал и сравните средние баллы\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [{"Юлия": [5, 5, 4], "Михаил": [3, 3, 4]}],
                        "expected": "Юлия",
                    },
                    {
                        "args": [{"Юлия": [4], "Михаил": [4], "Света": [3]}],
                        "expected": "Юлия",
                    },
                    {"args": [{"Ольга": [5], "Антон": [4]}], "expected": "Ольга"},
                ],
                "solution": (
                    "def best_student(journal):\n"
                    "    best_name = None\n"
                    "    best_avg = -1\n"
                    "    for name, grades in journal.items():\n"
                    "        avg = sum(grades) / len(grades)\n"
                    "        if avg > best_avg:\n"
                    "            best_avg = avg\n"
                    "            best_name = name\n"
                    "    return best_name\n"
                ),
            },
            {
                "id": "l25t3",
                "title": "Отчёт для учителя",
                "statement": (
                    "Реализуйте функцию `report(journal)`, которая возвращает список\n"
                    "строк вида `Юлия: 4.5` — по одной строке на ученика, отсортированных\n"
                    "по имени (алфавитный порядок). Средний балл округляйте до одного\n"
                    "знака.\n\n"
                    "```python\n"
                    'report({"Юлия": [5, 4], "Михаил": [3, 4]})\n'
                    "# ['Михаил: 3.5', 'Юлия: 4.5']\n"
                    "```"
                ),
                "kind": "func",
                "target": "report",
                "xp": 40,
                "starter": (
                    "def report(journal):\n"
                    "    # переберите имена в алфавитном порядке через sorted()\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [{"Юлия": [5, 4], "Михаил": [3, 4]}],
                        "expected": ["Михаил: 3.5", "Юлия: 4.5"],
                    },
                    {"args": [{"Света": [5, 5]}], "expected": ["Света: 5.0"]},
                ],
                "solution": (
                    "def report(journal):\n"
                    "    result = []\n"
                    "    for name in sorted(journal):\n"
                    "        avg = round(sum(journal[name]) / len(journal[name]), 1)\n"
                    '        result.append(f"{name}: {avg}")\n'
                    "    return result\n"
                ),
            },
        ],
    },
]
