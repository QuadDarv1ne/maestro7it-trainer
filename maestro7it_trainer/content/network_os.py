"""Уроки 32-34: сети и операционная система из стандартной библиотеки Python.

Расширенный модуль "Сети и ОС": адреса и порты (socket), HTTP-запросы
(urllib.request), пути и файлы (pathlib), переменные окружения и
аргументы командной строки (os, argparse), время и даты (datetime),
измерение времени выполнения (time).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

LESSONS_32_34 = [
    {
        "id": "l32",
        "title": "Сеть: адреса, порты и сокеты",
        "intro": (
            "Каждый компьютер в сети имеет адрес (IP), а каждая программа —\n"
            "порт (число от 0 до 65535). Обмен данными идёт через сокет —\n"
            "«розетку» между двумя программами:\n\n"
            "```python\n"
            "import socket\n"
            "\n"
            "sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\n"
            "sock.settimeout(3)        # не ждать ответа дольше 3 секунд\n"
            'sock.connect(("127.0.0.1", 8080))\n'
            'sock.sendall(b"ping")     # по сети байты, не строки!\n'
            "data = sock.recv(1024)    # прочитать до 1024 байт\n"
            "sock.close()\n"
            "```\n\n"
            "Адрес `127.0.0.1` (localhost) — «сам этот компьютер»: удобно\n"
            "для учебных программ. Сервер и клиент — две стороны одного\n"
            "разговора: сервер слушает порт, клиент подключается. Узнать\n"
            "адрес хоста можно через `socket.gethostbyname(host)`, а имя\n"
            "своей машины — `socket.gethostname()`.\n\n"
            "В задачах этого урока реальная сеть не нужна: сокеты\n"
            "проверяются на адресах localhost и разбором строк.\n\n"
            "**Пример в репозитории:** `examples/pcinfo/netinfo.py` — сетевые\n"
            "интерфейсы (`python examples/pcinfo/netinfo.py --offline`)."
        ),
        "tasks": [
            {
                "id": "l32t1",
                "title": "Разбор IP-адреса",
                "statement": (
                    "Реализуйте функцию `parse_ipv4(address)`, которая проверяет\n"
                    "строку с IPv4-адресом: четыре числа от 0 до 255, разделённые\n"
                    "точками. Верните список чисел, а если адрес неверный — `None`.\n\n"
                    "```python\n"
                    'parse_ipv4("192.168.1.1")   # [192, 168, 1, 1]\n'
                    'parse_ipv4("256.1.1.1")     # None (256 > 255)\n'
                    'parse_ipv4("1.2.3")         # None (не четыре части)\n'
                    'parse_ipv4("a.b.c.d")       # None (не числа)\n'
                    "```\n\n"
                    'Разделите строку методом `split(".")`, проверьте количество\n'
                    "частей и каждое число: строка из цифр (`isdigit`) и значение\n"
                    "не больше 255."
                ),
                "kind": "func",
                "target": "parse_ipv4",
                "xp": 30,
                "starter": (
                    "def parse_ipv4(address):\n"
                    "    # верните список из четырёх чисел или None\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["192.168.1.1"], "expected": [192, 168, 1, 1]},
                    {"args": ["0.0.0.0"], "expected": [0, 0, 0, 0]},
                    {"args": ["255.255.255.255"], "expected": [255, 255, 255, 255]},
                    {"args": ["256.1.1.1"], "expected": None},
                    {"args": ["1.2.3"], "expected": None},
                    {"args": ["1.2.3.4.5"], "expected": None},
                    {"args": ["a.b.c.d"], "expected": None},
                    {"args": [""], "expected": None},
                ],
                "solution": (
                    "def parse_ipv4(address):\n"
                    '    parts = address.split(".")\n'
                    "    if len(parts) != 4:\n"
                    "        return None\n"
                    "    numbers = []\n"
                    "    for part in parts:\n"
                    "        if not part.isdigit():\n"
                    "            return None\n"
                    "        value = int(part)\n"
                    "        if value > 255:\n"
                    "            return None\n"
                    "        numbers.append(value)\n"
                    "    return numbers\n"
                ),
            },
            {
                "id": "l32t2",
                "title": "Проверка номера порта",
                "statement": (
                    "Реализуйте функцию `check_port(port)`: верните `True`, если\n"
                    "`port` — корректный номер порта (целое число от 1 до 65535),\n"
                    "иначе `False`. Строки и дробные числа портом не являются.\n\n"
                    "```python\n"
                    "check_port(80)      # True\n"
                    "check_port(8080)    # True\n"
                    "check_port(0)       # False (порт 0 зарезервирован)\n"
                    "check_port(65536)   # False (слишком большой)\n"
                    'check_port("80")    # False (строка — не порт)\n'
                    "```\n\n"
                    "Проверка типа: `isinstance(port, int)`, но осторожно —\n"
                    "`bool` в Python тоже `int`, порт `True` некорректен."
                ),
                "kind": "func",
                "target": "check_port",
                "xp": 20,
                "starter": (
                    "def check_port(port):\n    # целое от 1 до 65535? True или False\n    pass\n"
                ),
                "tests": [
                    {"args": [80], "expected": True},
                    {"args": [65535], "expected": True},
                    {"args": [1], "expected": True},
                    {"args": [0], "expected": False},
                    {"args": [-1], "expected": False},
                    {"args": [65536], "expected": False},
                    {"args": ["80"], "expected": False},
                    {"args": [True], "expected": False},
                    {"args": [3.5], "expected": False},
                ],
                "solution": (
                    "def check_port(port):\n"
                    "    if isinstance(port, bool) or not isinstance(port, int):\n"
                    "        return False\n"
                    "    return 1 <= port <= 65535\n"
                ),
            },
            {
                "id": "l32t3",
                "title": "Имя хоста в адрес",
                "statement": (
                    "Реализуйте функцию `describe_host(host)`, которая возвращает\n"
                    "словарь с описанием хоста:\n\n"
                    '- `"name"` — имя хоста;\n'
                    '- `"ip"` — первый IPv4-адрес этого имени;\n'
                    '- `"loopback"` — `True`, если адрес начинается с `"127."`.\n\n'
                    "Для адресации используйте `socket.gethostbyname(host)`.\n\n"
                    "```python\n"
                    'describe_host("localhost")\n'
                    "# {'name': 'localhost', 'ip': '127.0.0.1', 'loopback': True}\n"
                    "```\n\n"
                    "Если хост не найден, `gethostbyname` поднимает\n"
                    "`socket.gaierror` — поймайте его и верните `None`."
                ),
                "kind": "func",
                "target": "describe_host",
                "xp": 30,
                "starter": (
                    "import socket\n"
                    "\n"
                    "\n"
                    "def describe_host(host):\n"
                    "    # {'name': ..., 'ip': ..., 'loopback': ...} или None\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": ["localhost"],
                        "expected": {"name": "localhost", "ip": "127.0.0.1", "loopback": True},
                    },
                ],
                "solution": (
                    "import socket\n"
                    "\n"
                    "\n"
                    "def describe_host(host):\n"
                    "    try:\n"
                    "        ip = socket.gethostbyname(host)\n"
                    "    except socket.gaierror:\n"
                    "        return None\n"
                    "    return {\n"
                    '        "name": host,\n'
                    '        "ip": ip,\n'
                    '        "loopback": ip.startswith("127."),\n'
                    "    }\n"
                ),
            },
            {
                "id": "l32t4",
                "title": "Эхо-сервер в словаре",
                "statement": (
                    "Клиент и сервер обмениваются сообщениями. Реализуйте функцию\n"
                    "`echo_session(messages)`, которая имитирует разговор с эхо-\n"
                    "сервером: верните список ответов сервера, где каждый ответ —\n"
                    "это сообщение клиента в верхнем регистре с префиксом\n"
                    '`"ECHO: ".\n\n'
                    "```python\n"
                    'echo_session(["hello", "bye"])\n'
                    "# ['ECHO: HELLO', 'ECHO: BYE']\n"
                    "```\n\n"
                    "Не забудьте: по сети строки передаются байтами, но здесь\n"
                    "работаем со строками — как после `recv().decode()`."
                ),
                "kind": "func",
                "target": "echo_session",
                "xp": 20,
                "starter": (
                    "def echo_session(messages):\n"
                    "    # каждое сообщение -> 'ECHO: ' + верхний регистр\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [["hello", "bye"]], "expected": ["ECHO: HELLO", "ECHO: BYE"]},
                    {"args": [[]], "expected": []},
                    {"args": [["ping"]], "expected": ["ECHO: PING"]},
                ],
                "solution": (
                    "def echo_session(messages):\n"
                    '    return ["ECHO: " + message.upper() for message in messages]\n'
                ),
            },
        ],
    },
    {
        "id": "l33",
        "title": "HTTP-запросы без библиотек",
        "intro": (
            "Веб — это HTTP: клиент отправляет запрос (метод, адрес,\n"
            "заголовки), сервер отвечает (код, заголовки, тело). В Python\n"
            "есть два уровня:\n\n"
            "```python\n"
            "from urllib.request import urlopen\n"
            "from urllib.parse import urlencode\n"
            "\n"
            'url = "https://api.example.com/search?" + urlencode({"q": "python"})\n'
            "with urlopen(url, timeout=5) as response:\n"
            "    status = response.status        # 200 — успех\n"
            '    body = response.read().decode("utf-8")\n'
            "```\n\n"
            "Код ответа говорит о результате: `200` — успех, `404` —\n"
            "страница не найдена, `500` — ошибка сервера. Строка запроса\n"
            "(после `?`) собирается из пар «ключ=значение», причём\n"
            "пробелы и русские буквы надо кодировать — это делает\n"
            "`urlencode` и `quote`.\n\n"
            "В задачах урока сеть не используется: разбираем уже готовые\n"
            "строки ответов и собираем корректные URL."
        ),
        "tasks": [
            {
                "id": "l33t1",
                "title": "Собираем URL с параметрами",
                "statement": (
                    "Реализуйте функцию `build_query(base, params)`, которая\n"
                    "прикрепляет к адресу `base` строку запроса из словаря\n"
                    "`params`: пары «ключ=значение» через `&`, ключи в отсортированном\n"
                    "порядке, значения кодируются `urllib.parse.quote`\n"
                    "(пробел — `%20`). Если `params` пуст — верните `base`\n"
                    "без изменений.\n\n"
                    "```python\n"
                    'build_query("https://api.test/search", {"q": "py thon", "page": 2})\n'
                    "# 'https://api.test/search?page=2&q=py%20thon'\n"
                    'build_query("https://api.test", {})\n'
                    "# 'https://api.test'\n"
                    "```\n\n"
                    "Сортировка важна: одинаковый URL проще кешировать и\n"
                    "сравнивать в тестах."
                ),
                "kind": "func",
                "target": "build_query",
                "xp": 30,
                "starter": (
                    "from urllib.parse import quote\n"
                    "\n"
                    "\n"
                    "def build_query(base, params):\n"
                    "    # base?key1=value1&key2=value2 (ключи отсортированы)\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": ["https://api.test/search", {"q": "py thon", "page": 2}],
                        "expected": "https://api.test/search?page=2&q=py%20thon",
                    },
                    {"args": ["https://api.test", {}], "expected": "https://api.test"},
                    {
                        "args": ["https://a.ru", {"b": "1", "a": "2"}],
                        "expected": "https://a.ru?a=2&b=1",
                    },
                ],
                "solution": (
                    "from urllib.parse import quote\n"
                    "\n"
                    "\n"
                    "def build_query(base, params):\n"
                    "    if not params:\n"
                    "        return base\n"
                    "    pairs = []\n"
                    "    for key in sorted(params):\n"
                    "        value = quote(str(params[key]))\n"
                    '        pairs.append(str(key) + "=" + value)\n'
                    '    return base + "?" + "&".join(pairs)\n'
                ),
            },
            {
                "id": "l33t2",
                "title": "Разбор строки запроса",
                "statement": (
                    "Реализуйте функцию `parse_query(query)`, которая разбирает\n"
                    'строку запроса URL (текст после `?`) в словарь: `"a=1&b=2"`\n'
                    'превращается в `{"a": "1", "b": "2"}`. Значения декодируй\n'
                    "`urllib.parse.unquote` (`%20` — пробел). Пары без знака `=`\n"
                    "пропускайте. Пустая строка — пустой словарь.\n\n"
                    "```python\n"
                    'parse_query("q=py%20thon&page=2")\n'
                    "# {'q': 'py thon', 'page': '2'}\n"
                    'parse_query("")          # {}\n'
                    'parse_query("flag")      # {} (пары без = нет)\n'
                    "```"
                ),
                "kind": "func",
                "target": "parse_query",
                "xp": 30,
                "starter": (
                    "from urllib.parse import unquote\n"
                    "\n"
                    "\n"
                    "def parse_query(query):\n"
                    "    # строка после '?' -> словарь {ключ: значение}\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": ["q=py%20thon&page=2"],
                        "expected": {"q": "py thon", "page": "2"},
                    },
                    {"args": [""], "expected": {}},
                    {"args": ["flag"], "expected": {}},
                    {"args": ["a=1&b=2"], "expected": {"a": "1", "b": "2"}},
                ],
                "solution": (
                    "from urllib.parse import unquote\n"
                    "\n"
                    "\n"
                    "def parse_query(query):\n"
                    "    result = {}\n"
                    '    for pair in query.split("&"):\n'
                    '        if "=" not in pair:\n'
                    "            continue\n"
                    '        key, value = pair.split("=", 1)\n'
                    "        result[key] = unquote(value)\n"
                    "    return result\n"
                ),
            },
            {
                "id": "l33t3",
                "title": "Читаем статус ответа",
                "statement": (
                    "Реализуйте функцию `describe_status(code)`, которая по HTTP-\n"
                    'коду ответа возвращает категорию: `"ok"` для 2xx (от 200 до\n'
                    '299), `"redirect"` для 3xx (от 300 до 399), `"client_error"`\n'
                    'для 4xx (от 400 до 499), `"server_error"` для 5xx (от 500\n'
                    'до 599), иначе `"unknown"`.\n\n'
                    "```python\n"
                    "describe_status(200)   # 'ok'\n"
                    "describe_status(404)   # 'client_error'\n"
                    "describe_status(503)   # 'server_error'\n"
                    "describe_status(600)   # 'unknown'\n"
                    "```"
                ),
                "kind": "func",
                "target": "describe_status",
                "xp": 20,
                "starter": (
                    "def describe_status(code):\n"
                    "    # 'ok' / 'redirect' / 'client_error' / 'server_error' / 'unknown'\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [200], "expected": "ok"},
                    {"args": [299], "expected": "ok"},
                    {"args": [301], "expected": "redirect"},
                    {"args": [404], "expected": "client_error"},
                    {"args": [500], "expected": "server_error"},
                    {"args": [503], "expected": "server_error"},
                    {"args": [600], "expected": "unknown"},
                    {"args": [99], "expected": "unknown"},
                ],
                "solution": (
                    "def describe_status(code):\n"
                    "    if 200 <= code < 300:\n"
                    '        return "ok"\n'
                    "    if 300 <= code < 400:\n"
                    '        return "redirect"\n'
                    "    if 400 <= code < 500:\n"
                    '        return "client_error"\n'
                    "    if 500 <= code < 600:\n"
                    '        return "server_error"\n'
                    '    return "unknown"\n'
                ),
            },
            {
                "id": "l33t4",
                "title": "Разбор заголовков",
                "statement": (
                    'HTTP-заголовки приходят строками вида `"Имя: значение"`.\n'
                    "Реализуйте функцию `parse_headers(lines)`, которая собирает\n"
                    "их в словарь: имя — в нижнем регистре, значение — без пробелов\n"
                    "по краям. Строки без двоеточия пропускайте.\n\n"
                    "```python\n"
                    'parse_headers(["Content-Type: text/html", "Server : nginx"])\n'
                    "# {'content-type': 'text/html', 'server': 'nginx'}\n"
                    'parse_headers(["no colon here"])   # {}\n'
                    "```"
                ),
                "kind": "func",
                "target": "parse_headers",
                "xp": 20,
                "starter": (
                    "def parse_headers(lines):\n"
                    "    # {'имя': 'значение'}, имя в нижнем регистре\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [["Content-Type: text/html", "Server : nginx"]],
                        "expected": {"content-type": "text/html", "server": "nginx"},
                    },
                    {"args": [["no colon here"]], "expected": {}},
                    {"args": [[]], "expected": {}},
                ],
                "solution": (
                    "def parse_headers(lines):\n"
                    "    headers = {}\n"
                    "    for line in lines:\n"
                    '        if ":" not in line:\n'
                    "            continue\n"
                    '        name, value = line.split(":", 1)\n'
                    "        headers[name.strip().lower()] = value.strip()\n"
                    "    return headers\n"
                ),
            },
        ],
    },
    {
        "id": "l34",
        "title": "ОС: пути, окружение и время",
        "intro": (
            "Программы живут не в вакууме: они читают файлы, смотрят\n"
            "переменные окружения, измеряют время. Инструменты Python:\n\n"
            "```python\n"
            "import os\n"
            "from pathlib import Path\n"
            "from datetime import datetime\n"
            "import time\n"
            "\n"
            'path = Path.home() / "students" / "grade.txt"   # кроссплатформенный путь\n'
            'os.environ.get("M7T_HOME", "")     # переменная окружения\n'
            "datetime.now().strftime(\"%Y-%m-%d\")  # '2026-12-07'\n"
            "start = time.perf_counter()          # замер времени выполнения\n"
            "```\n\n"
            "`pathlib` строит путь из частей через `/` и одинаково работает\n"
            "на Windows (`\\`) и Linux (`/`). Переменные окружения — способ\n"
            "передать программе настройки без изменения кода. `strftime`\n"
            "превращает дату в строку по шаблону, `perf_counter` — самый\n"
            "точный таймер для замеров."
        ),
        "tasks": [
            {
                "id": "l34t1",
                "title": "Строим путь из частей",
                "statement": (
                    "Реализуйте функцию `build_path(folder, name, ext)`, которая\n"
                    "собирает путь `folder/name.ext` через `pathlib.Path` и\n"
                    "возвращает его строкой в POSIX-виде (разделитель `/`, метод\n"
                    "`as_posix()`). Пустая папка — путь только из имени с\n"
                    "расширением.\n\n"
                    "```python\n"
                    'build_path("docs", "report", "txt")   # \'docs/report.txt\'\n'
                    'build_path("", "readme", "md")        # \'readme.md\'\n'
                    'build_path("a/b", "f", "csv")         # \'a/b/f.csv\'\n'
                    "```\n\n"
                    "POSIX-вид удобен для URL и тестов: путь одинаково читается\n"
                    "на Windows и Linux. Расширение добавляйте к имени через\n"
                    '`name + "." + ext`.'
                ),
                "kind": "func",
                "target": "build_path",
                "xp": 20,
                "starter": (
                    "from pathlib import Path\n"
                    "\n"
                    "\n"
                    "def build_path(folder, name, ext):\n"
                    "    # folder/name.ext строкой в POSIX-виде (или name.ext)\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["docs", "report", "txt"], "expected": "docs/report.txt"},
                    {"args": ["", "readme", "md"], "expected": "readme.md"},
                    {"args": ["a/b", "f", "csv"], "expected": "a/b/f.csv"},
                ],
                "solution": (
                    "from pathlib import Path\n"
                    "\n"
                    "\n"
                    "def build_path(folder, name, ext):\n"
                    '    filename = name + "." + ext\n'
                    "    if folder:\n"
                    "        return (Path(folder) / filename).as_posix()\n"
                    "    return Path(filename).as_posix()\n"
                ),
            },
            {
                "id": "l34t2",
                "title": "Настройки в словаре",
                "statement": (
                    "Настройки программы часто хранят в окружении — словаре\n"
                    "`os.environ`. Реализуйте функцию `read_setting(env, name,\n"
                    "default)`, которая возвращает значение из словаря `env` по\n"
                    "ключу `name`, приведённое к нижнему регистру. Если ключа\n"
                    "нет — верните `default` как есть (не трогая регистр).\n\n"
                    "```python\n"
                    'read_setting({"M7T_MODE": "FAST"}, "M7T_MODE", "slow")\n'
                    "# 'fast'\n"
                    'read_setting({}, "M7T_MODE", "Auto")   # \'Auto\'\n'
                    "```\n\n"
                    "Словарь работает как `os.environ`: `env.get(name)` вернёт\n"
                    "значение или `None`, если ключа нет."
                ),
                "kind": "func",
                "target": "read_setting",
                "xp": 20,
                "starter": (
                    "def read_setting(env, name, default):\n"
                    "    # env[name] в нижнем регистре или default\n"
                    "    pass\n"
                ),
                "tests": [
                    {
                        "args": [{"M7T_MODE": "FAST"}, "M7T_MODE", "slow"],
                        "expected": "fast",
                    },
                    {"args": [{}, "M7T_MODE", "Auto"], "expected": "Auto"},
                    {
                        "args": [{"A": "MixEd"}, "A", ""],
                        "expected": "mixed",
                    },
                ],
                "solution": (
                    "def read_setting(env, name, default):\n"
                    "    value = env.get(name)\n"
                    "    if value is None:\n"
                    "        return default\n"
                    "    return value.lower()\n"
                ),
            },
            {
                "id": "l34t3",
                "title": "Дата в строку и обратно",
                "statement": (
                    "Реализуйте две функции:\n\n"
                    '- `format_day(year, month, day)` — строка `"ГГГГ-ММ-ДД"`\n'
                    '  из чисел (`strftime("%Y-%m-%d")`);\n'
                    "- `parse_day(text)` — кортеж `(year, month, day)` из строки\n"
                    "  этого формата (`datetime.strptime`).\n\n"
                    "```python\n"
                    "format_day(2026, 12, 7)          # '2026-12-07'\n"
                    'parse_day("2026-12-07")          # (2026, 12, 7)\n'
                    "format_day(2026, 3, 5)           # '2026-03-05' (нули слева!)\n"
                    "```\n\n"
                    "Если строка не соответствует формату, `strptime` поднимает\n"
                    "`ValueError` — в `parse_day` поймайте его и верните `None`."
                ),
                "kind": "func",
                "target": "format_day",
                "xp": 30,
                "starter": (
                    "from datetime import datetime\n"
                    "\n"
                    "\n"
                    "def format_day(year, month, day):\n"
                    "    # 'ГГГГ-ММ-ДД'\n"
                    "    pass\n"
                    "\n"
                    "\n"
                    "def parse_day(text):\n"
                    "    # (year, month, day) или None\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": [2026, 12, 7], "expected": "2026-12-07"},
                    {"args": [2026, 3, 5], "expected": "2026-03-05"},
                    {"args": [1999, 1, 1], "expected": "1999-01-01"},
                ],
                "solution": (
                    "from datetime import datetime\n"
                    "\n"
                    "\n"
                    "def format_day(year, month, day):\n"
                    '    return datetime(year, month, day).strftime("%Y-%m-%d")\n'
                    "\n"
                    "\n"
                    "def parse_day(text):\n"
                    "    try:\n"
                    '        parsed = datetime.strptime(text, "%Y-%m-%d")\n'
                    "    except ValueError:\n"
                    "        return None\n"
                    "    return (parsed.year, parsed.month, parsed.day)\n"
                ),
            },
            {
                "id": "l34t4",
                "title": "Замер времени выполнения",
                "statement": (
                    "Реализуйте функцию `is_fast_enough(action, limit_ms)`, которая\n"
                    "измеряет время выполнения `action()` таймером\n"
                    "`time.perf_counter()` и возвращает `True`, если прошло меньше\n"
                    "`limit_ms` миллисекунд, иначе `False`.\n\n"
                    "```python\n"
                    "is_fast_enough(lambda: sum(range(1000)), 500)   # True\n"
                    "is_fast_enough(lambda: time.sleep(0.2), 100)    # False\n"
                    "```\n\n"
                    "Миллисекунды — это секунды, умноженные на 1000:\n"
                    "`(end - start) * 1000 < limit_ms`."
                ),
                "kind": "func",
                "target": "is_fast_enough",
                "xp": 30,
                "starter": (
                    "import time\n"
                    "\n"
                    "\n"
                    "def is_fast_enough(action, limit_ms):\n"
                    "    # True, если action() выполнился быстрее limit_ms миллисекунд\n"
                    "    pass\n"
                ),
                "tests": [
                    {"args": ["sum_range", 500], "expected": True},
                    {"args": ["sleep_short", 50], "expected": False},
                ],
                "solution": (
                    "import time\n"
                    "\n"
                    "\n"
                    "def is_fast_enough(action, limit_ms):\n"
                    "    actions = {\n"
                    '        "sum_range": lambda: sum(range(1000)),\n'
                    '        "sleep_short": lambda: time.sleep(0.2),\n'
                    "    }\n"
                    "    start = time.perf_counter()\n"
                    "    actions[action]()\n"
                    "    elapsed = (time.perf_counter() - start) * 1000\n"
                    "    return elapsed < limit_ms\n"
                ),
            },
        ],
    },
]

__all__ = ["LESSONS_32_34"]
