"""Редактор кода с автодополнением ключевых слов и встроенных функций Python.

``CompletionEditor`` расширяет ``textual.widgets.TextArea``:

* при вводе слова (2+ символа) или после точки показывается список вариантов
  (ключевые слова Python, встроенные функции, методы популярных типов,
  члены модулей math/random/sqlite3/datetime);
* ``Tab``/``Enter`` — вставить выбранный вариант, ``Esc`` — скрыть список,
  стрелки листают варианты; если список закрыт, клавиши работают как обычно;
* список выводится в слое ``_tooltips`` экрана, поэтому перекрывает контент;
* ``Ctrl+A`` выделяет весь текст (переопределяет встроенное «в начало
  строки»); контекстное меню для текстовых полей доступно во всём приложении.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import builtins
import keyword
import re
from dataclasses import dataclass
from typing import Any, ClassVar, Dict, List, Optional, Tuple

from textual import events
from textual.binding import Binding
from textual.content import Content
from textual.geometry import Offset
from textual.widgets import Input, Static, TextArea

from .ui_widgets import ContextMenuTextArea, TextInputWidget, widget_full_text

#: Максимальное число вариантов в списке.
_MAX_ITEMS = 12

#: Минимальная длина слова, при которой появляется список.
_MIN_WORD_LENGTH = 2

#: Регулярное выражение для слова перед курсором (идентификатор или путь через точку).
_WORD_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_.]*$")

#: Общие методы популярных типов: имя метода -> ключ i18n с описанием.
#: Перевод берётся в момент показа списка (t()), поэтому смена языка
#: сразу влияет на подсказки без пересоздания словарей.
_METHOD_HINTS: Dict[str, str] = {
    "append": "editor_hint_append",
    "extend": "editor_hint_extend",
    "insert": "editor_hint_insert",
    "remove": "editor_hint_remove",
    "pop": "editor_hint_pop",
    "index": "editor_hint_index",
    "count": "editor_hint_count",
    "sort": "editor_hint_sort",
    "reverse": "editor_hint_reverse",
    "copy": "editor_hint_copy",
    "clear": "editor_hint_clear",
    "keys": "editor_hint_keys",
    "values": "editor_hint_values",
    "items": "editor_hint_items",
    "get": "editor_hint_get",
    "split": "editor_hint_split",
    "rsplit": "editor_hint_rsplit",
    "join": "editor_hint_join",
    "strip": "editor_hint_strip",
    "lstrip": "editor_hint_lstrip",
    "rstrip": "editor_hint_rstrip",
    "lower": "editor_hint_lower",
    "upper": "editor_hint_upper",
    "title": "editor_hint_title",
    "capitalize": "editor_hint_capitalize",
    "replace": "editor_hint_replace",
    "startswith": "editor_hint_startswith",
    "endswith": "editor_hint_endswith",
    "find": "editor_hint_find",
    "format": "editor_hint_format",
    "isdigit": "editor_hint_isdigit",
    "isalpha": "editor_hint_isalpha",
    "isalnum": "editor_hint_isalnum",
    "execute": "editor_hint_execute",
    "executemany": "editor_hint_executemany",
    "fetchone": "editor_hint_fetchone",
    "fetchall": "editor_hint_fetchall",
    "commit": "editor_hint_commit",
    "close": "editor_hint_close",
    "add": "editor_hint_add",
    "union": "editor_hint_union",
    "intersection": "editor_hint_intersection",
    "difference": "editor_hint_difference",
    "discard": "editor_hint_discard",
    "partition": "editor_hint_partition",
    "zfill": "editor_hint_zfill",
    "ljust": "editor_hint_ljust",
    "rjust": "editor_hint_rjust",
}

#: Члены популярных модулей: имя модуля -> [(имя члена, ключ i18n с описанием)].
_MODULE_MEMBERS: Dict[str, List[Tuple[str, str]]] = {
    "math": [
        ("sqrt", "editor_hint_sqrt"),
        ("floor", "editor_hint_floor"),
        ("ceil", "editor_hint_ceil"),
        ("fabs", "editor_hint_fabs"),
        ("pow", "editor_hint_pow"),
        ("pi", "editor_hint_pi"),
        ("e", "editor_hint_e"),
    ],
    "random": [
        ("randint", "editor_hint_randint"),
        ("randrange", "editor_hint_randrange"),
        ("choice", "editor_hint_choice"),
        ("shuffle", "editor_hint_shuffle"),
        ("sample", "editor_hint_sample"),
        ("random", "editor_hint_random"),
        ("seed", "editor_hint_seed"),
    ],
    "sqlite3": [
        ("connect", "editor_hint_connect"),
        ("Error", "editor_hint_error_class"),
    ],
    "datetime": [
        ("now", "editor_hint_now"),
        ("today", "editor_hint_today"),
        ("date", "editor_hint_date"),
        ("timedelta", "editor_hint_timedelta"),
    ],
}

#: Методы, уместные для основных типов, чтобы не смешивать подсказки
#: строк, списков, словарей и множеств при дополнении переменной.
_TYPE_METHODS: Dict[str, set[str]] = {
    "str": {
        "split",
        "rsplit",
        "join",
        "strip",
        "lstrip",
        "rstrip",
        "lower",
        "upper",
        "title",
        "capitalize",
        "replace",
        "startswith",
        "endswith",
        "find",
        "format",
        "isdigit",
        "isalpha",
        "isalnum",
        "zfill",
        "ljust",
        "rjust",
        "partition",
        "count",
        "index",
    },
    "list": {
        "append",
        "extend",
        "insert",
        "remove",
        "pop",
        "index",
        "count",
        "sort",
        "reverse",
        "copy",
        "clear",
    },
    "dict": {"keys", "values", "items", "get", "pop", "copy", "clear", "update"},
    "set": {
        "add",
        "union",
        "intersection",
        "difference",
        "discard",
        "pop",
        "copy",
        "clear",
        "remove",
    },
    "tuple": {"index", "count"},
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
    #: Приоритет источника: имена задачи важнее общих вариантов.
    priority: int = 0


def infer_variable_types(code: str) -> Dict[str, str]:
    """Определить простые типы переменных по присваиваниям в коде."""
    types: Dict[str, str] = {}
    for match in re.finditer(
        r"^\s*([A-Za-z_]\w*)\s*=\s*(.+?)\s*$",
        code,
        re.M,
    ):
        name, value = match.group(1), match.group(2).strip()
        if value.startswith(("'", '"', "f'", 'f"', "r'", 'r"')):
            types[name] = "str"
        elif value.startswith("["):
            types[name] = "list"
        elif value.startswith("("):
            types[name] = "tuple"
        elif value.startswith("{"):
            inner = value[1:-1].strip()
            types[name] = "dict" if ":" in inner else "set"
        elif re.match(r"(?:[-+]?\d+\.\d*|[-+]?\d*\.\d+)\s*$", value):
            types[name] = "number"
        elif re.match(r"[-+]?\d+\s*$", value):
            types[name] = "number"
        elif re.match(r"(?:str|input)\s*\(", value):
            types[name] = "str"
        elif re.match(r"list\s*\(", value) or value.endswith(".split()"):
            types[name] = "list"
        elif re.match(r"dict\s*\(", value):
            types[name] = "dict"
        elif re.match(r"set\s*\(", value):
            types[name] = "set"
        elif re.match(r"tuple\s*\(", value):
            types[name] = "tuple"
    return types


def task_context_names(task: dict) -> List[str]:
    """Имена из задачи для приоритетного автодополнения.

    Собираем target, определения и импорты из starter, имена в обратных
    кавычках условия и имена методов из тестов. Это даёт подсказки именно
    для текущей задачи и не перегружает общий список встроенными функциями.
    """
    names: List[str] = []
    target = task.get("target")
    if isinstance(target, str) and target.isidentifier():
        names.append(target)
    starter = task.get("starter") or ""
    for match in re.finditer(r"\b(?:def|class)\s+([A-Za-z_]\w*)", starter):
        names.append(match.group(1))
    for match in re.finditer(r"^\s*([A-Za-z_]\w*)\s*(?:=|:=)", starter, re.M):
        names.append(match.group(1))
    for match in re.finditer(r"\b(?:for|with|except)\s+([A-Za-z_]\w*)", starter):
        names.append(match.group(1))
    for match in re.finditer(r"^\s*(?:from\s+\S+\s+import|import)\s+([^\n#]+)", starter, re.M):
        for part in match.group(1).split(","):
            chunk = part.strip().removeprefix("(").split(" as ")
            head = chunk[0].strip()
            if head and head != "*":
                names.append(chunk[-1].strip())
    statement = task.get("statement") or ""
    for match in re.finditer(r"`([A-Za-z_]\w*)`", statement):
        names.append(match.group(1))
    for match in re.finditer(r"\b([A-Za-z_]\w*)\s*\(", statement):
        names.append(match.group(1))

    tests = task.get("tests")
    if isinstance(tests, list):
        for test in tests:
            if not isinstance(test, dict):
                continue
            for key in ("method", "target", "name", "column"):
                value = test.get(key)
                if isinstance(value, str) and value.isidentifier():
                    names.append(value)
    seen: set[str] = set()
    out: List[str] = []
    for name in names:
        key = name.lower()
        if key in seen or keyword.iskeyword(name):
            continue
        seen.add(key)
        out.append(name)
    return out


def _candidates(
    prefix: str,
    task_names: Optional[List[str]] = None,
    variable_types: Optional[Dict[str, str]] = None,
) -> List[Completion]:
    """Варианты дополнения для префикса перед курсором.

    ``"pri"`` -> ключевые слова/встроенные функции (print, ...);
    ``"text.up"`` -> методы и члены (``text.upper``);
    ``"math."`` -> все члены модуля math.

    Описания переводятся в момент вызова (t() по ключам i18n), поэтому
    список подсказок следует текущему языку интерфейса.
    """
    from .i18n import t

    results: List[Completion] = []
    seen_lower: set[str] = set()
    if "." not in prefix and task_names:
        prefix_lower = prefix.lower()
        for name in task_names:
            if name.lower().startswith(prefix_lower):
                results.append(
                    Completion(
                        insert=name,
                        hint=t("editor_hint_task_context"),
                        priority=2,
                    )
                )
                seen_lower.add(name.lower())
    if "." in prefix:
        # Дополнение после точки: члены известного модуля + общие методы
        base, _, member = prefix.rpartition(".")
        base_lower = base.lower()
        member_lower = member.lower()
        known_module = base_lower in _MODULE_MEMBERS
        type_name = (variable_types or {}).get(base)
        if known_module:
            for name, hint_key in _MODULE_MEMBERS[base_lower]:
                if name.lower().startswith(member_lower):
                    results.append(Completion(insert=f"{base}.{name}", hint=t(hint_key)))
        # Методы объекта — только если известен тип (infer) или ученик
        # уже набрал часть имени после точки ("items.ap"). На голой точке
        # у неизвестной переменной список из десятков методов только шумит.
        if known_module:
            pass
        elif type_name or member_lower:
            for method, hint_key in _METHOD_HINTS.items():
                if type_name and method not in _TYPE_METHODS.get(type_name, set()):
                    continue
                if method.lower().startswith(member_lower):
                    results.append(Completion(insert=f"{base}.{method}", hint=t(hint_key)))
    else:
        # Без точки: ключевые слова, встроенные функции, методы
        prefix_lower = prefix.lower()
        for kw in keyword.kwlist:
            if kw.lower().startswith(prefix_lower) and kw.lower() not in seen_lower:
                results.append(Completion(insert=kw, hint=t("editor_keyword")))
        for name, hint in _BUILTIN_HINTS.items():
            if name.lower().startswith(prefix_lower) and name.lower() not in seen_lower:
                results.append(Completion(insert=name, hint=hint))
        # Методы (.append, .sort, …) предлагаются только после точки,
        # иначе короткий префикс забивается десятками нерелевантных вариантов.

    # Сначала точные совпадения, затем имена задачи, затем общие варианты.
    # Внутри каждой группы сохраняется приоритет начала слова и алфавит.
    results.sort(
        key=lambda c: (
            c.insert.lower() != prefix.lower(),
            -c.priority,
            not c.insert.startswith(prefix),
            c.insert.lower(),
        )
    )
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
        super().__init__(id="completion_dropdown", markup=False)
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
        """Отрисовать список вариантов в единственном Static.

        Текст собирается как Content, а не как строка разметки: подсказки
        встроенных функций содержат скобки (``dict[str, int]``,
        ``*[, default=obj, key=func]``). Строковая разметка либо падает
        с MarkupError, либо показывает лишний обратный слэш перед ``]``.
        """
        lines: List[Content] = []
        for index, item in enumerate(self._items):
            text = _shorten(f"{item.insert}  {item.hint}", 58)
            if index == self._selected:
                lines.append(Content.styled(text, "reverse"))
            else:
                lines.append(Content(text))
        self.update(Content("\n").join(lines))


class EditorContextMenu(Static):
    """Контекстное меню текстового поля: выделить всё / вырезать / копировать / вставить.

    Пункты — обычные Static; целевое поле и показ меню задаёт приложение.
    """

    DEFAULT_CSS = """
    EditorContextMenu {
        layer: _tooltips;
        width: 26;
        height: auto;
        background: $surface;
        border: round $secondary;
        display: none;
    }
    EditorContextMenu .menu-item {
        width: 1fr;
        height: 1;
        padding: 0 1;
    }
    EditorContextMenu .menu-item:hover {
        background: $block-cursor-background;
    }
    """

    def __init__(self) -> None:
        super().__init__(classes="editor-context-menu", markup=False)
        self.target: Optional[TextInputWidget] = None

    @property
    def editor(self) -> Optional[CompletionEditor]:
        """Целевой редактор кода, если меню открыто для него."""
        return self.target if isinstance(self.target, CompletionEditor) else None

    def open(self, target: TextInputWidget, x: int, y: int) -> None:
        """Показать меню в точке экрана (x, y) для текстового поля."""
        self.target = target
        screen_size = self.screen.size
        x = max(0, min(x, max(0, screen_size.width - 26)))
        y = max(0, min(y, max(0, screen_size.height - 6)))
        self.styles.offset = Offset(x, y)
        self.display = True

    def close(self) -> None:
        """Скрыть меню."""
        self.display = False
        self.target = None

    def is_open(self) -> bool:
        return self.display

    def perform_action(self, action: str) -> None:
        """Выполнить действие над текущим текстовым полем."""
        target = self.target
        self.close()
        if target is None:
            return

        if action == "select_all":
            target.select_all()
        elif action in ("cut", "copy"):
            selected = target.selected_text
            if selected:
                self.app.copy_to_clipboard(selected)
                if action == "cut":
                    self._replace_selection(target, "")
        elif action == "paste":
            self._replace_selection(target, self.app.clipboard)

    @staticmethod
    def _replace_selection(target: TextInputWidget, text: str) -> None:
        if isinstance(target, Input):
            # У Input.Selection start/end — int (позиции символов).
            input_start, input_end = sorted(target.selection)
            target.replace(text, input_start, input_end)
        else:
            # У TextArea.Selection start/end — Location (пара (строка, колонка)).
            area_start, area_end = sorted((target.selection.start, target.selection.end))
            target.replace(text, area_start, area_end, maintain_selection_offset=False)

    def compose(self):
        from .i18n import t

        yield Static(t("editor_menu_select_all"), classes="menu-item", id="mi_select_all")
        yield Static(t("editor_menu_cut"), classes="menu-item", id="mi_cut")
        yield Static(t("editor_menu_copy"), classes="menu-item", id="mi_copy")
        yield Static(t("editor_menu_paste"), classes="menu-item", id="mi_paste")


class CompletionEditor(ContextMenuTextArea):
    """TextArea с автодополнением Python и контекстным меню мыши."""

    BINDINGS: ClassVar[list] = [
        # В Textual 8 ctrl+a в TextArea двигает курсор в начало строки;
        # для редактора кода привычнее «выделить всё». Биндинг виджета
        # приоритетнее экранного (ctrl+a = достижения), когда фокус в редакторе.
        Binding("ctrl+a", "editor_select_all", show=False, id="binding_editor_select_all"),
    ]

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self._dropdown: Optional[CompletionDropdown] = None
        self._context_menu: Optional[EditorContextMenu] = None
        self._completion_prefix: str = ""
        self._task_names: List[str] = []
        self._variable_types: Dict[str, str] = {}

    def set_task_context(self, task: dict) -> None:
        """Подмешать в список имена из текущей задачи (функция, импорты, условие)."""
        self._task_names = task_context_names(task)

    # --------------------------------------------------------- инфраструктура
    def on_mount(self) -> None:
        """Создать выпадающий список и контекстное меню на экране (скрытыми)."""
        self._dropdown = CompletionDropdown()
        self.screen.mount(self._dropdown)
        self._dropdown.display = False
        self._context_menu = EditorContextMenu()
        self.screen.mount(self._context_menu)
        self._context_menu.display = False

    def on_unmount(self) -> None:
        if self._dropdown is not None:
            self._dropdown.remove()
            self._dropdown = None
        if self._context_menu is not None:
            self._context_menu.remove()
            self._context_menu = None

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

        self._variable_types = infer_variable_types(self.text)
        items = _candidates(word, self._task_names, self._variable_types)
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

    # ---------------------------------------------------- контекстное меню
    def menu_action(self, action: str) -> None:
        """Выполнить действие контекстного меню («select_all»/«copy»/«paste»)."""
        if self._context_menu is not None:
            self._context_menu.target = self
            self._context_menu.perform_action(action)

    def _close_context_menu(self) -> None:
        if self._context_menu is not None and self._context_menu.is_open():
            self._context_menu.close()

    def action_editor_select_all(self) -> None:
        """Ctrl+A: выделить весь текст в редакторе."""
        self.select_all()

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
        self._close_context_menu()


class TextContextMenu(Static):
    """Меню копирования статического текста (условие задачи, вывод и т.д.).

    Пункты: «Копировать выделенное» (если есть выделение) и «Копировать всё».
    Целевой виджет задаёт приложение при открытии; сам текст извлекает
    :func:`ui_widgets.widget_full_text`.
    """

    DEFAULT_CSS = """
    TextContextMenu {
        layer: _tooltips;
        width: auto;
        height: auto;
        background: $surface;
        border: round $secondary;
        display: none;
    }
    TextContextMenu .menu-item {
        width: 1fr;
        height: 1;
        padding: 0 1;
    }
    TextContextMenu .menu-item:hover {
        background: $block-cursor-background;
    }
    """

    def __init__(self) -> None:
        super().__init__(classes="text-context-menu", markup=False)
        self.target: Optional[Any] = None

    def open(self, target: Any, x: int, y: int) -> None:
        """Показать меню в точке экрана (x, y) для виджета с текстом."""
        self.target = target
        screen_size = self.screen.size
        width = max(20, self.size.width) if self.size.width else 24
        x = max(0, min(x, max(0, screen_size.width - width)))
        y = max(0, min(y, max(0, screen_size.height - 4)))
        self.styles.offset = Offset(x, y)
        self.display = True

    def close(self) -> None:
        """Скрыть меню."""
        self.display = False
        self.target = None

    def is_open(self) -> bool:
        return self.display

    def perform_action(self, action: str) -> None:
        """Скопировать выделенный текст или весь текст целевого виджета."""
        from .i18n import t

        target = self.target
        self.close()
        if target is None:
            return
        if action == "copy_selection":
            selected = self.screen.get_selected_text()
            text = selected if selected else widget_full_text(target)
        else:
            text = widget_full_text(target)
        if text:
            self.app.copy_to_clipboard(text)
            self.app.notify(t("text_copied"), title="", timeout=2)

    def compose(self):
        from .i18n import t

        yield Static(t("text_menu_copy_selection"), classes="menu-item", id="ti_copy_selection")
        yield Static(t("text_menu_copy_all"), classes="menu-item", id="ti_copy_all")


__all__ = [
    "Completion",
    "CompletionDropdown",
    "CompletionEditor",
    "EditorContextMenu",
    "TextContextMenu",
    "infer_variable_types",
    "task_context_names",
]
