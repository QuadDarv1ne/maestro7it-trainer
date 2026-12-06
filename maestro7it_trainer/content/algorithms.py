"""Уроки 29-31: алгоритмы — поиск, сортировки и рекурсия.

Дополнительный модуль "Алгоритмы": линейный и бинарный поиск,
точка вставки, пузырьковая и выборочная сортировки, слияние
отсортированных списков, рекурсивные функции.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

LESSONS_29_31 = [
    {
        "id": "l29",
        "title": "Поиск: линейный и бинарный",
        "intro": (
            "Поиск — одна из главных задач программиста: найти нужное\n"
            "значение среди тысяч. Самый простой способ — линейный поиск:\n"
            "перебрать всё подряд. Он работает всегда, но медленно на\n"
            "больших данных.\n\n"
            "Если список отсортирован, работает бинарный поиск: смотрим в\n"
            "середину, сравниваем и отбрасываем сразу половину списка.\n"
            "Миллион элементов находится за ~20 шагов вместо миллиона:\n\n"
            "```python\n"
            "low, high = 0, len(items) - 1\n"
            "while low <= high:\n"
            "    mid = (low + high) // 2\n"
            "    ...  # сравнили items[mid] с целым и сузили диапазон\n"
            "```\n\n"
            "Скорость поиска называют сложностью: линейный — O(n),\n"
            "бинарный — O(log n)."
        ),
        "tasks": [
            {
                "id": "l29t1",
                "title": "Линейный поиск",
                "statement": (
                    "Реализуйте функцию `linear_search(items, target)`, которая\n"
                    "возвращает индекс первого вхождения `target` в список\n"
                    "`items`, а если значения нет — `-1`.\n\n"
                    "```python\n"
                    "linear_search([5, 3, 8, 1], 8)  # 2\n"
                    "linear_search([5, 3, 8, 1], 9)  # -1\n"
                    "```\n\n"
                    "Переберите список с помощью `enumerate` и сравнивайте\n"
                    "элементы по очереди."
                ),
                "kind": "func",
                "target": "linear_search",
                "xp": 30,
                "starter": (
                    "def linear_search(items, target):\n"
                    "    # переберите элементы и верните индекс первого\n"
                    "    # совпадения, а если значения нет — -1\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[5, 3, 8, 1], 8], "expected": 2},
                    {"args": [[5, 3, 8, 1], 9], "expected": -1},
                    {"args": [[7], 7], "expected": 0},
                    {"args": [[4, 2, 4], 4], "expected": 0},
                ],
                "solution": (
                    "def linear_search(items, target):\n"
                    "    for index, item in enumerate(items):\n"
                    "        if item == target:\n"
                    "            return index\n"
                    "    return -1\n"
                ),
            },
            {
                "id": "l29t2",
                "title": "Бинарный поиск",
                "statement": (
                    "Реализуйте функцию `binary_search(items, target)`: список\n"
                    "`items` отсортирован по возрастанию. Верните индекс\n"
                    "`target` или `-1`, если значения нет.\n\n"
                    "```python\n"
                    "binary_search([1, 3, 5, 7, 9, 11], 7)  # 3\n"
                    "binary_search([1, 3, 5, 7], 4)         # -1\n"
                    "```\n\n"
                    "Держите две границы `low` и `high`, смотрите на середину\n"
                    "`mid = (low + high) // 2` и сдвигайте границу: если середина\n"
                    "меньше цели — цель правее, иначе левее."
                ),
                "kind": "func",
                "target": "binary_search",
                "xp": 40,
                "starter": (
                    "def binary_search(items, target):\n"
                    "    low, high = 0, len(items) - 1\n"
                    "    while low <= high:\n"
                    "        mid = (low + high) // 2\n"
                    "        # сравните items[mid] с target\n"
                    "        # и сдвиньте low или high\n"
                    "        pass\n"
                    "    return -1\n"
                ),
                "tests": [
                    {"args": [[1, 3, 5, 7, 9, 11], 7], "expected": 3},
                    {"args": [[1, 3, 5, 7], 4], "expected": -1},
                    {"args": [[2], 2], "expected": 0},
                    {"args": [[1, 2, 3, 4, 5, 6, 7, 8], 1], "expected": 0},
                    {"args": [[1, 2, 3, 4, 5, 6, 7, 8], 8], "expected": 7},
                ],
                "solution": (
                    "def binary_search(items, target):\n"
                    "    low, high = 0, len(items) - 1\n"
                    "    while low <= high:\n"
                    "        mid = (low + high) // 2\n"
                    "        if items[mid] == target:\n"
                    "            return mid\n"
                    "        elif items[mid] < target:\n"
                    "            low = mid + 1\n"
                    "        else:\n"
                    "            high = mid - 1\n"
                    "    return -1\n"
                ),
            },
            {
                "id": "l29t3",
                "title": "Точка вставки",
                "statement": (
                    "Реализуйте функцию `insert_point(items, target)`: список\n"
                    "`items` отсортирован по возрастанию. Верните индекс, на\n"
                    "который можно вставить `target`, чтобы список остался\n"
                    "отсортированным (если значение уже есть — верните индекс\n"
                    "первого такого элемента).\n\n"
                    "```python\n"
                    "insert_point([1, 3, 5], 4)  # 2\n"
                    "insert_point([1, 3, 5], 0)  # 0\n"
                    "insert_point([1, 3, 5], 3)  # 1\n"
                    "insert_point([], 7)         # 0\n"
                    "```\n\n"
                    "Это бинарный поиск, который не останавливается на совпадении,\n"
                    "а сужает диапазон до конца. Так устроен модуль `bisect`\n"
                    "из стандартной библиотеки."
                ),
                "kind": "func",
                "target": "insert_point",
                "xp": 40,
                "starter": (
                    "def insert_point(items, target):\n"
                    "    # бинарный поиск: сужайте диапазон, пока low < high,\n"
                    "    # и верните low\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[1, 3, 5], 4], "expected": 2},
                    {"args": [[1, 3, 5], 0], "expected": 0},
                    {"args": [[1, 3, 5], 6], "expected": 3},
                    {"args": [[1, 3, 5], 3], "expected": 1},
                    {"args": [[], 7], "expected": 0},
                ],
                "solution": (
                    "def insert_point(items, target):\n"
                    "    low, high = 0, len(items)\n"
                    "    while low < high:\n"
                    "        mid = (low + high) // 2\n"
                    "        if items[mid] < target:\n"
                    "            low = mid + 1\n"
                    "        else:\n"
                    "            high = mid\n"
                    "    return low\n"
                ),
            },
            {
                "id": "l29t4",
                "title": "Последнее вхождение",
                "statement": (
                    "Реализуйте функцию `last_index(items, target)`: список\n"
                    "`items` отсортирован по возрастанию (значения могут\n"
                    "повторяться). Верните индекс **последнего** вхождения\n"
                    "`target` или `-1`, если значения нет.\n\n"
                    "```python\n"
                    "last_index([1, 2, 2, 2, 3], 2)  # 3\n"
                    "last_index([1, 2, 3], 2)        # 1\n"
                    "last_index([1, 2, 3], 5)        # -1\n"
                    "```\n\n"
                    "Это вариация бинарного поиска: при совпадении запоминаем\n"
                    "индекс и продолжаем искать правее (`low = mid + 1`) —\n"
                    "так же устроен `bisect_right`."
                ),
                "kind": "func",
                "target": "last_index",
                "xp": 40,
                "starter": (
                    "def last_index(items, target):\n"
                    "    # бинарный поиск: при совпадении запомните mid\n"
                    "    # и продолжите поиск в правой половине\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[1, 2, 2, 2, 3], 2], "expected": 3},
                    {"args": [[1, 2, 3], 2], "expected": 1},
                    {"args": [[1, 2, 3], 5], "expected": -1},
                    {"args": [[2, 2], 2], "expected": 1},
                    {"args": [[], 1], "expected": -1},
                ],
                "solution": (
                    "def last_index(items, target):\n"
                    "    low, high = 0, len(items) - 1\n"
                    "    answer = -1\n"
                    "    while low <= high:\n"
                    "        mid = (low + high) // 2\n"
                    "        if items[mid] == target:\n"
                    "            answer = mid\n"
                    "            low = mid + 1\n"
                    "        elif items[mid] < target:\n"
                    "            low = mid + 1\n"
                    "        else:\n"
                    "            high = mid - 1\n"
                    "    return answer\n"
                ),
            },
        ],
    },
    {
        "id": "l30",
        "title": "Сортировки",
        "intro": (
            "Готовая функция `sorted()` — это чья-то реализация алгоритма.\n"
            "Сегодня напишем два классических своими руками и поймём, как\n"
            "сортировка работает изнутри.\n\n"
            "- Пузырьковая сортировка: идём по списку и меняем местами\n"
            "  соседние элементы, если они перепутаны; большие значения\n"
            '  "всплывают" в конец, как пузырьки.\n'
            "- Сортировка выбором: на каждом шаге ищем минимум в остатке\n"
            "  и ставим его на текущее место.\n\n"
            "```python\n"
            "if result[j] > result[j + 1]:\n"
            "    result[j], result[j + 1] = result[j + 1], result[j]\n"
            "```\n\n"
            "Оба алгоритма просты, но медленны (O(n²)) — на больших данных\n"
            "Python использует быстрый Timsort. И ещё разберём слияние\n"
            'двух отсортированных списков — основу "быстрых" сортировок.'
        ),
        "tasks": [
            {
                "id": "l30t1",
                "title": "Пузырьковая сортировка",
                "statement": (
                    "Реализуйте функцию `bubble_sort(nums)`, которая возвращает\n"
                    "**новый список** из чисел `nums`, отсортированный по\n"
                    "возрастанию. Исходный список менять не нужно.\n\n"
                    "```python\n"
                    "bubble_sort([3, 1, 2])      # [1, 2, 3]\n"
                    "bubble_sort([5, 4, 3, 2, 1])  # [1, 2, 3, 4, 5]\n"
                    "```\n\n"
                    "Скопируйте список (`list(nums)`), затем дважды пройдите\n"
                    "циклами по соседним парам и меняйте местами перепутанные.\n"
                    "Второй цикл можно делать короче на `i` — конец списка уже\n"
                    "упорядочен."
                ),
                "kind": "func",
                "target": "bubble_sort",
                "xp": 40,
                "starter": (
                    "def bubble_sort(nums):\n"
                    "    result = list(nums)\n"
                    "    # пройдите по парам соседей и меняйте местами,\n"
                    "    # если левый больше правого\n"
                    "    return result\n"
                ),
                "tests": [
                    {"args": [[3, 1, 2]], "expected": [1, 2, 3]},
                    {"args": [[5, 4, 3, 2, 1]], "expected": [1, 2, 3, 4, 5]},
                    {"args": [[2, 2, 1]], "expected": [1, 2, 2]},
                    {"args": [[]], "expected": []},
                    {"args": [[1]], "expected": [1]},
                ],
                "solution": (
                    "def bubble_sort(nums):\n"
                    "    result = list(nums)\n"
                    "    n = len(result)\n"
                    "    for i in range(n - 1):\n"
                    "        for j in range(n - 1 - i):\n"
                    "            if result[j] > result[j + 1]:\n"
                    "                result[j], result[j + 1] = (\n"
                    "                    result[j + 1], result[j],\n"
                    "                )\n"
                    "    return result\n"
                ),
            },
            {
                "id": "l30t2",
                "title": "Сортировка выбором",
                "statement": (
                    "Реализуйте функцию `selection_sort(nums)`, которая возвращает\n"
                    "**новый список** из чисел `nums`, отсортированный по\n"
                    "возрастанию.\n\n"
                    "```python\n"
                    "selection_sort([3, 1, 2])  # [1, 2, 3]\n"
                    "selection_sort([9, 7, 8])  # [7, 8, 9]\n"
                    "```\n\n"
                    "На каждом шаге найдите минимальный элемент в остатке списка\n"
                    "и обменяйте его с элементом на текущей позиции `i`."
                ),
                "kind": "func",
                "target": "selection_sort",
                "xp": 40,
                "starter": (
                    "def selection_sort(nums):\n"
                    "    result = list(nums)\n"
                    "    # для каждой позиции i найдите минимум в остатке\n"
                    "    # и обменяйте его с result[i]\n"
                    "    return result\n"
                ),
                "tests": [
                    {"args": [[3, 1, 2]], "expected": [1, 2, 3]},
                    {"args": [[9, 7, 8]], "expected": [7, 8, 9]},
                    {"args": [[5, 5, 5]], "expected": [5, 5, 5]},
                    {"args": [[]], "expected": []},
                ],
                "solution": (
                    "def selection_sort(nums):\n"
                    "    result = list(nums)\n"
                    "    for i in range(len(result)):\n"
                    "        smallest = i\n"
                    "        for j in range(i + 1, len(result)):\n"
                    "            if result[j] < result[smallest]:\n"
                    "                smallest = j\n"
                    "        result[i], result[smallest] = (\n"
                    "            result[smallest], result[i],\n"
                    "        )\n"
                    "    return result\n"
                ),
            },
            {
                "id": "l30t3",
                "title": "Слияние отсортированных списков",
                "statement": (
                    "Реализуйте функцию `merge_sorted(a, b)`, которая объединяет\n"
                    "два **уже отсортированных** списка `a` и `b` в один\n"
                    "отсортированный список, не используя `sorted()`.\n\n"
                    "```python\n"
                    "merge_sorted([1, 3, 5], [2, 4])   # [1, 2, 3, 4, 5]\n"
                    "merge_sorted([], [7, 8])          # [7, 8]\n"
                    "merge_sorted([1, 1, 2], [1, 3])   # [1, 1, 1, 2, 3]\n"
                    "```\n\n"
                    "Держите два курсора `i` и `j`: сравнивайте текущие элементы\n"
                    "`a[i]` и `b[j]`, меньший добавляйте в результат и сдвигайте\n"
                    "его курсор. Когда один список кончится, допишите хвост\n"
                    "второго."
                ),
                "kind": "func",
                "target": "merge_sorted",
                "xp": 40,
                "starter": (
                    "def merge_sorted(a, b):\n"
                    "    result = []\n"
                    "    i = j = 0\n"
                    "    # сравнивайте a[i] и b[j], меньший — в результат\n"
                    "    return result\n"
                ),
                "tests": [
                    {"args": [[1, 3, 5], [2, 4]], "expected": [1, 2, 3, 4, 5]},
                    {"args": [[], [7, 8]], "expected": [7, 8]},
                    {"args": [[1, 2], [3]], "expected": [1, 2, 3]},
                    {"args": [[1, 1, 2], [1, 3]], "expected": [1, 1, 1, 2, 3]},
                ],
                "solution": (
                    "def merge_sorted(a, b):\n"
                    "    result = []\n"
                    "    i = j = 0\n"
                    "    while i < len(a) and j < len(b):\n"
                    "        if a[i] <= b[j]:\n"
                    "            result.append(a[i])\n"
                    "            i += 1\n"
                    "        else:\n"
                    "            result.append(b[j])\n"
                    "            j += 1\n"
                    "    result.extend(a[i:])\n"
                    "    result.extend(b[j:])\n"
                    "    return result\n"
                ),
            },
            {
                "id": "l30t4",
                "title": "Сортировка вставками",
                "statement": (
                    "Реализуйте функцию `insertion_sort(nums)`, которая возвращает\n"
                    "**новый список** из чисел `nums`, отсортированный по\n"
                    "возрастанию, алгоритмом сортировки вставками.\n\n"
                    "```python\n"
                    "insertion_sort([3, 1, 2])       # [1, 2, 3]\n"
                    "insertion_sort([5, 4, 3, 2, 1]) # [1, 2, 3, 4, 5]\n"
                    "```\n\n"
                    "Идея: берём элементы по одному и вставляем каждый на своё\n"
                    "место в уже отсортированную часть — как карты в руке при\n"
                    "раздаче. Удобно идти от второго элемента и сдвигать\n"
                    "большие значения вправо, пока не найдётся место для\n"
                    "текущего (`while j > 0 and result[j - 1] > current`)."
                ),
                "kind": "func",
                "target": "insertion_sort",
                "xp": 40,
                "starter": (
                    "def insertion_sort(nums):\n"
                    "    result = list(nums)\n"
                    "    # вставляйте result[i] на место среди первых i элементов\n"
                    "    return result\n"
                ),
                "tests": [
                    {"args": [[3, 1, 2]], "expected": [1, 2, 3]},
                    {"args": [[5, 4, 3, 2, 1]], "expected": [1, 2, 3, 4, 5]},
                    {"args": [[]], "expected": []},
                    {"args": [[1]], "expected": [1]},
                    {"args": [[2, 2, 1, 1]], "expected": [1, 1, 2, 2]},
                ],
                "solution": (
                    "def insertion_sort(nums):\n"
                    "    result = list(nums)\n"
                    "    for i in range(1, len(result)):\n"
                    "        current = result[i]\n"
                    "        j = i\n"
                    "        while j > 0 and result[j - 1] > current:\n"
                    "            result[j] = result[j - 1]\n"
                    "            j -= 1\n"
                    "        result[j] = current\n"
                    "    return result\n"
                ),
            },
        ],
    },
    {
        "id": "l31",
        "title": "Рекурсия",
        "intro": (
            "Рекурсия — это функция, которая вызывает саму себя. Чтобы\n"
            "всё работало, нужны две вещи:\n\n"
            "- базовый случай — условие, при котором рекурсия\n"
            "  останавливается;\n"
            "- шаг — сведение задачи к такой же задаче поменьше.\n\n"
            "```python\n"
            "def factorial(n):\n"
            "    if n <= 1:               # базовый случай\n"
            "        return 1\n"
            "    return n * factorial(n - 1)  # шаг: n! = n * (n-1)!\n"
            "```\n\n"
            "Рекурсивное решение часто короче и ближе к математическому\n"
            "определению. Глубина рекурсии в Python ограничена (~1000\n"
            "вызовов), поэтому у задач должен быть разумный размер."
        ),
        "tasks": [
            {
                "id": "l31t1",
                "title": "Факториал",
                "statement": (
                    "Реализуйте функцию `factorial(n)` **рекурсивно** (без циклов\n"
                    "и без `math.factorial`): факториал числа `n` — произведение\n"
                    "всех чисел от 1 до `n`, причём `0! = 1! = 1`.\n\n"
                    "```python\n"
                    "factorial(0)  # 1\n"
                    "factorial(5)  # 120\n"
                    "```\n\n"
                    "Базовый случай: `n <= 1`. Шаг: `n * factorial(n - 1)`."
                ),
                "kind": "func",
                "target": "factorial",
                "xp": 30,
                "starter": (
                    "def factorial(n):\n    # базовый случай и рекурсивный шаг\n    pass\n"
                ),
                "tests": [
                    {"args": [0], "expected": 1},
                    {"args": [1], "expected": 1},
                    {"args": [5], "expected": 120},
                    {"args": [7], "expected": 5040},
                ],
                "solution": (
                    "def factorial(n):\n"
                    "    if n <= 1:\n"
                    "        return 1\n"
                    "    return n * factorial(n - 1)\n"
                ),
            },
            {
                "id": "l31t2",
                "title": "Числа Фибоначчи",
                "statement": (
                    "Реализуйте функцию `fibonacci(n)` рекурсивно: она возвращает\n"
                    "`n`-е число Фибоначчи, где `F(0) = 0`, `F(1) = 1`, а каждое\n"
                    "следующее равно сумме двух предыдущих.\n\n"
                    "```python\n"
                    "fibonacci(0)   # 0\n"
                    "fibonacci(6)   # 8\n"
                    "fibonacci(10)  # 55\n"
                    "```\n\n"
                    "Ряд начинается так: 0, 1, 1, 2, 3, 5, 8, 13, 21... Рекурсию\n"
                    "здесь проверяют на небольших `n` (до 20) — наивная рекурсия\n"
                    "пересчитывает одни и те же числа много раз; как её ускорить,\n"
                    'вы узнаете в теме "Динамическое программирование".'
                ),
                "kind": "func",
                "target": "fibonacci",
                "xp": 40,
                "starter": (
                    "def fibonacci(n):\n"
                    "    # базовый случай: n < 2 -> вернуть n\n"
                    "    # шаг: сумма двух предыдущих чисел\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [0], "expected": 0},
                    {"args": [1], "expected": 1},
                    {"args": [6], "expected": 8},
                    {"args": [10], "expected": 55},
                    {"args": [20], "expected": 6765},
                ],
                "solution": (
                    "def fibonacci(n):\n"
                    "    if n < 2:\n"
                    "        return n\n"
                    "    return fibonacci(n - 1) + fibonacci(n - 2)\n"
                ),
            },
            {
                "id": "l31t3",
                "title": "Быстрое возведение в степень",
                "statement": (
                    "Реализуйте функцию `quick_pow(base, exp)` рекурсивно (без\n"
                    "`**` и `pow`): возводит число `base` в целую неотрицательную\n"
                    "степень `exp`, используя возведение в квадрат.\n\n"
                    "```python\n"
                    "quick_pow(2, 10)  # 1024\n"
                    "quick_pow(5, 0)   # 1\n"
                    "quick_pow(3, 4)   # 81\n"
                    "```\n\n"
                    "Идея: `x^8 = (x^4)²`, и так по цепочке до `exp == 0`.\n"
                    "Посчитайте `half = quick_pow(base, exp // 2)` — тогда при\n"
                    "чётной степени ответ `half * half`, при нечётной —\n"
                    "`half * half * base`. Всего O(log exp) вызовов вместо\n"
                    "`exp` умножений."
                ),
                "kind": "func",
                "target": "quick_pow",
                "xp": 40,
                "starter": (
                    "def quick_pow(base, exp):\n"
                    "    # базовый случай: exp == 0 -> 1\n"
                    "    # затем half * half (+ base при нечётной степени)\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [2, 10], "expected": 1024},
                    {"args": [5, 0], "expected": 1},
                    {"args": [3, 4], "expected": 81},
                    {"args": [7, 1], "expected": 7},
                    {"args": [2, 0], "expected": 1},
                ],
                "solution": (
                    "def quick_pow(base, exp):\n"
                    "    if exp == 0:\n"
                    "        return 1\n"
                    "    half = quick_pow(base, exp // 2)\n"
                    "    if exp % 2 == 0:\n"
                    "        return half * half\n"
                    "    return half * half * base\n"
                ),
            },
            {
                "id": "l31t4",
                "title": "Сумма цифр рекурсией",
                "statement": (
                    "Реализуйте функцию `digit_sum(n)` рекурсивно (без циклов и\n"
                    "без `str`): возвращает сумму цифр неотрицательного числа\n"
                    "`n`.\n\n"
                    "```python\n"
                    "digit_sum(1234)  # 10  (1+2+3+4)\n"
                    "digit_sum(7)     # 7\n"
                    "digit_sum(0)     # 0\n"
                    "```\n\n"
                    "Базовый случай — одна цифра (`n < 10`) — возвращаем саму.\n"
                    "Шаг: последняя цифра это `n % 10`, остальное число —\n"
                    "`n // 10`, значит ответ `digit_sum(n // 10) + n % 10`."
                ),
                "kind": "func",
                "target": "digit_sum",
                "xp": 30,
                "starter": (
                    "def digit_sum(n):\n"
                    "    # база: n < 10 -> n\n"
                    "    # шаг: digit_sum(n // 10) + n % 10\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [1234], "expected": 10},
                    {"args": [7], "expected": 7},
                    {"args": [0], "expected": 0},
                    {"args": [999], "expected": 27},
                    {"args": [10], "expected": 1},
                ],
                "solution": (
                    "def digit_sum(n):\n"
                    "    if n < 10:\n"
                    "        return n\n"
                    "    return digit_sum(n // 10) + n % 10\n"
                ),
            },
            {
                "id": "l31t5",
                "title": "Палиндром рекурсией",
                "statement": (
                    "Реализуйте функцию `is_palindrome(text)`, которая проверяет\n"
                    "рекурсивно (без срезов с шагом `[::-1]` и без `reversed`),\n"
                    "является ли строка `text` палиндромом — читается одинаково\n"
                    "в обе стороны. Возвращает `True` или `False`.\n\n"
                    "```python\n"
                    'is_palindrome("шалаш")   # True\n'
                    'is_palindrome("привет")  # False\n'
                    'is_palindrome("")        # True (пустая строка — палиндром)\n'
                    'is_palindrome("а")       # True\n'
                    "```\n\n"
                    "База: строки длиной 0 или 1 — всегда палиндром. Шаг: если\n"
                    "первый и последний символ равны, проверяем рекурсивно\n"
                    "среднюю часть `text[1:-1]`."
                ),
                "kind": "func",
                "target": "is_palindrome",
                "xp": 40,
                "starter": (
                    "def is_palindrome(text):\n"
                    "    # база: len(text) <= 1 -> True\n"
                    "    # шаг: сравните крайние символы и проверьте text[1:-1]\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["шалаш"], "expected": True},
                    {"args": ["привет"], "expected": False},
                    {"args": [""], "expected": True},
                    {"args": ["а"], "expected": True},
                    {"args": ["абба"], "expected": True},
                    {"args": ["абаб"], "expected": False},
                ],
                "solution": (
                    "def is_palindrome(text):\n"
                    "    if len(text) <= 1:\n"
                    "        return True\n"
                    "    if text[0] != text[-1]:\n"
                    "        return False\n"
                    "    return is_palindrome(text[1:-1])\n"
                ),
            },
        ],
    },
]
