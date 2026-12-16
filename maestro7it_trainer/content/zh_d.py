"""Chinese translations of lessons l35-l40 (files and data: JSON, CSV;
advanced Python: decorators, generators, context managers).

Part D of the zh content split: extends zh_a (l01-l15), zh_b (l16-l31)
and zh_c (l32-l34) with the new modules.

Author: Dupley Maxim Igorevich, Maestro7IT Programming School.
"""

from typing import Any, Dict

TRANSLATIONS: Dict[str, Any] = {
    "lesson.l35": {
        "title": "JSON：字典与字符串的互相转换",
        "intro": (
            "JSON 是一种文本数据交换格式：程序之间用它传递字典、列表、数字和字符串。\n"
            "几乎所有网络服务的 API 都以 JSON 返回数据。Python 用 `json` 模块处理它：\n"
            "\n"
            "```python\n"
            "import json\n"
            "\n"
            "text = json.dumps({'name': '安雅', 'age': 13})\n"
            "# \"{'name': '安雅', 'age': 13}\"\n"
            "data = json.loads(text)   # 又变回字典\n"
            "```\n"
            "\n"
            "`dumps`（dump string）把 Python 对象变成字符串，`loads` 把字符串变回对象。\n"
            "数据在两者之间通过网络传输或保存在文件中。要得到便于阅读的格式，可以用\n"
            "`indent`：`json.dumps(data, indent=2, ensure_ascii=False)`——带缩进，\n"
            "并且显示真实字母而不是 `\\uXXXX`。\n"
            "\n"
            "本课的任务不需要文件：同样的字符串直接用 `f.write(...)` 写入文件，\n"
            "用 `json.load(f)` 从文件读取。"
        ),
    },
    "task.l35t1": {
        "title": "序列化设置",
        "statement": (
            "实现函数 `to_json(data)`，把对象 `data`（字典或列表）变成没有多余空格的\n"
            'JSON 字符串：键和值之间用 `": "` 和 `", "` 分隔——也就是 `json.dumps`\n'
            "使用默认分隔符时的标准输出。\n"
            "\n"
            "```python\n"
            "to_json({'a': 1})         # '{\"a\": 1}'\n"
            "to_json([1, 2])           # '[1, 2]'\n"
            "to_json({'b': 2, 'a': 1}) # '{\"b\": 2, \"a\": 1}'（保持字典顺序）\n"
            "```\n"
            "\n"
            '空字典是 `"{}"`，空列表是 `"[]"`。'
        ),
        "solution": ("import json\n\n\ndef to_json(data):\n    return json.dumps(data)\n"),
    },
    "task.l35t2": {
        "title": "从 JSON 读取数据",
        "statement": (
            "实现函数 `from_json(text)`，把 JSON 字符串解析成 Python 对象。如果字符串\n"
            "损坏（无法解析），返回 `None`：捕获 `json.JSONDecodeError`。\n"
            "\n"
            "```python\n"
            "from_json('[1, 2, 3]')        # [1, 2, 3]\n"
            "from_json('{\"x\": \"y\"}')      # {'x': 'y'}\n"
            "from_json('{损坏的字符串}')   # None\n"
            "from_json('')                 # None\n"
            "```\n"
            "\n"
            "`json.loads` 也会抛出 `ValueError`（`JSONDecodeError` 的父类）——\n"
            "捕获 `ValueError` 更可靠。"
        ),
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
    "task.l35t3": {
        "title": "美化打印 JSON",
        "statement": (
            "实现函数 `pretty_json(data)`，返回带 2 空格缩进（`indent=2`）、显示真实\n"
            "字母而不是 `\\uXXXX`（`ensure_ascii=False`）的 JSON。\n"
            "\n"
            "```python\n"
            "pretty_json({'a': 1})\n"
            "# '{\\n  \"a\": 1\\n}'\n"
            "```\n"
            "\n"
            "这种格式适合打印日志和保存配置：无需工具即可阅读。"
        ),
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def pretty_json(data):\n"
            "    return json.dumps(data, indent=2, ensure_ascii=False)\n"
        ),
    },
    "task.l35t4": {
        "title": "数据往返之旅",
        "statement": (
            "验证数据在打包时不会丢失：实现函数 `roundtrip(data)`，先把 `data` 序列化\n"
            "成 JSON，然后立即解析回来。如果结果等于原始数据，返回 `True`，否则返回\n"
            "`False`。\n"
            "\n"
            "```python\n"
            "roundtrip({'a': [1, 2]})    # True\n"
            "roundtrip({'t': True})      # True\n"
            "```\n"
            "\n"
            "函数需要处理损坏的数据吗？不需要：`data` 总是合法的 Python 对象，\n"
            "序列化不会失败。"
        ),
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def roundtrip(data):\n"
            "    return json.loads(json.dumps(data)) == data\n"
        ),
    },
    "hint.l35t1": "json.dumps(data)——默认分隔符和顺序；空字典/空列表会得到 '{}' 和 '[]'。",
    "hint.l35t2": "try: return json.loads(text)——except ValueError: return None（JSONDecodeError 是 ValueError 的子类）。",
    "hint.l35t3": "json.dumps(data, indent=2, ensure_ascii=False)——2 空格缩进和真实字母。",
    "hint.l35t4": "return json.loads(json.dumps(data)) == data——打包、解包后比较。",
    "lesson.l36": {
        "title": "JSON：配置文件与 API 数据",
        "intro": (
            "程序的设置保存在 JSON 文件中，API 的响应也是 JSON。`json` 模块有面向\n"
            "文件的命令版本：\n"
            "\n"
            "```python\n"
            "import json\n"
            "\n"
            "with open('config.json', 'w', encoding='utf-8') as f:\n"
            "    json.dump(settings, f, indent=2, ensure_ascii=False)  # 对象 -> 文件\n"
            "\n"
            "with open('config.json', 'r', encoding='utf-8') as f:\n"
            "    settings = json.load(f)   # 文件 -> 对象\n"
            "```\n"
            "\n"
            "JSON 的类型比 Python 少一些：有数字、字符串、列表、字典、`true`/`false`\n"
            "（Python 中是 `True`/`False`）和 `null`（Python 中是 `None`）。元组在\n"
            "JSON 中会变成列表：`json.loads(json.dumps((1, 2))) == [1, 2]`。\n"
            "\n"
            "我们来解析和构造典型的 API 数据——日志记录与问卷。文件仍然不需要：\n"
            "数据以字符串的形式到来。"
        ),
    },
    "task.l36t1": {
        "title": "日志记录的索引",
        "statement": (
            "API 把日志作为字典列表返回。实现函数 `index_records(records, key)`，\n"
            "构造一个字典：`record[key]` -> 记录本身。跳过没有该键的记录。如果相同的\n"
            "键重复出现，结果中保留最后一条记录。\n"
            "\n"
            "```python\n"
            "index_records([{'id': 'r1', 'msg': 'a'}, {'id': 'r2', 'msg': 'b'}], 'id')\n"
            "# {'r1': {'id': 'r1', 'msg': 'a'}, 'r2': {'id': 'r2', 'msg': 'b'}}\n"
            "index_records([{'msg': 'a'}], 'id')   # {}（没有 id 键）\n"
            "```"
        ),
        "solution": (
            "def index_records(records, key):\n"
            "    result = {}\n"
            "    for record in records:\n"
            "        if key in record:\n"
            "            result[record[key]] = record\n"
            "    return result\n"
        ),
    },
    "task.l36t2": {
        "title": "提取字段",
        "statement": (
            "实现函数 `pluck(records, key)`，返回所有含有该键的记录的 `record[key]`\n"
            "值列表（保持原始顺序）。\n"
            "\n"
            "```python\n"
            "pluck([{'n': 'A', 's': 1}, {'n': 'B', 's': 2}], 'n')\n"
            "# ['A', 'B']\n"
            "pluck([{'n': 'A'}, {}], 'n')   # ['A']\n"
            "```"
        ),
        "solution": (
            "def pluck(records, key):\n"
            "    return [record[key] for record in records if key in record]\n"
        ),
    },
    "task.l36t3": {
        "title": "API 响应中的平均分",
        "statement": (
            "服务器发来一个包含分数列表的 JSON 字符串。实现函数 `average_score(text)`，\n"
            '解析字符串（`json.loads`），取出 `"scores"` 字段并返回四舍五入到 2 位小数\n'
            "的平均值（`round`）。列表为空或字符串损坏时返回 `0.0`（捕获 `ValueError`\n"
            "并检查空列表）。\n"
            "\n"
            "```python\n"
            "average_score('{\"scores\": [5, 4]}')     # 4.5\n"
            "average_score('{\"scores\": [3, 3, 4]}')  # 3.33\n"
            "average_score('{\"scores\": []}')         # 0.0\n"
            "average_score('损坏的字符串')             # 0.0\n"
            "```"
        ),
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def average_score(text):\n"
            "    try:\n"
            "        data = json.loads(text)\n"
            "    except ValueError:\n"
            "        return 0.0\n"
            "    scores = data.get('scores', [])\n"
            "    if not scores:\n"
            "        return 0.0\n"
            "    return round(sum(scores) / len(scores), 2)\n"
        ),
    },
    "task.l36t4": {
        "title": "加载设置文件",
        "statement": (
            "实现函数 `load_config(path)`，读取 JSON 设置文件（`json.load`）并返回\n"
            "字典。文件不存在或损坏时返回 `None`：捕获 `FileNotFoundError` 和\n"
            "`ValueError`（损坏的 JSON 抛出的正是它）。\n"
            "\n"
            "```python\n"
            "load_config('cfg.json')      # {'theme': 'ocean'}\n"
            "load_config('empty.json')    # {}（内容为 \"{}\"）\n"
            "load_config('no-such.json')  # None（文件不存在）\n"
            "load_config('broken.json')   # None（不是 JSON）\n"
            "```\n"
            "\n"
            "保存设置用的是成对的命令——`json.dump(settings, f, indent=2,\n"
            "ensure_ascii=False)`；本任务中文件已由测试创建好。"
        ),
        "tests": [
            {
                "setup_write": ["cfg.json", '{"theme": "ocean", "level": 3}'],
                "args": ["cfg.json"],
                "expected": {"theme": "ocean", "level": 3},
            },
            {"setup_write": ["empty.json", "{}"], "args": ["empty.json"], "expected": {}},
            {"args": ["no-such.json"], "expected": None},
            {"setup_write": ["broken.json", "{oops"], "args": ["broken.json"], "expected": None},
        ],
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def load_config(path):\n"
            "    try:\n"
            "        with open(path, 'r', encoding='utf-8') as f:\n"
            "            return json.load(f)\n"
            "    except (FileNotFoundError, ValueError):\n"
            "        return None\n"
        ),
    },
    "hint.l36t1": "for record in records: if key in record: result[record[key]] = record——重复的键会自动被最后一条记录覆盖。",
    "hint.l36t2": "带条件的列表推导式：[record[key] for record in records if key in record]。",
    "hint.l36t3": "try: data = json.loads(text) except ValueError: return 0.0；scores = data.get('scores', [])；为空返回 0.0，否则 round(sum(scores) / len(scores), 2)。",
    "hint.l36t4": "try: with open(path, 'r', encoding='utf-8') as f: return json.load(f)——except (FileNotFoundError, ValueError): return None。",
    "lesson.l37": {
        "title": "CSV：表格与导出",
        "intro": (
            "CSV（comma-separated values，逗号分隔值）是表格的文本格式：文件的每一行\n"
            "就是表格的一行，值之间用逗号分隔。Excel、Google Sheets 和几乎所有数据库\n"
            "都能导出它。Python 中有 `csv` 模块：\n"
            "\n"
            "```python\n"
            "import csv\n"
            "\n"
            "with open('marks.csv', 'w', encoding='utf-8', newline='') as f:\n"
            "    writer = csv.writer(f)\n"
            "    writer.writerow(['姓名', '分数'])\n"
            "    writer.writerow(['安雅', 5])\n"
            "\n"
            "with open('marks.csv', 'r', encoding='utf-8', newline='') as f:\n"
            "    for row in csv.reader(f):\n"
            "        print(row)   # ['姓名', '分数'], ['安雅', '5']\n"
            "```\n"
            "\n"
            "重要：打开 CSV 文件时使用 `newline=''`，否则在 Windows 上行与行之间会\n"
            "出现空行。`csv.writer` 写入列表，`csv.reader` 读取字符串列表（数字\n"
            "以字符串形式到来！要用 `int(row[1])` 转换）。对于带表头的表格，\n"
            '`csv.DictReader` 更方便——行会变成字典，如 `{"姓名": "安雅", "分数": "5"}`。\n'
            "\n"
            "我们来解析和构造 CSV 字符串：同一个模块通过 `io.StringIO` 也能处理字符串。"
        ),
    },
    "task.l37t1": {
        "title": "构造 CSV 行",
        "statement": (
            "实现函数 `to_csv_row(cells)`，构造一行 CSV：值之间用逗号分隔，并返回\n"
            "末尾带换行符的字符串。把值转换成字符串（`str`）。\n"
            "\n"
            "```python\n"
            "to_csv_row(['姓名', '分数'])   # '姓名,分数\\n'\n"
            "to_csv_row(['弗拉德', 5])        # '弗拉德,5\\n'\n"
            "to_csv_row([])                # '\\n'\n"
            "```"
        ),
        "solution": (
            "def to_csv_row(cells):\n    return ','.join(str(cell) for cell in cells) + '\\n'\n"
        ),
        "tests": [
            {"args": [["姓名", "分数"]], "expected": "姓名,分数\n"},
            {"args": [["弗拉德", 5]], "expected": "弗拉德,5\n"},
            {"args": [[]], "expected": "\n"},
        ],
    },
    "task.l37t2": {
        "title": "解析 CSV 行",
        "statement": (
            "实现函数 `parse_csv_line(line)`，把一行 CSV（末尾没有换行符）解析成\n"
            "值列表。分隔符是逗号；把每个值两端的空白去掉（`strip`）。\n"
            "\n"
            "```python\n"
            "parse_csv_line('姓名,分数')      # ['姓名', '分数']\n"
            "parse_csv_line('格里沙 , 5')       # ['格里沙', '5']\n"
            "parse_csv_line('')              # ['']\n"
            "```\n"
            "\n"
            '空字符串会得到只含一个空值的列表——`"".split(",")` 就是这样工作的。'
        ),
        "solution": (
            "def parse_csv_line(line):\n    return [cell.strip() for cell in line.split(',')]\n"
        ),
        "tests": [
            {"args": ["姓名,分数"], "expected": ["姓名", "分数"]},
            {"args": ["格里沙 , 5"], "expected": ["格里沙", "5"]},
            {"args": [""], "expected": [""]},
            {"args": ["a,b,c"], "expected": ["a", "b", "c"]},
        ],
    },
    "task.l37t3": {
        "title": "表格变成字典",
        "statement": (
            "CSV 表格由两部分组成：表头和数据行。实现函数 `csv_to_dicts(header, rows)`，\n"
            "构造字典列表：`header[i]` 是键，`row[i]` 是值。如果某行的值比表头少，\n"
            "缺少的键取 `None`（使用类似 `dict(zip(header, row))` 的方法——它只保留\n"
            "两边都存在的配对；缺少的部分自己补上）。\n"
            "\n"
            "```python\n"
            "csv_to_dicts(['n', 's'], [['A', '1'], ['B']])\n"
            "# [{'n': 'A', 's': '1'}, {'n': 'B', 's': None}]\n"
            "```"
        ),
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
    "task.l37t4": {
        "title": "列的求和",
        "statement": (
            "实现函数 `column_sum(rows, index)`，返回 `index` 列中数字的和。值以字符串\n"
            '形式到来——要转换成数字（`float`）；空值跳过；非数字的值（`"不适用"`）\n'
            "也跳过（捕获 `ValueError`）。\n"
            "\n"
            "```python\n"
            "column_sum([['安雅', '5'], ['薇拉', '4']], 1)   # 9.0\n"
            "column_sum([['安雅', '5'], ['薇拉', '不适用']], 1) # 5.0\n"
            "column_sum([], 0)                              # 0.0\n"
            "```"
        ),
        "tests": [
            {
                "args": [[["安雅", "5"], ["薇拉", "4"]], 1],
                "expected": 9.0,
            },
            {
                "args": [[["安雅", "5"], ["薇拉", "不适用"]], 1],
                "expected": 5.0,
            },
            {
                "args": [[["安雅", ""], ["薇拉", "2.5"]], 1],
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
    "hint.l37t1": "','.join(str(cell) for cell in cells) + '\\n'——join 自己会插入逗号。",
    "hint.l37t2": "[cell.strip() for cell in line.split(',')]——按逗号分割，去掉空白。",
    "hint.l37t3": "record = dict(zip(header, row))，然后 for name in header: record.setdefault(name, None)——缺少的键得到 None。",
    "hint.l37t4": "value.strip() 为空——continue；try: total += float(value) except ValueError: continue；返回 total。",
    # ---------------------------------------------------------------- 课 38
    "lesson.l38": {
        "title": "装饰器：包裹函数的函数",
        "intro": (
            "Python 中的函数是对象：可以把函数传给另一个函数、从函数中返回函数、\n"
            "把函数赋给变量。装饰器是一个函数，它接受一个函数并返回一个新函数\n"
            "（通常是包在原函数外面的“包装函数”）：\n"
            "\n"
            "```python\n"
            "def shout(func):\n"
            "    def wrapper(*args, **kwargs):\n"
            "        result = func(*args, **kwargs)\n"
            "        return result.upper()\n"
            "    return wrapper\n"
            "\n"
            "@shout\n"
            "def greet(name):\n"
            "    return '你好, ' + name\n"
            "\n"
            "greet('安雅')   # '你好, 安雅'.upper()\n"
            "```\n"
            "\n"
            "写法 `@shout` 等价于 `greet = shout(greet)`。包装函数接受 `*args, **kwargs`\n"
            "并原样转发——所以同一个装饰器适合任何函数。为了让包装函数不丢失原函数的\n"
            "名字和文档，要用 `functools.wraps`。\n"
            "\n"
            "装饰器无处不在：`@staticmethod`、缓存、计时、权限检查。"
        ),
    },
    "task.l38t1": {
        "title": "统计调用次数的装饰器",
        "statement": (
            "实现装饰器 `count_calls(func)`，它统计被装饰函数的调用次数。计数器保存在\n"
            "包装函数自己的属性 `calls` 里，调用之后可以读取：`wrapped.calls`。\n"
            "\n"
            "```python\n"
            "@count_calls\n"
            "def double(n):\n"
            "    return n * 2\n"
            "\n"
            "double(1); double(5)\n"
            "double.calls   # 2\n"
            "```\n"
            "\n"
            "在包装函数里把计数器加一并返回原函数的结果，不做任何修改。"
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
    "task.l38t2": {
        "title": "结果变大写的装饰器",
        "statement": (
            "实现装饰器 `uppercase_result(func)`：被装饰函数返回的每个字符串都变成\n"
            "大写。非字符串的结果（数字、列表）原样通过。\n"
            "\n"
            "```python\n"
            "@uppercase_result\n"
            "def greet(name):\n"
            "    return '你好, ' + name\n"
            "\n"
            "greet('奥莉')     # '你好, 奥莉'.upper()\n"
            "@uppercase_result\n"
            "def square(n):\n"
            "    return n * n\n"
            "square(3)        # 9（数字不被改动）\n"
            "```\n"
            "\n"
            "类型检查用：`isinstance(result, str)`。"
        ),
        "tests": [
            {"args": ["奥莉"], "expected": "你好, 奥莉".upper()},
            {"args": ["鲍勃"], "expected": "你好, 鲍勃".upper()},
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
            "    return '你好, ' + name\n"
        ),
    },
    "task.l38t3": {
        "title": "记录日志的装饰器",
        "statement": (
            '实现装饰器 `log_calls(func)`：每次调用之前，把一行 `"名字: 参数1, 参数2"`\n'
            "写入列表 `wrapper.log`，并原样返回函数的结果。记录里的参数用 `str(...)`\n"
            "转换，用逗号加空格连接。\n"
            "\n"
            "```python\n"
            "@log_calls\n"
            "def add(a, b):\n"
            "    return a + b\n"
            "\n"
            "add(1, 2)      # 3\n"
            "add.log        # ['add: 1, 2']\n"
            "```\n"
            "\n"
            "位置参数都在 `*args` 里：记录行是\n"
            '`func.__name__ + ": " + ", ".join(str(a) for a in args)。`'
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
    "task.l38t4": {
        "title": "带缓存的装饰器",
        "statement": (
            "实现装饰器 `memoize(func)`，它按位置参数缓存结果：同样的参数再次调用时\n"
            "不再重新计算，而是从字典 `wrapper.cache` 里取值（键是元组 `args`）。\n"
            "\n"
            "```python\n"
            "calls = 0\n"
            "@memoize\n"
            "def slow_square(n):\n"
            "    global calls\n"
            "    calls += 1\n"
            "    return n * n\n"
            "\n"
            "slow_square(4)   # 16（计算过了）\n"
            "slow_square(4)   # 16（来自缓存，calls == 1）\n"
            "```\n"
            "\n"
            "模式：如果键不在缓存里——计算并保存，然后从缓存返回。"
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
    "hint.l38t1": "包装函数执行 wrapper.calls += 1 并返回 func(*args, **kwargs)；别忘了在 return wrapper 之前写 wrapper.calls = 0。",
    "hint.l38t2": "result = func(...)；if isinstance(result, str): return result.upper()——否则原样返回 result。",
    "hint.l38t3": '先写 wrapper.log = []；在包装函数里 entry = func.__name__ + ": " + ", ".join(str(a) for a in args)，append 之后返回 func 的结果。',
    "hint.l38t4": "wrapper.cache = {}；键是元组 args：如果 args not in wrapper.cache——计算并保存；再从缓存返回。",
    # ---------------------------------------------------------------- 课 39
    "lesson.l39": {
        "title": "生成器：懒惰的序列",
        "intro": (
            "生成器是带 `yield` 的函数：它按需一个一个地返回值，并在两次调用之间记住\n"
            "自己的状态。列表会整个构建好并放在内存里；生成器“边走边产出”数值——\n"
            "哪怕处理十亿个数也没问题：\n"
            "\n"
            "```python\n"
            "def countdown(n):\n"
            "    while n > 0:\n"
            "        yield n\n"
            "        n -= 1\n"
            "\n"
            "for value in countdown(3):\n"
            "    print(value)      # 3, 2, 1\n"
            "\n"
            "squares = (x * x for x in range(5))   # 生成器表达式\n"
            "sum(squares)                          # 30\n"
            "```\n"
            "\n"
            "函数执行到 `yield` 时会“睡着”并交出值；下一个请求（`next()` 或循环的一步）\n"
            "会从停下的地方继续。函数结束后生成器抛出 `StopIteration`——`for` 循环\n"
            "自己会接住它。\n"
            "\n"
            "生成器是数据处理流水线和逐行读取大文件的基础。"
        ),
    },
    "task.l39t1": {
        "title": "倒计时生成器",
        "statement": (
            "实现生成器 `countdown(n)`：它按降序产出从 `n` 到 1 的数字然后结束。\n"
            "`n` 小于 1——什么都不产出。\n"
            "\n"
            "```python\n"
            "list(countdown(3))   # [3, 2, 1]\n"
            "list(countdown(1))   # [1]\n"
            "list(countdown(0))   # []\n"
            "```\n"
            "\n"
            "一个带 `yield` 的 `while` 循环就够了。\n"
            "\n"
            "为了自动检查，再写一个包装函数 `run_countdown(n)`（它本身没有 `yield`）：\n"
            "它调用 `countdown(n)` 并返回产出的值组成的列表，就像 `list(...)` 那样。"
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
    "task.l39t2": {
        "title": "无穷的斐波那契数列",
        "statement": (
            "实现生成器 `fibonacci()`，它无穷地产出斐波那契数：1, 1, 2, 3, 5, 8, ...。\n"
            "用 `itertools.islice` 从中取前 N 个值——只要取有限个，无穷生成器是安全的。\n"
            "\n"
            "```python\n"
            "from itertools import islice\n"
            "\n"
            "list(islice(fibonacci(), 6))   # [1, 1, 2, 3, 5, 8]\n"
            "```\n"
            "\n"
            "经典写法：两个数 a, b = 1, 1；循环里 yield a，然后 a, b = b, a + b。\n"
            "\n"
            "为了自动检查，再写一个包装函数 `first_fibs(n)`（不带 `yield`）：返回生成器\n"
            "给出的前 `n` 个斐波那契数组成的列表——通过 `itertools.islice`。"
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
    "task.l39t3": {
        "title": "过滤用的生成器",
        "statement": (
            "实现生成器 `evens(items)`：接受可迭代对象，只产出其中的偶数（懒惰地，\n"
            "一个一个）。\n"
            "\n"
            "```python\n"
            "list(evens([1, 2, 3, 4, 5, 6]))   # [2, 4, 6]\n"
            "list(evens([1, 3]))               # []\n"
            "```\n"
            "\n"
            "这就是“流水线”：过滤生成器可以插在数据源和消费者之间，而且不创建列表。\n"
            "\n"
            "为了自动检查，再写一个包装函数 `pick_evens(items)`（不带 `yield`）：返回\n"
            "`evens(items)` 中偶数组成的列表。"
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
    "task.l39t4": {
        "title": "把序列切成块",
        "statement": (
            "实现生成器 `chunks(items, size)`：把列表按每 `size` 个元素切成块并以列表\n"
            "形式产出。最后一块可能更短。`size` 小于 1——什么都不产出。\n"
            "\n"
            "```python\n"
            "list(chunks([1, 2, 3, 4, 5], 2))   # [[1, 2], [3, 4], [5]]\n"
            "list(chunks([], 3))                # []\n"
            "list(chunks([1, 2], 0))            # []\n"
            "```\n"
            "\n"
            "带步长的切片：`items[start:start + size]`，直到 `start` 走到末尾。\n"
            "\n"
            "为了自动检查，再写一个包装函数 `cut_chunks(items, size)`（不带 `yield`）：\n"
            "返回 `chunks(items, size)` 的块组成的列表。"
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
    "hint.l39t1": "while n >= 1: yield n; n -= 1——循环结束时生成器就结束了。",
    "hint.l39t2": "a, b = 1, 1; while True: yield a; a, b = b, a + b——无穷生成器；包装函数 first_fibs 用 itertools.islice。",
    "hint.l39t3": "for item in items: if item % 2 == 0: yield item——循环里的 yield 让函数变成生成器。",
    "hint.l39t4": "if size < 1: return; for start in range(0, len(items), size): yield items[start:start + size]。",
    # ---------------------------------------------------------------- 课 40
    "lesson.l40": {
        "title": "上下文管理器：with 的内部机制",
        "intro": (
            "`with` 语句不只是关闭文件——它是一个通用的资源管理协议。任何带 `__enter__`\n"
            "和 `__exit__` 方法的对象都是上下文管理器：进入块时调用 `__enter__`（它的返回值\n"
            "进入 `as`），退出时调用 `__exit__`——即使块里发生了异常也一样：\n"
            "\n"
            "```python\n"
            "class Timer:\n"
            "    def __enter__(self):\n"
            "        self.start = time.perf_counter()\n"
            "        return self          # 这个值进入 `as`\n"
            "\n"
            "    def __exit__(self, exc_type, exc, tb):\n"
            "        self.elapsed = time.perf_counter() - self.start\n"
            "        return False         # False = 不吞掉异常\n"
            "\n"
            "with Timer() as timer:\n"
            "    sum(range(1000))\n"
            "timer.elapsed   # 秒数\n"
            "```\n"
            "\n"
            "如果 `__exit__` 返回 `True`，异常被视为已处理，不会跑到外面去。用 `contextlib`\n"
            "模块的 `@contextmanager` 装饰器写这类类更简单——一个在块前后各有一段代码的\n"
            "带 `yield` 的函数。"
        ),
    },
    "task.l40t1": {
        "title": "活动块计数器",
        "statement": (
            "实现类 `BlockCounter`——一个上下文管理器，统计当前有多少个 `with` 块是打开的。\n"
            "进入时 `__enter__` 把 `count` 加一，退出时减一。`count` 的值是对象的属性。\n"
            "\n"
            "```python\n"
            "counter = BlockCounter()\n"
            "with counter:\n"
            "    counter.count   # 1\n"
            "counter.count     # 0\n"
            "```\n"
            "\n"
            "`__exit__` 接收三个参数（异常类型、异常、回溯）并返回 `False`。\n"
            "\n"
            "为了自动检查，再写函数 `nested_counts(n)`：它创建一个共用的 `BlockCounter`，\n"
            "（递归地）打开 `n` 层嵌套的 `with` 块，收集每一层上的 `counter.count` 值——\n"
            "从最外层到最内层，然后返回这个列表加上离开所有块之后的值。"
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
    "task.l40t2": {
        "title": "收集用的管理器",
        "statement": (
            "实现类 `Collector`——一个上下文管理器，把块内添加的值收进列表 `items`。\n"
            "方法 `add(value)` 把值放进列表（只在块内有效：在 `with` 之前添加不行——\n"
            "返回 `False`）；离开块时 `items` 被清空。\n"
            "\n"
            "```python\n"
            "c = Collector()\n"
            "with c:\n"
            "    c.add('a')\n"
            "    c.add('b')\n"
            "    c.items       # ['a', 'b']\n"
            "c.items           # []（退出时清空了）\n"
            "c.add('x')        # False（在块外）\n"
            "```\n"
            "\n"
            "为了自动检查，再写函数 `collect_two(a, b)`：它打开块，添加 `a` 和 `b`，\n"
            "然后返回（块内的 items，块外的第三个 add 调用是否成功）——组成一个列表。"
        ),
        "tests": [
            {"args": ["甲", "乙"], "expected": [["甲", "乙"], False]},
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
    "task.l40t3": {
        "title": "通过 @contextmanager 实现管理器",
        "statement": (
            "用装饰器 `@contextmanager`（`contextlib` 模块）实现管理器 `suppress_errors`，\n"
            "它吞掉块内的任何异常：出错行之后的代码继续执行，异常不会跑到外面。\n"
            "\n"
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
            "    1 / 0        # 不会崩\n"
            "print('走到了')  # 会打印\n"
            "```\n"
            "\n"
            "带 `yield` 的函数就变成了管理器：`yield` 之前的代码是 `__enter__`，\n"
            "之后是 `__exit__`。\n"
            "\n"
            "为了自动检查，再写函数 `safe_divide(a, b)`：它在 `with suppress_errors():`\n"
            "里做 `a` 除以 `b` 并返回结果，除以零时返回字符串“错误”。"
        ),
        "tests": [
            {"args": [10, 2], "expected": 5.0},
            {"args": [9, 3], "expected": 3.0},
            {"args": [1, 0], "expected": "错误"},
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
            '    return "错误"\n'
        ),
    },
    "task.l40t4": {
        "title": "毕业项目：数据流水线",
        "statement": (
            "把学过的都用上。实现函数 `top_scores(text)`，它接受形如\n"
            '`{"scores": [5, 4, ...]}` 的 JSON 字符串，返回报告字符串：按降序排列的前三个\n'
            '分数用逗号连接，格式为 `"前3: 5, 4, 3"`。如果分数不足三个——有几个算几个；\n'
            '字符串损坏或列表为空——返回 `"前3: -"`。\n'
            "\n"
            "```python\n"
            'top_scores(\'{"scores": [4, 5, 3, 5]}\')   # "前3: 5, 5, 4"\n'
            'top_scores(\'{"scores": [2]}\')           # "前3: 2"\n'
            "top_scores('{oops}')                     # \"前3: -\"\n"
            "```\n"
            "\n"
            "内部：`json.loads` 放在 try/except 里、`sorted(..., reverse=True)`、切片 `[:3]`\n"
            '以及 `", ".join`（每个数字先过 `str`）。'
        ),
        "tests": [
            {"args": ['{"scores": [4, 5, 3, 5]}'], "expected": "前3: 5, 5, 4"},
            {"args": ['{"scores": [2]}'], "expected": "前3: 2"},
            {"args": ['{"scores": []}'], "expected": "前3: -"},
            {"args": ["{oops}"], "expected": "前3: -"},
        ],
        "solution": (
            "import json\n"
            "\n"
            "\n"
            "def top_scores(text):\n"
            "    try:\n"
            "        data = json.loads(text)\n"
            "    except ValueError:\n"
            '        return "前3: -"\n'
            '    scores = sorted(data.get("scores", []), reverse=True)[:3]\n'
            "    if not scores:\n"
            '        return "前3: -"\n'
            '    return "前3: " + ", ".join(str(s) for s in scores)\n'
        ),
    },
    "hint.l40t1": "__enter__: count += 1, return self；__exit__: count -= 1, return False。nested_counts：递归，每层 with counter 里 append(counter.count)。",
    "hint.l40t2": "not self.active 时 add 返回 False；__enter__ 设 active = True，__exit__ 设 False 并清空 items = []。collect_two 在块外返回 [inside, collector.add(b)]。",
    "hint.l40t3": "@contextmanager 下面写 try: yield except Exception: pass。safe_divide：with suppress_errors(): return a / b；块后 return '错误'。",
    "hint.l40t4": "json.loads 放在 try/except ValueError 里；sorted(scores, reverse=True)[:3]；空或坏 JSON——'前3: -'，否则 '前3: ' + ', '.join(str(s) ...)。",
    "lesson.l41": {
        "title": "小项目",
        "intro": (
            "五道综合小题：字典、排序、字符串和 CSV 往返。学生姓名与课程其他部分一致。\n\n"
            "这是**Bonus**课：一开始就开放，证书不强制要求。"
        ),
    },
    "task.l41t1": {
        "title": "班级花名册",
        "statement": (
            "实现 `class_journal(records)`，`records` 是 `(姓名, 分数)` 元组列表。\n"
            "返回字典：姓名 → 该生所有分数的列表（按出现顺序）。\n\n"
            "```python\n"
            'class_journal([("阿妮娅", 5), ("鲍里斯", 4), ("阿妮娅", 3)])\n'
            '# {"阿妮娅": [5, 3], "鲍里斯": [4]}\n'
            "```"
        ),
        "tests": [
            {
                "args": [[("阿妮娅", 5), ("鲍里斯", 4), ("阿妮娅", 3)]],
                "expected": {"阿妮娅": [5, 3], "鲍里斯": [4]},
            },
            {"args": [[("弗拉德", 5)]], "expected": {"弗拉德": [5]}},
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
    "task.l41t2": {
        "title": "优等生名单",
        "statement": (
            "实现 `honor_roll(records, min_grade)`：返回分数 **不低于** `min_grade`\n"
            "的学生姓名的**排序**列表（每个姓名至多一次）。\n\n"
            "```python\n"
            'honor_roll([("弗拉德", 5), ("伊利亚", 3), ("弗拉德", 4)], 4)\n'
            "# ['弗拉德']\n"
            "```"
        ),
        "tests": [
            {
                "args": [[("弗拉德", 5), ("伊利亚", 3), ("弗拉德", 4)], 4],
                "expected": ["弗拉德"],
            },
            {
                "args": [[("科利亚", 4), ("弗拉德", 5)], 4],
                "expected": ["弗拉德", "科利亚"],
            },
            {"args": [[("薇拉", 2)], 5], "expected": []},
        ],
        "solution": (
            "def honor_roll(records, min_grade):\n"
            "    names = {name for name, grade in records if grade >= min_grade}\n"
            "    return sorted(names)\n"
        ),
    },
    "task.l41t3": {
        "title": "导出 CSV",
        "statement": (
            "实现 `export_grades(records)`：把 `(姓名, 分数)` 列表变成一行行 CSV\n"
            "字符串（无表头），格式 `姓名,分数`，用 `\\n` 分隔，保留首次出现顺序。\n\n"
            "```python\n"
            'export_grades([("弗拉德", 5), ("科利亚", 4)])\n'
            "# '弗拉德,5\\n科利亚,4\\n'\n"
            "```"
        ),
        "tests": [
            {"args": [[("弗拉德", 5), ("科利亚", 4)]], "expected": "弗拉德,5\n科利亚,4\n"},
            {"args": [[("达莎", 3)]], "expected": "达莎,3\n"},
            {"args": [[]], "expected": ""},
        ],
        "solution": (
            "def export_grades(records):\n"
            '    lines = [f"{name},{grade}" for name, grade in records]\n'
            '    return "\\n".join(lines) + ("\\n" if lines else "")\n'
        ),
    },
    "task.l41t4": {
        "title": "平均成绩最高者",
        "statement": (
            "实现 `top_student(records)`：在 `(姓名, 分数)` 列表中找出**平均**分最高的\n"
            "学生。平局时返回按 `sorted` 字母顺序靠前的姓名。空列表为 `None`。\n\n"
            "```python\n"
            'top_student([("阿妮娅", 5), ("鲍里斯", 4), ("阿妮娅", 3)])\n'
            "# '阿妮娅'  （平均都是 4.0 — 字母序靠前者胜）\n"
            'top_student([("鲍里斯", 4), ("阿妮娅", 4)])  # "阿妮娅"\n'
            'top_student([("鲍里斯", 5), ("阿妮娅", 4)])  # "鲍里斯"\n'
            "top_student([])  # None\n"
            "```"
        ),
        "tests": [
            {
                "args": [[("阿妮娅", 5), ("鲍里斯", 4), ("阿妮娅", 3)]],
                "expected": "阿妮娅",
            },
            {"args": [[("鲍里斯", 4), ("阿妮娅", 4)]], "expected": "阿妮娅"},
            {"args": [[("鲍里斯", 5), ("阿妮娅", 4)]], "expected": "鲍里斯"},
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
    "task.l41t5": {
        "title": "从 CSV 导入",
        "statement": (
            "实现 `parse_grades_csv(text)`：与 `export_grades` 相反，\n"
            "无表头文本，每行恰好一个逗号（`姓名,分数`，姓名中无逗号）。\n"
            "按行顺序返回元组列表；跳过仅空白行。空或全空白 — `[]`。\n\n"
            "```python\n"
            'parse_grades_csv("阿妮娅,5\\n鲍里斯,4\\n")\n'
            "# [('阿妮娅', 5), ('鲍里斯', 4)]\n"
            'parse_grades_csv("")      # []\n'
            'parse_grades_csv(" \\n ")  # []  （仅空白）\n'
            'parse_grades_csv("   ")   # []\n'
            "```\n\n"
            "**库：** 标准库即可（`str.split`）。\n"
        ),
        "tests": [
            {
                "args": ["阿妮娅,5\n鲍里斯,4\n"],
                "expected": [("阿妮娅", 5), ("鲍里斯", 4)],
            },
            {"args": ["薇拉,3\n"], "expected": [("薇拉", 3)]},
            {"args": ["阿妮娅,5\n\n鲍里斯,4\n"], "expected": [("阿妮娅", 5), ("鲍里斯", 4)]},
            {"args": [" \n "], "expected": []},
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
    "hint.l41t5": (
        "not text 或 not text.strip() 则 []。splitlines，跳过空行；"
        "split(',', 1)，int。每行一个逗号，同 export_grades。"
    ),
    "hint.l41t4": (
        "空列表为 None。按姓名累加分数与次数；最高平均分获胜，平局取字母序最前者，"
        "可用 min(names, key=lambda n: (-平均, n))。"
    ),
    "hint.l41t1": "字典里列表：循环里 journal.setdefault(姓名, []).append(分数)。",
    "hint.l41t2": "用集合收集分数 >= min_grade 的姓名，再 sorted()。",
    "hint.l41t3": "f'{姓名},{分数}' 拼行，用 '\\n' 连接，非空时末尾加 '\\n'。",
    "lesson.l42": {
        "title": "监控：内存、CPU、网络与 GPU",
        "intro": (
            "监控看的是一份**快照**：已用内存、CPU 负载、以太网是否连通、\n"
            "显卡报告的显存。题目根据传入的数字计算答案，因此检查不依赖你的电脑。\n"
            "在编辑器里可以导入已安装的库，用「运行」读取自己的快照：\n\n"
            "```python\n"
            "import psutil  # pip install psutil\n"
            "\n"
            "mem = psutil.virtual_memory()\n"
            "print(mem.percent)          # RAM, %\n"
            "print(psutil.cpu_count())\n"
            "```\n\n"
            "NVIDIA 显卡在安装了 `nvidia-ml-py` 后可以 `import pynvml`。\n"
            "完整内存测试会向全部内存写入图案，并且作为独立启动程序运行，\n"
            "而不是在训练器里 import。这里只校验一小段样本的校验和。\n\n"
            "若 `import` 出现 `ModuleNotFoundError`，训练器会提示针对\n"
            "**当前** Python 的 `pip install` 命令。\n"
            "终端中可运行：`maestro7it-trainer --packages`。\n\n"
            "**pcinfo 示例：** `examples/pcinfo/sysinfo.py` 与 `netinfo.py` —\n"
            "仅用标准库的系统与网络报告。\n\n"
            '安装：`pip install "maestro7it-trainer[monitoring]"` — psutil；\n'
            '`pip install "maestro7it-trainer[gpu]"` — NVIDIA 显卡（pynvml）。\n\n'
            "**检查**任务不强制使用库：答案只由条件中的数字计算得出。"
        ),
    },
    "task.l42t1": {
        "title": "已用内存百分比",
        "statement": (
            "实现 `memory_percent(used, total)`：已用内存的百分比，\n"
            "用 `round` 取整。`used` 和 `total` 是字节。\n"
            "若 `total` 不大于 0 或 `used` 为负，返回 `None`。\n\n"
            "```python\n"
            "memory_percent(8, 16)   # 50\n"
            "memory_percent(1, 0)    # None\n"
            "```\n\n"
            "**库（可选）：** `import psutil` →\n"
            "`psutil.virtual_memory()`（字段 `used`、`total`、`percent`，\n"
            "字节和 %）。\n"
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
    "hint.l42t1": "total <= 0 或 used < 0 时返回 None，否则 round(used * 100 / total)。",
    "task.l42t2": {
        "title": "CPU 负载标签",
        "statement": (
            "实现 `cpu_label(percent)`，负载从 0 到 100：\n\n"
            '- 小于 20 — `"idle"`\n'
            '- 从 20（含）到 80（不含）— `"normal"`\n'
            '- 80 及以上 — `"busy"`\n\n'
            "超出 0…100 返回 `None`。\n\n"
            "```python\n"
            "cpu_label(5)     # 'idle'\n"
            "cpu_label(80)    # 'busy'\n"
            "cpu_label(120)   # None\n"
            "```\n\n"
            "**库（可选）：** `psutil.cpu_percent(interval=1)` —\n当前 CPU 负载（%）。\n"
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
    "hint.l42t2": "超出 0…100 返回 None；小于 20 为 idle，小于 80 为 normal，否则 busy。",
    "task.l42t3": {
        "title": "内存样本校验和",
        "statement": (
            "实现 `memory_sample_ok(values, checksum)`。\n"
            "把列表按模 256 相加，再与 `checksum` 比较。\n"
            "空列表仅在 `checksum == 0` 时为真。\n\n"
            "这是一小段样本的完整性检查，不是对全部内存跑 Memtest。\n\n"
            "```python\n"
            "memory_sample_ok([1, 2, 3], 6)    # True\n"
            "memory_sample_ok([300], 44)       # True\n"
            "memory_sample_ok([], 0)           # True\n"
            "```\n\n"
            "**库：** 标准库即可；无需第三方 pip 包。\n"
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
    "hint.l42t3": "按模 256 累加：total = (total + item) % 256，再与 checksum 比较。",
    "task.l42t4": {
        "title": "以太网链路",
        "statement": (
            "实现 `link_report(up, speed_mbps)`。\n"
            '链路未连通时返回 `"down"`，否则返回 `"up {speed} Mbit/s"`。\n\n'
            "```python\n"
            "link_report(False, 1000)   # 'down'\n"
            "link_report(True, 1000)    # 'up 1000 Mbit/s'\n"
            "```\n\n"
            "**库（可选）：** `psutil.net_if_stats()` 的 `isup`、\n"
            "`speed`（比特/秒，除以 1_000_000 得 Mbit/s）。网卡名因系统而异。\n"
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
    "hint.l42t4": "not up 时返回 'down'，否则 f'up {speed_mbps} Mbit/s'。",
    "task.l42t5": {
        "title": "显存合计",
        "statement": (
            "实现 `gpu_memory_total(adapters)`。输入是 `(名称, 兆字节)` 列表。\n"
            "返回兆字节之和。空列表为 `0`。\n\n"
            "```python\n"
            'gpu_memory_total([("Arc", 8192), ("Intel", 128)])  # 8320\n'
            "gpu_memory_total([])  # 0\n"
            "```\n\n"
            "**库（可选）：** `import pynvml`（NVIDIA 驱动）读 VRAM（MB）；\n"
            "核显在题目里用手动数字。\n"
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
    "hint.l42t5": "把每对的第二个数相加；空列表得到 0。",
    "task.l42t6": {
        "title": "指标一行显示",
        "statement": (
            "实现 `metrics_line(readings)`：把 `(名称, 数值)` 列表变成监控面板用的\n"
            '一行文字。按名称排序，格式 `名称=数值`，用 `", "` 连接。空列表返回 `""`。\n\n'
            "```python\n"
            'metrics_line([("mem", 50), ("cpu", 20)])\n'
            "# 'cpu=20, mem=50'\n"
            "metrics_line([])  # ''\n"
            "```\n\n"
            "**库（可选）：** 用 `psutil` 构造 readings\n"
            "（`virtual_memory().percent`、`cpu_percent()`），再 `metrics_line(...)`。\n"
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
    "hint.l42t6": (
        "sorted(readings) 按名称（元组第一个元素）排序；"
        "f'{name}={value}' 用 ', ' 连接；空列表 → ''。"
    ),
    "task.l42t7": {
        "title": "总体健康状态",
        "statement": (
            "实现 `health_status(cpu, mem)`，快照值范围 0…100。越界返回 `None`。\n"
            '否则：任意 ≥90 为 `"critical"`，否则任意 ≥70 为 `"warn"`，否则 `"ok"`。\n\n'
            "```python\n"
            "health_status(50, 50)    # 'ok'\n"
            "health_status(69, 69)    # 'ok'  （warn 从 70 起）\n"
            "health_status(70, 10)    # 'warn'\n"
            "health_status(90, 10)    # 'critical'\n"
            "health_status(50, 101)   # None\n"
            "```\n\n"
            "**库（可选）：** `cpu=psutil.cpu_percent()`，\n"
            "`mem=psutil.virtual_memory().percent`，再 `health_status(cpu, mem)`。\n"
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
    "hint.l42t7": (
        "cpu 或 mem 不在 0…100 → None。再判：≥90 为 critical；"
        "否则 ≥70 为 warn；否则 ok。69 和 69 仍是 ok。"
    ),
    "task.l42t8": {
        "title": "负载条",
        "statement": (
            "实现 `level_bar(percent, width=10)`：迷你仪表盘控件。\n"
            "方括号内用 `#` 表示已占比例，`-` 为剩余，空格后是 `percent%`。\n"
            "`filled = round(percent * width / 100)` 限制在 0…width。\n"
            "整数：percent 为 0…100，width ≥ 1，否则 `None`（含 percent 为 None）。\n\n"
            "```python\n"
            "level_bar(0)           # '[----------] 0%'\n"
            "level_bar(50, 10)      # '[#####-----] 50%'\n"
            "level_bar(100, 4)      # '[####] 100%'\n"
            "level_bar(100, 10)     # '[##########] 100%'\n"
            "level_bar(101)         # None\n"
            "```\n\n"
            "**库（可选）：** 用 `psutil` 的 percent 调用 `level_bar`。\n"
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
    "hint.l42t8": (
        "percent 为 None 或不在 0…100，或 width < 1 → None。"
        "filled = max(0, min(width, round(percent * width / 100)))；"
        "右侧百分比与传入的 percent 相同。"
    ),
    "task.l42t9": {
        "title": "美观的字节大小",
        "statement": (
            "实现 `human_bytes(n)`，用 `B`、`KB`、`MB`、`GB` 或 `TB` 格式化字节。\n"
            "只要数值至少为 1024 且单位未到 `TB`，就除以 1024。\n"
            "字节部分返回整数；更大的单位保留一位小数。\n"
            "负数和 `None` 返回 `None`。\n\n"
            "```python\n"
            "human_bytes(1023)       # '1023 B'\n"
            "human_bytes(1024)       # '1.0 KB'\n"
            "human_bytes(1536)       # '1.5 KB'\n"
            "human_bytes(-1)         # None\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
        ),
        "tests": [
            {"args": [1023], "expected": "1023 B"},
            {"args": [1024], "expected": "1.0 KB"},
            {"args": [1536], "expected": "1.5 KB"},
            {"args": [1048576], "expected": "1.0 MB"},
            {"args": [1099511627776], "expected": "1.0 TB"},
            {"args": [-1], "expected": None},
            {"args": [None], "expected": None},
        ],
        "solution": (
            "def human_bytes(n):\n"
            "    if n is None or n < 0:\n"
            "        return None\n"
            "    units = ('B', 'KB', 'MB', 'GB', 'TB')\n"
            "    value = float(n)\n"
            "    for unit in units:\n"
            "        if value < 1024 or unit == 'TB':\n"
            "            break\n"
            "        value /= 1024\n"
            "    if unit == 'B':\n"
            "        return f'{int(value)} B'\n"
            "    return f'{value:.1f} {unit}'\n"
        ),
    },
    "hint.l42t9": "n 为负数或 None 时返回 None；按 B/KB/MB/GB/TB 循环，每次除以 1024，直到数值小于 1024 或到达 TB。",
    "task.l42t10": {
        "title": "磁盘状态",
        "statement": (
            "实现 `disk_status(used, total)`。若 `total <= 0`、`used < 0`\n"
            "或 `used > total`，返回 `None`。否则对占用百分比取整：\n"
            '小于 70 为 `"ok"`，70 到 89 为 `"warn"`，大于等于 90 为 `"critical"`。\n\n'
            "```python\n"
            "disk_status(6, 10)     # 'ok'\n"
            "disk_status(7, 10)     # 'warn'\n"
            "disk_status(9, 10)     # 'critical'\n"
            "disk_status(11, 10)    # None\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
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
    "hint.l42t10": "边界无效时返回 None；round(used*100/total)，再使用 70 和 90 两个阈值。",
    "task.l42t11": {
        "title": "温度标签",
        "statement": (
            "实现 `temperature_label(celsius)`，参数为摄氏温度。\n"
            "低于绝对零度（-273.15 °C）时返回 `None`。\n"
            '小于 40 为 `"cool"`，40 到 79（含）为 `"warm"`，80 及以上为 `"hot"`。\n\n'
            "```python\n"
            "temperature_label(35)    # 'cool'\n"
            "temperature_label(40)    # 'warm'\n"
            "temperature_label(80)    # 'hot'\n"
            "temperature_label(-274)  # None\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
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
    "hint.l42t11": "低于 -273.15 返回 None；小于 40 为 cool，小于 80 为 warm，否则为 hot。",
    "task.l42t12": {
        "title": "美观的电池状态",
        "statement": (
            "实现 `battery_report(percent, charging)`。若百分比不在 0…100，返回 `None`。\n"
            '正在充电时返回 `"charging {percent}%"`，否则返回 `"battery {percent}%"`。\n\n'
            "```python\n"
            "battery_report(42, False)  # 'battery 42%'\n"
            "battery_report(42, True)   # 'charging 42%'\n"
            "battery_report(101, True)  # None\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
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
    "hint.l42t12": "不在 0…100 时返回 None；按 charging 选择 'charging' 或 'battery'，再格式化。",
    "task.l42t13": {
        "title": "美观的运行时间",
        "statement": (
            "实现 `uptime_text(seconds)`，把整秒转换为\n"
            '`"3 d 4 h 12 min"`。使用整除和取余。0 秒返回 `"0 min"`；\n'
            "负数或 `None` 返回 `None`。\n\n"
            "```python\n"
            "uptime_text(0)       # '0 min'\n"
            "uptime_text(3723)    # '1 h 2 min'\n"
            "uptime_text(90061)   # '1 d 1 h 1 min'\n"
            "uptime_text(-1)      # None\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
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
    "hint.l42t13": "负数或 None → None；d=seconds//86400，h=(seconds%86400)//3600，m=(seconds%3600)//60。",
    "task.l42t14": {
        "title": "检查 IPv4",
        "statement": (
            "实现 `parse_ipv4(text)`：把点分字符串拆成四个整数。\n"
            "空片段、非数字字符和超出 0…255 的数字都返回 `None`。\n\n"
            "```python\n"
            "parse_ipv4('192.168.0.1')  # [192, 168, 0, 1]\n"
            "parse_ipv4('127.0.0')     # None\n"
            "parse_ipv4('10.0.0.256')  # None\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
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
    "hint.l42t14": "用 split('.')；长度必须为 4，每段 isdigit()，int(part) 不超过 255。",
    "task.l42t15": {
        "title": "磁盘剩余空间",
        "statement": (
            "实现 `disk_free_percent(free, total)`，用 `round` 求剩余空间百分比。\n"
            "若 `total <= 0`、`free < 0` 或 `free > total`，返回 `None`。\n\n"
            "```python\n"
            "disk_free_percent(25, 100)  # 25\n"
            "disk_free_percent(1, 3)     # 33\n"
            "disk_free_percent(101, 100) # None\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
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
    "hint.l42t15": "拒绝 total <= 0、free < 0 或 free > total；否则 round(free*100/total)。",
    "task.l42t16": {
        "title": "WMI BIOS 日期",
        "statement": (
            "实现 `wmi_date(text)`。WMI 字符串开头是年、月、日：`YYYYMMDD...`。\n"
            '返回 `YYYY-MM-DD`；若字符串少于 8 个字符或为 `None`，返回 `""`。\n\n'
            "```python\n"
            "wmi_date('20240101120000.000000+180')  # '2024-01-01'\n"
            "wmi_date('20240229')                  # '2024-02-29'\n"
            "wmi_date(None)                         # ''\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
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
    "hint.l42t16": "使用 str(text or '')，长度至少为 8；组合 text[0:4]、text[4:6]、text[6:8]。",
    "task.l42t17": {
        "title": "USB 设备汇总",
        "statement": (
            "实现 `usb_summary(devices)`。输入是 `(名称, 已连接)` 列表。\n"
            '返回 `"已连接: 2/3"`；空列表返回 `"已连接: 0/0"`。\n\n'
            "```python\n"
            'usb_summary([("Keyboard", True), ("Mouse", False)])\n'
            "# '已连接: 1/2'\n"
            "usb_summary([])  # '已连接: 0/0'\n"
            "```\n\n"
            "**库：** 标准库即可。\n"
        ),
        "tests": [
            {"args": [[("Keyboard", True), ("Mouse", False)]], "expected": "已连接: 1/2"},
            {"args": [[("Drive", True), ("Camera", True)]], "expected": "已连接: 2/2"},
            {"args": [[]], "expected": "已连接: 0/0"},
        ],
        "solution": (
            "def usb_summary(devices):\n"
            "    active = sum(1 for _name, connected in devices if connected)\n"
            "    return f'已连接: {active}/{len(devices)}'\n"
        ),
    },
    "hint.l42t17": "active=sum(1 for _name, connected in devices if connected)；total=len(devices)。",
}
