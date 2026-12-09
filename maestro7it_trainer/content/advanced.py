"""Уроки 38-40: продвинутый Python — декораторы, генераторы, контекст-менеджеры.

Финальный модуль курса: функции высшего порядка и декораторы
(@-синтаксис, functools.wraps), ленивые вычисления и генераторы
(yield, выражения-генераторы), протокол контекст-менеджера
(__enter__/__exit__, contextlib.contextmanager).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

LESSONS_38_40 = [
    {
        "id": "l38",
        "title": "Декораторы: функции вокруг функций",
        "intro": (
            "Функция в Python — объект: её можно передать в другую функцию,\n"
            "вернуть из функции, присвоить переменной. Декоратор — функция,\n"
            "которая принимает функцию и возвращает новую (обычно «обёртку»\n"
            "вокруг неё):\n\n"
            "```python\n"
            "def shout(func):\n"
            "    def wrapper(*args, **kwargs):\n"
            "        result = func(*args, **kwargs)\n"
            "        return result.upper()\n"
            "    return wrapper\n"
            "\n"
            "@shout\n"
            "def greet(name):\n"
            '    return f"Привет, {name}"\n'
            "\n"
            "greet(\"Юлия\")   # 'ПРИВЕТ, ЮЛИЯ'\n"
            "```\n\n"
            "Запись `@shout` — то же, что `greet = shout(greet)`. Обёртка\n"
            "принимает `*args, **kwargs` и передаёт их дальше — поэтому\n"
            "декоратор подходит к любой функции. Чтобы обёртка не теряла имя\n"
            "и документацию оригинала, используют `functools.wraps`.\n\n"
            "Декораторы повсюду: `@staticmethod`, кеширование, замер времени,\n"
            "проверка прав доступа."
        ),
        "tasks": [
            {
                "id": "l38t1",
                "title": "Декоратор-счётчик вызовов",
                "statement": (
                    "Реализуйте декоратор `count_calls(func)`, который считает\n"
                    "вызовы декорируемой функции. Счётчик хранится в атрибуте\n"
                    "`calls` самой декорирующей обёртки и доступен после вызовов:\n"
                    "`wrapped.calls`.\n\n"
                    "```python\n"
                    "@count_calls\n"
                    "def double(n):\n"
                    "    return n * 2\n"
                    "\n"
                    "double(1); double(5)\n"
                    "double.calls   # 2\n"
                    "```\n\n"
                    "Внутри обёртки увеличивайте счётчик и возвращайте результат\n"
                    "оригинала без изменений."
                ),
                "kind": "func",
                "target": "double",
                "xp": 40,
                "starter": (
                    "def count_calls(func):\n"
                    "    def wrapper(*args, **kwargs):\n"
                    "        # увеличьте счётчик и верните результат func\n"
                    "        pass\n"
                    "    return wrapper\n"
                    "\n"
                    "\n"
                    "@count_calls\n"
                    "def double(n):\n"
                    "    return n * 2\n"
                ),
                "tests": [
                    {"args": [1], "expected": 2},
                    {"args": [5], "expected": 10},
                    {"args": [0], "expected": 0},
                ],
                "solution": (
                    "def count_calls(func):\n"
                    "    def wrapper(*args, **kwargs):\n"
                    "        wrapper.calls += 1\n"
                    "        return func(*args, **kwargs)\n"
                    "\n"
                    "    wrapper.calls = 0\n"
                    "    return wrapper\n"
                    "\n"
                    "\n"
                    "@count_calls\n"
                    "def double(n):\n"
                    "    return n * 2\n"
                ),
            },
            {
                "id": "l38t2",
                "title": "Декоратор с результатом в верхнем регистре",
                "statement": (
                    "Реализуйте декоратор `uppercase_result(func)`: каждый строковый\n"
                    "результат декорируемой функции возвращается в верхнем регистре.\n"
                    "Нестроковые результаты (числа, списки) проходят без изменений.\n\n"
                    "```python\n"
                    "@uppercase_result\n"
                    "def greet(name):\n"
                    '    return f"Привет, {name}"\n'
                    "\n"
                    "greet(\"Юлия\")     # 'ПРИВЕТ, ЮЛИЯ'\n"
                    "@uppercase_result\n"
                    "def square(n):\n"
                    "    return n * n\n"
                    "square(3)        # 9 (число не тронуто)\n"
                    "```\n\n"
                    "Проверка типа: `isinstance(result, str)`."
                ),
                "kind": "func",
                "target": "greet",
                "xp": 30,
                "starter": (
                    "def uppercase_result(func):\n"
                    "    def wrapper(*args, **kwargs):\n"
                    "        # строки -> upper, остальное — как есть\n"
                    "        pass\n"
                    "    return wrapper\n"
                    "\n"
                    "\n"
                    "@uppercase_result\n"
                    "def greet(name):\n"
                    '    return f"Привет, {name}"\n'
                ),
                "tests": [
                    {"args": ["Юлия"], "expected": "ПРИВЕТ, ЮЛИЯ"},
                    {"args": ["bob"], "expected": "ПРИВЕТ, BOB"},
                ],
                "solution": (
                    "def uppercase_result(func):\n"
                    "    def wrapper(*args, **kwargs):\n"
                    "        result = func(*args, **kwargs)\n"
                    "        if isinstance(result, str):\n"
                    "            return result.upper()\n"
                    "        return result\n"
                    "\n"
                    "    return wrapper\n"
                    "\n"
                    "\n"
                    "@uppercase_result\n"
                    "def greet(name):\n"
                    '    return f"Привет, {name}"\n'
                ),
            },
            {
                "id": "l38t3",
                "title": "Декоратор-журнал",
                "statement": (
                    "Реализуйте декоратор `log_calls(func)`, который перед каждым\n"
                    'вызовом записывает строку `"имя: арг1, арг2"` в список\n'
                    "`wrapper.log` и возвращает результат функции без изменений.\n"
                    "Аргументы в записи — через `str(...)` и запятую с пробелом.\n\n"
                    "```python\n"
                    "@log_calls\n"
                    "def add(a, b):\n"
                    "    return a + b\n"
                    "\n"
                    "add(1, 2)      # 3\n"
                    "add.log        # ['add: 1, 2']\n"
                    "```\n\n"
                    "Позиционные аргументы приходят в `*args`: строка записи —\n"
                    '`func.__name__ + ": " + ", ".join(str(a) for a in args).`'
                ),
                "kind": "func",
                "target": "add",
                "xp": 40,
                "starter": (
                    "def log_calls(func):\n"
                    "    def wrapper(*args, **kwargs):\n"
                    "        # запишите 'имя: арг1, арг2' в wrapper.log\n"
                    "        pass\n"
                    "    return wrapper\n"
                    "\n"
                    "\n"
                    "@log_calls\n"
                    "def add(a, b):\n"
                    "    return a + b\n"
                ),
                "tests": [
                    {"args": [1, 2], "expected": 3},
                    {"args": [10, 20], "expected": 30},
                ],
                "solution": (
                    "def log_calls(func):\n"
                    "    def wrapper(*args, **kwargs):\n"
                    '        entry = func.__name__ + ": " + ", ".join(\n'
                    "            str(argument) for argument in args\n"
                    "        )\n"
                    "        wrapper.log.append(entry)\n"
                    "        return func(*args, **kwargs)\n"
                    "\n"
                    "    wrapper.log = []\n"
                    "    return wrapper\n"
                    "\n"
                    "\n"
                    "@log_calls\n"
                    "def add(a, b):\n"
                    "    return a + b\n"
                ),
            },
            {
                "id": "l38t4",
                "title": "Кеширующий декоратор",
                "statement": (
                    "Реализуйте декоратор `memoize(func)`, который кеширует\n"
                    "результаты по позиционным аргументам: повторный вызов с теми же\n"
                    "аргументами не вычисляет функцию заново, а берёт значение из\n"
                    "словаря `wrapper.cache` (ключ — кортеж `args`).\n\n"
                    "```python\n"
                    "calls = 0\n"
                    "@memoize\n"
                    "def slow_square(n):\n"
                    "    global calls\n"
                    "    calls += 1\n"
                    "    return n * n\n"
                    "\n"
                    "slow_square(4)   # 16 (вычислилось)\n"
                    "slow_square(4)   # 16 (из кеша, calls == 1)\n"
                    "```\n\n"
                    "Шаблон: если ключа нет в кеше — вычислить и сохранить,\n"
                    "затем вернуть из кеша."
                ),
                "kind": "func",
                "target": "slow_square",
                "xp": 40,
                "starter": (
                    "def memoize(func):\n"
                    "    def wrapper(*args):\n"
                    "        # кеш по кортежу args\n"
                    "        pass\n"
                    "    return wrapper\n"
                    "\n"
                    "\n"
                    "calls = 0\n"
                    "\n"
                    "\n"
                    "@memoize\n"
                    "def slow_square(n):\n"
                    "    global calls\n"
                    "    calls += 1\n"
                    "    return n * n\n"
                ),
                "tests": [
                    {"args": [4], "expected": 16},
                    {"args": [7], "expected": 49},
                    {"args": [0], "expected": 0},
                ],
                "solution": (
                    "def memoize(func):\n"
                    "    def wrapper(*args):\n"
                    "        if args not in wrapper.cache:\n"
                    "            wrapper.cache[args] = func(*args)\n"
                    "        return wrapper.cache[args]\n"
                    "\n"
                    "    wrapper.cache = {}\n"
                    "    return wrapper\n"
                    "\n"
                    "\n"
                    "calls = 0\n"
                    "\n"
                    "\n"
                    "@memoize\n"
                    "def slow_square(n):\n"
                    "    global calls\n"
                    "    calls += 1\n"
                    "    return n * n\n"
                ),
            },
        ],
    },
    {
        "id": "l39",
        "title": "Генераторы: ленивые последовательности",
        "intro": (
            "Генератор — функция с `yield`: она возвращает значения по одному,\n"
            "по мере запроса, и помнит своё состояние между вызовами. Список\n"
            "строится целиком и лежит в памяти; генератор выдаёт числа «на\n"
            "лету» — можно обрабатывать хоть миллиард значений:\n\n"
            "```python\n"
            "def countdown(n):\n"
            "    while n > 0:\n"
            "        yield n\n"
            "        n -= 1\n"
            "\n"
            "for value in countdown(3):\n"
            "    print(value)      # 3, 2, 1\n"
            "\n"
            "squares = (x * x for x in range(5))   # выражение-генератор\n"
            "sum(squares)                          # 30\n"
            "```\n\n"
            "Когда функция доходит до `yield`, она «засыпает» и отдаёт\n"
            "значение; следующий запрос (`next()` или шаг цикла) продолжает\n"
            "с места остановки. После конца функции генератор поднимает\n"
            "`StopIteration` — цикл `for` сам его перехватывает.\n\n"
            "Генераторы — основа пайплайнов обработки данных и чтения\n"
            "больших файлов построчно."
        ),
        "tasks": [
            {
                "id": "l39t1",
                "title": "Генератор обратного отсчёта",
                "statement": (
                    "Реализуйте генератор `countdown(n)`: выдаёт числа от `n` до 1\n"
                    "по убыванию и заканчивается. `n` меньше 1 — не выдаёт ничего.\n\n"
                    "```python\n"
                    "list(countdown(3))   # [3, 2, 1]\n"
                    "list(countdown(1))   # [1]\n"
                    "list(countdown(0))   # []\n"
                    "```\n\n"
                    "Хватит одного цикла `while` с `yield` внутри.\n\n"
                    "Для автопроверки допишите функцию-обёртку `run_countdown(n)`\n"
                    "(в ней самого `yield` нет): она вызывает `countdown(n)` и\n"
                    "возвращает список выданных значений, как это делает `list(...)`."
                ),
                "kind": "func",
                "target": "run_countdown",
                "xp": 30,
                "starter": (
                    "def countdown(n):\n"
                    "    # yield от n до 1\n"
                    "    pass\n"
                    "\n"
                    "\n"
                    "def run_countdown(n):\n"
                    "    # верните список значений генератора countdown\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [3], "expected": [3, 2, 1]},
                    {"args": [1], "expected": [1]},
                    {"args": [0], "expected": []},
                    {"args": [5], "expected": [5, 4, 3, 2, 1]},
                ],
                "solution": (
                    "def countdown(n):\n"
                    "    while n >= 1:\n"
                    "        yield n\n"
                    "        n -= 1\n"
                    "\n"
                    "\n"
                    "def run_countdown(n):\n"
                    "    return list(countdown(n))\n"
                ),
            },
            {
                "id": "l39t2",
                "title": "Бесконечная последовательность Фибоначчи",
                "statement": (
                    "Реализуйте генератор `fibonacci()`, который выдаёт числа\n"
                    "Фибоначчи бесконечно: 1, 1, 2, 3, 5, 8, ... Берите из него\n"
                    "первые N значений через `itertools.islice` — бесконечный\n"
                    "генератор безопасен, пока берёшь конечное количество.\n\n"
                    "```python\n"
                    "from itertools import islice\n"
                    "\n"
                    "list(islice(fibonacci(), 6))   # [1, 1, 2, 3, 5, 8]\n"
                    "```\n\n"
                    "Классика: два числа a, b = 1, 1; в цикле yield a,\n"
                    "затем a, b = b, a + b.\n\n"
                    "Для автопроверки допишите функцию-обёртку `first_fibs(n)`\n"
                    "(без `yield`): возвращает список первых `n` чисел\n"
                    "Фибоначчи из генератора — через `itertools.islice`."
                ),
                "kind": "func",
                "target": "first_fibs",
                "xp": 30,
                "starter": (
                    "def fibonacci():\n"
                    "    # бесконечный yield 1, 1, 2, 3, 5, 8, ...\n"
                    "    pass\n"
                    "\n"
                    "\n"
                    "def first_fibs(n):\n"
                    "    # список первых n чисел из fibonacci()\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [6], "expected": [1, 1, 2, 3, 5, 8]},
                    {"args": [1], "expected": [1]},
                    {"args": [0], "expected": []},
                ],
                "solution": (
                    "from itertools import islice\n"
                    "\n"
                    "\n"
                    "def fibonacci():\n"
                    "    a, b = 1, 1\n"
                    "    while True:\n"
                    "        yield a\n"
                    "        a, b = b, a + b\n"
                    "\n"
                    "\n"
                    "def first_fibs(n):\n"
                    "    return list(islice(fibonacci(), n))\n"
                ),
            },
            {
                "id": "l39t3",
                "title": "Фильтрующий генератор",
                "statement": (
                    "Реализуйте генератор `evens(items)`: принимает перебираемый\n"
                    "объект и выдаёт только чётные числа из него (лениво, по одному).\n\n"
                    "```python\n"
                    "list(evens([1, 2, 3, 4, 5, 6]))   # [2, 4, 6]\n"
                    "list(evens([1, 3]))               # []\n"
                    "```\n\n"
                    "Это «пайплайн»: генератор-фильтр можно вставить между\n"
                    "источником и потребителем, и списки не создаются.\n\n"
                    "Для автопроверки допишите функцию-обёртку `pick_evens(items)`\n"
                    "(без `yield`): возвращает список чётных из `evens(items)`."
                ),
                "kind": "func",
                "target": "pick_evens",
                "xp": 30,
                "starter": (
                    "def evens(items):\n"
                    "    # yield только чётные\n"
                    "    pass\n"
                    "\n"
                    "\n"
                    "def pick_evens(items):\n"
                    "    # верните список значений генератора evens\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[1, 2, 3, 4, 5, 6]], "expected": [2, 4, 6]},
                    {"args": [[1, 3]], "expected": []},
                    {"args": [[]], "expected": []},
                    {"args": [[2, 2]], "expected": [2, 2]},
                ],
                "solution": (
                    "def evens(items):\n"
                    "    for item in items:\n"
                    "        if item % 2 == 0:\n"
                    "            yield item\n"
                    "\n"
                    "\n"
                    "def pick_evens(items):\n"
                    "    return list(evens(items))\n"
                ),
            },
            {
                "id": "l39t4",
                "title": "Разрезание последовательности кусками",
                "statement": (
                    "Реализуйте генератор `chunks(items, size)`: режет список на\n"
                    "куски по `size` элементов и выдаёт их списками. Последний кусок\n"
                    "может быть меньше. `size` меньше 1 — не выдаёт ничего.\n\n"
                    "```python\n"
                    "list(chunks([1, 2, 3, 4, 5], 2))   # [[1, 2], [3, 4], [5]]\n"
                    "list(chunks([], 3))                # []\n"
                    "list(chunks([1, 2], 0))            # []\n"
                    "```\n\n"
                    "Срезы с шагом: `items[start:start + size]`, пока `start` не\n"
                    "дойдёт до конца.\n\n"
                    "Для автопроверки допишите функцию-обёртку `cut_chunks(items,\n"
                    "size)` (без `yield`): возвращает список кусков из\n"
                    "`chunks(items, size)`."
                ),
                "kind": "func",
                "target": "cut_chunks",
                "xp": 40,
                "starter": (
                    "def chunks(items, size):\n"
                    "    # yield списки по size элементов\n"
                    "    pass\n"
                    "\n"
                    "\n"
                    "def cut_chunks(items, size):\n"
                    "    # верните список кусков генератора chunks\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[1, 2, 3, 4, 5], 2], "expected": [[1, 2], [3, 4], [5]]},
                    {"args": [[], 3], "expected": []},
                    {"args": [[1, 2], 0], "expected": []},
                    {"args": [[1, 2, 3], 5], "expected": [[1, 2, 3]]},
                ],
                "solution": (
                    "def chunks(items, size):\n"
                    "    if size < 1:\n"
                    "        return\n"
                    "    for start in range(0, len(items), size):\n"
                    "        yield items[start : start + size]\n"
                    "\n"
                    "\n"
                    "def cut_chunks(items, size):\n"
                    "    return list(chunks(items, size))\n"
                ),
            },
        ],
    },
    {
        "id": "l40",
        "title": "Контекст-менеджеры: with изнутри",
        "intro": (
            "Конструкция `with` не только закрывает файлы — это общий протокол\n"
            "управления ресурсами. Любой объект с методами `__enter__` и\n"
            "`__exit__` — контекст-менеджер: при входе в блок вызывается\n"
            "`__enter__` (её значение попадает в `as`), при выходе — `__exit__`,\n"
            "даже если внутри блока было исключение:\n\n"
            "```python\n"
            "class Timer:\n"
            "    def __enter__(self):\n"
            "        self.start = time.perf_counter()\n"
            "        return self          # это попадёт в `as`\n"
            "\n"
            "    def __exit__(self, exc_type, exc, tb):\n"
            "        self.elapsed = time.perf_counter() - self.start\n"
            "        return False         # False = не глушить исключения\n"
            "\n"
            "with Timer() as timer:\n"
            "    sum(range(1000))\n"
            "timer.elapsed   # секунды\n"
            "```\n\n"
            "Если `__exit__` вернёт `True`, исключение считается обработанным\n"
            "и не выходит наружу. Писать такие классы проще через декоратор\n"
            "`@contextmanager` из `contextlib` — функция с `yield` до и после\n"
            "блока."
        ),
        "tasks": [
            {
                "id": "l40t1",
                "title": "Счётчик активных блоков",
                "statement": (
                    "Реализуйте класс `BlockCounter` — контекст-менеджер, считающий\n"
                    "сколько `with`-блоков открыто прямо сейчас. На входе `__enter__`\n"
                    "увеличивает `count`, на выходе уменьшает. Значение `count` —\n"
                    "атрибут объекта.\n\n"
                    "```python\n"
                    "counter = BlockCounter()\n"
                    "with counter:\n"
                    "    counter.count   # 1\n"
                    "counter.count     # 0\n"
                    "```\n\n"
                    "`__exit__` получает три аргумента (тип исключения, исключение,\n"
                    "трассировка) и возвращает `False`.\n\n"
                    "Для автопроверки также допишите функцию `nested_counts(n)`: она\n"
                    "создаёт один общий `BlockCounter`, открывает `n` вложенных\n"
                    "`with`-блоков (рекурсивно) и собирает значения `counter.count`\n"
                    "на каждом уровне — от самого внешнего к внутреннему, а затем\n"
                    "возвращает список значений вместе с числом после выхода из\n"
                    "всех блоков."
                ),
                "kind": "func",
                "target": "nested_counts",
                "xp": 30,
                "starter": (
                    "class BlockCounter:\n"
                    "    def __init__(self):\n"
                    "        self.count = 0\n"
                    "\n"
                    "    def __enter__(self):\n"
                    "        # увеличьте count и верните self\n"
                    "        pass\n"
                    "\n"
                    "    def __exit__(self, exc_type, exc, tb):\n"
                    "        # уменьшите count\n"
                    "        pass\n"
                    "\n"
                    "\n"
                    "def nested_counts(n):\n"
                    "    # список count на каждом уровне + значение после выхода\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [1], "expected": [1, 0]},
                    {"args": [3], "expected": [1, 2, 3, 0]},
                    {"args": [0], "expected": [0]},
                ],
                "solution": (
                    "class BlockCounter:\n"
                    "    def __init__(self):\n"
                    "        self.count = 0\n"
                    "\n"
                    "    def __enter__(self):\n"
                    "        self.count += 1\n"
                    "        return self\n"
                    "\n"
                    "    def __exit__(self, exc_type, exc, tb):\n"
                    "        self.count -= 1\n"
                    "        return False\n"
                    "\n"
                    "\n"
                    "def nested_counts(n):\n"
                    "    counter = BlockCounter()\n"
                    "    counts = []\n"
                    "\n"
                    "    def open_level(depth):\n"
                    "        if depth == 0:\n"
                    "            return\n"
                    "        with counter:\n"
                    "            counts.append(counter.count)\n"
                    "            open_level(depth - 1)\n"
                    "\n"
                    "    open_level(n)\n"
                    "    return counts + [counter.count]\n"
                ),
            },
            {
                "id": "l40t2",
                "title": "Собирающий менеджер",
                "statement": (
                    "Реализуйте класс `Collector` — контекст-менеджер, который\n"
                    "собирает значения, добавленные внутри блока, в список `items`.\n"
                    "Метод `add(value)` кладёт значение в список (работает только\n"
                    "внутри блока: до `with` добавлять нельзя — возвращает `False`);\n"
                    "при выходе из блока `items` очищается.\n\n"
                    "```python\n"
                    "c = Collector()\n"
                    "with c:\n"
                    '    c.add("a")\n'
                    '    c.add("b")\n'
                    "    c.items       # ['a', 'b']\n"
                    "c.items           # [] (очистилось на выходе)\n"
                    'c.add("x")        # False (вне блока)\n'
                    "```\n\n"
                    "Для автопроверки также допишите функцию `collect_two(a, b)`:\n"
                    "она открывает блок, добавляет `a` и `b` и возвращает кортеж\n"
                    "`(items внутри блока, добавился ли третий вызов add вне блока)`."
                ),
                "kind": "func",
                "target": "collect_two",
                "xp": 40,
                "starter": (
                    "class Collector:\n"
                    "    def __init__(self):\n"
                    "        self.items = []\n"
                    "        self.active = False\n"
                    "\n"
                    "    def add(self, value):\n"
                    "        # только внутри блока\n"
                    "        pass\n"
                    "\n"
                    "    def __enter__(self):\n"
                    "        pass\n"
                    "\n"
                    "    def __exit__(self, exc_type, exc, tb):\n"
                    "        pass\n"
                    "\n"
                    "\n"
                    "def collect_two(a, b):\n"
                    "    # ([items внутри блока], add вне блока)\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["a", "b"], "expected": [["a", "b"], False]},
                    {"args": [1, 2], "expected": [[1, 2], False]},
                    {"args": ["", 0], "expected": [["", 0], False]},
                ],
                "solution": (
                    "class Collector:\n"
                    "    def __init__(self):\n"
                    "        self.items = []\n"
                    "        self.active = False\n"
                    "\n"
                    "    def add(self, value):\n"
                    "        if not self.active:\n"
                    "            return False\n"
                    "        self.items.append(value)\n"
                    "        return True\n"
                    "\n"
                    "    def __enter__(self):\n"
                    "        self.active = True\n"
                    "        return self\n"
                    "\n"
                    "    def __exit__(self, exc_type, exc, tb):\n"
                    "        self.active = False\n"
                    "        self.items = []\n"
                    "        return False\n"
                    "\n"
                    "\n"
                    "def collect_two(a, b):\n"
                    "    collector = Collector()\n"
                    "    with collector:\n"
                    "        collector.add(a)\n"
                    "        collector.add(b)\n"
                    "        inside = list(collector.items)\n"
                    "    return [inside, collector.add(b)]\n"
                ),
            },
            {
                "id": "l40t3",
                "title": "Менеджер через @contextmanager",
                "statement": (
                    "Реализуйте через декоратор `@contextmanager` (модуль\n"
                    "`contextlib`) менеджер `suppress_errors`, который глушит\n"
                    "любое исключение внутри блока: код после ошибочной строки\n"
                    "выполняется, исключение наружу не выходит.\n\n"
                    "```python\n"
                    "from contextlib import contextmanager\n"
                    "\n"
                    "@contextmanager\n"
                    "def suppress_errors():\n"
                    "    try:\n"
                    "        yield\n"
                    "    except Exception:\n"
                    "        pass\n"
                    "\n"
                    "with suppress_errors():\n"
                    "    1 / 0        # не упадёт\n"
                    'print("дошли")  # напечатается\n'
                    "```\n\n"
                    "Функция с `yield` становится менеджером: код до `yield` —\n"
                    "`__enter__`, после — `__exit__`.\n\n"
                    "Для автопроверки также допишите функцию `safe_divide(a, b)`:\n"
                    "она делит `a` на `b` внутри `with suppress_errors():` и\n"
                    'возвращает результат, а при делении на ноль — строку `"ошибка"`.'
                ),
                "kind": "func",
                "target": "safe_divide",
                "xp": 40,
                "starter": (
                    "from contextlib import contextmanager\n"
                    "\n"
                    "\n"
                    "@contextmanager\n"
                    "def suppress_errors():\n"
                    "    # try: yield — except: pass\n"
                    "    pass\n"
                    "\n"
                    "\n"
                    "def safe_divide(a, b):\n"
                    "    # a / b внутри with, при ошибке — 'ошибка'\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [10, 2], "expected": 5.0},
                    {"args": [9, 3], "expected": 3.0},
                    {"args": [1, 0], "expected": "ошибка"},
                ],
                "solution": (
                    "from contextlib import contextmanager\n"
                    "\n"
                    "\n"
                    "@contextmanager\n"
                    "def suppress_errors():\n"
                    "    try:\n"
                    "        yield\n"
                    "    except Exception:\n"
                    "        pass\n"
                    "\n"
                    "\n"
                    "def safe_divide(a, b):\n"
                    "    with suppress_errors():\n"
                    "        return a / b\n"
                    '    return "ошибка"\n'
                ),
            },
            {
                "id": "l40t4",
                "title": "Итоговый проект: пайплайн данных",
                "statement": (
                    "Соберите всё изученное. Реализуйте функцию `top_scores(text)`,\n"
                    'которая принимает JSON-строку вида `{"scores": [5, 4, ...]}` и\n'
                    "возвращает строку-отчёт: топ-3 оценок через запятую по убыванию\n"
                    'в формате `"Топ-3: 5, 4, 3"`. Если оценок меньше трёх — сколько\n'
                    'есть; строка битая или список пуст — верните `"Топ-3: -"`.\n\n'
                    "```python\n"
                    'top_scores(\'{"scores": [4, 5, 3, 5]}\')   # "Топ-3: 5, 5, 4"\n'
                    'top_scores(\'{"scores": [2]}\')           # "Топ-3: 2"\n'
                    'top_scores("{oops}")                     # "Топ-3: -"\n'
                    "```\n\n"
                    "Внутри: `json.loads` в try/except, `sorted(..., reverse=True)`,\n"
                    'срез `[:3]` и `", ".join` со `str` для каждого числа.'
                ),
                "kind": "func",
                "target": "top_scores",
                "xp": 40,
                "starter": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def top_scores(text):\n"
                    "    # 'Топ-3: 5, 4, 3' или 'Топ-3: -'\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ['{"scores": [4, 5, 3, 5]}'], "expected": "Топ-3: 5, 5, 4"},
                    {"args": ['{"scores": [2]}'], "expected": "Топ-3: 2"},
                    {"args": ['{"scores": []}'], "expected": "Топ-3: -"},
                    {"args": ["{oops}"], "expected": "Топ-3: -"},
                ],
                "solution": (
                    "import json\n"
                    "\n"
                    "\n"
                    "def top_scores(text):\n"
                    "    try:\n"
                    "        data = json.loads(text)\n"
                    "    except ValueError:\n"
                    '        return "Топ-3: -"\n'
                    '    scores = sorted(data.get("scores", []), reverse=True)[:3]\n'
                    "    if not scores:\n"
                    '        return "Топ-3: -"\n'
                    '    return "Топ-3: " + ", ".join(str(s) for s in scores)\n'
                ),
            },
        ],
    },
]

__all__ = ["LESSONS_38_40"]
