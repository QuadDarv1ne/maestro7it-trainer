"""Редактор кода с автодополнением ключевых слов и встроенных функций Python.

``CompletionEditor`` расширяет ``textual.widgets.TextArea``:

* при вводе слова (2+ символа) или после точки показывается список вариантов
  (ключевые слова Python, встроенные функции, методы популярных типов,
  члены модулей math/random/sqlite3/datetime);
* ``Tab``/``Enter`` — вставить выбранный вариант, ``Esc`` — скрыть список,
  стрелки листают варианты; если список закрыт, клавиши работают как обычно;
* список выводится в слое ``_tooltips`` экрана, поэтому перекрывает контент.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import builtins
import keyword
import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

from textual import events
from textual.geometry import Offset
from textual.widgets import Static, TextArea

#: Максимальное число вариантов в списке.
_MAX_ITEMS = 12

#: Минимальная длина слова, при которой появляется список.
_MIN_WORD_LENGTH = 2

#: Регулярное выражение для слова перед курсором (идентификатор или путь через точку).
_WORD_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_.]*$")

#: Общие методы популярных типов: имя метода -> краткое описание.
_METHOD_HINTS: Dict[str, str] = {
    "append": "list.append(x) — добавить в конец",
    "extend": "list.extend(iterable) — добавить элементы",
    "insert": "list.insert(i, x) — вставить по индексу",
    "remove": "list.remove(x) — удалить первое вхождение",
    "pop": "list.pop() — извлечь элемент",
    "index": "seq.index(x) — индекс элемента",
    "count": "seq.count(x) — число вхождений",
    "sort": "list.sort() — отсортировать на месте",
    "reverse": "list.reverse() — развернуть на месте",
    "copy": "seq.copy() — поверхностная копия",
    "clear": "dict/list.clear() — очистить",
    "keys": "dict.keys() — ключи словаря",
    "values": "dict.values() — значения словаря",
    "items": "dict.items() — пары (ключ, значение)",
    "get": "dict.get(key, default) — значение по ключу",
    "split": "str.split(sep) — разделить строку",
    "rsplit": "str.rsplit(sep) — разделить справа",
    "join": "sep.join(iterable) — склеить строку",
    "strip": "str.strip() — убрать пробелы по краям",
    "lstrip": "str.lstrip() — убрать слева",
    "rstrip": "str.rstrip() — убрать справа",
    "lower": "str.lower() — нижний регистр",
    "upper": "str.upper() — верхний регистр",
    "title": "str.title() — каждое слово с заглавной",
    "capitalize": "str.capitalize() — первая заглавная",
    "replace": "str.replace(old, new) — заменить подстроку",
    "startswith": "str.startswith(prefix) — начинается ли с",
    "endswith": "str.endswith(suffix) — кончается ли на",
    "find": "str.find(sub) — индекс подстроки или -1",
    "format": "str.format(...) — подстановка значений",
    "isdigit": "str.isdigit() — все цифры?",
    "isalpha": "str.isalpha() — все буквы?",
    "isalnum": "str.isalnum() — буквы и цифры?",
    "add": "set.add(x) — добавить в множество",
    "union": "set.union(other) — объединение",
    "intersection": "set.intersection(other) — пересечение",
    "difference": "set.difference(other) — разность",
    "discard": "set.discard(x) — удалить без ошибки",
    "partition": "str.partition(sep) — разделить на 3 части",
    "zfill": "str.zfill(width) — нули слева",
    "ljust": "str.ljust(width) — выравнивание влево",
    "rjust": "str.rjust(width) — выравнивание вправо",
}

#: Члены популярных модулей: имя модуля -> [(имя члена, краткое описание)].
_MODULE_MEMBERS: Dict[str, List[Tuple[str, str]]] = {
    "math": [
        ("sqrt", "math.sqrt(x) — квадратный корень"),
        ("floor", "math.floor(x) — округление вниз"),
        ("ceil", "math.ceil(x) — округление вверх"),
        ("fabs", "math.fabs(x) — модуль числа"),
        ("pow", "math.pow(x, y) — возведение в степень"),
        ("pi", "math.pi — число пи"),
        ("e", "math.e — число e"),
    ],
    "random": [
        ("randint", "random.randint(a, b) — случайное целое [a, b]"),
        ("randrange", "random.randrange(stop) — случайное из диапазона"),
        ("choice", "random.choice(seq) — случайный элемент"),
        ("shuffle", "random.shuffle(seq) — перемешать на месте"),
        ("sample", "random.sample(seq, k) — k случайных без повторов"),
        ("random", "random.random() — дробь [0.0, 1.0)"),
        ("seed", "random.seed(a) — инициализация генератора"),
    ],
    "sqlite3": [
        ("connect", "sqlite3.connect(path) — подключиться к базе"),
        ("Error", "sqlite3.Error — базовый класс ошибок"),
    ],
    "datetime": [
        ("now", "datetime.now() — текущие дата и время"),
        ("today", "datetime.today() — сегодняшние дата и время"),
        ("date", "datetime.date(...) — объект даты"),
        ("timedelta", "datetime.timedelta(...) — разница дат"),
    ],
}


def _shorten(hint: str, limit: int = 60) -> str:
    """Обрезать описание до limit символов с многоточием."""
    if len(hint) <= limit:
        return hint
    return hint[: limit - 3] + "..."


def _builtin_hints() -> Dict[str, str]:
    """Краткие описания встроенных функций из модуля builtins."""
    hints: Dict[str, str] = {}
    for name in dir(builtins):
        if name.startswith("_"):
            continue
        obj = getattr(builtins, name)
        doc = getattr(obj, "__doc__", "") or ""
        first_line = doc.splitlines()[0].strip() if doc else ""
        hints[name] = _shorten(first_line) if first_line else name
    return hints


_BUILTIN_HINTS = _builtin_hints()


@dataclass
class Completion:
    """Вариант автодополнения."""

    #: Полный текст для вставки вместо префикса
    insert: str
    #: Краткое описание
    hint: str = ""


def _candidates(prefix: str) -> List[Completion]:
    """Варианты дополнения для префикса перед курсором.

    ``"pri"`` -> ключевые слова/встроенные функции (print, ...);
    ``"text.up"`` -> методы и члены (``text.upper``);
    ``"math."`` -> все члены модуля math.
    """
    results: List[Completion] = []
    if "." in prefix:
        # Дополнение после точки: члены известного модуля + общие методы
        base, _, member = prefix.rpartition(".")
        base_lower = base.lower()
        member_lower = member.lower()
        known_module = base_lower in _MODULE_MEMBERS
        if known_module:
            for name, hint in _MODULE_MEMBERS[base_lower]:
                if name.lower().startswith(member_lower):
                    results.append(Completion(insert=f"{base}.{name}", hint=hint))
        for method, hint in _METHOD_HINTS.items():
            if member_lower and method.lower().startswith(member_lower):
                results.append(Completion(insert=f"{base}.{method}", hint=hint))
    else:
        # Без точки: ключевые слова, встроенные функции, методы
        prefix_lower = prefix.lower()
        for kw in keyword.kwlist:
            if kw.lower().startswith(prefix_lower):
                results.append(Completion(insert=kw, hint="ключевое слово"))
        for name, hint in _BUILTIN_HINTS.items():
            if name.lower().startswith(prefix_lower):
                results.append(Completion(insert=name, hint=hint))
        for method, hint in _METHOD_HINTS.items():
            if method.lower().startswith(prefix_lower):
                results.append(Completion(insert=method, hint=hint))

    # Сначала совпадения с начала слова в исходном регистре, затем по алфавиту
    results.sort(key=lambda c: (not c.insert.startswith(prefix), c.insert.lower()))
    return results[:_MAX_ITEMS]


def _word_before_cursor(text: str, row: int, column: int) -> str:
    """Слово (или путь ``obj.attr``) непосредственно перед курсором."""
    lines = text.splitlines()
    line = lines[row] if row < len(lines) else ""
    match = _WORD_RE.search(line[:column])
    return match.group(0) if match else ""


class CompletionDropdown(Static):
    """Плавающий список вариантов автодополнения (в слое ``_tooltips``)."""

    DEFAULT_CSS = """
    CompletionDropdown {
        layer: _tooltips;
        width: auto;
        max-width: 64;
        height: auto;
        max-height: 12;
        background: $surface;
        border: round $secondary;
        padding: 0 1;
        display: none;
    }
    """

    def __init__(self) -> None:
        super().__init__(id="completion_dropdown", markup=True)
        self._items: List[Completion] = []
        self._selected = 0

    @property
    def is_open(self) -> bool:
        return self.display

    @property
    def current(self) -> Optional[Completion]:
        """Выбранный в данный момент вариант."""
        if self._items:
            return self._items[self._selected % len(self._items)]
        return None

    def open(self, items: List[Completion]) -> None:
        """Показать список с данными вариантами."""
        self._items = items
        self._selected = 0
        self.display = True
        self._render_items()

    def close(self) -> None:
        """Скрыть список."""
        self.display = False
        self._items = []

    def move(self, delta: int) -> None:
        """Сместить выбор на delta позиций по кругу."""
        if self._items:
            self._selected = (self._selected + delta) % len(self._items)
            self._render_items()

    def _render_items(self) -> None:
        """Отрисовать список вариантов в единственном Static."""
        lines = []
        for index, item in enumerate(self._items):
            text = _shorten(f"{item.insert}  {item.hint}", 58)
            if index == self._selected:
                lines.append(f"[reverse]{text}[/]")
            else:
                lines.append(text)
        self.update("\n".join(lines))


class CompletionEditor(TextArea):
    """TextArea с автодополнением Python."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._dropdown: Optional[CompletionDropdown] = None
        self._completion_prefix: str = ""

    # --------------------------------------------------------- инфраструктура
    def on_mount(self) -> None:
        """Создать выпадающий список на экране (скрытым)."""
        self._dropdown = CompletionDropdown()
        self.screen.mount(self._dropdown)
        self._dropdown.display = False

    def on_unmount(self) -> None:
        if self._dropdown is not None:
            self._dropdown.remove()
            self._dropdown = None

    def _position_dropdown(self) -> None:
        """Разместить список под курсором."""
        if self._dropdown is None:
            return
        try:
            x, y = self.cursor_screen_offset
        except Exception:
            self._dropdown.close()
            return
        self._dropdown.styles.offset = Offset(x, y + 1)

    # ------------------------------------------------------------- дополнения
    def _update_completions(self) -> None:
        """Пересчитать варианты по слову перед курсором."""
        if self._dropdown is None:
            return
        row, column = self.cursor_location
        word = _word_before_cursor(self.text, row, column)

        # Показываем список для слова от 2 символов (включая вариант "obj.")
        if not word or len(word) < _MIN_WORD_LENGTH:
            if self._dropdown.is_open:
                self._dropdown.close()
            return

        items = _candidates(word)
        if not items:
            if self._dropdown.is_open:
                self._dropdown.close()
            return

        # Слово уже полное (единственный вариант — само слово): не показывать
        if len(items) == 1 and items[0].insert == word:
            if self._dropdown.is_open:
                self._dropdown.close()
            return

        self._completion_prefix = word
        self._dropdown.open(items)
        self._position_dropdown()

    def _apply_completion(self) -> bool:
        """Вставить выбранный вариант вместо префикса; True, если применили."""
        if self._dropdown is None or not self._dropdown.is_open:
            return False
        completion = self._dropdown.current
        if completion is None:
            self._dropdown.close()
            return False

        row, column = self.cursor_location
        start_column = column - len(self._completion_prefix)
        if start_column < 0:
            self._dropdown.close()
            return False
        # Заменяем префикс полным именем
        self.replace(
            completion.insert,
            (row, start_column),
            (row, column),
            maintain_selection_offset=False,
        )
        self._dropdown.close()
        return True

    # ------------------------------------------------------------- клавиатура
    async def _on_key(self, event: events.Key) -> None:
        """Перехват клавиш, когда список открыт (иначе — обычная обработка)."""
        dropdown = self._dropdown
        if dropdown is None or not dropdown.is_open:
            return

        if event.key in ("tab", "enter"):
            event.stop()
            event.prevent_default()
            if not self._apply_completion():
                dropdown.close()
        elif event.key == "escape":
            event.stop()
            event.prevent_default()
            dropdown.close()
        elif event.key == "up":
            event.stop()
            event.prevent_default()
            dropdown.move(-1)
        elif event.key == "down":
            event.stop()
            event.prevent_default()
            dropdown.move(1)
        elif event.character == " ":
            # Пробел закрывает список и вставляется как обычно
            dropdown.close()

    # -------------------------------------------------------------- сообщения
    def on_text_area_selection_changed(self, event: TextArea.SelectionChanged) -> None:
        """При изменении курсора — обновить/скрыть список."""
        if event.text_area is not self:
            return
        self._update_completions()

    def on_focus(self) -> None:
        self._update_completions()

    def on_blur(self) -> None:
        if self._dropdown is not None:
            self._dropdown.close()


__all__ = [
    "Completion",
    "CompletionDropdown",
    "CompletionEditor",
]
