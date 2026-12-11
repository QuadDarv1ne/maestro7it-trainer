"""Бонусный урок: мониторинг системы по готовым снимкам показателей.

Задачи считают проценты и подписи по числам, которые уже сняты
(RAM, CPU, Ethernet, GPU). Настоящий Memtest86, который заполняет
всю оперативную память шаблонами, здесь не запускается: вместо этого
ученик проверяет контрольную сумму короткого образца.
"""


def _lib_note(*, detail: str) -> str:
    """Хвост условия задачи: опциональные сторонние библиотеки (коротко)."""
    return f"\n\n**Библиотеки (по желанию):** {detail}\n"


def _lib_note_stdlib_only() -> str:
    return "\n\n**Библиотеки:** достаточно стандартного Python.\n"


LESSONS_42 = [
    {
        "id": "l42",
        "title": "Мониторинг: память, CPU, сеть и GPU",
        "intro": (
            "Мониторинг смотрит на **снимок** состояния машины: сколько\n"
            "памяти занято, какова загрузка процессора, поднят ли Ethernet\n"
            "и сколько видеопамяти у видеокарт. Задачи урока считают ответ\n"
            "по уже переданным числам, чтобы проверка не зависела от вашего\n"
            "компьютера. В редакторе можно импортировать установленные\n"
            'библиотеки и снять свой снимок кнопкой "Запустить":\n\n'
            "```python\n"
            "import psutil  # pip install psutil\n"
            "\n"
            "mem = psutil.virtual_memory()\n"
            "print(mem.percent)          # ОЗУ, %\n"
            "print(psutil.cpu_count())   # логические ядра CPU\n"
            "```\n\n"
            "Видеокарта NVIDIA, если установлен пакет `nvidia-ml-py`:\n"
            "`import pynvml`. Полный тест памяти (Memtest) пишет шаблоны\n"
            "во всю ОЗУ и запускается отдельной программой с диска, а не\n"
            "импортом внутри тренажёра. Здесь вместо этого контрольная\n"
            "сумма короткого образца.\n\n"
            "Если при `import` появится `ModuleNotFoundError`, тренажёр\n"
            "подскажет команду `pip install` для **этого** Python.\n"
            "Список пакетов в терминале: `maestro7it-trainer --packages`.\n\n"
            'Установка: `pip install "maestro7it-trainer[monitoring]"` — psutil;\n'
            '`pip install "maestro7it-trainer[gpu]"` — видеокарта NVIDIA (pynvml).\n\n'
            "Для **проверки** задач библиотеки не обязательны: ответ считается\n"
            "по числам в условии."
        ),
        "tasks": [
            {
                "id": "l42t1",
                "title": "Сколько ОЗУ занято",
                "statement": (
                    "Реализуйте `memory_percent(used, total)`: доля занятой\n"
                    "памяти в процентах, округлённая до целого (`round`).\n"
                    "`used` и `total` — байты. Если `total` не больше нуля\n"
                    "или `used` отрицательный, верните `None`.\n\n"
                    "```python\n"
                    "memory_percent(8, 16)   # 50\n"
                    "memory_percent(1, 0)    # None\n"
                    "```"
                    + _lib_note(
                        detail=(
                            "`import psutil` → `psutil.virtual_memory()` —\n"
                            "поля `used`, `total`, `percent` (байты и %)."
                        )
                    )
                ),
                "kind": "func",
                "target": "memory_percent",
                "xp": 30,
                "starter": (
                    "def memory_percent(used, total):\n"
                    "    # round(used * 100 / total) или None\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [8, 16], "expected": 50},
                    {"args": [0, 16], "expected": 0},
                    {"args": [16, 16], "expected": 100},
                    {"args": [1, 3], "expected": 33},
                    {"args": [1, 0], "expected": None},
                    {"args": [-1, 16], "expected": None},
                ],
                "solution": (
                    "def memory_percent(used, total):\n"
                    "    if total <= 0 or used < 0:\n"
                    "        return None\n"
                    "    return round(used * 100 / total)\n"
                ),
            },
            {
                "id": "l42t2",
                "title": "Подпись загрузки CPU",
                "statement": (
                    "Реализуйте `cpu_label(percent)` по загрузке процессора\n"
                    "от 0 до 100:\n\n"
                    '- меньше 20 — `"idle"`\n'
                    '- от 20 включительно до 80 не включая — `"normal"`\n'
                    '- 80 и выше — `"busy"`\n\n'
                    "Число вне диапазона 0…100 — `None`.\n\n"
                    "```python\n"
                    "cpu_label(5)     # 'idle'\n"
                    "cpu_label(80)    # 'busy'\n"
                    "cpu_label(120)   # None\n"
                    "```"
                    + _lib_note(
                        detail="`psutil.cpu_percent(interval=1)` — текущая загрузка CPU в %."
                    )
                ),
                "kind": "func",
                "target": "cpu_label",
                "xp": 30,
                "starter": (
                    "def cpu_label(percent):\n    # idle / normal / busy или None\n    pass\n"
                ),
                "tests": [
                    {"args": [0], "expected": "idle"},
                    {"args": [19], "expected": "idle"},
                    {"args": [20], "expected": "normal"},
                    {"args": [79], "expected": "normal"},
                    {"args": [80], "expected": "busy"},
                    {"args": [100], "expected": "busy"},
                    {"args": [-1], "expected": None},
                    {"args": [101], "expected": None},
                ],
                "solution": (
                    "def cpu_label(percent):\n"
                    "    if percent < 0 or percent > 100:\n"
                    "        return None\n"
                    "    if percent < 20:\n"
                    "        return 'idle'\n"
                    "    if percent < 80:\n"
                    "        return 'normal'\n"
                    "    return 'busy'\n"
                ),
            },
            {
                "id": "l42t3",
                "title": "Контрольная сумма образца памяти",
                "statement": (
                    "Реализуйте `memory_sample_ok(values, checksum)`.\n"
                    "Сложите числа списка по модулю 256 и сравните с\n"
                    "`checksum`. Пустой список считается верным только при\n"
                    "`checksum == 0`.\n\n"
                    "Это учебная проверка целостности короткого образца,\n"
                    "а не прогон Memtest по всей ОЗУ.\n\n"
                    "```python\n"
                    "memory_sample_ok([1, 2, 3], 6)    # True\n"
                    "memory_sample_ok([300], 44)       # True  (300 % 256 == 44)\n"
                    "memory_sample_ok([], 0)           # True\n"
                    "```" + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "memory_sample_ok",
                "xp": 30,
                "starter": (
                    "def memory_sample_ok(values, checksum):\n"
                    "    # сумма по модулю 256 равна checksum\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[1, 2, 3], 6], "expected": True},
                    {"args": [[1, 2, 3], 7], "expected": False},
                    {"args": [[300], 44], "expected": True},
                    {"args": [[], 0], "expected": True},
                    {"args": [[], 1], "expected": False},
                    {"args": [[255, 1], 0], "expected": True},
                ],
                "solution": (
                    "def memory_sample_ok(values, checksum):\n"
                    "    total = 0\n"
                    "    for item in values:\n"
                    "        total = (total + item) % 256\n"
                    "    return total == checksum\n"
                ),
            },
            {
                "id": "l42t4",
                "title": "Состояние Ethernet",
                "statement": (
                    "Реализуйте `link_report(up, speed_mbps)`.\n"
                    'Если линк не поднят (`up` ложно), верните `"down"`.\n'
                    'Иначе верните строку `"up {speed} Mbit/s"`.\n\n'
                    "```python\n"
                    "link_report(False, 1000)   # 'down'\n"
                    "link_report(True, 1000)    # 'up 1000 Mbit/s'\n"
                    "```"
                    + _lib_note(
                        detail=(
                            "`psutil.net_if_stats()` — у интерфейса поля\n"
                            "`isup` и `speed` (бит/с; для Mbit/s делите\n"
                            "на 1_000_000). Имя интерфейса зависит от ОС."
                        )
                    )
                ),
                "kind": "func",
                "target": "link_report",
                "xp": 30,
                "starter": (
                    "def link_report(up, speed_mbps):\n"
                    "    # 'down' или f-строка со скоростью\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [False, 1000], "expected": "down"},
                    {"args": [False, 0], "expected": "down"},
                    {"args": [True, 100], "expected": "up 100 Mbit/s"},
                    {"args": [True, 1000], "expected": "up 1000 Mbit/s"},
                    {"args": [True, 2500], "expected": "up 2500 Mbit/s"},
                ],
                "solution": (
                    "def link_report(up, speed_mbps):\n"
                    "    if not up:\n"
                    "        return 'down'\n"
                    "    return f'up {speed_mbps} Mbit/s'\n"
                ),
            },
            {
                "id": "l42t5",
                "title": "Суммарная видеопамять",
                "statement": (
                    "Реализуйте `gpu_memory_total(adapters)`. На входе список\n"
                    "пар `(имя, мегабайты)`. Верните сумму мегабайт. Пустой\n"
                    "список — `0` (видеокарт в снимке нет).\n\n"
                    "```python\n"
                    'gpu_memory_total([("Arc", 8192), ("Intel", 128)])  # 8320\n'
                    "gpu_memory_total([])  # 0\n"
                    "```"
                    + _lib_note(
                        detail=(
                            "`import pynvml` (драйвер NVIDIA) — объём VRAM\n"
                            "в МБ; встроенные GPU в задаче задаются числами."
                        )
                    )
                ),
                "kind": "func",
                "target": "gpu_memory_total",
                "xp": 30,
                "starter": (
                    "def gpu_memory_total(adapters):\n"
                    "    # сложите второй элемент каждой пары\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[("Arc", 8192), ("Intel", 128)]], "expected": 8320},
                    {"args": [[("RTX", 12288)]], "expected": 12288},
                    {"args": [[]], "expected": 0},
                ],
                "solution": (
                    "def gpu_memory_total(adapters):\n"
                    "    total = 0\n"
                    "    for _name, megabytes in adapters:\n"
                    "        total += megabytes\n"
                    "    return total\n"
                ),
            },
            {
                "id": "l42t6",
                "title": "Строка показателей",
                "statement": (
                    "Реализуйте `metrics_line(readings)`: список пар\n"
                    "`(имя, значение)` превратите в одну строку для панели\n"
                    "мониторинга. Пары отсортируйте по имени и запишите как\n"
                    "`имя=значение`, разделив запятой с пробелом. Пустой список —\n"
                    "пустая строка.\n\n"
                    "```python\n"
                    'metrics_line([("mem", 50), ("cpu", 20)])\n'
                    "# 'cpu=20, mem=50'\n"
                    "metrics_line([])  # ''\n"
                    "```"
                    + _lib_note(
                        detail=(
                            "снимок из `psutil`: например\n"
                            "`('mem', virtual_memory().percent)` и\n"
                            "`('cpu', cpu_percent())`, затем `metrics_line(...)`."
                        )
                    )
                ),
                "kind": "func",
                "target": "metrics_line",
                "xp": 40,
                "starter": (
                    "def metrics_line(readings):\n"
                    '    """Строка name=value через ", "; пары отсортированы по имени."""\n'
                    "    # sorted(readings) — по первому элементу кортежа (имени)\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [[("mem", 50), ("cpu", 20)]],
                        "expected": "cpu=20, mem=50",
                    },
                    {"args": [[("a", 1)]], "expected": "a=1"},
                    {"args": [[]], "expected": ""},
                ],
                "solution": (
                    "def metrics_line(readings):\n"
                    "    parts = [f'{name}={value}' for name, value in sorted(readings)]\n"
                    "    return ', '.join(parts)\n"
                ),
            },
            {
                "id": "l42t7",
                "title": "Сводный статус здоровья",
                "statement": (
                    "Реализуйте `health_status(cpu, mem)` по снимку загрузки CPU\n"
                    "и памяти (каждый показатель 0…100). Если число вне диапазона —\n"
                    "`None`. Иначе:\n\n"
                    "- `\"critical\"`, если хотя бы один показатель ≥ 90;\n"
                    "- иначе `\"warn\"`, если хотя бы один ≥ 70;\n"
                    "- иначе `\"ok\"`.\n\n"
                    "```python\n"
                    "health_status(50, 50)    # 'ok'\n"
                    "health_status(69, 69)    # 'ok'  (порог warn с 70)\n"
                    "health_status(70, 10)    # 'warn'\n"
                    "health_status(90, 10)    # 'critical'\n"
                    "health_status(50, 101)   # None\n"
                    "```"
                    + _lib_note(
                        detail=(
                            "`cpu=psutil.cpu_percent()` и\n"
                            "`mem=psutil.virtual_memory().percent` —\n"
                            "передайте оба в `health_status`."
                        )
                    )
                ),
                "kind": "func",
                "target": "health_status",
                "xp": 40,
                "starter": (
                    "def health_status(cpu, mem):\n"
                    '    """Статус ok/warn/critical по загрузке CPU и RAM 0…100."""\n'
                    "    # сначала проверка диапазона; critical (≥90) важнее warn (≥70)\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [50, 50], "expected": "ok"},
                    {"args": [69, 69], "expected": "ok"},
                    {"args": [70, 0], "expected": "warn"},
                    {"args": [10, 89], "expected": "warn"},
                    {"args": [90, 10], "expected": "critical"},
                    {"args": [10, 95], "expected": "critical"},
                    {"args": [-1, 50], "expected": None},
                    {"args": [50, 101], "expected": None},
                ],
                "solution": (
                    "def health_status(cpu, mem):\n"
                    "    for value in (cpu, mem):\n"
                    "        if value < 0 or value > 100:\n"
                    "            return None\n"
                    "    if cpu >= 90 or mem >= 90:\n"
                    "        return 'critical'\n"
                    "    if cpu >= 70 or mem >= 70:\n"
                    "        return 'warn'\n"
                    "    return 'ok'\n"
                ),
            },
            {
                "id": "l42t8",
                "title": "Полоска загрузки",
                "statement": (
                    "Реализуйте `level_bar(percent, width=10)` — мини-виджет для\n"
                    "панели мониторинга: квадратные скобки, внутри `#` под долю\n"
                    "заполнения, остальное `-`, затем пробел и `процент%`.\n"
                    "Долю считайте как `round(percent * width / 100)` и обрежьте\n"
                    "к диапазону 0…`width`. Аргументы — целые: `percent` от 0 до 100\n"
                    "включительно, `width` не меньше 1; иначе `None` — в том числе\n"
                    "когда `percent` передан как `None`.\n\n"
                    "```python\n"
                    "level_bar(0)           # '[----------] 0%'\n"
                    "level_bar(50, 10)      # '[#####-----] 50%'\n"
                    "level_bar(100, 4)      # '[####] 100%'\n"
                    "level_bar(100, 10)     # '[##########] 100%'\n"
                    "level_bar(101)         # None\n"
                    "```"
                    + _lib_note(
                        detail=(
                            "подставьте `percent` из `psutil` (RAM, CPU)\n"
                            'и напечатайте `level_bar(...)` в "Запустить".'
                        )
                    )
                ),
                "kind": "func",
                "target": "level_bar",
                "xp": 30,
                "starter": (
                    "def level_bar(percent, width=10):\n"
                    '    """Текстовая полоска загрузки или None, если аргументы неверны."""\n'
                    "    # сначала проверка диапазона; filled = round(...); '#' и '-'\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [0], "expected": "[----------] 0%"},
                    {"args": [50, 10], "expected": "[#####-----] 50%"},
                    {"args": [100, 10], "expected": "[##########] 100%"},
                    {"args": [100, 4], "expected": "[####] 100%"},
                    {"args": [15, 5], "expected": "[#----] 15%"},
                    {"args": [101], "expected": None},
                    {"args": [-1], "expected": None},
                    {"args": [50, 0], "expected": None},
                    {"args": [None], "expected": None},
                ],
                "solution": (
                    "def level_bar(percent, width=10):\n"
                    "    if percent is None:\n"
                    "        return None\n"
                    "    if percent < 0 or percent > 100:\n"
                    "        return None\n"
                    "    if width < 1:\n"
                    "        return None\n"
                    "    filled = round(percent * width / 100)\n"
                    "    filled = max(0, min(width, filled))\n"
                    "    return '[' + '#' * filled + '-' * (width - filled) + f'] {percent}%'\n"
                ),
            },
            {
                "id": "l42t9",
                "title": "Красивый размер в байтах",
                "statement": (
                    "Реализуйте `human_bytes(n)`: преобразуйте байты в строку\n"
                    "с единицей `Б`, `КБ`, `МБ`, `ГБ` или `ТБ`. Делите на 1024,\n"
                    "пока значение не меньше 1024 и единица не достигла `ТБ`.\n"
                    "Для байт верните целое вида `123 Б`, для остальных — одно\n"
                    "знак после запятой. Отрицательное число и `None` — `None`.\n\n"
                    "```python\n"
                    "human_bytes(1023)       # '1023 Б'\n"
                    "human_bytes(1024)       # '1.0 КБ'\n"
                    "human_bytes(1536)       # '1.5 КБ'\n"
                    "human_bytes(-1)         # None\n"
                    "```\n"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "human_bytes",
                "xp": 30,
                "starter": (
                    "def human_bytes(n):\n"
                    "    # 1024: Б → КБ → МБ → ГБ → ТБ\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [1023], "expected": "1023 Б"},
                    {"args": [1024], "expected": "1.0 КБ"},
                    {"args": [1536], "expected": "1.5 КБ"},
                    {"args": [1048576], "expected": "1.0 МБ"},
                    {"args": [1099511627776], "expected": "1.0 ТБ"},
                    {"args": [-1], "expected": None},
                    {"args": [None], "expected": None},
                ],
                "solution": (
                    "def human_bytes(n):\n"
                    "    if n is None or n < 0:\n"
                    "        return None\n"
                    "    units = ('Б', 'КБ', 'МБ', 'ГБ', 'ТБ')\n"
                    "    value = float(n)\n"
                    "    unit = units[0]\n"
                    "    for unit in units:\n"
                    "        if value < 1024 or unit == 'ТБ':\n"
                    "            break\n"
                    "        value /= 1024\n"
                    "    if unit == 'Б':\n"
                    "        return f'{int(value)} Б'\n"
                    "    return f'{value:.1f} {unit}'\n"
                ),
            },
            {
                "id": "l42t10",
                "title": "Состояние диска",
                "statement": (
                    "Реализуйте `disk_status(used, total)`: если числа неверны\n"
                    "(total ≤ 0, used < 0 или used > total), верните `None`.\n"
                    "Иначе округлите занятое место до процентов и верните:\n"
                    "`\"ok\"` при <70, `\"warn\"` при 70–89, `\"critical\"` при ≥90.\n\n"
                    "```python\n"
                    "disk_status(6, 10)     # 'ok'\n"
                    "disk_status(7, 10)     # 'warn'\n"
                    "disk_status(9, 10)     # 'critical'\n"
                    "disk_status(11, 10)    # None\n"
                    "```"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "disk_status",
                "xp": 30,
                "starter": (
                    "def disk_status(used, total):\n"
                    "    # проверка границ, затем round(used * 100 / total)\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [6, 10], "expected": "ok"},
                    {"args": [69, 100], "expected": "ok"},
                    {"args": [7, 10], "expected": "warn"},
                    {"args": [89, 100], "expected": "warn"},
                    {"args": [9, 10], "expected": "critical"},
                    {"args": [11, 10], "expected": None},
                    {"args": [1, 0], "expected": None},
                ],
                "solution": (
                    "def disk_status(used, total):\n"
                    "    if total <= 0 or used < 0 or used > total:\n"
                    "        return None\n"
                    "    percent = round(used * 100 / total)\n"
                    "    if percent < 70:\n"
                    "        return 'ok'\n"
                    "    if percent < 90:\n"
                    "        return 'warn'\n"
                    "    return 'critical'\n"
                ),
            },
            {
                "id": "l42t11",
                "title": "Температурная отметка",
                "statement": (
                    "Реализуйте `temperature_label(celsius)`: для датчика в °C.\n"
                    "Если температура ниже абсолютного нуля (-273.15 °C), верните\n"
                    "`None`. Ниже 40 — `\"cool\"`, от 40 до 79 включительно —\n"
                    '`"warm"`, от 80 — `"hot"`.\n\n'
                    "```python\n"
                    "temperature_label(35)    # 'cool'\n"
                    "temperature_label(40)    # 'warm'\n"
                    "temperature_label(80)    # 'hot'\n"
                    "temperature_label(-274)  # None\n"
                    "```"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "temperature_label",
                "xp": 30,
                "starter": (
                    "def temperature_label(celsius):\n"
                    "    # сначала абсолютный ноль, затем пороги cool/warm/hot\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [35], "expected": "cool"},
                    {"args": [39], "expected": "cool"},
                    {"args": [40], "expected": "warm"},
                    {"args": [79], "expected": "warm"},
                    {"args": [80], "expected": "hot"},
                    {"args": [-273.15], "expected": "cool"},
                    {"args": [-274], "expected": None},
                ],
                "solution": (
                    "def temperature_label(celsius):\n"
                    "    if celsius < -273.15:\n"
                    "        return None\n"
                    "    if celsius < 40:\n"
                    "        return 'cool'\n"
                    "    if celsius < 80:\n"
                    "        return 'warm'\n"
                    "    return 'hot'\n"
                ),
            },
            {
                "id": "l42t12",
                "title": "Красивая строка батареи",
                "statement": (
                    "Реализуйте `battery_report(percent, charging)`. При проценте\n"
                    "вне 0…100 верните `None`. Если зарядка включена, верните\n"
                    "`\"charging {percent}%\"`, иначе `\"battery {percent}%\"`.\n\n"
                    "```python\n"
                    "battery_report(42, False)  # 'battery 42%'\n"
                    "battery_report(42, True)   # 'charging 42%'\n"
                    "battery_report(101, True)  # None\n"
                    "```"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "battery_report",
                "xp": 30,
                "starter": (
                    "def battery_report(percent, charging):\n"
                    "    # сначала диапазон, затем имя режима\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [42, False], "expected": "battery 42%"},
                    {"args": [42, True], "expected": "charging 42%"},
                    {"args": [0, False], "expected": "battery 0%"},
                    {"args": [100, True], "expected": "charging 100%"},
                    {"args": [-1, False], "expected": None},
                    {"args": [101, True], "expected": None},
                ],
                "solution": (
                    "def battery_report(percent, charging):\n"
                    "    if percent < 0 or percent > 100:\n"
                    "        return None\n"
                    "    state = 'charging' if charging else 'battery'\n"
                    "    return f'{state} {percent}%'\n"
                ),
            },
            {
                "id": "l42t13",
                "title": "Красивое время аптайма",
                "statement": (
                    "Реализуйте `uptime_text(seconds)`: преобразуйте целые секунды\n"
                    "в строку `\"3 d 4 h 12 min\"`. Используйте деление нацело и остаток.\n"
                    "Для нулевого времени добавьте только минуты: `\"0 min\"`.\n"
                    "Отрицательное число или `None` — `None`.\n\n"
                    "```python\n"
                    "uptime_text(0)       # '0 min'\n"
                    "uptime_text(3723)    # '1 h 2 min'\n"
                    "uptime_text(90061)   # '1 d 1 h 1 min'\n"
                    "uptime_text(-1)      # None\n"
                    "```\n"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "uptime_text",
                "xp": 30,
                "starter": (
                    "def uptime_text(seconds):\n"
                    "    # d, h, m через // и %\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [0], "expected": "0 min"},
                    {"args": [3723], "expected": "1 h 2 min"},
                    {"args": [90061], "expected": "1 d 1 h 1 min"},
                    {"args": [86400], "expected": "1 d 0 min"},
                    {"args": [-1], "expected": None},
                    {"args": [None], "expected": None},
                ],
                "solution": (
                    "def uptime_text(seconds):\n"
                    "    if seconds is None or seconds < 0:\n"
                    "        return None\n"
                    "    days = seconds // 86400\n"
                    "    hours = (seconds % 86400) // 3600\n"
                    "    minutes = (seconds % 3600) // 60\n"
                    "    parts = []\n"
                    "    if days:\n"
                    "        parts.append(f'{days} d')\n"
                    "    if hours:\n"
                    "        parts.append(f'{hours} h')\n"
                    "    parts.append(f'{minutes} min')\n"
                    "    return ' '.join(parts)\n"
                ),
            },
            {
                "id": "l42t14",
                "title": "Проверка IPv4",
                "statement": (
                    "Реализуйте `parse_ipv4(text)`: строку из четырёх частей,\n"
                    "разделённых точкой, превратите в список целых чисел.\n"
                    "Пустые части, нецифровые символы и числа вне 0…255 — `None`.\n\n"
                    "```python\n"
                    "parse_ipv4('192.168.0.1')  # [192, 168, 0, 1]\n"
                    "parse_ipv4('127.0.0')     # None\n"
                    "parse_ipv4('10.0.0.256')  # None\n"
                    "```"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "parse_ipv4",
                "xp": 30,
                "starter": (
                    "def parse_ipv4(text):\n"
                    "    # split('.'), проверка len и isdigit()\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["192.168.0.1"], "expected": [192, 168, 0, 1]},
                    {"args": ["127.0.0.1"], "expected": [127, 0, 0, 1]},
                    {"args": ["127.0.0"], "expected": None},
                    {"args": ["10.0.0.256"], "expected": None},
                    {"args": ["a.0.0.1"], "expected": None},
                    {"args": [None], "expected": None},
                ],
                "solution": (
                    "def parse_ipv4(text):\n"
                    "    if text is None:\n"
                    "        return None\n"
                    "    parts = text.split('.')\n"
                    "    if len(parts) != 4:\n"
                    "        return None\n"
                    "    numbers = []\n"
                    "    for part in parts:\n"
                    "        if not part.isdigit():\n"
                    "            return None\n"
                    "        number = int(part)\n"
                    "        if number > 255:\n"
                    "            return None\n"
                    "        numbers.append(number)\n"
                    "    return numbers\n"
                ),
            },
            {
                "id": "l42t15",
                "title": "Свободное место на диске",
                "statement": (
                    "Реализуйте `disk_free_percent(free, total)`: долю свободного\n"
                    "места в процентах с `round`. Если `total <= 0`, `free < 0`\n"
                    "или `free > total`, верните `None`.\n\n"
                    "```python\n"
                    "disk_free_percent(25, 100)  # 25\n"
                    "disk_free_percent(1, 3)     # 33\n"
                    "disk_free_percent(101, 100) # None\n"
                    "```"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "disk_free_percent",
                "xp": 30,
                "starter": (
                    "def disk_free_percent(free, total):\n"
                    "    # проверка границ, затем round(free * 100 / total)\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [25, 100], "expected": 25},
                    {"args": [1, 3], "expected": 33},
                    {"args": [100, 100], "expected": 100},
                    {"args": [101, 100], "expected": None},
                    {"args": [-1, 100], "expected": None},
                    {"args": [10, 0], "expected": None},
                ],
                "solution": (
                    "def disk_free_percent(free, total):\n"
                    "    if total <= 0 or free < 0 or free > total:\n"
                    "        return None\n"
                    "    return round(free * 100 / total)\n"
                ),
            },
            {
                "id": "l42t16",
                "title": "Дата BIOS из WMI",
                "statement": (
                    "Реализуйте `wmi_date(text)`: строка WMI начинается с года,\n"
                    "месяца и дня в формате `YYYYMMDD...`. Верните `YYYY-MM-DD`.\n"
                    "Если в строке меньше 8 символов или `text` равен `None`,\n"
                    "верните пустую строку `\"\"`.\n\n"
                    "```python\n"
                    "wmi_date('20240101120000.000000+180')  # '2024-01-01'\n"
                    "wmi_date('20240229')                  # '2024-02-29'\n"
                    "wmi_date(None)                         # ''\n"
                    "```"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "wmi_date",
                "xp": 30,
                "starter": (
                    "def wmi_date(text):\n"
                    "    # первые 4, 4:6, 6:8 символа\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["20240101120000.000000+180"], "expected": "2024-01-01"},
                    {"args": ["20240229"], "expected": "2024-02-29"},
                    {"args": [None], "expected": ""},
                    {"args": ["202401"], "expected": ""},
                ],
                "solution": (
                    "def wmi_date(text):\n"
                    "    text = str(text or '')\n"
                    "    if len(text) < 8:\n"
                    "        return ''\n"
                    "    return f'{text[0:4]}-{text[4:6]}-{text[6:8]}'\n"
                ),
            },
            {
                "id": "l42t17",
                "title": "Сводка USB-устройств",
                "statement": (
                    "Реализуйте `usb_summary(devices)`: на входе список пар\n"
                    "`(название, подключено?)`, где флаг может быть `True` или\n"
                    "`False`. Верните строку вида `\"Включено: 2 из 3\"`. Пустой\n"
                    "список — `\"Включено: 0 из 0\"`.\n\n"
                    "```python\n"
                    'usb_summary([(\"Клавиатура\", True), (\"Мышь\", False)])\n'
                    "# 'Включено: 1 из 2'\n"
                    "usb_summary([])  # 'Включено: 0 из 0'\n"
                    "```"
                    + _lib_note_stdlib_only()
                ),
                "kind": "func",
                "target": "usb_summary",
                "xp": 30,
                "starter": (
                    "def usb_summary(devices):\n"
                    "    # total=len(devices), active=sum(1 for _name, connected in devices if connected)\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [[("Клавиатура", True), ("Мышь", False)]], "expected": "Включено: 1 из 2"},
                    {"args": [[("Тест", True), ("Камера", True)]], "expected": "Включено: 2 из 2"},
                    {"args": [[]], "expected": "Включено: 0 из 0"},
                ],
                "solution": (
                    "def usb_summary(devices):\n"
                    "    active = sum(1 for _name, connected in devices if connected)\n"
                    "    return f'Включено: {active} из {len(devices)}'\n"
                ),
            },
        ],
    },
]

__all__ = ["LESSONS_42"]
