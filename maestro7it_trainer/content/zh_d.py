"""Chinese translations of lessons l35-l37 (files and data: JSON, CSV).

Part D of the zh content split: extends zh_a (l01-l15), zh_b (l16-l31)
and zh_c (l32-l34) with the new module.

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
            "to_csv_row(['安雅', 5])        # '安雅,5\\n'\n"
            "to_csv_row([])                # '\\n'\n"
            "```"
        ),
        "solution": (
            "def to_csv_row(cells):\n    return ','.join(str(cell) for cell in cells) + '\\n'\n"
        ),
    },
    "task.l37t2": {
        "title": "解析 CSV 行",
        "statement": (
            "实现函数 `parse_csv_line(line)`，把一行 CSV（末尾没有换行符）解析成\n"
            "值列表。分隔符是逗号；把每个值两端的空白去掉（`strip`）。\n"
            "\n"
            "```python\n"
            "parse_csv_line('姓名,分数')      # ['姓名', '分数']\n"
            "parse_csv_line('安雅 , 5')       # ['安雅', '5']\n"
            "parse_csv_line('')              # ['']\n"
            "```\n"
            "\n"
            '空字符串会得到只含一个空值的列表——`"".split(",")` 就是这样工作的。'
        ),
        "solution": (
            "def parse_csv_line(line):\n    return [cell.strip() for cell in line.split(',')]\n"
        ),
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
            "column_sum([['安雅', '5'], ['鲍里斯', '4']], 1)   # 9.0\n"
            "column_sum([['安雅', '5'], ['鲍里斯', '不适用']], 1) # 5.0\n"
            "column_sum([], 0)                              # 0.0\n"
            "```"
        ),
        "tests": [
            {
                "args": [[["安雅", "5"], ["鲍里斯", "4"]], 1],
                "expected": 9.0,
            },
            {
                "args": [[["安雅", "5"], ["鲍里斯", "不适用"]], 1],
                "expected": 5.0,
            },
            {
                "args": [[["安雅", ""], ["鲍里斯", "2.5"]], 1],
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
}
