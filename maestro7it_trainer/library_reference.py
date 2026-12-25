"""Справочник библиотек Python: stdlib и популярные пакеты (офлайн).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from html import escape
from typing import Optional

from .i18n import get_language

_REFERENCE: dict[str, str] = {
    "ru": """\
# Справочник библиотек

Краткая шпаргалка: что установить и для чего. В тренажёре задачи проверяются
без сторонних пакетов, кроме бонусного мониторинга; здесь — для своих скриптов.

## Стандартная библиотека (ничего не ставить)

| Модуль | Назначение |
| --- | --- |
| `os` | переменные окружения, `getcwd`, `listdir`, `environ` |
| `sys` | аргументы `argv`, версия Python, `exit` |
| `pathlib.Path` | пути: `/` оператор, `.read_text()`, `.exists()` |
| `subprocess` | запуск команд: `run(["cmd", ...], capture_output=True, text=True)` |
| `shutil` | копирование дерева, `copy2`, `rmtree` |
| `json` | `loads`/`dumps`, `load`/`dump` для файлов |
| `csv` | таблицы: `reader`, `writer`, `DictReader` |
| `sqlite3` | базы SQLite в файле (модуль курса SQL) |
| `socket` / `urllib` | сеть (модуль "Сети и ОС") |
| `datetime`, `time` | даты и замеры времени |
| `math` | `sqrt`, `ceil`, `floor`, `pi`, `gcd` |
| `statistics` | `mean`, `median`, `stdev` |
| `random` | `randint`, `choice`, `shuffle`, `sample` |
| `re` | регулярные выражения: `findall`, `sub`, `match` |
| `collections` | `Counter`, `defaultdict`, `deque`, `namedtuple` |
| `itertools` | `product`, `combinations`, `chain`, `groupby` |
| `functools` | `lru_cache`, `partial`, `reduce`, `wraps` |
| `dataclasses` | `@dataclass` — классы данных |
| `typing` | `Optional`, `List`, `Dict`, `Callable`, `Any` |
| `argparse` | аргументы командной строки |
| `logging` | журнал вместо `print` |
| `hashlib` | контрольные суммы: `md5`, `sha256` |
| `zipfile` | архивы ZIP: `ZipFile`, `writestr` |
| `tempfile` | временные файлы и каталоги |
| `threading` | фоновые потоки |
| `decimal` | точные денежные расчёты |

## Установка пакетов

```text
python -m pip install ИМЯ
python -m pip install "maestro7it-trainer[monitoring]"   # psutil
python -m pip install "maestro7it-trainer[syntax]"      # подсветка в редакторе
```

Список для **этого** Python: `maestro7it-trainer --packages`.

## Документы и таблицы (pip)

| Пакет | Установка | Задача |
| --- | --- | --- |
| openpyxl | `pip install openpyxl` | чтение/запись `.xlsx` Excel |
| python-docx | `pip install python-docx` | документы Word `.docx` |
| pypdf | `pip install pypdf` | страницы PDF, извлечь текст |
| pandas | `pip install pandas` | таблицы, CSV/Excel, анализ данных |
| matplotlib | `pip install matplotlib` | графики PNG/SVG |

## Веб и сеть (pip)

| Пакет | Установка | Задача |
| --- | --- | --- |
| requests | `pip install requests` | HTTP-запросы: `get`, `post`, `.json()` |
| httpx | `pip install httpx` | современный HTTP-клиент (sync/async) |
| beautifulsoup4 | `pip install beautifulsoup4` | разбор HTML: `BeautifulSoup(html, "html.parser")` |

## Картинки и звук (pip)

| Пакет | Установка | Задача |
| --- | --- | --- |
| Pillow | `pip install Pillow` | `Image.open`, resize, save (JPG/PNG) |
| pydub | `pip install pydub` | обрезка/склейка аудио (нужен ffmpeg) |

## Система и мониторинг

| Пакет | Установка | Задача |
| --- | --- | --- |
| psutil | `maestro7it-trainer[monitoring]` | ОЗУ, CPU, диск, процессы |
| nvidia-ml-py | `maestro7it-trainer[gpu]` | видеопамять NVIDIA (`pynvml`) |

**Примеры в репозитории:** `examples/pcinfo/sysinfo.py` и `netinfo.py` — отчёты
о системе и сети на чистом Python (stdlib; без pip).

## Тесты и качество кода

| Инструмент | Установка | Задача |
| --- | --- | --- |
| pytest | `pip install pytest` | тесты: `pytest tests/` |
| ruff | `pip install ruff` | линтер и форматтер: `ruff check .` |
| mypy | `pip install mypy` | проверка типов: `mypy пакет/` |

## Программы и ОС

- **Windows:** `subprocess.run(["powershell", "-Command", "..."])` или `cmd /c`.
- **Linux/macOS:** те же `subprocess` + утилиты (`df`, `ip`, `ping`); права root
  нужны редко — в учебных скриптах избегайте `sudo`.

## Частые задачи — короткие рецепты

```python
# Прочитать файл построчно
from pathlib import Path
for line in Path("data.txt").read_text(encoding="utf-8").splitlines():
    print(line.strip())

# Разобрать JSON из файла
import json
with open("config.json", encoding="utf-8") as fh:
    config = json.load(fh)

# Собрать CSV в словари
import csv
with open("scores.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))

# Запустить команду и получить вывод
import subprocess
result = subprocess.run(["python", "--version"], capture_output=True, text=True)
print(result.stdout.strip())

# Пройтись по всем .py-файлам папки
for path in Path("project").rglob("*.py"):
    print(path)
```

## Своя шпаргалка в файл

```text
maestro7it-trainer --libraries                    # показать в терминале
maestro7it-trainer --libraries-export ref.md      # сохранить Markdown
maestro7it-trainer --libraries-export ref.html    # сохранить HTML
maestro7it-trainer --radio                        # список интернет-радио
```

Экран "Справочник библиотек" открывается из главного меню; радио — **Ctrl+N**.
""",
    "en": """\
# Library reference

What to install and why. Course checks use stdlib only (except bonus monitoring).

## Standard library (no install)

| Module | Use |
| --- | --- |
| `os`, `sys` | environment, `argv`, paths |
| `pathlib.Path` | modern file paths |
| `subprocess` | run shell commands safely |
| `shutil` | copy trees, remove dirs |
| `json`, `csv` | data exchange |
| `sqlite3`, `socket`, `urllib` | course modules |
| `datetime`, `time` | dates and timing |
| `math`, `statistics` | `sqrt`, `mean`, `median`, `stdev` |
| `random` | `randint`, `choice`, `shuffle`, `sample` |
| `re` | regular expressions |
| `collections` | `Counter`, `defaultdict`, `deque` |
| `itertools` | `product`, `combinations`, `groupby` |
| `functools` | `lru_cache`, `partial`, `reduce` |
| `dataclasses`, `typing` | data classes and type hints |
| `argparse`, `logging` | CLI arguments and logs |
| `hashlib`, `zipfile`, `tempfile` | checksums, ZIP, temp files |
| `threading`, `decimal` | threads, exact money math |

## Installing packages

```text
python -m pip install PACKAGE
maestro7it-trainer --packages
```

## Documents & tables

openpyxl (Excel), python-docx (Word), pypdf (PDF text), pandas (tables),
matplotlib (charts).

## Web & network

requests (HTTP: `get`, `post`, `.json()`), httpx (modern HTTP client),
beautifulsoup4 (HTML parsing).

## Images & audio

Pillow (images: open, resize, save), pydub (audio editing; needs ffmpeg).

## Monitoring

psutil — `maestro7it-trainer[monitoring]`; see `examples/pcinfo/` for stdlib demos.

## Tests & code quality

pytest (tests), ruff (lint/format), mypy (type checking).

## Programs & OS

- **Windows:** `subprocess.run(["powershell", "-Command", "..."])` or `cmd /c`.
- **Linux/macOS:** the same `subprocess` plus tools (`df`, `ip`, `ping`).

## Common recipes

```python
# Read a file line by line
from pathlib import Path
for line in Path("data.txt").read_text(encoding="utf-8").splitlines():
    print(line.strip())

# Parse JSON from a file
import json
with open("config.json", encoding="utf-8") as fh:
    config = json.load(fh)

# Collect CSV rows as dicts
import csv
with open("scores.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))

# Run a command and capture output
import subprocess
result = subprocess.run(["python", "--version"], capture_output=True, text=True)
print(result.stdout.strip())
```

## Save the reference

```text
maestro7it-trainer --libraries                    # show in the terminal
maestro7it-trainer --libraries-export ref.md      # save as Markdown
maestro7it-trainer --libraries-export ref.html    # save as HTML
maestro7it-trainer --radio                        # internet radio station list
```

The "Library reference" screen is available from the main menu; radio — **Ctrl+N**.
""",
    "zh": """\
# 库参考

课程检查默认只用标准库（监控 bonus 除外）。

## 标准库（无需安装）

| 模块 | 用途 |
| --- | --- |
| `os`, `sys` | 环境变量、`argv`、路径 |
| `pathlib.Path` | 现代文件路径 |
| `subprocess` | 安全地运行命令 |
| `shutil` | 复制目录树、删除目录 |
| `json`, `csv` | 数据交换 |
| `sqlite3`, `socket`, `urllib` | 课程模块 |
| `datetime`, `time` | 日期与计时 |
| `math`, `statistics` | `sqrt`、`mean`、`median`、`stdev` |
| `random` | `randint`、`choice`、`shuffle`、`sample` |
| `re` | 正则表达式 |
| `collections` | `Counter`、`defaultdict`、`deque` |
| `itertools` | `product`、`combinations`、`groupby` |
| `functools` | `lru_cache`、`partial`、`reduce` |
| `dataclasses`, `typing` | 数据类与类型注解 |
| `argparse`, `logging` | 命令行参数与日志 |
| `hashlib`, `zipfile`, `tempfile` | 校验和、ZIP、临时文件 |
| `threading`, `decimal` | 线程、精确金额计算 |

## 安装

`python -m pip install 包名` · `maestro7it-trainer --packages`

## 文档与表格

openpyxl（Excel）、python-docx（Word）、pypdf（PDF 文本）、pandas（表格）、
matplotlib（图表）。

## 网络

requests（HTTP：`get`、`post`、`.json()`）、httpx（现代 HTTP 客户端）、
beautifulsoup4（HTML 解析）。

## 图像与音频

Pillow（图像：打开、缩放、保存）、pydub（音频编辑，需要 ffmpeg）。

## 监控

psutil — `maestro7it-trainer[monitoring]`；仓库 `examples/pcinfo/` 有纯标准库示例。

## 测试与代码质量

pytest（测试）、ruff（检查与格式化）、mypy（类型检查）。

## 程序与操作系统

- **Windows：** `subprocess.run(["powershell", "-Command", "..."])` 或 `cmd /c`。
- **Linux/macOS：** 同样用 `subprocess` 加系统工具（`df`、`ip`、`ping`）。

## 常用示例

```python
# 逐行读取文件
from pathlib import Path
for line in Path("data.txt").read_text(encoding="utf-8").splitlines():
    print(line.strip())

# 读取 JSON 文件
import json
with open("config.json", encoding="utf-8") as fh:
    config = json.load(fh)

# 把 CSV 读成字典列表
import csv
with open("scores.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))

# 运行命令并获取输出
import subprocess
result = subprocess.run(["python", "--version"], capture_output=True, text=True)
print(result.stdout.strip())
```

## 保存参考

```text
maestro7it-trainer --libraries                    # 在终端显示
maestro7it-trainer --libraries-export ref.md      # 保存为 Markdown
maestro7it-trainer --libraries-export ref.html    # 保存为 HTML
maestro7it-trainer --radio                        # 电台列表
```

"库参考" 屏幕可从主菜单打开；电台 — **Ctrl+N**。
""",
}


def reference_markdown(language: Optional[str] = None) -> str:
    lang = language or get_language()
    return _REFERENCE.get(lang) or _REFERENCE["ru"]


def reference_html(language: Optional[str] = None) -> str:
    """Простой HTML для печати/офлайн (без внешних стилей)."""
    body = escape(reference_markdown(language))
    title = "Maestro7IT — library reference"
    return (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        f"<title>{title}</title></head><body><pre>"
        f"{body}</pre></body></html>"
    )
