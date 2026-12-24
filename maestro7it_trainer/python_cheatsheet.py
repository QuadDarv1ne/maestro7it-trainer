"""Краткая шпаргалка по синтаксису Python для экрана Ctrl+K.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Optional

from .i18n import get_language

_SHEETS: dict[str, str] = {
    "ru": """\
## Переменные и типы
`x = 5`  `name = "Аня"`  `ok = True`  `items = [1, 2]`  `user = {"id": 1}`

## Условия и циклы
```python
if x > 0:
    ...
elif x < 0:
    ...
else:
    ...
for i in range(3):
    ...
while n:
    ...
```

## Функции
```python
def greet(name, prefix="Привет"):
    return f"{prefix}, {name}!"
```

## Срезы
`s[1:4]`  `s[:3]`  `s[::-1]`  `nums[::2]`

## Файлы
```python
with open("data.txt", encoding="utf-8") as f:
    text = f.read()
```

## Исключения
```python
try:
    ...
except ValueError as e:
    ...
finally:
    ...
```

## Полезное
`len(x)`  `sum(nums)`  `min()` / `max()`  `sorted()`  `enumerate()`  `zip()`
""",
    "en": """\
## Variables and types
`x = 5`  `name = "Ann"`  `ok = True`  `items = [1, 2]`  `user = {"id": 1}`

## Conditions and loops
```python
if x > 0:
    ...
elif x < 0:
    ...
else:
    ...
for i in range(3):
    ...
while n:
    ...
```

## Functions
```python
def greet(name, prefix="Hello"):
    return f"{prefix}, {name}!"
```

## Slicing
`s[1:4]`  `s[:3]`  `s[::-1]`  `nums[::2]`

## Files
```python
with open("data.txt", encoding="utf-8") as f:
    text = f.read()
```

## Exceptions
```python
try:
    ...
except ValueError as e:
    ...
finally:
    ...
```

## Useful
`len(x)`  `sum(nums)`  `min()` / `max()`  `sorted()`  `enumerate()`  `zip()`
""",
    "zh": """\
## 变量与类型
`x = 5`  `name = "小安"`  `ok = True`  `items = [1, 2]`  `user = {"id": 1}`

## 条件与循环
```python
if x > 0:
    ...
elif x < 0:
    ...
else:
    ...
for i in range(3):
    ...
while n:
    ...
```

## 函数
```python
def greet(name, prefix="你好"):
    return f"{prefix}, {name}!"
```

## 切片
`s[1:4]`  `s[:3]`  `s[::-1]`  `nums[::2]`

## 文件
```python
with open("data.txt", encoding="utf-8") as f:
    text = f.read()
```

## 异常
```python
try:
    ...
except ValueError as e:
    ...
finally:
    ...
```

## 常用
`len(x)`  `sum(nums)`  `min()` / `max()`  `sorted()`  `enumerate()`  `zip()`
""",
}


def cheatsheet_markdown(language: Optional[str] = None) -> str:
    lang = language or get_language()
    return _SHEETS.get(lang) or _SHEETS["ru"]
