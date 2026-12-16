"""Микро-квизы для уроков l21–l42 (дополнение к l01–l20)."""

from __future__ import annotations

from typing import Dict, List

QUIZZES_RU_EXT: Dict[str, List[dict]] = {
    "l21": [
        {
            "id": "q1",
            "prompt": "`with open(..., encoding=\"utf-8\")` нужно, чтобы…",
            "choices": [
                "Корректно читать и писать русский текст",
                "Ускорить диск в 2 раза",
                "Открыть файл только на чтение в бинарном виде",
            ],
            "correct": 0,
        },
    ],
    "l22": [
        {
            "id": "q1",
            "prompt": "Первый параметр метода экземпляра обычно называют…",
            "choices": ["`self` (сам объект)", "`this`", "`me`"],
            "correct": 0,
        },
    ],
    "l23": [
        {
            "id": "q1",
            "prompt": "Запись `class Dog(Animal):` означает…",
            "choices": [
                "Наследование: Dog получает методы Animal",
                "Dog и Animal — один класс",
                "Dog нельзя создавать",
            ],
            "correct": 0,
        },
    ],
    "l24": [
        {
            "id": "q1",
            "prompt": "Частотный словарь для текста обычно считает…",
            "choices": [
                "Сколько раз встретилось каждое слово",
                "Сумму ASCII-кодов букв",
                "Только длину текста",
            ],
            "correct": 0,
        },
    ],
    "l25": [
        {
            "id": "q1",
            "prompt": "Итоговый проект урока — программа над…",
            "choices": [
                "Списками оценок и словарями (журнал класса)",
                "Только графикой turtle",
                "SQL-сервером в интернете",
            ],
            "correct": 0,
        },
    ],
    "l26": [
        {
            "id": "q1",
            "prompt": "В `sqlite3` знак `?` в запросе — это…",
            "choices": [
                "Безопасная подстановка значения параметром",
                "Любой символ в тексте",
                "Комментарий до конца строки",
            ],
            "correct": 0,
        },
    ],
    "l27": [
        {
            "id": "q1",
            "prompt": "`ORDER BY grade DESC` в SQL…",
            "choices": [
                "Сортирует строки по столбцу grade по убыванию",
                "Удаляет столбец grade",
                "Считает среднее grade",
            ],
            "correct": 0,
        },
    ],
    "l28": [
        {
            "id": "q1",
            "prompt": "Команда SQL `UPDATE` …",
            "choices": [
                "Изменяет существующие строки в таблице",
                "Создаёт новую таблицу",
                "Только читает данные",
            ],
            "correct": 0,
        },
    ],
    "l29": [
        {
            "id": "q1",
            "prompt": "Бинарный поиск применим, если список…",
            "choices": [
                "Отсортирован по возрастанию",
                "Содержит только строки",
                "Имеет длину ровно 2",
            ],
            "correct": 0,
        },
    ],
    "l30": [
        {
            "id": "q1",
            "prompt": "Пузырьковая сортировка часто меняет местами…",
            "choices": [
                "Соседние элементы, если они в неправильном порядке",
                "Первый и последний элементы списка",
                "Только элемент с индексом 0",
            ],
            "correct": 0,
        },
    ],
    "l31": [
        {
            "id": "q1",
            "prompt": "В рекурсии обязательно нужен…",
            "choices": [
                "Базовый случай, останавливающий вызовы",
                "Цикл `while True`",
                "Импорт math",
            ],
            "correct": 0,
        },
    ],
    "l32": [
        {
            "id": "q1",
            "prompt": "Адрес `127.0.0.1` (localhost) — это…",
            "choices": [
                "Этот же компьютер в сети",
                "Широковещательный адрес всего интернета",
                "Номер порта программы",
            ],
            "correct": 0,
        },
    ],
    "l33": [
        {
            "id": "q1",
            "prompt": "Модуль `urllib.request` в Python используют для…",
            "choices": [
                "HTTP-запросов по URL (учебных)",
                "Рисования окон",
                "Компиляции в EXE",
            ],
            "correct": 0,
        },
    ],
    "l34": [
        {
            "id": "q1",
            "prompt": "`pathlib.Path` удобен для…",
            "choices": [
                "Работы с путями файлов через `/` и методы `.name`, `.suffix`",
                "Только чтения переменных окружения",
                "Сортировки списков",
            ],
            "correct": 0,
        },
    ],
    "l35": [
        {
            "id": "q1",
            "prompt": "`json.loads(text)` …",
            "choices": [
                "Превращает JSON-строку в объект Python (dict/list)",
                "Сохраняет dict в файл на диск",
                "Шифрует текст",
            ],
            "correct": 0,
        },
    ],
    "l36": [
        {
            "id": "q1",
            "prompt": "CSV-файл — это…",
            "choices": [
                "Текстовая таблица: строки, столбцы через запятую",
                "Двоичный образ диска",
                "Только формат для картинок",
            ],
            "correct": 0,
        },
    ],
    "l37": [
        {
            "id": "q1",
            "prompt": "При записи JSON в файл обычно используют…",
            "choices": [
                "`json.dump` и файл, открытый с `encoding=\"utf-8\"`",
                "Только `print` в консоль",
                "`os.system` без файла",
            ],
            "correct": 0,
        },
    ],
    "l38": [
        {
            "id": "q1",
            "prompt": "Запись `@decorator` над `def f` эквивалентна…",
            "choices": [
                "`f = decorator(f)` после определения функции",
                "Удалению функции f",
                "Импорту модуля decorator",
            ],
            "correct": 0,
        },
    ],
    "l39": [
        {
            "id": "q1",
            "prompt": "Ключевое слово `yield` в функции делает её…",
            "choices": [
                "Генератором: выдаёт значения по одному",
                "Асинхронной корутиной `async`",
                "Статическим методом класса",
            ],
            "correct": 0,
        },
    ],
    "l40": [
        {
            "id": "q1",
            "prompt": "Контекст-менеджер `with` гарантирует…",
            "choices": [
                "Выполнение кода очистки (например `close`) при выходе из блока",
                "Ускорение цикла в 10 раз",
                "Что переменные станут глобальными",
            ],
            "correct": 0,
        },
    ],
    "l41": [
        {
            "id": "q1",
            "prompt": "Бонусный урок l41 — это…",
            "choices": [
                "Мини-проект: журнал оценок и CSV",
                "Установка Linux",
                "Только экзамен без кода",
            ],
            "correct": 0,
        },
    ],
    "l42": [
        {
            "id": "q1",
            "prompt": "Задачи урока l42 считают ответ по…",
            "choices": [
                "Числам в условии (снимок), а не по вашему ПК",
                "Реальной загрузке CPU в момент проверки",
                "Ответу сервера в интернете",
            ],
            "correct": 0,
        },
    ],
}

QUIZZES_EN_EXT: Dict[str, List[dict]] = {
    "l21": [
        {
            "id": "q1",
            "prompt": "`with open(..., encoding=\"utf-8\")` helps…",
            "choices": [
                "Read and write Unicode text correctly",
                "Make the disk 2× faster",
                "Open the file only as raw bytes",
            ],
            "correct": 0,
        },
    ],
    "l22": [
        {
            "id": "q1",
            "prompt": "The first parameter of an instance method is usually…",
            "choices": ["`self` (the object itself)", "`this`", "`me`"],
            "correct": 0,
        },
    ],
    "l23": [
        {
            "id": "q1",
            "prompt": "`class Dog(Animal):` means…",
            "choices": [
                "Inheritance: Dog gets Animal's methods",
                "Dog and Animal are the same class",
                "Dog cannot be instantiated",
            ],
            "correct": 0,
        },
    ],
    "l24": [
        {
            "id": "q1",
            "prompt": "A word-frequency dict counts…",
            "choices": [
                "How many times each word appears",
                "The sum of letter ASCII codes",
                "Only the text length",
            ],
            "correct": 0,
        },
    ],
    "l25": [
        {
            "id": "q1",
            "prompt": "The capstone lesson builds…",
            "choices": [
                "A class grade journal with lists and dicts",
                "Only turtle graphics",
                "A remote SQL server",
            ],
            "correct": 0,
        },
    ],
    "l26": [
        {
            "id": "q1",
            "prompt": "In sqlite3, `?` in a query is…",
            "choices": [
                "A safe parameter placeholder",
                "Any single character wildcard",
                "A comment to end of line",
            ],
            "correct": 0,
        },
    ],
    "l27": [
        {
            "id": "q1",
            "prompt": "SQL `ORDER BY grade DESC` …",
            "choices": [
                "Sorts rows by grade descending",
                "Drops the grade column",
                "Computes the average grade",
            ],
            "correct": 0,
        },
    ],
    "l28": [
        {
            "id": "q1",
            "prompt": "SQL `UPDATE` …",
            "choices": [
                "Changes existing rows in a table",
                "Creates a new database",
                "Only reads data",
            ],
            "correct": 0,
        },
    ],
    "l29": [
        {
            "id": "q1",
            "prompt": "Binary search requires the list to be…",
            "choices": [
                "Sorted in ascending order",
                "Made of strings only",
                "Exactly length 2",
            ],
            "correct": 0,
        },
    ],
    "l30": [
        {
            "id": "q1",
            "prompt": "Bubble sort often swaps…",
            "choices": [
                "Neighbouring items when they are out of order",
                "First and last elements only",
                "Only index 0",
            ],
            "correct": 0,
        },
    ],
    "l31": [
        {
            "id": "q1",
            "prompt": "Recursion needs…",
            "choices": [
                "A base case that stops the calls",
                "A `while True` loop",
                "import math",
            ],
            "correct": 0,
        },
    ],
    "l32": [
        {
            "id": "q1",
            "prompt": "Address `127.0.0.1` (localhost) is…",
            "choices": [
                "This same computer on the network",
                "A broadcast to the whole Internet",
                "A program port number",
            ],
            "correct": 0,
        },
    ],
    "l33": [
        {
            "id": "q1",
            "prompt": "`urllib.request` is used for…",
            "choices": [
                "HTTP requests by URL (learning tasks)",
                "Drawing GUI windows",
                "Building EXE files",
            ],
            "correct": 0,
        },
    ],
    "l34": [
        {
            "id": "q1",
            "prompt": "`pathlib.Path` is handy for…",
            "choices": [
                "File paths with `/` and `.name`, `.suffix`",
                "Only environment variables",
                "Sorting lists only",
            ],
            "correct": 0,
        },
    ],
    "l35": [
        {
            "id": "q1",
            "prompt": "`json.loads(text)` …",
            "choices": [
                "Parses a JSON string into Python objects",
                "Writes a dict to disk only",
                "Encrypts text",
            ],
            "correct": 0,
        },
    ],
    "l36": [
        {
            "id": "q1",
            "prompt": "A CSV file is…",
            "choices": [
                "A text table: rows, comma-separated columns",
                "A disk image",
                "An image format only",
            ],
            "correct": 0,
        },
    ],
    "l37": [
        {
            "id": "q1",
            "prompt": "Writing JSON to a file usually uses…",
            "choices": [
                "`json.dump` and a file opened with `encoding=\"utf-8\"`",
                "Only `print` to the console",
                "`os.system` without a file",
            ],
            "correct": 0,
        },
    ],
    "l38": [
        {
            "id": "q1",
            "prompt": "`@decorator` above `def f` is like…",
            "choices": [
                "`f = decorator(f)` after defining f",
                "Deleting f",
                "Importing decorator module",
            ],
            "correct": 0,
        },
    ],
    "l39": [
        {
            "id": "q1",
            "prompt": "`yield` inside a function makes it a…",
            "choices": [
                "Generator that produces values one by one",
                "An `async` coroutine",
                "A static class method",
            ],
            "correct": 0,
        },
    ],
    "l40": [
        {
            "id": "q1",
            "prompt": "A `with` context manager ensures…",
            "choices": [
                "Cleanup (e.g. `close`) runs when leaving the block",
                "Loops run 10× faster",
                "All variables become global",
            ],
            "correct": 0,
        },
    ],
    "l41": [
        {
            "id": "q1",
            "prompt": "Bonus lesson l41 is…",
            "choices": [
                "A mini-project: grade journal and CSV",
                "Installing Linux",
                "Exam only, no code",
            ],
            "correct": 0,
        },
    ],
    "l42": [
        {
            "id": "q1",
            "prompt": "l42 tasks compute answers from…",
            "choices": [
                "Numbers in the statement (snapshot), not your live PC",
                "Real CPU load during the check",
                "A remote server response",
            ],
            "correct": 0,
        },
    ],
}

QUIZZES_ZH_EXT: Dict[str, List[dict]] = {
    "l21": [
        {
            "id": "q1",
            "prompt": "`with open(..., encoding=\"utf-8\")` 用于…",
            "choices": ["正确读写中文等 Unicode 文本", "让磁盘快两倍", "只能二进制读取"],
            "correct": 0,
        },
    ],
    "l22": [
        {
            "id": "q1",
            "prompt": "实例方法的第一个参数通常叫…",
            "choices": ["`self`（对象本身）", "`this`", "`me`"],
            "correct": 0,
        },
    ],
    "l23": [
        {
            "id": "q1",
            "prompt": "`class Dog(Animal):` 表示…",
            "choices": ["继承：Dog 拥有 Animal 的方法", "两个类相同", "不能创建 Dog"],
            "correct": 0,
        },
    ],
    "l24": [
        {
            "id": "q1",
            "prompt": "词频字典统计…",
            "choices": ["每个词出现次数", "字母 ASCII 之和", "仅文本长度"],
            "correct": 0,
        },
    ],
    "l25": [
        {
            "id": "q1",
            "prompt": "总结项目课用…",
            "choices": ["列表和字典做班级成绩", "仅 turtle 绘图", "远程 SQL 服务器"],
            "correct": 0,
        },
    ],
    "l26": [
        {
            "id": "q1",
            "prompt": "sqlite3 里 SQL 的 `?` 是…",
            "choices": ["安全的参数占位符", "任意通配符", "行尾注释"],
            "correct": 0,
        },
    ],
    "l27": [
        {
            "id": "q1",
            "prompt": "`ORDER BY grade DESC` …",
            "choices": ["按 grade 降序排序行", "删除 grade 列", "求平均 grade"],
            "correct": 0,
        },
    ],
    "l28": [
        {
            "id": "q1",
            "prompt": "SQL `UPDATE` …",
            "choices": ["修改表中已有行", "创建新库", "只读数据"],
            "correct": 0,
        },
    ],
    "l29": [
        {
            "id": "q1",
            "prompt": "二分查找要求列表…",
            "choices": ["已按升序排序", "全是字符串", "长度必须为 2"],
            "correct": 0,
        },
    ],
    "l30": [
        {
            "id": "q1",
            "prompt": "冒泡排序常交换…",
            "choices": ["相邻且顺序错的元素", "只交换首尾", "只交换下标 0"],
            "correct": 0,
        },
    ],
    "l31": [
        {
            "id": "q1",
            "prompt": "递归必须有…",
            "choices": ["终止递归的基础情况", "`while True`", "import math"],
            "correct": 0,
        },
    ],
    "l32": [
        {
            "id": "q1",
            "prompt": "`127.0.0.1`（localhost）是…",
            "choices": ["本机地址", "全网广播地址", "端口号"],
            "correct": 0,
        },
    ],
    "l33": [
        {
            "id": "q1",
            "prompt": "`urllib.request` 用于…",
            "choices": ["按 URL 发 HTTP 请求", "画窗口", "打包 EXE"],
            "correct": 0,
        },
    ],
    "l34": [
        {
            "id": "q1",
            "prompt": "`pathlib.Path` 便于…",
            "choices": ["用 `/` 和方法处理路径", "只读环境变量", "只排序列表"],
            "correct": 0,
        },
    ],
    "l35": [
        {
            "id": "q1",
            "prompt": "`json.loads(text)` …",
            "choices": ["把 JSON 字符串解析为 Python 对象", "只写盘", "加密"],
            "correct": 0,
        },
    ],
    "l36": [
        {
            "id": "q1",
            "prompt": "CSV 文件是…",
            "choices": ["逗号分隔的文本表", "磁盘镜像", "仅图片格式"],
            "correct": 0,
        },
    ],
    "l37": [
        {
            "id": "q1",
            "prompt": "写 JSON 到文件常用…",
            "choices": [
                "`json.dump` 与 `encoding=\"utf-8\"` 打开的文件",
                "只用 print",
                "无文件的 os.system",
            ],
            "correct": 0,
        },
    ],
    "l38": [
        {
            "id": "q1",
            "prompt": "函数上的 `@decorator` 等价于…",
            "choices": ["定义后 `f = decorator(f)`", "删除 f", "导入模块"],
            "correct": 0,
        },
    ],
    "l39": [
        {
            "id": "q1",
            "prompt": "函数里的 `yield` 使其成为…",
            "choices": ["生成器", "`async` 协程", "静态方法"],
            "correct": 0,
        },
    ],
    "l40": [
        {
            "id": "q1",
            "prompt": "`with` 上下文管理器保证…",
            "choices": ["退出块时执行清理（如 close）", "循环快十倍", "变量变全局"],
            "correct": 0,
        },
    ],
    "l41": [
        {
            "id": "q1",
            "prompt": "bonus 课 l41 是…",
            "choices": ["迷你项目：成绩与 CSV", "安装 Linux", "无代码考试"],
            "correct": 0,
        },
    ],
    "l42": [
        {
            "id": "q1",
            "prompt": "l42 任务根据…计算答案",
            "choices": ["题目中的数字（快照）", "检查时真实 CPU", "远程服务器"],
            "correct": 0,
        },
    ],
}

__all__ = ["QUIZZES_EN_EXT", "QUIZZES_RU_EXT", "QUIZZES_ZH_EXT"]