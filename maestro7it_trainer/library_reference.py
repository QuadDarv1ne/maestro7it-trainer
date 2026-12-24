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
| `socket` / `urllib` | сеть (модуль «Сети и ОС») |
| `datetime`, `time` | даты и замеры времени |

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

## Система и мониторинг

| Пакет | Установка | Задача |
| --- | --- | --- |
| psutil | `maestro7it-trainer[monitoring]` | ОЗУ, CPU, диск, процессы |
| nvidia-ml-py | `maestro7it-trainer[gpu]` | видеопамять NVIDIA (`pynvml`) |

**Примеры в репозитории:** `examples/pcinfo/sysinfo.py` и `netinfo.py` — отчёты
о системе и сети на чистом Python (stdlib; без pip).

## Программы и ОС

- **Windows:** `subprocess.run(["powershell", "-Command", "..."])` или `cmd /c`.
- **Linux/macOS:** те же `subprocess` + утилиты (`df`, `ip`, `ping`); права root
  нужны редко — в учебных скриптах избегайте `sudo`.

Сохранить справочник в файл: `maestro7it-trainer --libraries-export справочник.md`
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

## Installing packages

```text
python -m pip install PACKAGE
maestro7it-trainer --packages
```

## Documents & tables

openpyxl (Excel), python-docx (Word), pypdf (PDF text), pandas (tables).

## Monitoring

psutil — `maestro7it-trainer[monitoring]`; see `examples/pcinfo/` for stdlib demos.

Export: `maestro7it-trainer --libraries-export ref.md`
""",
    "zh": """\
# 库参考

课程检查默认只用标准库（监控 bonus 除外）。

## 标准库

`os` `sys` `pathlib` `subprocess` `shutil` `json` `csv` `sqlite3` 等。

## 安装

`python -m pip install 包名` · `maestro7it-trainer --packages`

## 文档与表格

openpyxl、pandas、python-docx、pypdf — 需 pip 安装。

## 示例

仓库 `examples/pcinfo/` — 系统与网络报告（仅标准库）。

导出：`maestro7it-trainer --libraries-export ref.md`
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
