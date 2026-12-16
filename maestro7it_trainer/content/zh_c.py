"""Chinese translations of lessons l32-l34 (networking and OS).

Part C of the zh content split: extends zh_a (l01-l15) and
zh_b (l16-l31) with the new advanced module.

Author: Dupley Maxim Igorevich, Maestro7IT Programming School.
"""

from typing import Any, Dict

TRANSLATIONS: Dict[str, Any] = {
    "lesson.l32": {
        "title": "网络：地址、端口与套接字",
        "intro": (
            "每台计算机在网络中都有一个地址（IP），每个程序都有一个\n"
            "端口（0 到 65535 之间的数字）。数据通过套接字——两个程序\n"
            "之间的“插座”进行交换：\n"
            "\n"
            "```python\n"
            "import socket\n"
            "\n"
            "sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\n"
            "sock.settimeout(3)        # 等待响应不超过 3 秒\n"
            "sock.connect(('127.0.0.1', 8080))\n"
            "sock.sendall(b'ping')     # 网络上传送的是字节，不是字符串！\n"
            "data = sock.recv(1024)    # 读取最多 1024 字节\n"
            "sock.close()\n"
            "```\n"
            "\n"
            "地址 `127.0.0.1`（localhost）表示“就是这台计算机”：非常适合\n"
            "教学程序。服务器和客户端是同一次对话的两端：服务器监听\n"
            "端口，客户端连接。主机地址可以用 `socket.gethostbyname(host)`\n"
            "获取，本机名称用 `socket.gethostname()`。\n"
            "\n"
            "本课的任务不需要真实网络：套接字在 localhost 地址上\n"
            "检查，并通过解析字符串来练习。\n"
            "\n"
            "**仓库示例：** `examples/pcinfo/netinfo.py` — 网络接口\n"
            "（`python examples/pcinfo/netinfo.py --offline`）。"
        ),
    },
    "task.l32t1": {
        "title": "解析 IP 地址",
        "statement": (
            "实现函数 `parse_ipv4(address)`：检查 IPv4 地址字符串——四个\n"
            "用点分隔的 0 到 255 的数字。返回数字列表；地址错误时返回\n"
            "`None`。\n"
            "\n"
            "```python\n"
            "parse_ipv4('192.168.1.1')   # [192, 168, 1, 1]\n"
            "parse_ipv4('256.1.1.1')     # None (256 > 255)\n"
            "parse_ipv4('1.2.3')         # None (不是四段)\n"
            "parse_ipv4('a.b.c.d')       # None (不是数字)\n"
            "```\n"
            "\n"
            "用 `split('.')` 分割字符串，检查段数和每个数字：字符串\n"
            "由数字组成（`isdigit`），且值不超过 255。"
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
    "hint.l32t1": "用 split('.') 分割；不是四段就返回 None；每段用 isdigit 检查，值不超过 255，否则返回 None。",
    "task.l32t2": {
        "title": "检查端口号",
        "statement": (
            "实现函数 `check_port(port)`：如果 `port` 是有效端口号\n"
            "（1 到 65535 之间的整数）返回 `True`，否则返回 `False`。\n"
            "字符串和小数都不是端口。\n"
            "\n"
            "```python\n"
            "check_port(80)      # True\n"
            "check_port(8080)    # True\n"
            "check_port(0)       # False (端口 0 被保留)\n"
            "check_port(65536)   # False (太大)\n"
            "check_port('80')    # False (字符串不是端口)\n"
            "```\n"
            "\n"
            "类型检查用 `isinstance(port, int)`，但要小心——\n"
            "`bool` 在 Python 中也是 `int`，端口 `True` 无效。"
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
    "hint.l32t2": "用 isinstance(port, int) 检查并排除 bool；返回 1 <= port <= 65535。",
    "task.l32t3": {
        "title": "主机名转地址",
        "statement": (
            "实现函数 `describe_host(host)`，返回描述主机的字典：\n"
            "\n"
            '- `"name"` — 主机名；\n'
            '- `"ip"` — 该名称的第一个 IPv4 地址；\n'
            '- `"loopback"` — 如果地址以 `"127."` 开头则为 `True`。\n'
            "\n"
            "地址解析用 `socket.gethostbyname(host)`。\n"
            "\n"
            "```python\n"
            "describe_host('localhost')\n"
            "# {'name': 'localhost', 'ip': '127.0.0.1', 'loopback': True}\n"
            "```\n"
            "\n"
            "如果找不到主机，`gethostbyname` 会抛出\n"
            "`socket.gaierror`——捕获它并返回 `None`。"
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
    "hint.l32t3": "try: ip = socket.gethostbyname(host)；except socket.gaierror: 返回 None；返回 {'name': host, 'ip': ip, 'loopback': ip.startswith('127.')}。",
    "task.l32t4": {
        "title": "字典里的回声服务器",
        "statement": (
            "客户端和服务器交换消息。实现函数 `echo_session(messages)`，\n"
            "模拟与回声服务器的对话：返回服务器回复列表，每个回复是\n"
            '客户端消息的大写形式，加上前缀 `"ECHO: "`。\n'
            "\n"
            "```python\n"
            "echo_session(['hello', 'bye'])\n"
            "# ['ECHO: HELLO', 'ECHO: BYE']\n"
            "```\n"
            "\n"
            "别忘了：网络上传送的是字节，但这里处理字符串——\n"
            "就像 `recv().decode()` 之后那样。"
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
    "hint.l32t4": "列表推导式：每个消息取 'ECHO: ' + message.upper()。",
    "lesson.l33": {
        "title": "不用库的 HTTP 请求",
        "intro": (
            "网络就是 HTTP：客户端发送请求（方法、地址、\n"
            "头部），服务器回复（状态码、头部、正文）。Python\n"
            "有两个层次：\n"
            "\n"
            "```python\n"
            "from urllib.request import urlopen\n"
            "from urllib.parse import urlencode\n"
            "\n"
            "url = 'https://api.example.com/search?' + urlencode({'q': 'python'})\n"
            "with urlopen(url, timeout=5) as response:\n"
            "    status = response.status        # 200 — 成功\n"
            "    body = response.read().decode('utf-8')\n"
            "```\n"
            "\n"
            "状态码说明结果：`200` — 成功，`404` —\n"
            "页面未找到，`500` — 服务器错误。查询字符串\n"
            "（`?` 之后）由“键=值”对组成，其中\n"
            "空格和中文需要编码——由\n"
            "`urlencode` 和 `quote` 完成。\n"
            "\n"
            "本课任务不使用网络：我们解析现成的\n"
            "响应字符串并组装正确的 URL。"
        ),
    },
    "task.l33t1": {
        "title": "构建带参数的 URL",
        "statement": (
            "实现函数 `build_query(base, params)`，把由字典 `params`\n"
            "生成的查询字符串附加到地址 `base`：用 `&` 连接“键=值”对，\n"
            "键按排序顺序，值用 `urllib.parse.quote` 编码\n"
            "（空格变成 `%20`）。如果 `params` 为空——返回 `base`\n"
            "不变。\n"
            "\n"
            "```python\n"
            "build_query('https://api.test/search', {'q': 'py thon', 'page': 2})\n"
            "# 'https://api.test/search?page=2&q=py%20thon'\n"
            "build_query('https://api.test', {})\n"
            "# 'https://api.test'\n"
            "```\n"
            "\n"
            "排序很重要：相同的 URL 更容易缓存和\n"
            "在测试中比较。"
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
    "hint.l33t1": "if not params: 返回 base；for key in sorted(params): pairs.append(str(key) + '=' + quote(str(params[key])))；返回 base + '?' + '&'.join(pairs)。",
    "task.l33t2": {
        "title": "解析查询字符串",
        "statement": (
            "实现函数 `parse_query(query)`，把 URL 查询字符串（`?` 之后的\n"
            '文本）解析成字典：`"a=1&b=2"` 变成 `{"a": "1", "b": "2"}`。\n'
            "值用 `urllib.parse.unquote` 解码（`%20` — 空格）。没有 `=`\n"
            "的对跳过。空字符串——空字典。\n"
            "\n"
            "```python\n"
            "parse_query('q=py%20thon&page=2')\n"
            "# {'q': 'py thon', 'page': '2'}\n"
            "parse_query('')          # {}\n"
            "parse_query('flag')      # {} (没有 = 的对)\n"
            "```"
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
    "hint.l33t2": "对 query.split('&') 的每一对：没有 '=' 就跳过；key, value = pair.split('=', 1)；result[key] = unquote(value)。",
    "task.l33t3": {
        "title": "读取响应状态",
        "statement": (
            "实现函数 `describe_status(code)`，根据 HTTP\n"
            '响应码返回类别：2xx（200 到 299）返回 `"ok"`，3xx（300 到\n'
            '399）返回 `"redirect"`，4xx（400 到 499）返回 `"client_error"`，\n'
            '5xx（500 到 599）返回 `"server_error"`，否则返回 `"unknown"`。\n'
            "\n"
            "```python\n"
            "describe_status(200)   # 'ok'\n"
            "describe_status(404)   # 'client_error'\n"
            "describe_status(503)   # 'server_error'\n"
            "describe_status(600)   # 'unknown'\n"
            "```"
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
    "hint.l33t3": "按区间判断：200<=code<300 → 'ok'；300..399 → 'redirect'；400..499 → 'client_error'；500..599 → 'server_error'；否则 'unknown'。",
    "task.l33t4": {
        "title": "解析头部",
        "statement": (
            'HTTP 头部以 `"名称: 值"` 形式的字符串到达。\n'
            "实现函数 `parse_headers(lines)`，把它们收集成\n"
            "字典：名称转小写，值去掉两端空格。没有冒号的\n"
            "行跳过。\n"
            "\n"
            "```python\n"
            "parse_headers(['Content-Type: text/html', 'Server : nginx'])\n"
            "# {'content-type': 'text/html', 'server': 'nginx'}\n"
            "parse_headers(['no colon here'])   # {}\n"
            "```"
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
    "hint.l33t4": "对每一行：没有 ':' 就跳过；name, value = line.split(':', 1)；headers[name.strip().lower()] = value.strip()。",
    "lesson.l34": {
        "title": "操作系统：路径、环境与时间",
        "intro": (
            "程序不是生活在真空里：它们读取文件、查看\n"
            "环境变量、测量时间。Python 工具：\n"
            "\n"
            "```python\n"
            "import os\n"
            "from pathlib import Path\n"
            "from datetime import datetime\n"
            "import time\n"
            "\n"
            "path = Path.home() / 'students' / 'grade.txt'   # 跨平台路径\n"
            "os.environ.get('M7T_HOME', '')     # 环境变量\n"
            "datetime.now().strftime('%Y-%m-%d')  # '2026-12-07'\n"
            "start = time.perf_counter()          # 测量执行时间\n"
            "```\n"
            "\n"
            "`pathlib` 用 `/` 把路径各部分拼接，在 Windows 和\n"
            "Linux 上行为一致。环境变量是给程序\n"
            "传递设置而无需修改代码的方式。`strftime`\n"
            "按模板把日期变成字符串，`perf_counter` 是测量\n"
            "最精确的计时器。"
        ),
    },
    "task.l34t1": {
        "title": "从各部分构建路径",
        "statement": (
            "实现函数 `build_path(folder, name, ext)`，用 `pathlib.Path`\n"
            "组装路径 `folder/name.ext`，并以 POSIX 形式返回字符串\n"
            "（分隔符 `/`，方法 `as_posix()`）。空文件夹——路径只有\n"
            "带扩展名的名称。\n"
            "\n"
            "```python\n"
            "build_path('docs', 'report', 'txt')   # 'docs/report.txt'\n"
            "build_path('', 'readme', 'md')        # 'readme.md'\n"
            "build_path('a/b', 'f', 'csv')         # 'a/b/f.csv'\n"
            "```\n"
            "\n"
            "POSIX 形式适合 URL 和测试：路径在 Windows 和 Linux 上\n"
            "读起来一样。用 `name + '.' + ext` 把扩展名加到名称上。"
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
    "hint.l34t1": "filename = name + '.' + ext；如果 folder 非空用 (Path(folder) / filename).as_posix()，否则 Path(filename).as_posix()。",
    "task.l34t2": {
        "title": "字典中的设置",
        "statement": (
            "程序设置常常存在环境里——即 `os.environ` 字典。\n"
            "实现函数 `read_setting(env, name, default)`：从字典 `env`\n"
            "按键 `name` 返回转为小写的值。如果键不存在——\n"
            "原样返回 `default`（不改大小写）。\n"
            "\n"
            "```python\n"
            "read_setting({'M7T_MODE': 'FAST'}, 'M7T_MODE', 'slow')\n"
            "# 'fast'\n"
            "read_setting({}, 'M7T_MODE', 'Auto')   # 'Auto'\n"
            "```\n"
            "\n"
            "字典用法与 `os.environ` 一样：`env.get(name)` 返回\n"
            "值，如果键不存在则返回 `None`。"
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
    "hint.l34t2": "value = env.get(name)；如果 value 是 None 就返回 default；否则返回 value.lower()。",
    "task.l34t3": {
        "title": "日期与字符串互转",
        "statement": (
            "实现两个函数：\n"
            "\n"
            '- `format_day(year, month, day)` — 从数字生成字符串 `"YYYY-MM-DD"`\n'
            '  （`strftime("%Y-%m-%d")`）；\n'
            "- `parse_day(text)` — 从该格式的字符串得到元组 `(year, month, day)`\n"
            "  （`datetime.strptime`）。\n"
            "\n"
            "```python\n"
            "format_day(2026, 12, 7)          # '2026-12-07'\n"
            "parse_day('2026-12-07')          # (2026, 12, 7)\n"
            "format_day(2026, 3, 5)           # '2026-03-05' (左侧补零！)\n"
            "```\n"
            "\n"
            "如果字符串不符合格式，`strptime` 会抛出\n"
            "`ValueError`——在 `parse_day` 中捕获它并返回 `None`。"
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
    "hint.l34t3": "format_day: datetime(y, m, d).strftime('%Y-%m-%d')；parse_day: try datetime.strptime(text, '%Y-%m-%d')，except ValueError 返回 None，否则返回 (year, month, day)。",
    "task.l34t4": {
        "title": "测量执行时间",
        "statement": (
            "实现函数 `is_fast_enough(action, limit_ms)`，用\n"
            "`time.perf_counter()` 计时器测量 `action()` 的执行时间，\n"
            "如果少于 `limit_ms` 毫秒则返回 `True`，否则返回 `False`。\n"
            "\n"
            "```python\n"
            "is_fast_enough(lambda: sum(range(1000)), 500)   # True\n"
            "is_fast_enough(lambda: time.sleep(0.2), 100)    # False\n"
            "```\n"
            "\n"
            "毫秒是秒乘以 1000：\n"
            "`(end - start) * 1000 < limit_ms`。"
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
    "hint.l34t4": "start = time.perf_counter()；action()；elapsed = (time.perf_counter() - start) * 1000；返回 elapsed < limit_ms。",
}
