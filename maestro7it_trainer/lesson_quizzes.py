"""Микро-квизы в конце теории урока (выбор ответа, без XP).

Ответы пишутся в ``progress.json`` (``lesson_quizzes``); на разблокировку
задач не влияют. Переводы: таблицы ``QUIZZES_EN`` / ``QUIZZES_ZH``; для
остальных языков — русский оригинал.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Mapping, Sequence

from .i18n import get_language

#: lesson_id -> список вопросов (русский).
QUIZZES_RU: Dict[str, List[dict]] = {
    "l01": [
        {
            "id": "q1",
            "prompt": "Что выводит команда `print(\"текст\")`?",
            "choices": [
                "Строку «текст» на экран",
                "Число, равное длине слова",
                "Ничего — это комментарий",
            ],
            "correct": 0,
        },
        {
            "id": "q2",
            "prompt": "Как в Python записать строковый литерал?",
            "choices": [
                "В кавычках: \"...\" или '...'",
                "В круглых скобках без кавычек",
                "Только в тройных кавычках ```",
            ],
            "correct": 0,
        },
    ],
    "l02": [
        {
            "id": "q1",
            "prompt": "Оператор `=` в выражении `x = 5` — это…",
            "choices": [
                "Присваивание: имя `x` связывается со значением 5",
                "Проверка равенства `x` и 5",
                "Сравнение «больше или равно»",
            ],
            "correct": 0,
        },
        {
            "id": "q2",
            "prompt": "`print(a, b)` с двумя переменными выведет…",
            "choices": [
                "Значения через пробел в одной строке",
                "Только первое значение",
                "Слова «a» и «b» как текст",
            ],
            "correct": 0,
        },
    ],
    "l03": [
        {
            "id": "q1",
            "prompt": "Тип результата `3 + 4.5` в Python — …",
            "choices": ["float (дробное число)", "int (целое)", "str (строка)"],
            "correct": 0,
        },
    ],
    "l04": [
        {
            "id": "q1",
            "prompt": "Индексация строк: у `'Python'` символ с индексом `0` — …",
            "choices": ["'P'", "'p'", "Ошибка"],
            "correct": 0,
        },
    ],
    "l05": [
        {
            "id": "q1",
            "prompt": "`input()` в учебных задачах обычно возвращает…",
            "choices": [
                "Строку (str), даже если ввели цифры",
                "Целое число (int)",
                "Список символов",
            ],
            "correct": 0,
        },
    ],
    "l06": [
        {
            "id": "q1",
            "prompt": "Условие `if x > 0:` выполнит блок только когда…",
            "choices": [
                "Значение `x` строго больше нуля",
                "`x` любое ненулевое",
                "`x` — строка",
            ],
            "correct": 0,
        },
    ],
    "l07": [
        {
            "id": "q1",
            "prompt": "Логическое «и» в Python записывается как…",
            "choices": ["`and`", "`&`", "`&&`"],
            "correct": 0,
        },
    ],
    "l08": [
        {
            "id": "q1",
            "prompt": "Цикл `for i in range(3):` выполнит тело …",
            "choices": ["3 раза (i = 0, 1, 2)", "2 раза", "Бесконечно"],
            "correct": 0,
        },
    ],
    "l09": [
        {
            "id": "q1",
            "prompt": "`while` продолжает работу, пока условие…",
            "choices": ["истинно (True)", "ложно (False)", "равно None"],
            "correct": 0,
        },
    ],
    "l10": [
        {
            "id": "q1",
            "prompt": "Пустой список в Python записывается как…",
            "choices": ["`[]`", "`{}`", "`()`"],
            "correct": 0,
        },
    ],
    "l11": [
        {
            "id": "q1",
            "prompt": "`lst.append(x)` …",
            "choices": [
                "Добавляет `x` в конец списка на месте",
                "Возвращает новый список, не меняя `lst`",
                "Удаляет `x` из списка",
            ],
            "correct": 0,
        },
    ],
    "l12": [
        {
            "id": "q1",
            "prompt": "В срезе `lst[1:4]` включаются индексы…",
            "choices": ["1, 2, 3 (4 не входит)", "1, 2, 3, 4", "0, 1, 2, 3"],
            "correct": 0,
        },
    ],
    "l13": [
        {
            "id": "q1",
            "prompt": "Кортеж `(1, 2, 3)` в Python…",
            "choices": [
                "Неизменяем: нельзя заменить элемент на месте",
                "Такой же изменяемый, как список",
                "Может содержать только числа",
            ],
            "correct": 0,
        },
    ],
    "l14": [
        {
            "id": "q1",
            "prompt": "В словаре `book[\"имя\"]` — это…",
            "choices": [
                "Доступ к значению по ключу «имя»",
                "Добавление нового ключа без значения",
                "Сортировка ключей",
            ],
            "correct": 0,
        },
    ],
    "l15": [
        {
            "id": "q1",
            "prompt": "Множество `set` в Python хранит…",
            "choices": [
                "Уникальные элементы без фиксированного порядка",
                "Пары ключ–значение",
                "Только отсортированные числа",
            ],
            "correct": 0,
        },
    ],
    "l16": [
        {
            "id": "q1",
            "prompt": "`return` внутри функции…",
            "choices": [
                "Завершает функцию и отдаёт результат вызывающему коду",
                "Печатает результат на экран",
                "Нужен только в `lambda`",
            ],
            "correct": 0,
        },
    ],
    "l17": [
        {
            "id": "q1",
            "prompt": "Параметр `p=2` в определении функции — …",
            "choices": [
                "Значение по умолчанию, если аргумент не передан",
                "Обязательный второй аргумент",
                "Константа, которую нельзя менять",
            ],
            "correct": 0,
        },
    ],
    "l18": [
        {
            "id": "q1",
            "prompt": "`[x ** 2 for x in nums]` — это…",
            "choices": [
                "Генератор списка: новый список квадратов",
                "Цикл `for`, который ничего не создаёт",
                "Сортировка `nums`",
            ],
            "correct": 0,
        },
    ],
    "l19": [
        {
            "id": "q1",
            "prompt": "`import math` нужен, чтобы…",
            "choices": [
                "Использовать функции вроде `math.sqrt` и константы вроде `math.pi`",
                "Ускорить любой цикл в два раза",
                "Заменить все `print` на `math.print`",
            ],
            "correct": 0,
        },
    ],
    "l20": [
        {
            "id": "q1",
            "prompt": "Блок `try` / `except` нужен, чтобы…",
            "choices": [
                "Перехватить ошибку и продолжить работу программы",
                "Ускорить код в 10 раз",
                "Объявить функцию",
            ],
            "correct": 0,
        },
    ],
}

QUIZZES_EN: Dict[str, List[dict]] = {
    "l01": [
        {
            "id": "q1",
            "prompt": "What does `print(\"text\")` do?",
            "choices": [
                'Prints the string "text" to the screen',
                "Prints the length of the word as a number",
                "Nothing — it is a comment",
            ],
            "correct": 0,
        },
        {
            "id": "q2",
            "prompt": "How do you write a string literal in Python?",
            "choices": [
                'In quotes: "..." or \'...\'',
                "In parentheses without quotes",
                "Only in triple backticks ```",
            ],
            "correct": 0,
        },
    ],
    "l02": [
        {
            "id": "q1",
            "prompt": "In `x = 5`, the `=` operator is…",
            "choices": [
                "Assignment: name `x` is bound to the value 5",
                "An equality test between `x` and 5",
                "A greater-or-equal comparison",
            ],
            "correct": 0,
        },
        {
            "id": "q2",
            "prompt": "`print(a, b)` with two variables prints…",
            "choices": [
                "Both values separated by a space on one line",
                "Only the first value",
                'The letters "a" and "b" as text',
            ],
            "correct": 0,
        },
    ],
    "l03": [
        {
            "id": "q1",
            "prompt": "The type of `3 + 4.5` in Python is…",
            "choices": ["float", "int", "str"],
            "correct": 0,
        },
    ],
    "l04": [
        {
            "id": "q1",
            "prompt": "For the string `'Python'`, index `0` is…",
            "choices": ["'P'", "'p'", "An error"],
            "correct": 0,
        },
    ],
    "l05": [
        {
            "id": "q1",
            "prompt": "In training tasks, `input()` usually returns…",
            "choices": [
                "A str, even if digits were typed",
                "An int",
                "A list of characters",
            ],
            "correct": 0,
        },
    ],
    "l06": [
        {
            "id": "q1",
            "prompt": "`if x > 0:` runs its block only when…",
            "choices": [
                "`x` is strictly greater than zero",
                "`x` is any nonzero value",
                "`x` is a string",
            ],
            "correct": 0,
        },
    ],
    "l07": [
        {
            "id": "q1",
            "prompt": "Logical AND in Python is written as…",
            "choices": ["`and`", "`&`", "`&&`"],
            "correct": 0,
        },
    ],
    "l08": [
        {
            "id": "q1",
            "prompt": "`for i in range(3):` runs the body …",
            "choices": [
                "3 times (i = 0, 1, 2)",
                "2 times",
                "Forever",
            ],
            "correct": 0,
        },
    ],
    "l09": [
        {
            "id": "q1",
            "prompt": "A `while` loop continues while the condition is…",
            "choices": ["True", "False", "None"],
            "correct": 0,
        },
    ],
    "l10": [
        {
            "id": "q1",
            "prompt": "An empty list in Python is written as…",
            "choices": ["`[]`", "`{}`", "`()`"],
            "correct": 0,
        },
    ],
    "l11": [
        {
            "id": "q1",
            "prompt": "`lst.append(x)` …",
            "choices": [
                "Adds `x` to the end of the list in place",
                "Returns a new list without changing `lst`",
                "Removes `x` from the list",
            ],
            "correct": 0,
        },
    ],
    "l12": [
        {
            "id": "q1",
            "prompt": "In the slice `lst[1:4]`, which indices are included?",
            "choices": ["1, 2, 3 (4 is excluded)", "1, 2, 3, 4", "0, 1, 2, 3"],
            "correct": 0,
        },
    ],
    "l13": [
        {
            "id": "q1",
            "prompt": "A tuple `(1, 2, 3)` in Python…",
            "choices": [
                "Is immutable: you cannot replace an element in place",
                "Is mutable like a list",
                "May contain only numbers",
            ],
            "correct": 0,
        },
    ],
    "l14": [
        {
            "id": "q1",
            "prompt": "In a dict, `book[\"name\"]` is…",
            "choices": [
                "Access to the value for the key \"name\"",
                "Adding a key without a value",
                "Sorting keys",
            ],
            "correct": 0,
        },
    ],
    "l15": [
        {
            "id": "q1",
            "prompt": "A Python `set` stores…",
            "choices": [
                "Unique elements with no fixed order",
                "Key–value pairs",
                "Only sorted numbers",
            ],
            "correct": 0,
        },
    ],
    "l16": [
        {
            "id": "q1",
            "prompt": "`return` inside a function…",
            "choices": [
                "Ends the function and passes a result back to the caller",
                "Prints the result to the screen",
                "Is required only in `lambda`",
            ],
            "correct": 0,
        },
    ],
    "l17": [
        {
            "id": "q1",
            "prompt": "A parameter `p=2` in a function definition is…",
            "choices": [
                "A default used when the argument is omitted",
                "A mandatory second argument",
                "A constant that cannot change",
            ],
            "correct": 0,
        },
    ],
    "l18": [
        {
            "id": "q1",
            "prompt": "`[x ** 2 for x in nums]` is…",
            "choices": [
                "A list comprehension: a new list of squares",
                "A `for` loop that creates nothing",
                "A sort of `nums`",
            ],
            "correct": 0,
        },
    ],
    "l19": [
        {
            "id": "q1",
            "prompt": "`import math` lets you…",
            "choices": [
                "Use functions like `math.sqrt` and constants like `math.pi`",
                "Speed up any loop by 2×",
                "Replace all `print` with `math.print`",
            ],
            "correct": 0,
        },
    ],
    "l20": [
        {
            "id": "q1",
            "prompt": "`try` / `except` is used to…",
            "choices": [
                "Catch an error and keep the program running",
                "Make code 10× faster",
                "Define a function",
            ],
            "correct": 0,
        },
    ],
}

QUIZZES_ZH: Dict[str, List[dict]] = {
    "l01": [
        {
            "id": "q1",
            "prompt": "`print(\"文本\")` 会做什么？",
            "choices": [
                "在屏幕上输出字符串「文本」",
                "输出词的长度（数字）",
                "什么都不做——这是注释",
            ],
            "correct": 0,
        },
        {
            "id": "q2",
            "prompt": "在 Python 中如何写字符串字面量？",
            "choices": [
                "用引号：\"...\" 或 '...'",
                "括号里不写引号",
                "只能用三重反引号 ```",
            ],
            "correct": 0,
        },
    ],
    "l02": [
        {
            "id": "q1",
            "prompt": "在 `x = 5` 中，`=` 表示…",
            "choices": [
                "赋值：名字 `x` 绑定到值 5",
                "判断 `x` 是否等于 5",
                "大于等于比较",
            ],
            "correct": 0,
        },
        {
            "id": "q2",
            "prompt": "`print(a, b)` 会输出…",
            "choices": [
                "两个值，中间有空格，在同一行",
                "只输出第一个值",
                "字母 a 和 b 的文本",
            ],
            "correct": 0,
        },
    ],
    "l03": [
        {
            "id": "q1",
            "prompt": "`3 + 4.5` 的结果类型是…",
            "choices": ["float（浮点数）", "int（整数）", "str（字符串）"],
            "correct": 0,
        },
    ],
    "l04": [
        {
            "id": "q1",
            "prompt": "字符串 `'Python'` 中索引 `0` 的字符是…",
            "choices": ["'P'", "'p'", "报错"],
            "correct": 0,
        },
    ],
    "l05": [
        {
            "id": "q1",
            "prompt": "在习题中 `input()` 通常返回…",
            "choices": [
                "str，即使输入的是数字",
                "int",
                "字符列表",
            ],
            "correct": 0,
        },
    ],
    "l06": [
        {
            "id": "q1",
            "prompt": "`if x > 0:` 仅在什么时候执行代码块？",
            "choices": [
                "`x` 严格大于 0",
                "`x` 为任意非零值",
                "`x` 是字符串",
            ],
            "correct": 0,
        },
    ],
    "l07": [
        {
            "id": "q1",
            "prompt": "Python 中逻辑「与」写作…",
            "choices": ["`and`", "`&`", "`&&`"],
            "correct": 0,
        },
    ],
    "l08": [
        {
            "id": "q1",
            "prompt": "`for i in range(3):` 会执行循环体…",
            "choices": ["3 次（i = 0, 1, 2）", "2 次", "无限次"],
            "correct": 0,
        },
    ],
    "l09": [
        {
            "id": "q1",
            "prompt": "`while` 在条件为…时继续循环",
            "choices": ["True（真）", "False（假）", "None"],
            "correct": 0,
        },
    ],
    "l10": [
        {
            "id": "q1",
            "prompt": "Python 中空列表写作…",
            "choices": ["`[]`", "`{}`", "`()`"],
            "correct": 0,
        },
    ],
    "l11": [
        {
            "id": "q1",
            "prompt": "`lst.append(x)` 会…",
            "choices": [
                "把 `x` 添加到列表末尾（原地修改）",
                "返回新列表，不修改 `lst`",
                "从列表中删除 `x`",
            ],
            "correct": 0,
        },
    ],
    "l12": [
        {
            "id": "q1",
            "prompt": "切片 `lst[1:4]` 包含的下标是…",
            "choices": ["1、2、3（不含 4）", "1、2、3、4", "0、1、2、3"],
            "correct": 0,
        },
    ],
    "l13": [
        {
            "id": "q1",
            "prompt": "元组 `(1, 2, 3)` 在 Python 中…",
            "choices": [
                "不可变：不能原地替换元素",
                "和列表一样可变",
                "只能放数字",
            ],
            "correct": 0,
        },
    ],
    "l14": [
        {
            "id": "q1",
            "prompt": "字典中 `book[\"name\"]` 表示…",
            "choices": [
                "按键 «name» 取值",
                "添加没有值的键",
                "对键排序",
            ],
            "correct": 0,
        },
    ],
    "l15": [
        {
            "id": "q1",
            "prompt": "Python 的 `set` 存放…",
            "choices": [
                "不重复的元素（无固定顺序）",
                "键值对",
                "只能是有序数字",
            ],
            "correct": 0,
        },
    ],
    "l16": [
        {
            "id": "q1",
            "prompt": "函数里的 `return` …",
            "choices": [
                "结束函数并把结果返回给调用方",
                "把结果打印到屏幕",
                "只在 `lambda` 里需要",
            ],
            "correct": 0,
        },
    ],
    "l17": [
        {
            "id": "q1",
            "prompt": "定义函数时参数 `p=2` 表示…",
            "choices": [
                "未传参时使用的默认值",
                "必须的第二个参数",
                "不能改的常量",
            ],
            "correct": 0,
        },
    ],
    "l18": [
        {
            "id": "q1",
            "prompt": "`[x ** 2 for x in nums]` 是…",
            "choices": [
                "列表推导：生成平方的新列表",
                "不创建结果的 for 循环",
                "对 `nums` 排序",
            ],
            "correct": 0,
        },
    ],
    "l19": [
        {
            "id": "q1",
            "prompt": "`import math` 用来…",
            "choices": [
                "使用 `math.sqrt`、`math.pi` 等",
                "让任意循环快两倍",
                "把所有 `print` 换成 `math.print`",
            ],
            "correct": 0,
        },
    ],
    "l20": [
        {
            "id": "q1",
            "prompt": "`try` / `except` 用来…",
            "choices": [
                "捕获错误并让程序继续运行",
                "让代码快十倍",
                "定义函数",
            ],
            "correct": 0,
        },
    ],
}

@dataclass(frozen=True)
class QuizQuestion:
    id: str
    prompt: str
    choices: Sequence[str]
    correct: int


def _table_for_language(language: str) -> Mapping[str, List[dict]]:
    from .lesson_quizzes_extensions import (
        QUIZZES_EN_EXT,
        QUIZZES_RU_EXT,
        QUIZZES_ZH_EXT,
    )

    if language == "en":
        return {**QUIZZES_EN, **QUIZZES_EN_EXT}
    if language == "zh":
        merged = {**QUIZZES_ZH, **QUIZZES_ZH_EXT}
        return merged if merged else {**QUIZZES_RU, **QUIZZES_RU_EXT}
    return {**QUIZZES_RU, **QUIZZES_RU_EXT}


def _parse_questions(raw: List[dict]) -> List[QuizQuestion]:
    questions: List[QuizQuestion] = []
    for item in raw:
        if not isinstance(item, dict):
            continue
        qid = item.get("id")
        prompt = item.get("prompt")
        choices = item.get("choices")
        correct = item.get("correct")
        if not isinstance(qid, str) or not isinstance(prompt, str):
            continue
        if not isinstance(choices, list) or not choices:
            continue
        if not isinstance(correct, int) or not (0 <= correct < len(choices)):
            continue
        text_choices = [str(c) for c in choices]
        questions.append(
            QuizQuestion(id=qid, prompt=prompt, choices=text_choices, correct=correct),
        )
    return questions


def lesson_quiz_questions(lesson_id: str) -> List[QuizQuestion]:
    """Вопросы квиза для урока на текущем языке (с откатом на русский)."""
    language = get_language()
    table = _table_for_language(language)
    raw = table.get(lesson_id)
    if not raw and language != "ru":
        raw = _table_for_language("ru").get(lesson_id)
    if not raw:
        return []
    return _parse_questions(list(raw))


__all__ = [
    "QUIZZES_EN",
    "QUIZZES_RU",
    "QUIZZES_ZH",
    "QuizQuestion",
    "lesson_quiz_questions",
]