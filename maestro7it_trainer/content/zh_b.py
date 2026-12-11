"""Chinese translations of the course content.

The entry format is described in ``content.localized``. Filled in parts:
missing lessons/tasks are shown with the Russian original.

Author: Dupley Maxim Igorevich, Maestro7IT Programming School.
"""

from __future__ import annotations

from typing import Any, Dict

TRANSLATIONS: Dict[str, Any] = {
    # --------------------------------------------------------------- lesson 16
    "lesson.l16": {
        "title": "函数",
        "intro": (
            "函数是一段有名字的代码块，可以反复调用。命令 `return`\n"
            "返回结果：\n\n"
            "```python\n"
            "def double(x):\n"
            "    return x * 2\n"
            "\n"
            "print(double(5))  # 10\n"
            "```\n\n"
            "本课的任务中，自动测试会自己调用你的函数——\n"
            "不需要在里面写 `print` 命令。"
        ),
    },
    "task.l16t1": {
        "title": "问候函数",
        "statement": (
            "实现函数 `greet(name)`，它返回问候字符串：\n\n"
            "```python\n"
            'greet("格里沙")   # "你好，格里沙！"\n'
            'greet("科利亚")   # "你好，科利亚！"\n'
            "```"
        ),
        "tests": [
            {"args": ["格里沙"], "expected": "你好，格里沙！"},
            {"args": ["科利亚"], "expected": "你好，科利亚！"},
        ],
        "solution": 'def greet(name):\n    return f"你好，{name}！"\n',
    },
    "hint.l16t1": '在函数里返回 f"你好，{name}！"——用 return，不要用 print。',
    "task.l16t2": {
        "title": "矩形的面积",
        "statement": (
            "实现函数 `area(width, height)`，它返回矩形的面积。\n\n"
            "```python\n"
            "area(3, 4)   # 12\n"
            "area(5, 5)   # 25\n"
            "```"
        ),
        "tests": [
            {"args": [3, 4], "expected": 12},
            {"args": [5, 5], "expected": 25},
            {"args": [2, 10], "expected": 20},
        ],
        "solution": "def area(width, height):\n    return width * height\n",
    },
    "hint.l16t2": "一行搞定：return width * height。",
    "task.l16t3": {
        "title": "偶数吗？",
        "statement": (
            "实现函数 `is_even(n)`，如果数是偶数返回 `True`，\n"
            "否则返回 `False`。\n\n"
            "```python\n"
            "is_even(4)  # True\n"
            "is_even(7)  # False\n"
            "```"
        ),
        "tests": [
            {"args": [4], "expected": True},
            {"args": [7], "expected": False},
            {"args": [0], "expected": True},
        ],
        "solution": "def is_even(n):\n    return n % 2 == 0\n",
    },
    "hint.l16t3": "表达式 n % 2 == 0 本身就是 True 或 False——直接返回它。",
    # --------------------------------------------------------------- lesson 17
    "lesson.l17": {
        "title": "参数与 return",
        "intro": (
            "参数可以设置默认值——调用时就可以不传它：\n\n"
            "```python\n"
            "def power(n, p=2):\n"
            "    return n ** p\n"
            "\n"
            "power(3)      # 9\n"
            "power(3, 3)   # 27\n"
            "```\n\n"
            "没有 `return` 的函数返回 `None`。好的函数只解决一件事，\n"
            "并通过 `return` 返回结果。"
        ),
    },
    "task.l17t1": {
        "title": "默认次方",
        "statement": (
            "实现函数 `power(n, p=2)`，它返回 `n` 的 `p` 次方。\n"
            "如果没有传入次方——就求平方。\n\n"
            "```python\n"
            "power(3)      # 9\n"
            "power(3, 3)   # 27\n"
            "```"
        ),
        "tests": [
            {"args": [3], "expected": 9},
            {"args": [3, 3], "expected": 27},
            {"args": [5], "expected": 25},
        ],
        "solution": "def power(n, p=2):\n    return n ** p\n",
    },
    "hint.l17t1": "默认值直接写在参数里：def power(n, p=2)，然后 n ** p。",
    "task.l17t2": {
        "title": "平均分",
        "statement": (
            "实现函数 `average(grades)`，它返回列表数字的算术平均值。\n"
            "空列表返回 `0`。\n\n"
            "```python\n"
            "average([5, 4, 5])  # 4.666...\n"
            "average([])         # 0\n"
            "```"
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
    "hint.l17t2": "先检查空列表（return 0），然后返回 sum(grades) / len(grades)。",
    "task.l17t3": {
        "title": "不用 max 找最大值",
        "statement": (
            "实现函数 `biggest(nums)`，它返回列表中最大的数，"
            "**不许使用**内置函数 `max`。\n"
            "空列表返回 `None`。\n\n"
            "```python\n"
            "biggest([3, 9, 5])  # 9\n"
            "biggest([])         # None\n"
            "```"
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
    "hint.l17t3": "用一个变量保存当前最大值并逐个比较；空列表返回 None。",
    # --------------------------------------------------------------- lesson 18
    "lesson.l18": {
        "title": "lambda 与列表推导式",
        "intro": (
            "lambda 是一行写成的短函数。它常作为 `key` 参数\n"
            "传给 `sorted`：\n\n"
            "```python\n"
            'words = ["bb", "a", "ccc"]\n'
            "print(sorted(words, key=len))  # ['a', 'bb', 'ccc']\n"
            "```\n\n"
            "列表推导式从另一个列表的元素创建新列表：\n\n"
            "```python\n"
            "squares = [x ** 2 for x in range(3)]  # [0, 1, 4]\n"
            "```"
        ),
    },
    "task.l18t1": {
        "title": "按长度排序",
        "statement": (
            "实现函数 `sort_by_len(words)`，它返回单词从短到长排列的新列表。\n"
            "长度相同的单词保持原来的顺序。\n\n"
            "```python\n"
            'sort_by_len(["js", "python", "c", "go"])\n'
            "# ['c', 'js', 'go', 'python']\n"
            "```"
        ),
        "tests": [
            {
                "args": [["js", "python", "c", "go"]],
                "expected": ["c", "js", "go", "python"],
            },
            {"args": [["abc", "de"]], "expected": ["de", "abc"]},
        ],
        "solution": "def sort_by_len(words):\n    return sorted(words, key=len)\n",
    },
    "hint.l18t1": "sorted(words, key=len) 按长度排序并保持相等元素的顺序。",
    "task.l18t2": {
        "title": "数字的平方",
        "statement": (
            "实现函数 `squares(nums)`，它返回原列表中各数字平方组成的列表。\n\n"
            "```python\n"
            "squares([1, 2, 3])  # [1, 4, 9]\n"
            "squares([])         # []\n"
            "```"
        ),
        "tests": [
            {"args": [[1, 2, 3]], "expected": [1, 4, 9]},
            {"args": [[]], "expected": []},
            {"args": [[-2, 5]], "expected": [4, 25]},
        ],
        "solution": "def squares(nums):\n    return [x ** 2 for x in nums]\n",
    },
    "hint.l18t2": "列表推导式：[x ** 2 for x in nums]。",
    "task.l18t3": {
        "title": "长单词",
        "statement": (
            "实现函数 `long_words(words, n)`，它返回长度**严格大于** `n`\n"
            "的单词列表。顺序保持不变。\n\n"
            "```python\n"
            'long_words(["py", "code", "程序设计"], 3)\n'
            "# ['code', '程序设计']\n"
            "```"
        ),
        "tests": [
            {
                "args": [["py", "code", "程序设计"], 3],
                "expected": ["code", "程序设计"],
            },
            {"args": [["a"], 0], "expected": ["a"]},
            {"args": [[], 1], "expected": []},
        ],
        "solution": ("def long_words(words, n):\n    return [w for w in words if len(w) > n]\n"),
    },
    "hint.l18t3": "带条件的推导式：[w for w in words if len(w) > n]。",
    # --------------------------------------------------------------- lesson 19
    "lesson.l19": {
        "title": "模块与 import",
        "intro": (
            "模块是现成函数的库。用 `import` 命令连接：\n\n"
            "```python\n"
            "import math\n"
            "print(math.sqrt(9))  # 3.0\n"
            "print(math.pi)       # 3.14159...\n"
            "```\n\n"
            "模块 `random` 会生成随机数。函数 `random.seed(n)` 开启\n"
            "“可预测的随机”模式：之后对相同的 `n`，`random.randint(a, b)`\n"
            "总是给出同一个数——测试时很方便。"
        ),
    },
    "task.l19t1": {
        "title": "斜边",
        "statement": (
            "实现函数 `hypotenuse(a, b)`，按勾股定理返回斜边长度。\n"
            "使用 `math.sqrt`。\n\n"
            "```python\n"
            "hypotenuse(3, 4)  # 5.0\n"
            "```"
        ),
        "tests": [
            {"args": [3, 4], "expected": 5.0},
            {"args": [6, 8], "expected": 10.0},
            {"args": [1, 1], "expected": 1.4142135623730951},
        ],
        "solution": (
            "import math\n\n\ndef hypotenuse(a, b):\n    return math.sqrt(a ** 2 + b ** 2)\n"
        ),
    },
    "hint.l19t1": "导入 math 并返回 math.sqrt(a ** 2 + b ** 2)。",
    "task.l19t2": {
        "title": "圆的面积",
        "statement": (
            "实现函数 `circle_area(r)`，按公式 `pi * r ** 2` 返回半径为 `r`\n"
            "的圆的面积。使用 `math.pi`。\n\n"
            "```python\n"
            "circle_area(1)  # 3.14159...\n"
            "```"
        ),
        "tests": [
            {"args": [1], "expected": 3.141592653589793},
            {"args": [2], "expected": 12.566370614359172},
            {"args": [0], "expected": 0.0},
        ],
        "solution": "import math\n\n\ndef circle_area(r):\n    return math.pi * r ** 2\n",
    },
    "hint.l19t2": "公式：math.pi * r ** 2。",
    "task.l19t3": {
        "title": "可预测的骰子",
        "statement": (
            "实现函数 `roll(seed)`，“掷骰子”：先用 `random.seed(seed)`\n"
            "设置种子，然后返回 `random.randint(1, 6)`。\n\n"
            "```python\n"
            "roll(1)  # 2 — 永远是同一个数\n"
            "```"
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
    "hint.l19t3": "先 random.seed(seed)，再 random.randint(1, 6)——顺序很重要。",
    # --------------------------------------------------------------- lesson 20
    "lesson.l20": {
        "title": "错误处理：try / except",
        "intro": (
            "运行时的错误可以被捕获，程序就不会崩溃：\n\n"
            "```python\n"
            "try:\n"
            "    x = 10 / 0\n"
            "except ZeroDivisionError:\n"
            '    print("不能除以零")\n'
            "```\n\n"
            "常见错误：`ZeroDivisionError` — 除以零，\n"
            "`ValueError` — 无效的值，`IndexError` — 索引超出列表，\n"
            "`FileNotFoundError` — 文件不存在。"
        ),
    },
    "task.l20t1": {
        "title": "安全除法",
        "statement": (
            "实现函数 `safe_divide(a, b)`，它返回 `a / b`，\n"
            "除以零时返回 `None`（不崩溃）。\n\n"
            "```python\n"
            "safe_divide(10, 2)  # 5.0\n"
            "safe_divide(1, 0)   # None\n"
            "```"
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
    "hint.l20t1": "把除法包在 try 里，在 except ZeroDivisionError 中返回 None。",
    "task.l20t2": {
        "title": "字符串变数字",
        "statement": (
            "实现函数 `to_int(text)`，它返回字符串里的数字；\n"
            "对无法变成整数的文本返回 `None`。\n\n"
            "```python\n"
            'to_int("42")    # 42\n'
            'to_int("abc")   # None\n'
            'to_int("3.14")  # None\n'
            "```"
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
    "hint.l20t2": "try: return int(text) — except ValueError: return None。",
    "task.l20t3": {
        "title": "按下标取元素",
        "statement": (
            "实现函数 `get_item(items, index)`，它按下标返回列表元素；\n"
            "无效下标返回 `None`。\n\n"
            "```python\n"
            "get_item([1, 2, 3], 1)   # 2\n"
            "get_item([1, 2, 3], 10)  # None\n"
            "```"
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
    "hint.l20t3": "访问 items[index] 时捕获 IndexError。",
    # --------------------------------------------------------------- lesson 21
    "lesson.l21": {
        "title": "文件",
        "intro": (
            "文件操作围绕 `open` 命令展开。`with` 结构会自动关闭文件：\n\n"
            "```python\n"
            'with open("notes.txt", "w", encoding="utf-8") as f:\n'
            '    f.write("第一行\\n")\n'
            "\n"
            'with open("notes.txt", "r", encoding="utf-8") as f:\n'
            "    content = f.read()\n"
            "```\n\n"
            '模式：`"w"` — 写入（从头开始），`"r"` — 读取，`"a"` —\n'
            '追加到末尾。请始终指定 `encoding="utf-8"`——这样文本\n'
            "在任何电脑上都能正确显示。"
        ),
    },
    "task.l21t1": {
        "title": "记事本",
        "statement": (
            "实现函数 `save_notes(path, lines)`，它把字符串列表写入文件\n"
            "（每行末尾带 `\\n`），然后以字符串形式返回文件内容。\n\n"
            "```python\n"
            'save_notes("notes.txt", ["第一行", "第二行"])\n'
            "# '第一行\\n第二行\\n'\n"
            'save_notes("empty.txt", [])\n'
            "# ''\n"
            "```"
        ),
        "tests": [
            {
                "args": ["notes.txt", ["第一行", "第二行"]],
                "expected": "第一行\n第二行\n",
            },
            {"args": ["empty.txt", []], "expected": ""},
        ],
        "solution": (
            "def save_notes(path, lines):\n"
            '    with open(path, "w", encoding="utf-8") as f:\n'
            "        for line in lines:\n"
            '            f.write(line + "\\n")\n'
            '    with open(path, "r", encoding="utf-8") as f:\n'
            "        return f.read()\n"
        ),
    },
    "hint.l21t1": '用模式 "w" 打开文件，逐行写入并带 "\\n"，然后重新读取文件并返回其内容。',
    "task.l21t2": {
        "title": "读取文件",
        "statement": (
            "实现函数 `read_all(path)`，它以字符串形式返回文件内容；\n"
            "如果文件不存在，返回 `None`（捕获 `FileNotFoundError`）。\n\n"
            "```python\n"
            "read_all(\"note.txt\")      # '你好\\n'\n"
            'read_all("no-such.txt")   # None\n'
            "```\n\n"
            "测试会在检查前自己创建文件 `note.txt`。"
        ),
        "tests": [
            {
                "setup_write": ["note.txt", "你好\n"],
                "args": ["note.txt"],
                "expected": "你好\n",
            },
            {"args": ["no-such.txt"], "expected": None},
        ],
        "solution": (
            "def read_all(path):\n"
            "    try:\n"
            '        with open(path, "r", encoding="utf-8") as f:\n'
            "            return f.read()\n"
            "    except FileNotFoundError:\n"
            "        return None\n"
        ),
    },
    "hint.l21t2": "try: open 并读取 — except FileNotFoundError: return None。",
    "task.l21t3": {
        "title": "行数统计",
        "statement": (
            "实现函数 `count_lines(path)`，它返回文件中**非空**行的数量\n"
            "（如果一行里有非空白字符，就算非空行）。如果文件不存在，\n"
            "返回 `0`。\n\n"
            "```python\n"
            'count_lines("data.txt")    # 3\n'
            'count_lines("empty.txt")   # 0\n'
            'count_lines("no-such.txt") # 0\n'
            "```"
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
            '        with open(path, "r", encoding="utf-8") as f:\n'
            "            return len(\n"
            "                [l for l in f.read().splitlines() if l.strip()]\n"
            "            )\n"
            "    except FileNotFoundError:\n"
            "        return 0\n"
        ),
    },
    "hint.l21t3": "把内容按行拆开，统计 line.strip() 非空的行；没有文件就返回 0。",
    # --------------------------------------------------------------- lesson 22
    "lesson.l22": {
        "title": "类与对象",
        "intro": (
            "类是创建对象的模板。在类里描述 `__init__` 方法\n"
            "（创建对象时发生的事情）和普通方法。每个方法的第一个参数是\n"
            "`self`，它就是对象本身：\n\n"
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
            "自动测试会自己创建对象并调用方法。"
        ),
    },
    "task.l22t1": {
        "title": "类 Dog",
        "statement": (
            "创建类 `Dog`：\n\n"
            "- `__init__` 接收名字并把它保存到属性 `name` 中；\n"
            "- 方法 `bark()` 返回如下形式的字符串\n"
            "  `汪！我叫雷克斯`。\n\n"
            "```python\n"
            'dog = Dog("雷克斯")\n'
            "dog.bark()  # '汪！我叫雷克斯'\n"
            "```"
        ),
        "tests": [
            {
                "construct": ["雷克斯"],
                "method": "bark",
                "args": [],
                "expected": "汪！我叫雷克斯",
            },
            {
                "construct": ["杰克"],
                "method": "bark",
                "args": [],
                "expected": "汪！我叫杰克",
            },
        ],
        "solution": (
            "class Dog:\n"
            "    def __init__(self, name):\n"
            "        self.name = name\n"
            "\n"
            "    def bark(self):\n"
            '        return f"汪！我叫{self.name}"\n'
        ),
    },
    "hint.l22t1": '在 __init__ 里保存 self.name = name；在 bark 里返回 f"汪！我叫{self.name}"。',
    "task.l22t2": {
        "title": "计数器",
        "statement": (
            "创建类 `Counter`：\n\n"
            "- `__init__` 接收初始值并把它保存到属性 `value` 中；\n"
            "- 方法 `increment()` 把 `value` 加 1 并返回新值。\n\n"
            "```python\n"
            "c = Counter(5)\n"
            "c.increment()  # 6\n"
            "```"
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
    "hint.l22t2": "在 increment 里把 self.value 加 1 并返回它。",
    "task.l22t3": {
        "title": "矩形",
        "statement": (
            "创建类 `Rect`（矩形）：\n\n"
            "- `__init__` 接收边长 `width` 和 `height`；\n"
            "- 方法 `area()` 返回面积；\n"
            "- 方法 `perimeter()` 返回周长。\n\n"
            "```python\n"
            "r = Rect(3, 4)\n"
            "r.area()       # 12\n"
            "r.perimeter()  # 14\n"
            "```"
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
    "hint.l22t3": "area 是 width * height，perimeter 是 2 * (width + height)。",
    # --------------------------------------------------------------- lesson 23
    "lesson.l23": {
        "title": "继承与 __str__",
        "intro": (
            "继承可以基于另一个类创建新类：子类获得父类的全部方法，\n"
            "并且可以重写它们：\n\n"
            "```python\n"
            "class Animal:\n"
            "    def speak(self):\n"
            '        return "..."\n'
            "\n"
            "class Dog(Animal):\n"
            "    def speak(self):  # 重写方法\n"
            '        return "汪"\n'
            "```\n\n"
            "方法 `__str__` 决定对象如何变成字符串：\n"
            "`print(obj)` 调用的正是它。"
        ),
    },
    "task.l23t1": {
        "title": "动物",
        "statement": (
            "创建两个类：\n\n"
            '- `Animal`，方法 `speak()` 返回字符串 `"..."`，\n'
            "  方法 `info()` 返回字符串 `我是动物`；\n"
            "- `Dog` 继承自 `Animal`，它的 `speak()` 返回\n"
            "  `汪`（而 `info()` 通过继承获得）。\n\n"
            "```python\n"
            "Dog().speak()  # '汪'\n"
            "Dog().info()   # '我是动物'\n"
            "```"
        ),
        "tests": [
            {"construct": [], "method": "speak", "args": [], "expected": "汪"},
            {"construct": [], "method": "info", "args": [], "expected": "我是动物"},
        ],
        "solution": (
            "class Animal:\n"
            "    def speak(self):\n"
            '        return "..."\n'
            "\n"
            "    def info(self):\n"
            '        return "我是动物"\n'
            "\n"
            "\n"
            "class Dog(Animal):\n"
            "    def speak(self):\n"
            '        return "汪"\n'
        ),
    },
    "hint.l23t1": "class Dog(Animal) 继承 info()；只需重写 speak。",
    "task.l23t2": {
        "title": "银行账户",
        "statement": (
            "创建类 `Account`：\n\n"
            "- `__init__` 接收初始余额 `balance`；\n"
            "- 方法 `deposit(amount)` 把金额加到余额上并返回新余额；\n"
            "- 方法 `withdraw(amount)` 在钱够时取款（返回 `True`），\n"
            "  否则什么都不改并返回 `False`。\n\n"
            "```python\n"
            "acc = Account(100)\n"
            "acc.deposit(50)    # 150\n"
            "acc.withdraw(150)  # False\n"
            "```"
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
    "hint.l23t2": "在 withdraw 里比较 amount <= self.balance：够就取款并返回 True，否则返回 False。",
    "task.l23t3": {
        "title": "带 __str__ 的点",
        "statement": (
            "创建类 `Point`：\n\n"
            "- `__init__` 接收坐标 `x` 和 `y`；\n"
            "- 方法 `__str__` 返回形如 `(3, 5)` 的字符串。\n\n"
            "```python\n"
            "p = Point(3, 5)\n"
            "str(p)  # '(3, 5)'\n"
            "```"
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
    "hint.l23t3": '方法 __str__ 返回 f"({self.x}, {self.y})"。',
    # --------------------------------------------------------------- lesson 24
    "lesson.l24": {
        "title": "综合运用",
        "intro": (
            "我们来分析三道经典任务，它们用到了我们学过的一切：\n"
            "字典、循环、条件和列表。在真实程序中这些技巧随处可见——\n"
            "从统计计数到数据处理。别急着看条件——先自己试试。"
        ),
    },
    "task.l24t1": {
        "title": "词频字典",
        "statement": (
            "实现函数 `word_counts(text)`，它返回字典：单词 — 出现次数。\n"
            "分隔符是空格，大小写不重要（把单词转成小写）。\n\n"
            "```python\n"
            "word_counts(\"猫 狗 猫\")  # {'猫': 2, '狗': 1}\n"
            'word_counts("")             # {}\n'
            "```"
        ),
        "tests": [
            {"args": ["猫 狗 猫"], "expected": {"猫": 2, "狗": 1}},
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
    "hint.l24t1": "text.lower().split()，然后对每个词用 counts.get(word, 0) + 1。",
    "task.l24t2": {
        "title": "按顺序去重",
        "statement": (
            "实现函数 `unique_in_order(items)`，它返回唯一元素的列表，\n"
            "保持它们首次出现的顺序。\n\n"
            "```python\n"
            "unique_in_order([1, 2, 2, 3, 1])   # [1, 2, 3]\n"
            'unique_in_order(["a", "a", "b"])  # [\'a\', \'b\']\n'
            "unique_in_order([])                # []\n"
            "```"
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
    "hint.l24t2": "收集到新列表里，只在 if item not in seen 时添加。",
    "task.l24t3": {
        "title": "FizzBuzz",
        "statement": (
            "实现函数 `fizzbuzz(n)`，它返回 `1` 到 `n` 各数对应的字符串列表：\n"
            '3 的倍数 — `"Fizz"`，5 的倍数 —\n'
            '`"Buzz"`，既是 3 又是 5 的倍数 — `"FizzBuzz"`，其余 — 数字本身\n'
            "的字符串形式。\n\n"
            "```python\n"
            "fizzbuzz(5)  # ['1', '2', 'Fizz', '4', 'Buzz']\n"
            "```"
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
    "hint.l24t3": "先检查能否被 15 整除，再检查 3，然后 5——顺序很重要。",
    # --------------------------------------------------------------- lesson 25
    "lesson.l25": {
        "title": "综合项目：班级日志",
        "intro": (
            "最后一课是迷你项目“班级日志”。它综合了所有内容：\n"
            "字典、列表、函数、平均值和排序。\n\n"
            "日志是如下形式的字典：\n\n"
            "```python\n"
            "journal = {\n"
            '    "鲍里斯": [5, 4, 5],\n'
            '    "薇拉": [3, 4, 3],\n'
            "}\n"
            "```\n\n"
            "键是学生的名字，值是成绩列表。"
        ),
    },
    "task.l25t1": {
        "title": "平均分",
        "statement": (
            "实现函数 `average_grade(grades)`，它返回成绩列表的算术平均值，\n"
            "**四舍五入到一位小数**（`round(x, 1)`）。\n\n"
            "```python\n"
            "average_grade([5, 4, 5])  # 4.7\n"
            "average_grade([3, 4])     # 3.5\n"
            "```"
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
    "hint.l25t1": "round(sum(grades) / len(grades), 1)。",
    "task.l25t2": {
        "title": "最好的学生",
        "statement": (
            "实现函数 `best_student(journal)`，它返回平均分最高的学生名字。\n"
            "平均分相同时，返回日志中排在前面的学生。\n\n"
            "```python\n"
            'best_student({"格里沙": [5, 5, 4], "弗拉德": [3, 3, 4]})  # \'格里沙\'\n'
            "```"
        ),
        "tests": [
            {
                "args": [{"格里沙": [5, 5, 4], "弗拉德": [3, 3, 4]}],
                "expected": "格里沙",
            },
            {
                "args": [{"格里沙": [4], "弗拉德": [4], "鲍里斯": [3]}],
                "expected": "格里沙",
            },
            {"args": [{"奥利亚": [5], "弗拉德": [4]}], "expected": "奥利亚"},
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
    "hint.l25t2": "遍历 journal.items()，用变量保存当前最好的名字和平均分。",
    "task.l25t3": {
        "title": "给老师的报告",
        "statement": (
            "实现函数 `report(journal)`，它返回形如 `鲍里斯: 4.5` 的字符串列表\n"
            "——每个学生一行，按名字排序（字母顺序）。平均分四舍五入到\n"
            "一位小数。\n\n"
            "```python\n"
            'report({"鲍里斯": [5, 4], "格里沙": [3, 4]})\n'
            "# ['格里沙: 3.5', '鲍里斯: 4.5']\n"
            "```"
        ),
        "tests": [
            {
                "args": [{"鲍里斯": [5, 4], "格里沙": [3, 4]}],
                "expected": ["格里沙: 3.5", "鲍里斯: 4.5"],
            },
            {"args": [{"弗拉德": [5, 5]}], "expected": ["弗拉德: 5.0"]},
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
    "hint.l25t3": '遍历 sorted(journal)，用 f"{name}: {avg}" 添加，四舍五入到一位小数。',
    # --------------------------------------------------------------- lesson 26
    "lesson.l26": {
        "title": "数据库：第一张表",
        "intro": (
            "SQL 是与数据库交流的语言。数据库把记录保存在类似 Excel\n"
            "工作表的表格里：一行是记录，一列是字段（比如名字或成绩）。\n\n"
            "Python 自带 `sqlite3` 模块——程序里内置的完整数据库，\n"
            "无需安装服务器：\n\n"
            "```python\n"
            "import sqlite3\n"
            "\n"
            'conn = sqlite3.connect(":memory:")  # 直接在内存里的数据库\n'
            "cur = conn.cursor()                 # 执行 SQL 命令的“手”\n"
            'cur.execute("CREATE TABLE students (name TEXT, grade INTEGER)")\n'
            'cur.execute("INSERT INTO students VALUES (?, ?)", ("鲍里斯", 5))\n'
            "conn.commit()                       # 保存更改\n"
            "```\n\n"
            "`?` 符号是值的占位符：数据库会自己安全地填入数据，\n"
            "不需要拼接字符串。数据库 `:memory:` 存活到函数运行结束，\n"
            "所以每次调用都从一张干净的表开始。"
        ),
    },
    "task.l26t1": {
        "title": "创建表",
        "statement": (
            "实现函数 `create_table(rows)`，它：\n\n"
            "- 创建内存数据库和表\n"
            "  `students (name TEXT, grade INTEGER)`；\n"
            '- 插入列表 `rows` 中的所有记录（"名字, 成绩"成对）；\n'
            "- 返回表中的记录数。\n\n"
            "```python\n"
            'create_table([["格里沙", 5], ["鲍里斯", 4]])  # 2\n'
            "create_table([])                           # 0\n"
            "```\n\n"
            "用查询 `SELECT COUNT(*) FROM students` 可以方便地\n"
            "得到记录数。"
        ),
        "tests": [
            {"args": [[["格里沙", 5], ["鲍里斯", 4]]], "expected": 2},
            {"args": [[]], "expected": 0},
            {"args": [[["索妮娅", 5], ["弗拉德", 3], ["伊利亚", 4]]], "expected": 3},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def create_table(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT COUNT(*) FROM students")\n'
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l26t1": 'sqlite3.connect(":memory:")，CREATE TABLE，用 executemany 和 ? 插入，commit，然后 SELECT COUNT(*)。',
    "task.l26t2": {
        "title": "用 WHERE 找成绩",
        "statement": (
            "实现函数 `find_grade(rows, name)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入 `rows`\n"
            "中的记录，返回名字为 `name` 的学生的成绩。\n"
            "如果表中没有这个名字——返回 `None`。\n\n"
            "```python\n"
            'find_grade([["科利亚", 5], ["索妮娅", 4]], "索妮娅")  # 4\n'
            'find_grade([["科利亚", 5]], "奥利亚")                  # None\n'
            "```\n\n"
            "会用到 `WHERE name = ?` 和方法 `fetchone()`，后者返回\n"
            "找到的第一行或 `None`。"
        ),
        "tests": [
            {"args": [[["科利亚", 5], ["索妮娅", 4]], "索妮娅"], "expected": 4},
            {"args": [[["科利亚", 5]], "奥利亚"], "expected": None},
            {"args": [[["伊利亚", 3]], "伊利亚"], "expected": 3},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def find_grade(rows, name):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT grade FROM students WHERE name = ?", (name,)\n'
            "    )\n"
            "    row = cur.fetchone()\n"
            "    return row[0] if row else None\n"
        ),
    },
    "hint.l26t2": "SELECT grade ... WHERE name = ?；fetchone() 会返回元组或 None。",
    "task.l26t3": {
        "title": "以某个字母开头的名字",
        "statement": (
            "实现函数 `names_starting(rows, letter)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回以字母 `letter` 开头的名字列表，按字母顺序排序。\n\n"
            "```python\n"
            'names_starting([["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊")\n'
            "# ['伊利亚', '伊利亚']\n"
            "```\n\n"
            "`LIKE` 的模式由字母和百分号组成：\n"
            '`letter + "%"` 表示“以这个字母开头”。排序用\n'
            "`ORDER BY name`。"
        ),
        "tests": [
            {
                "args": [[["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊"],
                "expected": ["伊利亚", "伊利亚"],
            },
            {"args": [[["伊利亚", 5], ["鲍里斯", 4]], "鲍"], "expected": ["鲍里斯"]},
            {"args": [[["伊利亚", 5]], "Z"], "expected": []},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def names_starting(rows, letter):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT name FROM students WHERE name LIKE ? ORDER BY name",\n'
            '        (letter + "%",),\n'
            "    )\n"
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l26t3": 'WHERE name LIKE ?，模式为 letter + "%"，并按 ORDER BY name 排序；名字是每行的第一列。',
    "task.l26t4": {
        "title": "最常见的成绩",
        "statement": (
            "实现函数 `most_common_grade(rows)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回出现次数最多的成绩。\n"
            "频率相同时返回较小的成绩。\n\n"
            "```python\n"
            'most_common_grade([["鲍里斯", 5], ["伊利亚", 4], ["索妮娅", 5]])  # 5\n'
            'most_common_grade([["鲍里斯", 3], ["伊利亚", 4]])                # 3\n'
            "```\n\n"
            "按成绩分组：`GROUP BY grade`，用 `COUNT(*)` 统计每组，\n"
            "按频率降序、按成绩本身升序排序，然后取第一行（`LIMIT 1`）。"
        ),
        "tests": [
            {
                "args": [[["鲍里斯", 5], ["伊利亚", 4], ["索妮娅", 5]]],
                "expected": 5,
            },
            {"args": [[["鲍里斯", 3], ["伊利亚", 4]]], "expected": 3},
            {
                "args": [[["鲍里斯", 4], ["伊利亚", 3], ["索妮娅", 4], ["科利亚", 3]]],
                "expected": 3,
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def most_common_grade(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT grade FROM students "\n'
            '        "GROUP BY grade ORDER BY COUNT(*) DESC, grade ASC LIMIT 1"\n'
            "    )\n"
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l26t4": "SELECT grade FROM students GROUP BY grade ORDER BY COUNT(*) DESC, grade ASC LIMIT 1 — 频率放在 ORDER BY，相等时较小的成绩靠 ASC 得到。",
    "task.l26t5": {
        "title": "用 SUM 求成绩总和",
        "statement": (
            "实现函数 `sum_grades(rows)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回所有成绩的总和。\n\n"
            "```python\n"
            'sum_grades([["伊利亚", 5], ["达莎", 4]])  # 9\n'
            "sum_grades([])                           # 0\n"
            "```\n\n"
            "聚合函数 `SUM(grade)` 把列中的所有值相加。\n"
            "对空表它返回 `NULL`（在 Python 中是 `None`）——\n"
            "这种情况要返回 `0`。"
        ),
        "tests": [
            {"args": [[["伊利亚", 5], ["达莎", 4]]], "expected": 9},
            {"args": [[["伊利亚", 5], ["达莎", 4], ["索妮娅", 3]]], "expected": 12},
            {"args": [[]], "expected": 0},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def sum_grades(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT SUM(grade) FROM students")\n'
            "    value = cur.fetchone()[0]\n"
            "    if value is None:\n"
            "        return 0\n"
            "    return value\n"
        ),
    },
    "hint.l26t5": "SUM(grade) 对空表返回 NULL（在 Python 中是 None）——这种情况要返回 0。",
    "task.l26t6": {
        "title": "统计以某个字母开头的名字",
        "statement": (
            "实现函数 `count_names(rows, letter)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回以字母 `letter` 开头的名字数量。\n\n"
            "```python\n"
            'count_names([["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊")\n'
            "# 2\n"
            'count_names([["阿妮娅", 5]], "鲍")  # 0\n'
            "```\n\n"
            '模式 `letter + "%"` 代入 `LIKE ?`，而统计满足条件的行\n'
            "用 `COUNT(*)`。"
        ),
        "tests": [
            {
                "args": [[["伊利亚", 5], ["伊利亚", 4], ["鲍里斯", 3]], "伊"],
                "expected": 2,
            },
            {"args": [[["阿妮娅", 5]], "鲍"], "expected": 0},
            {"args": [[["鲍里斯", 3], ["薇拉", 4]], "鲍"], "expected": 1},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def count_names(rows, letter):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT COUNT(*) FROM students WHERE name LIKE ?",\n'
            '        (letter + "%",),\n'
            "    )\n"
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l26t6": 'SELECT COUNT(*) FROM students WHERE name LIKE ?，模式为 letter + "%"。',
    # --------------------------------------------------------------- lesson 27
    "lesson.l27": {
        "title": "查询：排序与聚合",
        "intro": (
            "表中的数据不仅可以“原样取出”，还可以直接在查询里处理：\n\n"
            "- `ORDER BY grade DESC` — 降序排序（`ASC` — 升序）；\n"
            "- `LIMIT 5` — 只取结果的前 5 行；\n"
            "- `COUNT(*)` — 统计行数；\n"
            "- `AVG(grade)` — 列的平均值。\n\n"
            "```python\n"
            "cur.execute(\n"
            '    "SELECT name FROM students ORDER BY grade DESC LIMIT 3"\n'
            ")\n"
            "top3 = cur.fetchall()  # 三名最好的学生\n"
            "```\n\n"
            "这类计算由数据库自己完成——比在 Python 里算更快也更简洁。"
        ),
    },
    "task.l27t1": {
        "title": "最好的学生",
        "statement": (
            "实现函数 `top_names(rows, n)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回 `n` 名最好学生的名字列表——分数从高到低。\n"
            "如果学生少于 `n`，返回所有人。\n\n"
            "```python\n"
            'top_names([["弗拉德", 4], ["索妮娅", 5], ["弗拉德", 3]], 2)\n'
            "# ['索妮娅', '弗拉德']\n"
            "```\n\n"
            "需要 `ORDER BY grade DESC` 和 `LIMIT ?`。"
        ),
        "tests": [
            {
                "args": [[["弗拉德", 4], ["索妮娅", 5], ["弗拉德", 3]], 2],
                "expected": ["索妮娅", "弗拉德"],
            },
            {"args": [[["弗拉德", 5]], 3], "expected": ["弗拉德"]},
            {"args": [[["弗拉德", 4], ["索妮娅", 5]], 0], "expected": []},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def top_names(rows, n):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT name FROM students ORDER BY grade DESC LIMIT ?",\n'
            "        (n,),\n"
            "    )\n"
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l27t1": "SELECT name FROM students ORDER BY grade DESC LIMIT ? — 然后取每行的第一列。",
    "task.l27t2": {
        "title": "用 AVG 求平均分",
        "statement": (
            "实现函数 `average_grade(rows)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回班级平均分，四舍五入到一位小数（`round(x, 1)`）。\n"
            "如果表为空——返回 `0`。\n\n"
            "```python\n"
            'average_grade([["安雅", 5], ["奥莉", 4]])  # 4.5\n'
            "average_grade([])                           # 0\n"
            "```\n\n"
            "注意：对空表 `AVG` 返回 `NULL`，在 Python 里变成 `None`——\n"
            "这种情况需要处理。"
        ),
        "tests": [
            {"args": [[["安雅", 5], ["奥莉", 4]]], "expected": 4.5},
            {"args": [[["安雅", 5], ["奥莉", 4], ["伊利亚", 5]]], "expected": 4.7},
            {"args": [[]], "expected": 0},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def average_grade(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT AVG(grade) FROM students")\n'
            "    value = cur.fetchone()[0]\n"
            "    if value is None:\n"
            "        return 0\n"
            "    return round(value, 1)\n"
        ),
    },
    "hint.l27t2": "对空表 AVG(grade) 返回 NULL（Python 里是 None）——这种情况按 0 返回。",
    "task.l27t3": {
        "title": "统计优等生",
        "statement": (
            "实现函数 `count_above(rows, min_grade)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回分数不小于 `min_grade` 的学生人数。\n\n"
            "```python\n"
            'count_above([["弗拉德", 5], ["达莎", 4], ["科利亚", 3]], 4)  # 2\n'
            'count_above([["弗拉德", 2]], 5)                              # 0\n'
            "```\n\n"
            "SQL 里“不小于”写成 `>=`，统计行数用 `COUNT(*)`。"
        ),
        "tests": [
            {
                "args": [[["弗拉德", 5], ["达莎", 4], ["科利亚", 3]], 4],
                "expected": 2,
            },
            {"args": [[["弗拉德", 2]], 5], "expected": 0},
            {"args": [[["弗拉德", 5], ["达莎", 5]], 5], "expected": 2},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def count_above(rows, min_grade):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT COUNT(*) FROM students WHERE grade >= ?",\n'
            "        (min_grade,),\n"
            "    )\n"
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l27t3": "SELECT COUNT(*) FROM students WHERE grade >= ?。",
    "task.l27t4": {
        "title": "最好和最差的成绩",
        "statement": (
            "实现函数 `grade_range(rows)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回元组 `(最低成绩, 最高成绩)`。\n\n"
            "```python\n"
            'grade_range([["伊利亚", 4], ["鲍里斯", 5], ["弗拉德", 3]])  # (3, 5)\n'
            'grade_range([["伊利亚", 4]])                              # (4, 4)\n'
            "```\n\n"
            "两个值可以用一条查询获得：\n"
            "`SELECT MIN(grade), MAX(grade) FROM students` 会一次返回\n"
            "包含两个数的一行。"
        ),
        "tests": [
            {
                "args": [[["伊利亚", 4], ["鲍里斯", 5], ["弗拉德", 3]]],
                "expected": (3, 5),
            },
            {"args": [[["伊利亚", 4]]], "expected": (4, 4)},
            {
                "args": [[["伊利亚", 2], ["鲍里斯", 2]]],
                "expected": (2, 2),
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def grade_range(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT MIN(grade), MAX(grade) FROM students"\n'
            "    )\n"
            "    row = cur.fetchone()\n"
            "    return (row[0], row[1])\n"
        ),
    },
    "hint.l27t4": "一条查询同时返回两个值：SELECT MIN(grade), MAX(grade) FROM students — 它们以元组形式返回。",
    "task.l27t5": {
        "title": "成绩按降序排列",
        "statement": (
            "实现函数 `unique_grades(rows)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回不同成绩的列表——从大到小。\n\n"
            "```python\n"
            'unique_grades([["达莎", 5], ["达莎", 4], ["格里沙", 5]])\n'
            "# [5, 4]\n"
            'unique_grades([["达莎", 3]])  # [3]\n'
            "```\n\n"
            "重复值由 `DISTINCT` 去除：查询\n"
            "`SELECT DISTINCT grade FROM students ORDER BY grade DESC`\n"
            "会把每个值只返回一次。"
        ),
        "tests": [
            {
                "args": [[["达莎", 5], ["达莎", 4], ["格里沙", 5]]],
                "expected": [5, 4],
            },
            {"args": [[["达莎", 3]]], "expected": [3]},
            {
                "args": [[["达莎", 4], ["达莎", 3], ["格里沙", 4], ["奥莉", 5]]],
                "expected": [5, 4, 3],
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def unique_grades(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT DISTINCT grade FROM students ORDER BY grade DESC"\n'
            "    )\n"
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l27t5": "SELECT DISTINCT grade FROM students ORDER BY grade DESC — DISTINCT 去除重复值，ORDER BY 决定顺序。",
    "task.l27t6": {
        "title": "高于平均分的成绩",
        "statement": (
            "实现函数 `grades_above_avg(rows)`：创建表\n"
            "`students (name TEXT, grade INTEGER)`，插入记录，\n"
            "返回成绩严格大于班级平均分的学生数量。\n\n"
            "```python\n"
            'grades_above_avg([["伊利亚", 5], ["格里沙", 4], ["格里沙", 3]])  # 1\n'
            'grades_above_avg([["伊利亚", 4], ["格里沙", 4]])                # 0\n'
            "```\n\n"
            "平均值可以直接用在条件里：子查询\n"
            "`WHERE grade > (SELECT AVG(grade) FROM students)` 会把每行\n"
            "与平均值比较。"
        ),
        "tests": [
            {
                "args": [[["伊利亚", 5], ["格里沙", 4], ["格里沙", 3]]],
                "expected": 1,
            },
            {"args": [[["伊利亚", 4], ["格里沙", 4]]], "expected": 0},
            {
                "args": [[["伊利亚", 5], ["格里沙", 3], ["格里沙", 3], ["奥莉", 5]]],
                "expected": 2,
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def grades_above_avg(rows):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students VALUES (?, ?)", rows\n'
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT COUNT(*) FROM students "\n'
            '        "WHERE grade > (SELECT AVG(grade) FROM students)"\n'
            "    )\n"
            "    return cur.fetchone()[0]\n"
        ),
    },
    "hint.l27t6": "统计满足 WHERE grade > (SELECT AVG(grade) FROM students) 的行——子查询会把每个成绩与平均值比较。",
    # --------------------------------------------------------------- lesson 28
    "lesson.l28": {
        "title": "修改数据：UPDATE 和 DELETE",
        "intro": (
            "数据库里的数据不仅可以添加，还可以修改：\n\n"
            '- `UPDATE students SET grade = 5 WHERE name = "伊利亚"` —\n'
            "  修改满足条件的行的字段；\n"
            "- `DELETE FROM students WHERE grade < 3` — 删除行。\n\n"
            "```python\n"
            "cur.execute(\n"
            '    "UPDATE students SET grade = grade + ? WHERE name = ?",\n'
            '    (1, "伊利亚"),\n'
            ")\n"
            "conn.commit()  # 更改只有在 commit 之后才会生效\n"
            "```\n\n"
            "本课的表会有第三列——\n"
            "`id INTEGER PRIMARY KEY`。它自动填充并保存记录编号，\n"
            "所以 `ORDER BY id` 按插入顺序返回行。"
        ),
    },
    "task.l28t1": {
        "title": "提高成绩",
        "statement": (
            "实现函数 `give_bonus(rows, name, bonus)`：创建表\n"
            "`students (id INTEGER PRIMARY KEY, name TEXT,\n"
            "grade INTEGER)`，插入记录，给名字为 `name` 的学生的成绩加上\n"
            "`bonus`（用 `UPDATE`），并按插入顺序（`ORDER BY id`）返回\n"
            "成绩列表。\n\n"
            "```python\n"
            'give_bonus([["索妮娅", 4], ["伊利亚", 5]], "索妮娅", 1)\n'
            "# [5, 5]\n"
            "```\n\n"
            "如果表中没有这个名字，`UPDATE` 不会改变任何行——也不会报错。"
        ),
        "tests": [
            {
                "args": [[["索妮娅", 4], ["伊利亚", 5]], "索妮娅", 1],
                "expected": [5, 5],
            },
            {
                "args": [[["索妮娅", 4], ["伊利亚", 4]], "索尼娅", 2],
                "expected": [4, 4],
            },
            {"args": [[["索妮娅", 3]], "索妮娅", 2], "expected": [5]},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def give_bonus(rows, name, bonus):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "UPDATE students SET grade = grade + ? WHERE name = ?",\n'
            "        (bonus, name),\n"
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT grade FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t1": "UPDATE students SET grade = grade + ? WHERE name = ?，然后 SELECT grade ORDER BY id。",
    "task.l28t2": {
        "title": "开除落后学生",
        "statement": (
            "实现函数 `remove_weak(rows, min_grade)`：创建表\n"
            "`students (id INTEGER PRIMARY KEY, name TEXT,\n"
            "grade INTEGER)`，插入记录，删除分数低于 `min_grade`\n"
            "的学生（用 `DELETE`），并按插入顺序返回剩下学生的名字列表。\n\n"
            "```python\n"
            'remove_weak([["安雅", 5], ["科利亚", 3], ["安雅", 4]], 4)\n'
            "# ['安雅', '安雅']\n"
            "```"
        ),
        "tests": [
            {
                "args": [[["安雅", 5], ["科利亚", 3], ["安雅", 4]], 4],
                "expected": ["安雅", "安雅"],
            },
            {"args": [[["安雅", 2], ["科利亚", 1]], 5], "expected": []},
            {"args": [[["安雅", 5]], 1], "expected": ["安雅"]},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def remove_weak(rows, min_grade):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "DELETE FROM students WHERE grade < ?", (min_grade,)\n'
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT name FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t2": "DELETE FROM students WHERE grade < ?，然后 SELECT name ORDER BY id。",
    "task.l28t3": {
        "title": "修正成绩",
        "statement": (
            "实现函数 `fix_grade(rows, name, new_grade)`：\n"
            "创建表 `students (id INTEGER PRIMARY KEY,\n"
            "name TEXT, grade INTEGER)`，插入记录，把学生 `name`\n"
            "的成绩设为 `new_grade`，并按插入顺序返回完整的\n"
            '"名字, 成绩"对列表。\n\n'
            "```python\n"
            'fix_grade([["达莎", 4], ["科利亚", 5]], "达莎", 5)\n'
            "# [('达莎', 5), ('科利亚', 5)]\n"
            "```\n\n"
            "要一次得到两列，把它们在\n"
            "`SELECT name, grade FROM ...` 中列出。"
        ),
        "tests": [
            {
                "args": [[["达莎", 4], ["科利亚", 5]], "达莎", 5],
                "expected": [("达莎", 5), ("科利亚", 5)],
            },
            {"args": [[["达莎", 4]], "奥利亚", 3], "expected": [("达莎", 4)]},
            {
                "args": [[["达莎", 3], ["科利亚", 2]], "科利亚", 4],
                "expected": [("达莎", 3), ("科利亚", 4)],
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def fix_grade(rows, name, new_grade):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "UPDATE students SET grade = ? WHERE name = ?",\n'
            "        (new_grade, name),\n"
            "    )\n"
            "    conn.commit()\n"
            "    cur.execute(\n"
            '        "SELECT name, grade FROM students ORDER BY id"\n'
            "    )\n"
            "    return cur.fetchall()\n"
        ),
    },
    "hint.l28t3": "UPDATE ... SET grade = ? WHERE name = ?，成对列表由 SELECT name, grade ORDER BY id 得到。",
    "task.l28t4": {
        "title": "全体补考加分",
        "statement": (
            "实现函数 `curve_grades(rows, add)`：创建表\n"
            "`students (id INTEGER PRIMARY KEY, name TEXT,\n"
            "grade INTEGER)`，插入记录，给所有成绩一次性加上 `add`\n"
            "（一条不带 `WHERE` 的 `UPDATE`），但不能超过 5：\n"
            "成绩 5 必须保持 5。按插入顺序返回成绩列表。\n\n"
            "```python\n"
            'curve_grades([["弗拉德", 4], ["弗拉德", 5]], 1)  # [5, 5]\n'
            'curve_grades([["弗拉德", 3]], 2)                 # [5]\n'
            "```\n\n"
            "上限由 SQL 函数 `MIN` 给出：写法\n"
            "`SET grade = MIN(grade + ?, 5)` 会返回两个值中较小的那个。\n"
            "不带 `WHERE` 的 `UPDATE` 会修改表中的所有行。"
        ),
        "tests": [
            {
                "args": [[["弗拉德", 4], ["弗拉德", 5]], 1],
                "expected": [5, 5],
            },
            {"args": [[["弗拉德", 3]], 2], "expected": [5]},
            {
                "args": [[["弗拉德", 2], ["弗拉德", 3], ["科利亚", 4]], 1],
                "expected": [3, 4, 5],
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def curve_grades(rows, add):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "UPDATE students SET grade = MIN(grade + ?, 5)",\n'
            "        (add,),\n"
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT grade FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t4": "不带 WHERE 的 UPDATE 会改所有行：SET grade = MIN(grade + ?, 5) — SQL 函数 MIN 返回两个值中较小的。",
    "task.l28t5": {
        "title": "重命名学生",
        "statement": (
            "实现函数 `rename_student(rows, old, new)`：\n"
            "创建表 `students (id INTEGER PRIMARY KEY,\n"
            "name TEXT, grade INTEGER)`，插入记录，把名字 `old`\n"
            "改为 `new`，并按插入顺序返回名字列表。\n\n"
            "```python\n"
            'rename_student([["伊利亚", 4], ["薇拉", 5]], "伊利亚", "伊利亚")\n'
            "# ['伊利亚', '薇拉']\n"
            'rename_student([["伊利亚", 4]], "奥利亚", "克谢尼娅")  # [\'伊利亚\']\n'
            "```\n\n"
            "如果表中没有名字 `old`，`UPDATE` 不会修改任何行——\n"
            "不会引发错误。"
        ),
        "tests": [
            {
                "args": [[["伊利亚", 4], ["薇拉", 5]], "伊利亚", "伊利亚"],
                "expected": ["伊利亚", "薇拉"],
            },
            {"args": [[["伊利亚", 4]], "奥利亚", "克谢尼娅"], "expected": ["伊利亚"]},
            {
                "args": [[["伊利亚", 3], ["薇拉", 2]], "薇拉", "鲍里斯"],
                "expected": ["伊利亚", "鲍里斯"],
            },
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def rename_student(rows, old, new):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            "    cur.execute(\n"
            '        "UPDATE students SET name = ? WHERE name = ?",\n'
            "        (new, old),\n"
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT name FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t5": "UPDATE students SET name = ? WHERE name = ? — 如果旧名字不存在，不会修改任何行。",
    "task.l28t6": {
        "title": "按名单删除",
        "statement": (
            "实现函数 `remove_named(rows, names)`：创建表\n"
            "`students (id INTEGER PRIMARY KEY, name TEXT,\n"
            "grade INTEGER)`，插入记录，删除名字在列表 `names`\n"
            "中的所有学生。按插入顺序返回剩余学生的名字。\n\n"
            "```python\n"
            'remove_named([["阿妮娅", 5], ["鲍里斯", 3], ["达莎", 4]],\n'
            "             [\"鲍里斯\"])  # ['阿妮娅', '达莎']\n"
            "```\n\n"
            "SQL 中“名字在列表里”的条件是 `IN`：查询\n"
            "`DELETE FROM students WHERE name IN (?, ?)` 会删除这两行。\n"
            "占位符列表这样构造：\n"
            '`",".join("?" for _ in names)`——不要把值拼接进字符串，\n'
            "只拼接 `?` 符号。"
        ),
        "tests": [
            {
                "args": [[["阿妮娅", 5], ["鲍里斯", 3], ["达莎", 4]], ["鲍里斯"]],
                "expected": ["阿妮娅", "达莎"],
            },
            {
                "args": [[["阿妮娅", 5], ["鲍里斯", 3], ["达莎", 4]], ["阿妮娅", "达莎"]],
                "expected": ["鲍里斯"],
            },
            {"args": [[["阿妮娅", 5]], ["索妮娅"]], "expected": ["阿妮娅"]},
        ],
        "solution": (
            "import sqlite3\n"
            "\n"
            "\n"
            "def remove_named(rows, names):\n"
            '    conn = sqlite3.connect(":memory:")\n'
            "    cur = conn.cursor()\n"
            "    cur.execute(\n"
            '        "CREATE TABLE students (id INTEGER PRIMARY KEY, "\n'
            '        "name TEXT, grade INTEGER)"\n'
            "    )\n"
            "    cur.executemany(\n"
            '        "INSERT INTO students (name, grade) VALUES (?, ?)",\n'
            "        rows,\n"
            "    )\n"
            '    placeholders = ",".join("?" for _ in names)\n'
            "    cur.execute(\n"
            '        "DELETE FROM students WHERE name IN ("\n'
            '        + placeholders + ")",\n'
            "        names,\n"
            "    )\n"
            "    conn.commit()\n"
            '    cur.execute("SELECT name FROM students ORDER BY id")\n'
            "    return [row[0] for row in cur.fetchall()]\n"
        ),
    },
    "hint.l28t6": '构造占位符：",".join("?" for _ in names)，然后 DELETE FROM students WHERE name IN (...)，把 names 作为参数传入。',
    # --------------------------------------------------------------- lesson 29
    "lesson.l29": {
        "title": "查找：线性与二分",
        "intro": (
            "查找是程序员的主要任务之一：在数千个值中找到需要的那一个。\n"
            "最简单的办法是线性查找：逐个遍历所有元素。它总是有效，\n"
            "但在大数据上很慢。\n\n"
            "如果列表已排序，就可以用二分查找：看中间元素，比较之后\n"
            "立刻丢掉一半列表。一百万个元素约 20 步就能找到，\n"
            "而不是一百万步：\n\n"
            "```python\n"
            "low, high = 0, len(items) - 1\n"
            "while low <= high:\n"
            "    mid = (low + high) // 2\n"
            "    ...  # 比较 items[mid] 与目标并缩小范围\n"
            "```\n\n"
            "查找速度称为复杂度：线性 — O(n)，二分 — O(log n)。"
        ),
    },
    "task.l29t1": {
        "title": "线性查找",
        "statement": (
            "实现函数 `linear_search(items, target)`，它返回 `target`\n"
            "在列表 `items` 中第一次出现的下标；如果没有这个值，\n"
            "返回 `-1`。\n\n"
            "```python\n"
            "linear_search([5, 3, 8, 1], 8)  # 2\n"
            "linear_search([5, 3, 8, 1], 9)  # -1\n"
            "```\n\n"
            "用 `enumerate` 遍历列表，逐个比较元素。"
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
    "hint.l29t1": "遍历 enumerate(items)，匹配时立刻返回下标；循环结束后返回 -1。",
    "task.l29t2": {
        "title": "二分查找",
        "statement": (
            "实现函数 `binary_search(items, target)`：列表\n"
            "`items` 已按升序排序。返回 `target` 的下标，\n"
            "如果没有这个值则返回 `-1`。\n\n"
            "```python\n"
            "binary_search([1, 3, 5, 7, 9, 11], 7)  # 3\n"
            "binary_search([1, 3, 5, 7], 4)         # -1\n"
            "```\n\n"
            "维护两个边界 `low` 和 `high`，看中间位置\n"
            "`mid = (low + high) // 2` 并移动边界：如果中间元素\n"
            "小于目标——目标在右边，否则在左边。"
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
    "hint.l29t2": "维护 low 和 high，mid = (low + high) // 2：相等就 return mid，中间小于目标就 low = mid + 1，否则 high = mid - 1。",
    "task.l29t3": {
        "title": "插入点",
        "statement": (
            "实现函数 `insert_point(items, target)`：列表\n"
            "`items` 已按升序排序。返回可以把 `target` 插入并保持\n"
            "列表有序的下标（如果值已经存在——返回第一个这样的\n"
            "元素的下标）。\n\n"
            "```python\n"
            "insert_point([1, 3, 5], 4)  # 2\n"
            "insert_point([1, 3, 5], 0)  # 0\n"
            "insert_point([1, 3, 5], 3)  # 1\n"
            "insert_point([], 7)         # 0\n"
            "```\n\n"
            "这是不停在匹配处、而是一直缩小范围到最后的二分查找。\n"
            "标准库的 `bisect` 模块就是这样工作的。"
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
    "hint.l29t3": "while low < high: 如果 items[mid] < target，则 low = mid + 1，否则 high = mid；最后返回 low。",
    "task.l29t4": {
        "title": "最后一次出现",
        "statement": (
            "实现函数 `last_index(items, target)`：列表\n"
            "`items` 已按升序排序（值可能重复）。返回 `target`\n"
            "**最后一次**出现的下标；如果没有这个值，返回 `-1`。\n\n"
            "```python\n"
            "last_index([1, 2, 2, 2, 3], 2)  # 3\n"
            "last_index([1, 2, 3], 2)        # 1\n"
            "last_index([1, 2, 3], 5)        # -1\n"
            "```\n\n"
            "这是二分查找的变体：匹配时记下下标，并继续向右查找\n"
            "（`low = mid + 1`）——`bisect_right` 也是这样工作的。"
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
    "hint.l29t4": "当 items[mid] == target 时记下 answer = mid 并继续向右（low = mid + 1）：右边可能还有相同的副本。",
    # --------------------------------------------------------------- lesson 30
    "lesson.l30": {
        "title": "排序算法",
        "intro": (
            "现成的函数 `sorted()` 是某人实现的算法。今天我们亲手写\n"
            "两个经典算法，看看排序内部是如何工作的。\n\n"
            "- 冒泡排序：遍历列表，如果相邻元素顺序错了就交换；\n"
            "  大的值像气泡一样“浮”到末尾。\n"
            "- 选择排序：每一步在剩余部分找最小值，\n"
            "  把它放到当前位置。\n\n"
            "```python\n"
            "if result[j] > result[j + 1]:\n"
            "    result[j], result[j + 1] = result[j + 1], result[j]\n"
            "```\n\n"
            "两个算法都简单但慢（O(n²))——在大数据上 Python 使用\n"
            "快速的 Timsort。我们还会分析两个已排序列表的合并——\n"
            "它是“快速”排序的核心。"
        ),
    },
    "task.l30t1": {
        "title": "冒泡排序",
        "statement": (
            "实现函数 `bubble_sort(nums)`，它返回由数字 `nums` 组成的\n"
            "**新列表**，按升序排序。不需要修改原列表。\n\n"
            "```python\n"
            "bubble_sort([3, 1, 2])      # [1, 2, 3]\n"
            "bubble_sort([5, 4, 3, 2, 1])  # [1, 2, 3, 4, 5]\n"
            "```\n\n"
            "先复制列表（`list(nums)`），然后用双重循环遍历相邻的对，\n"
            "顺序错了就交换。第二层循环可以随着 `i` 变短——列表末尾\n"
            "已经有序。"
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
    "hint.l30t1": "result = list(nums)；对相邻元素做双重循环：如果左边更大就交换。",
    "task.l30t2": {
        "title": "选择排序",
        "statement": (
            "实现函数 `selection_sort(nums)`，它返回由数字 `nums` 组成的\n"
            "**新列表**，按升序排序。\n\n"
            "```python\n"
            "selection_sort([3, 1, 2])  # [1, 2, 3]\n"
            "selection_sort([9, 7, 8])  # [7, 8, 9]\n"
            "```\n\n"
            "每一步在列表剩余部分找最小元素，\n"
            "把它与当前位置 `i` 的元素交换。"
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
    "hint.l30t2": "每一步在剩余部分找最小元素的唯一下标，并与 result[i] 交换。",
    "task.l30t3": {
        "title": "合并已排序列表",
        "statement": (
            "实现函数 `merge_sorted(a, b)`，它把两个**已经排序**的列表\n"
            "`a` 和 `b` 合并为一个有序列表，不使用 `sorted()`。\n\n"
            "```python\n"
            "merge_sorted([1, 3, 5], [2, 4])   # [1, 2, 3, 4, 5]\n"
            "merge_sorted([], [7, 8])          # [7, 8]\n"
            "merge_sorted([1, 1, 2], [1, 3])   # [1, 1, 1, 2, 3]\n"
            "```\n\n"
            "维护两个游标 `i` 和 `j`：比较当前元素\n"
            "`a[i]` 和 `b[j]`，把较小的加入结果并移动它的游标。\n"
            "当一个列表用完，把另一个的尾部接上。"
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
    "hint.l30t3": "两个游标 i 和 j：加入 a[i]、b[j] 中较小的并移动它的游标；尾部用 extend 接上。",
    "task.l30t4": {
        "title": "插入排序",
        "statement": (
            "实现函数 `insertion_sort(nums)`，它用插入排序算法返回由数字\n"
            "`nums` 组成的**新列表**，按升序排序。\n\n"
            "```python\n"
            "insertion_sort([3, 1, 2])       # [1, 2, 3]\n"
            "insertion_sort([5, 4, 3, 2, 1]) # [1, 2, 3, 4, 5]\n"
            "```\n\n"
            "思路：逐个取出元素，把每个插到已排序部分的合适位置——\n"
            "就像发牌时手里的牌。方便的做法是从第二个元素开始，\n"
            "把较大的值向右移，直到给当前元素找到位置\n"
            "（`while j > 0 and result[j - 1] > current`）。"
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
    "hint.l30t4": "对每个 result[i] 保存 current，把较大的元素向右移（while j > 0 and result[j - 1] > current），再把 current 放到位置 j。",
    # --------------------------------------------------------------- lesson 31
    "lesson.l31": {
        "title": "递归",
        "intro": (
            "递归是调用自身的函数。为了让一切正常工作，需要两样东西：\n\n"
            "- 基本情形——递归停止的条件；\n"
            "- 递归步骤——把任务归结为同样的更小的任务。\n\n"
            "```python\n"
            "def factorial(n):\n"
            "    if n <= 1:               # 基本情形\n"
            "        return 1\n"
            "    return n * factorial(n - 1)  # 步骤：n! = n * (n-1)!\n"
            "```\n\n"
            "递归解法往往更短，也更接近数学定义。Python 的递归深度\n"
            "有限制（约 1000 次调用），所以任务的规模必须合理。"
        ),
    },
    "task.l31t1": {
        "title": "阶乘",
        "statement": (
            "**用递归**实现函数 `factorial(n)`（不用循环，\n"
            "也不用 `math.factorial`）：数 `n` 的阶乘是\n"
            "从 1 到 `n` 所有数的乘积，且 `0! = 1! = 1`。\n\n"
            "```python\n"
            "factorial(0)  # 1\n"
            "factorial(5)  # 120\n"
            "```\n\n"
            "基本情形：`n <= 1`。步骤：`n * factorial(n - 1)`。"
        ),
        "tests": [
            {"args": [0], "expected": 1},
            {"args": [1], "expected": 1},
            {"args": [5], "expected": 120},
            {"args": [7], "expected": 5040},
        ],
        "solution": (
            "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n"
        ),
    },
    "hint.l31t1": "基本情形：if n <= 1: return 1；步骤：return n * factorial(n - 1)。",
    "task.l31t2": {
        "title": "斐波那契数",
        "statement": (
            "用递归实现函数 `fibonacci(n)`：它返回第 `n` 个斐波那契数，\n"
            "其中 `F(0) = 0`，`F(1) = 1`，每个后续的数等于前两个之和。\n\n"
            "```python\n"
            "fibonacci(0)   # 0\n"
            "fibonacci(6)   # 8\n"
            "fibonacci(10)  # 55\n"
            "```\n\n"
            "数列开头是：0, 1, 1, 2, 3, 5, 8, 13, 21... 这里只在小 `n`\n"
            "（20 以内）上检查递归——朴素递归会把同样的数重复算很多次；\n"
            "如何加速它，你会在“动态规划”主题中学到。"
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
    "hint.l31t2": "基本情形：if n < 2: return n；步骤：fibonacci(n - 1) 与 fibonacci(n - 2) 之和。",
    "task.l31t3": {
        "title": "快速幂",
        "statement": (
            "用递归实现函数 `quick_pow(base, exp)`（不用 `**` 和\n"
            "`pow`）：通过平方把数 `base` 升到非负整数次幂 `exp`。\n\n"
            "```python\n"
            "quick_pow(2, 10)  # 1024\n"
            "quick_pow(5, 0)   # 1\n"
            "quick_pow(3, 4)   # 81\n"
            "```\n\n"
            "思路：`x^8 = (x^4)²`，如此一路到 `exp == 0`。\n"
            "算出 `half = quick_pow(base, exp // 2)`——那么偶次幂时\n"
            "答案是 `half * half`，奇次幂时是\n"
            "`half * half * base`。总共 O(log exp) 次调用，\n"
            "而不是 `exp` 次乘法。"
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
    "hint.l31t3": "if exp == 0: return 1；half = quick_pow(base, exp // 2)；偶次幂是 half * half，奇次幂是 half * half * base。",
    "task.l31t4": {
        "title": "递归求数位和",
        "statement": (
            "用递归实现函数 `digit_sum(n)`（不用循环和 `str`）：\n"
            "返回非负数 `n` 的各位数字之和。\n\n"
            "```python\n"
            "digit_sum(1234)  # 10  (1+2+3+4)\n"
            "digit_sum(7)     # 7\n"
            "digit_sum(0)     # 0\n"
            "```\n\n"
            "基本情形——只有一位数字（`n < 10`）——返回它本身。\n"
            "步骤：最后一位是 `n % 10`，其余的数是\n"
            "`n // 10`，所以答案是 `digit_sum(n // 10) + n % 10`。"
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
    "hint.l31t4": "基本情形：if n < 10: return n；步骤：digit_sum(n // 10) + n % 10 — 其余的数加最后一位。",
    "task.l31t5": {
        "title": "递归判断回文",
        "statement": (
            "实现函数 `is_palindrome(text)`，它用递归检查（不用步长为\n"
            "`[::-1]` 的切片，也不用 `reversed`）字符串 `text`\n"
            "是否为回文——正着读和反着读一样。返回 `True` 或 `False`。\n\n"
            "```python\n"
            'is_palindrome(" kayak ")   # True\n'
            'is_palindrome("level")   # True\n'
            'is_palindrome("hello")  # False\n'
            'is_palindrome("")        # True (空字符串是回文)\n'
            'is_palindrome("a")       # True\n'
            "```\n\n"
            "基本情形：长度为 0 或 1 的字符串总是回文。步骤：如果\n"
            "第一个和最后一个字符相等，就递归检查中间部分\n"
            "`text[1:-1]`。"
        ),
        "tests": [
            {"args": ["level"], "expected": True},
            {"args": ["hello"], "expected": False},
            {"args": [""], "expected": True},
            {"args": ["a"], "expected": True},
            {"args": ["abba"], "expected": True},
            {"args": ["abab"], "expected": False},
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
    "hint.l31t5": "基本情形：len(text) <= 1 — True；两端字符不相等 — False，否则递归检查 text[1:-1]。",
}
