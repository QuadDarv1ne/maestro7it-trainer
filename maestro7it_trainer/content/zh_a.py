"""Chinese translations of the course content.

The entry format is described in ``content.localized``. Filled in parts:
missing lessons/tasks are shown with the Russian original.

Author: Dupley Maxim Igorevich, Maestro7IT Programming School.
"""

from __future__ import annotations

from typing import Any, Dict

TRANSLATIONS: Dict[str, Any] = {
    # ---------------------------------------------------------------- lesson 1
    "lesson.l01": {
        "title": "第一步：print()",
        "intro": (
            "程序就是给计算机的一组指令。Python 中最基础的指令是 `print()`\n"
            "命令：它把文本输出到屏幕。程序输出的文本叫做**字符串**，\n"
            "并且总是写在引号里。\n\n"
            "```python\n"
            'print("你好，世界！")\n'
            "```\n\n"
            "用**运行**按钮运行你的代码，再用**检查**按钮测试——\n"
            "测试会告诉你任务是否解对了。"
        ),
    },
    "task.l01t1": {
        "title": "你好，Maestro！",
        "statement": (
            "在屏幕上输出这一行：\n\n```\n你好，Maestro！\n```\n\n别忘了 `print` 命令里的引号。"
        ),
        "tests": [{"stdout": "你好，Maestro！\n"}],
        "solution": 'print("你好，Maestro！")',
    },
    "hint.l01t1": '一条带引号文本的 print 命令：print("你好，Maestro！")。',
    "task.l01t2": {
        "title": "三行文字",
        "statement": (
            "输出三行文字，每行用单独一条 `print` 命令：\n\n```\n编程\n是\n一门艺术\n```"
        ),
        "tests": [{"stdout": "编程\n是\n一门艺术\n"}],
        "solution": 'print("编程")\nprint("是")\nprint("一门艺术")',
    },
    "hint.l01t2": "三条独立的 print 调用——每条输出自己的一行。",
    "task.l01t3": {
        "title": "星号矩形",
        "statement": (
            "输出一个由星号组成的矩形——三行，每行五个星号：\n\n```\n*****\n*****\n*****\n```"
        ),
        "tests": [{"stdout": "*****\n*****\n*****\n"}],
        "solution": 'print("*****\\n*****\\n*****")',
    },
    "hint.l01t3": '字符串可以相乘：print("*" * 5)。重复三次即可。',
    # ---------------------------------------------------------------- lesson 2
    "lesson.l02": {
        "title": "变量",
        "intro": (
            "变量是一个与值关联的名字。符号 `=` 执行赋值：\n"
            "左边是名字，右边是值。\n\n"
            "```python\n"
            'name = "马克西姆"\n'
            "age = 17\n"
            "print(name)\n"
            "```\n\n"
            "在 `print` 里可以用逗号列出多个值——它们之间会自动插入空格。"
        ),
    },
    "task.l02t1": {
        "title": "交换两个值",
        "statement": (
            "代码里已经创建了两个变量。请交换它们的值：\n"
            "最终 `a` 里是 7，`b` 里是 5。然后输出两个变量的值\n"
            "（输出语句已经写好）。\n\n"
            "提示：解包赋值可以一行完成交换——`a, b = b, a`。\n\n"
            "期望输出：\n\n"
            "```\n"
            "7\n"
            "5\n"
            "```"
        ),
        "tests": [{"stdout": "7\n5\n"}],
        "solution": "a = 5\nb = 7\na, b = b, a\nprint(a)\nprint(b)\n",
    },
    "hint.l02t1": "一行完成值交换：a, b = b, a。",
    "task.l02t2": {
        "title": "用变量拼出字符串",
        "statement": (
            "变量 `name` 和 `age` 已经创建。请输出如下形式的字符串：\n\n"
            "```\n"
            "我叫马克西姆，今年 17 岁\n"
            "```\n\n"
            "要在输出中使用变量，而不是把名字和年龄直接写成文字。"
        ),
        "tests": [{"stdout": "我叫马克西姆，今年 17 岁\n"}],
        "solution": ('name = "马克西姆"\nage = 17\nprint("我叫" + name + "，今年", age, "岁")\n'),
    },
    "hint.l02t2": '用 f 字符串拼接：f"我叫 {name}，今年 {age} 岁"。',
    "task.l02t3": {
        "title": "周长与面积",
        "statement": (
            "已知矩形的尺寸：`width = 8`，`height = 3`。\n"
            "计算周长和面积，并输出两行：\n\n"
            "```\n"
            "周长: 22\n"
            "面积: 24\n"
            "```\n\n"
            "周长：`2 * (width + height)`，面积：`width * height`。"
        ),
        "tests": [{"stdout": "周长: 22\n面积: 24\n"}],
        "solution": (
            "width = 8\n"
            "height = 3\n"
            "perimeter = 2 * (width + height)\n"
            "area = width * height\n"
            'print("周长:", perimeter)\n'
            'print("面积:", area)\n'
        ),
    },
    "hint.l02t3": "周长是 2 * (width + height)，面积是 width * height。",
    # ---------------------------------------------------------------- lesson 3
    "lesson.l03": {
        "title": "数字与算术",
        "intro": (
            "Python 会计算：`+`、`-`、`*`、`/` 是普通算术运算。\n"
            "特殊运算符：\n\n"
            "- `//` — 整除（舍弃小数部分）；\n"
            "- `%` — 取余数；\n"
            "- `**` — 幂运算。\n\n"
            "```python\n"
            "print(17 // 5)  # 3\n"
            "print(17 % 5)   # 2\n"
            "print(2 ** 10)  # 1024\n"
            "```\n\n"
            "要把 `input()` 得到的文本变成整数，请使用 `int(...)`。\n"
            "除法 `/` 总是产生小数，所以在任务中我们使用 `//` 和 `%`。"
        ),
    },
    "task.l03t1": {
        "title": "分钟和秒",
        "statement": (
            "从键盘输入秒数（一个整数）。\n"
            "按以下格式输出它是几分几秒：\n\n"
            "```\n"
            "2 分 10 秒\n"
            "```\n\n"
            "示例：输入 `130` — 输出 `2 分 10 秒`。"
        ),
        "tests": [
            {"stdin": "130\n", "stdout": "2 分 10 秒\n"},
            {"stdin": "59\n", "stdout": "0 分 59 秒\n"},
            {"stdin": "3600\n", "stdout": "60 分 0 秒\n"},
        ],
        "solution": 'n = int(input())\nprint(n // 60, "分", n % 60, "秒")\n',
    },
    "hint.l03t1": "整除：seconds // 60 是分钟，seconds % 60 是秒。",
    "task.l03t2": {
        "title": "分糖果",
        "statement": (
            "输入两行，各一个数：`n` — 糖果总数，`k` — 孩子人数。\n"
            "糖果平均分配。输出两行——每人得到多少颗，剩下多少颗：\n\n"
            "```\n"
            "每人: 4\n"
            "剩下: 2\n"
            "```\n\n"
            "示例：`14` 颗糖和 `3` 个孩子。"
        ),
        "tests": [
            {"stdin": "14\n3\n", "stdout": "每人: 4\n剩下: 2\n"},
            {"stdin": "10\n5\n", "stdout": "每人: 2\n剩下: 0\n"},
            {"stdin": "7\n12\n", "stdout": "每人: 0\n剩下: 7\n"},
        ],
        "solution": (
            'n = int(input())\nk = int(input())\nprint("每人:", n // k)\nprint("剩下:", n % k)\n'
        ),
    },
    "hint.l03t2": "每人得到 n // k 颗糖，剩下的是 n % k。",
    "task.l03t3": {
        "title": "数的幂",
        "statement": (
            "输入一个整数 `n`。输出它的平方和立方——各占一行。\n\n"
            "示例：输入 `3` — 输出：\n\n"
            "```\n"
            "9\n"
            "27\n"
            "```"
        ),
        "tests": [
            {"stdin": "3\n", "stdout": "9\n27\n"},
            {"stdin": "5\n", "stdout": "25\n125\n"},
            {"stdin": "12\n", "stdout": "144\n1728\n"},
        ],
        "solution": "n = int(input())\nprint(n ** 2)\nprint(n ** 3)\n",
    },
    "hint.l03t3": "平方是 n ** 2，立方是 n ** 3；每个 print 输出自己的一行。",
    # ---------------------------------------------------------------- lesson 4
    "lesson.l04": {
        "title": "字符串",
        "intro": (
            "字符串是字符的序列。有用的操作：\n\n"
            "- `len(s)` — 字符串长度（字符个数）；\n"
            "- `s.upper()` — 全部转大写，`s.lower()` — 全部转小写；\n"
            "- `s * 3` — 把字符串重复三次。\n\n"
            "```python\n"
            'word = "Python"\n'
            "print(len(word))   # 6\n"
            "print(word.upper())  # PYTHON\n"
            "```"
        ),
    },
    "task.l04t1": {
        "title": "短语的长度",
        "statement": (
            "输入一个字符串。按以下格式输出它的长度：\n\n"
            "```\n"
            "长度: 7\n"
            "```\n\n"
            "示例：输入 `Maestro` — 输出 `长度: 7`。\n"
            "空格和标点符号也计入长度。"
        ),
        "tests": [
            {"stdin": "Maestro\n", "stdout": "长度: 7\n"},
            {"stdin": "你好，世界！\n", "stdout": "长度: 6\n"},
            {"stdin": "\n", "stdout": "长度: 0\n"},
        ],
        "solution": 's = input()\nprint("长度:", len(s))\n',
    },
    "hint.l04t1": "字符串长度用 len(text) 计算。",
    "task.l04t2": {
        "title": "全部大写",
        "statement": (
            "输入一个字符串。把它以大写字母形式输出。\n\n示例：输入 `python` — 输出 `PYTHON`。"
        ),
        "tests": [
            {"stdin": "python\n", "stdout": "PYTHON\n"},
            {"stdin": "привет\n", "stdout": "ПРИВЕТ\n"},
        ],
        "solution": "s = input()\nprint(s.upper())\n",
    },
    "hint.l04t2": "方法 upper() 把字符串转为大写。",
    "task.l04t3": {
        "title": "重复单词",
        "statement": (
            "输入一个单词。把它连续输出三次，中间不加空格。\n\n"
            "示例：输入 `ха` — 输出 `хахаха`。\n\n"
            "提示：乘法对字符串同样有效。"
        ),
        "tests": [
            {"stdin": "ха\n", "stdout": "хахаха\n"},
            {"stdin": "бум\n", "stdout": "бумбумбум\n"},
        ],
        "solution": "s = input()\nprint(s * 3)\n",
    },
    "hint.l04t3": "乘法对字符串也有效：word * 3。",
    # ---------------------------------------------------------------- lesson 5
    "lesson.l05": {
        "title": "输入数据：input()",
        "intro": (
            "命令 `input()` 从键盘读取一行。如果需要两个数——\n"
            "就调用两次 `input()`，并把结果包进 `int()`：\n\n"
            "```python\n"
            "a = int(input())\n"
            "b = int(input())\n"
            "print(a + b)\n"
            "```\n\n"
            "在训练器的“输入内容（input）”框里，每一行就是\n"
            "下一次 `input()` 的返回值。"
        ),
    },
    "task.l05t1": {
        "title": "两个数的和",
        "statement": (
            "输入两个整数（各占一行）。\n输出它们的和。\n\n示例：输入 `3` 和 `4` — 输出 `7`。"
        ),
        "tests": [
            {"stdin": "3\n4\n", "stdout": "7\n"},
            {"stdin": "10\n25\n", "stdout": "35\n"},
            {"stdin": "-5\n5\n", "stdout": "0\n"},
        ],
        "solution": "a = int(input())\nb = int(input())\nprint(a + b)\n",
    },
    "hint.l05t1": "把每个 input() 都包进 int() 再相加。",
    "task.l05t2": {
        "title": "算术平均值",
        "statement": (
            "输入两个整数。输出它们的算术平均值：`(a + b) / 2`。\n\n"
            "示例：输入 `4` 和 `7` — 输出 `5.5`。"
        ),
        "tests": [
            {"stdin": "4\n7\n", "stdout": "5.5\n"},
            {"stdin": "6\n9\n", "stdout": "7.5\n"},
            {"stdin": "8\n12\n", "stdout": "10.0\n"},
        ],
        "solution": "a = int(input())\nb = int(input())\nprint((a + b) / 2)\n",
    },
    "hint.l05t2": "平均值：(a + b) / 2 — 这里要用普通除法，不是整除。",
    "task.l05t3": {
        "title": "一年之后",
        "statement": (
            "输入名字（字符串）和年龄（数字）。输出一句话：\n\n"
            "```\n"
            "你好，马克斯！一年后你就 18 岁了。\n"
            "```\n\n"
            "注意结尾的感叹号和句号。"
        ),
        "tests": [
            {"stdin": "马克斯\n17\n", "stdout": "你好，马克斯！一年后你就 18 岁了。\n"},
            {"stdin": "安雅\n14\n", "stdout": "你好，安雅！一年后你就 15 岁了。\n"},
        ],
        "solution": (
            "name = input()\n"
            "age = int(input())\n"
            'print(f"你好，{name}！一年后你就 {age + 1} 岁了。")\n'
        ),
    },
    "hint.l05t3": "年龄用 int() 转成数字；输出用 f 字符串，包含名字和年龄 + 1。",
    # ---------------------------------------------------------------- lesson 6
    "lesson.l06": {
        "title": "条件语句：if / else",
        "intro": (
            "条件让程序能够选择动作。在 `if` 之后写逻辑表达式，\n"
            "代码块向右缩进 4 个空格：\n\n"
            "```python\n"
            "if age >= 18:\n"
            '    print("成年人")\n'
            "else:\n"
            '    print("孩子")\n'
            "```\n\n"
            "比较用 `==`（等于）、`!=`（不等于）、\n"
            "`<`、`>`、`<=`、`>=`。余数 `%` 可以判断整除性：\n"
            "`n % 2 == 0` 表示数是偶数。"
        ),
    },
    "task.l06t1": {
        "title": "偶数还是奇数",
        "statement": (
            "输入一个整数。如果它能被 2 整除，输出 `偶数`，\n"
            "否则输出 `奇数`。\n\n"
            "示例：输入 `4` — 输出 `偶数`，输入 `7` — 输出 `奇数`。"
        ),
        "tests": [
            {"stdin": "4\n", "stdout": "偶数\n"},
            {"stdin": "7\n", "stdout": "奇数\n"},
            {"stdin": "0\n", "stdout": "偶数\n"},
        ],
        "solution": (
            'n = int(input())\nif n % 2 == 0:\n    print("偶数")\nelse:\n    print("奇数")\n'
        ),
    },
    "hint.l06t1": "偶偶性靠余数判断：n % 2 == 0。",
    "task.l06t2": {
        "title": "访问代码",
        "statement": (
            "输入一个数字代码。如果它等于 `777`，输出 `欢迎光临`，\n否则输出 `拒绝访问`。"
        ),
        "tests": [
            {"stdin": "777\n", "stdout": "欢迎光临\n"},
            {"stdin": "123\n", "stdout": "拒绝访问\n"},
            {"stdin": "787\n", "stdout": "拒绝访问\n"},
        ],
        "solution": (
            "code = int(input())\n"
            "if code == 777:\n"
            '    print("欢迎光临")\n'
            "else:\n"
            '    print("拒绝访问")\n'
        ),
    },
    "hint.l06t2": "相等比较：if code == 777: ... else: ...",
    "task.l06t3": {
        "title": "三个数中的最大值",
        "statement": (
            "输入三个整数（各占一行）。\n输出其中最大的数。\n\n示例：`3`、`9`、`5` — 输出 `9`。"
        ),
        "tests": [
            {"stdin": "3\n9\n5\n", "stdout": "9\n"},
            {"stdin": "-1\n-7\n-3\n", "stdout": "-1\n"},
            {"stdin": "4\n4\n4\n", "stdout": "4\n"},
        ],
        "solution": (
            "a = int(input())\n"
            "b = int(input())\n"
            "c = int(input())\n"
            "if a >= b and a >= c:\n"
            "    print(a)\n"
            "elif b >= c:\n"
            "    print(b)\n"
            "else:\n"
            "    print(c)\n"
        ),
    },
    "hint.l06t3": "最简单的办法是 max(a, b, c)；经典写法是 if/elif 比较链。",
    # ---------------------------------------------------------------- lesson 7
    "lesson.l07": {
        "title": "elif 与逻辑运算符",
        "intro": (
            "当选项多于两个时，使用 `elif`——“否则如果”。\n"
            "检查从上到下执行，直到第一个匹配：\n\n"
            "```python\n"
            "if score >= 85:\n"
            '    print("优秀")\n'
            "elif score >= 70:\n"
            '    print("良好")\n'
            "else:\n"
            '    print("继续学习")\n'
            "```\n\n"
            "条件可以组合：`and` — “与”，`or` — “或”，`not` — “非”。"
        ),
    },
    "task.l07t1": {
        "title": "测试成绩",
        "statement": (
            "输入 0 到 100 之间的分数。用文字输出评价：\n\n"
            "- `85` 及以上 — `优秀`；\n"
            "- `70` 到 `84` — `良好`；\n"
            "- `50` 到 `69` — `及格`；\n"
            "- 低于 `50` — `不及格`。"
        ),
        "tests": [
            {"stdin": "92\n", "stdout": "优秀\n"},
            {"stdin": "85\n", "stdout": "优秀\n"},
            {"stdin": "70\n", "stdout": "良好\n"},
            {"stdin": "50\n", "stdout": "及格\n"},
            {"stdin": "3\n", "stdout": "不及格\n"},
        ],
        "solution": (
            "score = int(input())\n"
            "if score >= 85:\n"
            '    print("优秀")\n'
            "elif score >= 70:\n"
            '    print("良好")\n'
            "elif score >= 50:\n"
            '    print("及格")\n'
            "else:\n"
            '    print("不及格")\n'
        ),
    },
    "hint.l07t1": "从上往下检查：先 if score >= 85，然后 elif score >= 70，依此类推。",
    "task.l07t2": {
        "title": "闰年",
        "statement": (
            "输入年份。如果是闰年输出 `是`，否则输出 `否`。\n\n"
            "年份是闰年，当它被 4 整除且不被 100 整除，\n"
            "或者被 400 整除。\n\n"
            "示例：`2024` — `是`，`1900` — `否`，`2000` — `是`。"
        ),
        "tests": [
            {"stdin": "2024\n", "stdout": "是\n"},
            {"stdin": "1900\n", "stdout": "否\n"},
            {"stdin": "2000\n", "stdout": "是\n"},
            {"stdin": "2023\n", "stdout": "否\n"},
        ],
        "solution": (
            "year = int(input())\n"
            "if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:\n"
            '    print("是")\n'
            "else:\n"
            '    print("否")\n'
        ),
    },
    "hint.l07t2": "闰年条件：(y % 4 == 0 and y % 100 != 0) or y % 400 == 0。",
    "task.l07t3": {
        "title": "公园门票",
        "statement": (
            "输入游客的年龄。输出票价：\n"
            "如果年龄小于 `6` 或者大于等于 `70`，输出 `免费`，\n"
            "否则输出 `收费`。\n\n"
            "示例：`5` — `免费`，`6` — `收费`，`70` — `免费`。"
        ),
        "tests": [
            {"stdin": "5\n", "stdout": "免费\n"},
            {"stdin": "6\n", "stdout": "收费\n"},
            {"stdin": "70\n", "stdout": "免费\n"},
            {"stdin": "30\n", "stdout": "收费\n"},
        ],
        "solution": (
            "age = int(input())\n"
            "if age < 6 or age >= 70:\n"
            '    print("免费")\n'
            "else:\n"
            '    print("收费")\n'
        ),
    },
    "hint.l07t3": "免费入场：age < 6 or age >= 70 — 别忘了 or。",
    # ---------------------------------------------------------------- lesson 8
    "lesson.l08": {
        "title": "while 循环",
        "intro": (
            "循环 `while` 在条件为真时重复执行代码块。重要的是在循环体内\n"
            "修改条件中用到的变量，否则循环会变成死循环：\n\n"
            "```python\n"
            "n = 3\n"
            "while n > 0:\n"
            "    print(n)\n"
            "    n -= 1\n"
            "```\n\n"
            "运算符 `+=` 会增大变量的值：`total += x` 等价于\n"
            "`total = total + x`。"
        ),
    },
    "task.l08t1": {
        "title": "倒计时",
        "statement": (
            "输入一个整数 `n`。逐行输出从 `n` 到 `1` 的数字，\n"
            "然后输出一行 `开始！`。\n\n"
            "示例：输入 `3` — 输出：\n\n"
            "```\n"
            "3\n"
            "2\n"
            "1\n"
            "开始！\n"
            "```"
        ),
        "tests": [
            {"stdin": "3\n", "stdout": "3\n2\n1\n开始！\n"},
            {"stdin": "1\n", "stdout": "1\n开始！\n"},
        ],
        "solution": ('n = int(input())\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("开始！")\n'),
    },
    "hint.l08t1": "while n > 0: 输出 n 并递减计数器（n -= 1），循环结束后输出“开始！”。",
    "task.l08t2": {
        "title": "求和直到零",
        "statement": (
            "数字逐行输入。零是输入结束的标志（不并入总和）。\n"
            "输出所有输入数字的总和。\n\n"
            "示例：输入 `3`、`4`、`5`、`0` — 输出 `12`。"
        ),
        "tests": [
            {"stdin": "3\n4\n5\n0\n", "stdout": "12\n"},
            {"stdin": "0\n", "stdout": "0\n"},
            {"stdin": "-2\n2\n0\n", "stdout": "0\n"},
        ],
        "solution": (
            "total = 0\n"
            "n = int(input())\n"
            "while n != 0:\n"
            "    total += n\n"
            "    n = int(input())\n"
            "print(total)\n"
        ),
    },
    "hint.l08t2": "建一个求和变量；在 while 循环里读取数字，直到输入为 0。",
    "task.l08t3": {
        "title": "2 的幂",
        "statement": (
            "输入一个数 `n`。输出所有不超过 `n` 的 2 的幂（从 1 开始）——\n"
            "每个数占一行。\n\n"
            "示例：输入 `10` — 输出：\n\n"
            "```\n"
            "1\n"
            "2\n"
            "4\n"
            "8\n"
            "```"
        ),
        "tests": [
            {"stdin": "10\n", "stdout": "1\n2\n4\n8\n"},
            {"stdin": "1\n", "stdout": "1\n"},
            {"stdin": "64\n", "stdout": "1\n2\n4\n8\n16\n32\n64\n"},
        ],
        "solution": "n = int(input())\np = 1\nwhile p <= n:\n    print(p)\n    p *= 2\n",
    },
    "hint.l08t3": "设乘数：power = 1，在循环里先输出再乘以 2，直到 power > n。",
    # ---------------------------------------------------------------- lesson 9
    "lesson.l09": {
        "title": "for 循环与 range()",
        "intro": (
            "循环 `for` 遍历序列中的元素。函数 `range(n)` 产生 0 到 n-1 的数，\n"
            "`range(1, n + 1)` 产生 1 到 n：\n\n"
            "```python\n"
            "for i in range(1, 4):\n"
            "    print(i)  # 1, 2, 3\n"
            "```\n\n"
            '也可以遍历字符串：`for ch in "abc":` 会依次给出 `a`、`b`、`c`。'
        ),
    },
    "task.l09t1": {
        "title": "从 1 到 N 的和",
        "statement": (
            "输入一个数 `n`。输出从 `1` 到 `n` 所有数字的和。\n\n"
            "示例：输入 `5` — 输出 `15`（1+2+3+4+5）。"
        ),
        "tests": [
            {"stdin": "5\n", "stdout": "15\n"},
            {"stdin": "1\n", "stdout": "1\n"},
            {"stdin": "100\n", "stdout": "5050\n"},
        ],
        "solution": (
            "n = int(input())\ntotal = 0\nfor i in range(1, n + 1):\n    total += i\nprint(total)\n"
        ),
    },
    "hint.l09t1": "在循环 range(1, n + 1) 中累加求和，或者直接用 sum(range(...))。",
    "task.l09t2": {
        "title": "乘法口诀表",
        "statement": (
            "输入一个数 `n`。输出十行乘法表，格式严格如下：\n\n"
            "```\n"
            "3 x 1 = 3\n"
            "3 x 2 = 6\n"
            "...\n"
            "3 x 10 = 30\n"
            "```\n\n"
            '提示：使用 f 字符串 `f"{n} x {i} = {n * i}"`。'
        ),
        "tests": [
            {
                "stdin": "3\n",
                "stdout": (
                    "3 x 1 = 3\n3 x 2 = 6\n3 x 3 = 9\n3 x 4 = 12\n"
                    "3 x 5 = 15\n3 x 6 = 18\n3 x 7 = 21\n3 x 8 = 24\n"
                    "3 x 9 = 27\n3 x 10 = 30\n"
                ),
            },
            {
                "stdin": "7\n",
                "stdout": (
                    "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n"
                    "7 x 5 = 35\n7 x 6 = 42\n7 x 7 = 49\n7 x 8 = 56\n"
                    "7 x 9 = 63\n7 x 10 = 70\n"
                ),
            },
        ],
        "solution": (
            'n = int(input())\nfor i in range(1, 11):\n    print(f"{n} x {i} = {n * i}")\n'
        ),
    },
    "hint.l09t2": 'for i in range(1, 11) 加上 f 字符串：f"{n} x {i} = {n * i}"。',
    "task.l09t3": {
        "title": "阶梯",
        "statement": (
            "输入一个数 `n`。输出 `n` 行：第一行一个符号 `#`，第二行两个，\n"
            "第三行三个，依此类推。\n\n"
            "示例：输入 `4` — 输出：\n\n"
            "```\n"
            "#\n"
            "##\n"
            "###\n"
            "####\n"
            "```"
        ),
        "tests": [
            {"stdin": "4\n", "stdout": "#\n##\n###\n####\n"},
            {"stdin": "1\n", "stdout": "#\n"},
        ],
        "solution": 'n = int(input())\nfor i in range(1, n + 1):\n    print("#" * i)\n',
    },
    "hint.l09t3": '第 i 行台阶由符号 # 重复 i 次组成："#" * i。',
    # --------------------------------------------------------------- lesson 10
    "lesson.l10": {
        "title": "列表",
        "intro": (
            "列表是有序的值集合。元素从零开始编号，负索引从末尾起算：\n\n"
            "```python\n"
            "numbers = [4, 8, 15]\n"
            "print(numbers[0])    # 4\n"
            "print(numbers[-1])   # 15\n"
            "print(len(numbers))  # 3\n"
            "```\n\n"
            "运算符 `in` 检查元素是否在列表中。"
        ),
    },
    "task.l10t1": {
        "title": "第一个和最后一个",
        "statement": (
            "列表 `numbers` 已经创建。逐行输出它的第一个和最后一个元素。\n\n"
            "期望输出：\n\n"
            "```\n"
            "4\n"
            "42\n"
            "```\n\n"
            "提示：索引 `-1` 是最后一个元素。"
        ),
        "tests": [{"stdout": "4\n42\n"}],
        "solution": ("numbers = [4, 8, 15, 16, 23, 42]\nprint(numbers[0])\nprint(numbers[-1])\n"),
    },
    "hint.l10t1": "第一个元素是 numbers[0]，最后一个是 numbers[-1]。",
    "task.l10t2": {
        "title": "长度与总和",
        "statement": (
            "列表 `numbers` 已经创建。输出两行——元素个数和它们的总和：\n\n"
            "```\n"
            "元素个数: 6\n"
            "总和: 108\n"
            "```"
        ),
        "tests": [{"stdout": "元素个数: 6\n总和: 108\n"}],
        "solution": (
            "numbers = [4, 8, 15, 16, 23, 42]\n"
            'print("元素个数:", len(numbers))\n'
            'print("总和:", sum(numbers))\n'
        ),
    },
    "hint.l10t2": "个数用 len(numbers)，总和用 sum(numbers)。",
    "task.l10t3": {
        "title": "在不在列表里",
        "statement": (
            "列表 `names` 已经创建。输入一个名字。如果它在列表中，\n"
            "输出 `学校学生`，否则输出 `新学生`。\n\n"
            "示例：输入 `安娜` — 输出 `学校学生`。"
        ),
        "tests": [
            {"stdin": "安娜\n", "stdout": "学校学生\n"},
            {"stdin": "彼得\n", "stdout": "新学生\n"},
        ],
        "solution": (
            'names = ["马克西姆", "安娜", "伊利亚"]\n'
            "name = input()\n"
            "if name in names:\n"
            '    print("学校学生")\n'
            "else:\n"
            '    print("新学生")\n'
        ),
    },
    "hint.l10t3": "用成员检查：if name in names:。",
    # --------------------------------------------------------------- lesson 11
    "lesson.l11": {
        "title": "列表方法",
        "intro": (
            "列表有一些会修改自身的方法：\n\n"
            "- `append(x)` — 把元素加到末尾；\n"
            "- `insert(i, x)` — 插入到指定位置；\n"
            "- `remove(x)` — 删除第一个匹配的值；\n"
            "- `sort()` — 排序（`sorted(lst)` 还支持 `reverse=True`，\n"
            "  且不修改原列表）。\n\n"
            "```python\n"
            "items = [3, 1]\n"
            "items.append(2)   # [3, 1, 2]\n"
            "items.sort()      # [1, 2, 3]\n"
            "```"
        ),
    },
    "task.l11t1": {
        "title": "收集技能",
        "statement": (
            "列表 `skills` 是空的。用 `append` 方法依次把字符串\n"
            '`"print"`、`"input"`、`"if"` 加进去，然后输出整个列表。\n\n'
            "期望输出：\n\n"
            "```\n"
            "['print', 'input', 'if']\n"
            "```"
        ),
        "tests": [{"stdout": "['print', 'input', 'if']\n"}],
        "solution": (
            "skills = []\n"
            'skills.append("print")\n'
            'skills.append("input")\n'
            'skills.append("if")\n'
            "print(skills)\n"
        ),
    },
    "hint.l11t1": '依次调用三次 skills.append("...")。',
    "task.l11t2": {
        "title": "列表排序",
        "statement": (
            "列表 `nums` 已经创建。输出两个排序后的列表：先升序，后降序——\n"
            "各占一行。\n\n"
            "期望输出：\n\n"
            "```\n"
            "[3, 7, 19, 25, 42]\n"
            "[42, 25, 19, 7, 3]\n"
            "```\n\n"
            "提示：`sorted(nums)` 和 `sorted(nums, reverse=True)`。"
        ),
        "tests": [{"stdout": "[3, 7, 19, 25, 42]\n[42, 25, 19, 7, 3]\n"}],
        "solution": (
            "nums = [42, 7, 19, 3, 25]\nprint(sorted(nums))\nprint(sorted(nums, reverse=True))\n"
        ),
    },
    "hint.l11t2": "sorted(nums) 是升序，sorted(nums, reverse=True) 是降序。",
    "task.l11t3": {
        "title": "编辑列表",
        "statement": (
            "列表 `nums = [1, 2, 3, 4, 5]` 已经创建。删除其中的数字\n"
            "`3`（方法 `remove`），把数字 `99` 加到末尾（方法 `append`），\n"
            "然后输出列表。\n\n"
            "期望输出：\n\n"
            "```\n"
            "[1, 2, 4, 5, 99]\n"
            "```"
        ),
        "tests": [{"stdout": "[1, 2, 4, 5, 99]\n"}],
        "solution": ("nums = [1, 2, 3, 4, 5]\nnums.remove(3)\nnums.append(99)\nprint(nums)\n"),
    },
    "hint.l11t3": "nums.remove(3) 删除数字，nums.append(99) 把元素加到末尾。",
    # --------------------------------------------------------------- lesson 12
    "lesson.l12": {
        "title": "切片",
        "intro": (
            "切片取出序列的一部分：`lst[start:stop:step]`。\n"
            "边界 `stop` 不包含在内。省略切片的某一部分很常见：\n\n"
            "```python\n"
            "lst = [1, 2, 3, 4, 5]\n"
            "print(lst[0:3])   # [1, 2, 3]\n"
            "print(lst[::2])   # [1, 3, 5]\n"
            "print(lst[::-1])  # [5, 4, 3, 2, 1]\n"
            "```\n\n"
            "切片同样适用于字符串。"
        ),
    },
    "task.l12t1": {
        "title": "前三个元素",
        "statement": (
            "列表 `numbers` 已经创建。输出前三个元素的切片。\n\n期望输出：\n\n```\n[4, 8, 15]\n```"
        ),
        "tests": [{"stdout": "[4, 8, 15]\n"}],
        "solution": "numbers = [4, 8, 15, 16, 23, 42]\nprint(numbers[:3])\n",
    },
    "hint.l12t1": "从开头取切片：numbers[:3]。",
    "task.l12t2": {
        "title": "每隔一个元素",
        "statement": (
            "列表 `numbers` 已经创建。从第一个开始，输出每个第二个元素\n"
            "（步长为 2 的切片）。\n\n"
            "期望输出：\n\n"
            "```\n"
            "[4, 15, 23]\n"
            "```"
        ),
        "tests": [{"stdout": "[4, 15, 23]\n"}],
        "solution": "numbers = [4, 8, 15, 16, 23, 42]\nprint(numbers[::2])\n",
    },
    "hint.l12t2": "带步长的切片：numbers[::2]。",
    "task.l12t3": {
        "title": "倒转的单词",
        "statement": (
            "输入一个单词。按相反的字符顺序输出它。\n\n示例：输入 `Python` — 输出 `nohtyP`。"
        ),
        "tests": [
            {"stdin": "Python\n", "stdout": "nohtyP\n"},
            {"stdin": "Маэстро\n", "stdout": "ортсэаМ\n"},
        ],
        "solution": "word = input()\nprint(word[::-1])\n",
    },
    "hint.l12t3": "用负步长的切片可以倒转字符串：word[::-1]。",
    # --------------------------------------------------------------- lesson 13
    "lesson.l13": {
        "title": "元组与解包",
        "intro": (
            "元组（tuple）和列表类似，但创建之后不能再修改。\n"
            "它写在圆括号里：\n\n"
            "```python\n"
            "point = (3, 5)\n"
            "x, y = point       # 解包\n"
            "a, b = b, a        # 交换值\n"
            "```\n\n"
            "函数 `min()`、`max()`、`sum()` 也适用于元组。"
        ),
    },
    "task.l13t1": {
        "title": "点的坐标",
        "statement": (
            "元组 `point = (3, 5)` 已经创建。把它解包到变量 `x` 和 `y`，\n"
            "然后输出两行：\n\n"
            "```\n"
            "x = 3\n"
            "y = 5\n"
            "```"
        ),
        "tests": [{"stdout": "x = 3\ny = 5\n"}],
        "solution": 'point = (3, 5)\nx, y = point\nprint("x =", x)\nprint("y =", y)\n',
    },
    "hint.l13t1": "解包元组：x, y = point。",
    "task.l13t2": {
        "title": "不用第三个变量交换",
        "statement": (
            "变量 `a = 1` 和 `b = 2` 已经创建。通过解包交换它们的值\n"
            "（`a, b = b, a`），然后先输出 `a`，再输出 `b`。\n\n"
            "期望输出：\n\n"
            "```\n"
            "2\n"
            "1\n"
            "```"
        ),
        "tests": [{"stdout": "2\n1\n"}],
        "solution": "a = 1\nb = 2\na, b = b, a\nprint(a)\nprint(b)\n",
    },
    "hint.l13t2": "通过解包交换：a, b = b, a。",
    "task.l13t3": {
        "title": "最小值和最大值",
        "statement": (
            "温度元组已经创建。输出两行——最小值和最大值：\n\n```\n最小值: 5\n最大值: 28\n```"
        ),
        "tests": [{"stdout": "最小值: 5\n最大值: 28\n"}],
        "solution": (
            "temps = (12, 21, 5, 28, 17)\n"
            'print("最小值:", min(temps))\n'
            'print("最大值:", max(temps))\n'
        ),
    },
    "hint.l13t3": "min(temps) 和 max(temps) 返回最小值和最大值。",
    # --------------------------------------------------------------- lesson 14
    "lesson.l14": {
        "title": "字典",
        "intro": (
            "字典（dict）保存“键—值”对。值按键取出，运算符 `in`\n"
            "检查键是否存在：\n\n"
            "```python\n"
            'student = {"名字": "安娜", "年龄": 15}\n'
            'print(student["名字"])       # 安娜\n'
            'student["城市"] = "莫斯科"  # 添加了一对\n'
            "```"
        ),
    },
    "task.l14t1": {
        "title": "电话簿",
        "statement": (
            "字典 `phones` 已经创建。输入一个名字。如果名字在字典中，\n"
            "输出它的号码，否则输出 `没有该联系人`。\n\n"
            "示例：输入 `马克西姆` — 输出 `101`，输入 `奥尔加` — 输出\n"
            "`没有该联系人`。"
        ),
        "tests": [
            {"stdin": "马克西姆\n", "stdout": "101\n"},
            {"stdin": "安娜\n", "stdout": "202\n"},
            {"stdin": "奥尔加\n", "stdout": "没有该联系人\n"},
        ],
        "solution": (
            'phones = {"马克西姆": "101", "安娜": "202"}\n'
            "name = input()\n"
            "if name in phones:\n"
            "    print(phones[name])\n"
            "else:\n"
            '    print("没有该联系人")\n'
        ),
    },
    "hint.l14t1": "先检查 if name in phones:，再取 phones[name]；否则输出“没有该联系人”。",
    "task.l14t2": {
        "title": "新联系人",
        "statement": (
            '字典 `phones` 已经创建。添加联系人 `"伊利亚"`\n'
            '（号码 `"303"`），然后输出整个字典。\n\n'
            "期望输出：\n\n"
            "```\n"
            "{'马克西姆': '101', '安娜': '202', '伊利亚': '303'}\n"
            "```"
        ),
        "tests": [{"stdout": "{'马克西姆': '101', '安娜': '202', '伊利亚': '303'}\n"}],
        "solution": (
            'phones = {"马克西姆": "101", "安娜": "202"}\nphones["伊利亚"] = "303"\nprint(phones)\n'
        ),
    },
    "hint.l14t2": '新联系人就是一次赋值：phones["伊利亚"] = "303"。',
    "task.l14t3": {
        "title": "学生的成绩",
        "statement": (
            "字典 `grades` 已经创建。输出两行——科目数量和最高分：\n\n"
            "```\n"
            "科目数: 3\n"
            "最高分: 5\n"
            "```\n\n"
            "提示：字典有方法 `values()`。"
        ),
        "tests": [{"stdout": "科目数: 3\n最高分: 5\n"}],
        "solution": (
            'grades = {"数学": 5, "python": 5, "历史": 4}\n'
            'print("科目数:", len(grades))\n'
            'print("最高分:", max(grades.values()))\n'
        ),
    },
    "hint.l14t3": "个数用 len(grades)，最高分用 max(grades.values())。",
    # --------------------------------------------------------------- lesson 15
    "lesson.l15": {
        "title": "集合",
        "intro": (
            "集合（set）只保存唯一的元素。集合支持运算：`&` — 交集\n"
            "（公共元素），`-` — 差集：\n\n"
            "```python\n"
            "a = {1, 2, 3}\n"
            "b = {2, 3, 4}\n"
            "print(a & b)  # {2, 3}\n"
            "print(a - b)  # {1}\n"
            "```\n\n"
            "要从集合得到排序后的列表，请使用 `sorted(...)`。"
        ),
    },
    "task.l15t1": {
        "title": "唯一语言",
        "statement": (
            "带重复的列表 `langs` 已经创建。把它转成集合，\n"
            "输出唯一元素的数量：\n\n"
            "```\n"
            "唯一元素: 3\n"
            "```"
        ),
        "tests": [{"stdout": "唯一元素: 3\n"}],
        "solution": (
            'langs = ["python", "js", "python", "c++", "js", "python"]\n'
            'print("唯一元素:", len(set(langs)))\n'
        ),
    },
    "hint.l15t1": "set(langs) 去掉重复，len() 统计唯一元素。",
    "task.l15t2": {
        "title": "共同的学生",
        "statement": (
            "两个集合已经创建。输出两条信息：先输出排序后的共同学生列表\n"
            "（交集），再输出他们的人数：\n\n"
            "```\n"
            "['安娜', '马克西姆']\n"
            "共同人数: 2\n"
            "```"
        ),
        "tests": [{"stdout": "['安娜', '马克西姆']\n共同人数: 2\n"}],
        "solution": (
            'group_a = {"安娜", "马克西姆", "伊利亚"}\n'
            'group_b = {"奥尔加", "马克西姆", "安娜"}\n'
            "common = group_a & group_b\n"
            "print(sorted(common))\n"
            'print("共同人数:", len(common))\n'
        ),
    },
    "hint.l15t2": "集合的交集是 first & second；结果用 sorted(...) 排序。",
    "task.l15t3": {
        "title": "只属于第一组",
        "statement": (
            "两个主题集合已经创建。输出排序后的主题列表，这些主题\n"
            "只在 `first` 中存在而不在 `second` 中（集合的差集）。\n\n"
            "期望输出：\n\n"
            "```\n"
            "['git']\n"
            "```"
        ),
        "tests": [{"stdout": "['git']\n"}],
        "solution": (
            'first = {"python", "git", "sql"}\n'
            'second = {"python", "sql", "docker"}\n'
            "print(sorted(first - second))\n"
        ),
    },
    "hint.l15t3": "集合的差集是 first - second；对结果排序。",
}
