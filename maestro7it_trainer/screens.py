"""Экран урока и экран задачи: теория, редактор кода, запуск и проверка.

Поддержка мыши: перетаскивание файла с кодом в редактор (терминал
вставляет путь файла как текст — тренажёр распознаёт его и загружает
содержимое файла в редактор).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import os
from typing import Any, ClassVar, Dict, Optional

from textual import events, work
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.screen import Screen
from textual.widgets import (
    Button,
    Footer,
    Header,
    ListItem,
    ListView,
    Markdown,
    RichLog,
    Static,
    TextArea,
)

from .checker import TIME_LIMIT, check_task, run_snippet
from .content import LESSONS, lesson_solved_count
from .content.hints import hint_for
from .editor import CompletionEditor
from .progress import ProgressStore
from .theme_screen import ThemeScreen

#: Максимальный размер файла с кодом, который можно перетащить в редактор.
MAX_DROPPED_FILE_SIZE = 64 * 1024

#: Расширения файлов, которые считаем кодом для загрузки в редактор.
CODE_EXTENSIONS = (".py",)


def _dropped_file_code(text: str) -> Optional[str]:
    """Распознать вставленный путь файла с кодом и вернуть его содержимое.

    При перетаскивании файла в терминал большинство оболочек вставляют
    путь как обычный текст. Если вставленный текст — путь к существующему
    файлу с расширением .py, читаем и возвращаем его содержимое.
    Иначе возвращаем None — это обычная вставка текста.
    """
    candidate = text.strip().strip("'\"")
    if not candidate or "\n" in candidate or len(candidate) > 500:
        return None
    root, ext = os.path.splitext(candidate)
    if ext.lower() not in CODE_EXTENSIONS or not root:
        return None
    if os.path.isdir(candidate) or not os.path.isfile(candidate):
        return None
    try:
        with open(candidate, encoding="utf-8") as fh:
            content = fh.read(MAX_DROPPED_FILE_SIZE + 1)
    except (OSError, UnicodeDecodeError):
        return None
    if len(content) > MAX_DROPPED_FILE_SIZE:
        return None
    return content


def _enable_syntax(editor: TextArea) -> None:
    """Включить подсветку синтаксиса, если установлен tree-sitter."""
    try:
        editor.language = "python"
    except Exception:
        # tree-sitter не установлен — редактор работает без подсветки
        pass


class LessonScreen(Screen):
    """Экран урока: краткая теория и список задач."""

    BINDINGS: ClassVar[list] = [
        ("escape", "back", "К списку уроков"),
        ("ctrl+t", "themes", "Тема"),
    ]

    DEFAULT_CSS = """
    #lesson_title {
        height: auto;
        padding: 1 2;
        margin: 1 1 0 1;
        border: round $primary;
        background: $panel;
    }
    #lesson_intro {
        height: 1fr;
        border: round $secondary;
        background: $surface;
        padding: 0 2;
        margin: 0 1;
    }
    #task_list {
        height: 12;
        border: round $accent;
        background: $surface;
        margin: 0 1;
    }
    """

    def __init__(self, store: ProgressStore, lesson_index: int) -> None:
        super().__init__()
        self.store = store
        self.lesson_index = lesson_index
        self.lesson = LESSONS[lesson_index]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        yield Static(id="lesson_title")
        yield Markdown(self.lesson["intro"], id="lesson_intro")
        yield ListView(id="task_list")
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = self.lesson["title"]
        self.refresh_tasks()

    def on_screen_resume(self) -> None:
        self.refresh_tasks()

    def refresh_tasks(self) -> None:
        solved_ids = list(self.store.load().solved.keys())
        task_list = self.query_one("#task_list", ListView)
        title = self.query_one("#lesson_title", Static)

        solved = lesson_solved_count(self.lesson, solved_ids)
        total = len(self.lesson["tasks"])
        title.update(
            f"[b]Урок {self.lesson_index + 1}: {self.lesson['title']}[/]"
            f"   [dim]решено {solved}/{total}[/]"
        )

        task_list.clear()
        for task_index, task in enumerate(self.lesson["tasks"]):
            if task["id"] in solved_ids:
                marker = "[green]✓[/]"
            else:
                marker = "[cyan]•[/]"
            label = f"{marker} Задача {task_index + 1}. {task['title']}  [dim]{task['xp']} XP[/]"
            item = ListItem(Static(label, markup=True))
            item.task_index = task_index  # type: ignore[attr-defined]
            task_list.append(item)

        # Курсор на первый элемент — иначе Enter не сработает,
        # пока пользователь не нажмёт стрелку
        if task_list.index is None and task_list.children:
            task_list.index = 0

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        task_index = getattr(event.item, "task_index", None)
        if task_index is None:
            return
        self.app.push_screen(TaskScreen(self.store, self.lesson_index, task_index))

    def action_back(self) -> None:
        self.app.pop_screen()

    def action_themes(self) -> None:
        self.app.push_screen(ThemeScreen(self.store))


class TaskScreen(Screen):
    """Экран задачи: условие, редактор кода, запуск и проверка."""

    BINDINGS: ClassVar[list] = [
        ("ctrl+r", "run", "Запустить"),
        ("ctrl+s", "check", "Проверить"),
        ("ctrl+h", "hint", "Подсказка"),
        ("ctrl+t", "themes", "Тема"),
        ("escape", "back", "К задачам урока"),
    ]

    DEFAULT_CSS = """
    #task_body {
        height: 1fr;
        margin: 1 0 0 0;
    }
    #statement {
        width: 42%;
        height: 100%;
        padding: 0 2;
        border: round $primary;
        background: $surface;
        margin: 0 0 0 1;
    }
    #editor_column {
        width: 1fr;
        height: 100%;
    }
    #code {
        height: 1fr;
        border: tall $accent;
        margin: 0 1;
    }
    #stdin_area {
        height: 6;
        border: tall $secondary;
        margin: 0 1;
    }
    #buttons {
        height: auto;
        padding: 0 1;
        align: left middle;
    }
    #buttons Button {
        margin: 0 1 0 0;
    }
    #attempts_info {
        height: auto;
        padding: 0 2;
        margin: 0 1;
    }
    #output {
        height: 1fr;
        border: round $success;
        background: $surface;
        margin: 0 1;
    }
    """

    def __init__(self, store: ProgressStore, lesson_index: int, task_index: int) -> None:
        super().__init__()
        self.store = store
        self.lesson_index = lesson_index
        self.task_index = task_index
        self.lesson = LESSONS[lesson_index]
        self.current_task: Dict[str, Any] = self.lesson["tasks"][task_index]
        self.solved_before_open = False

    # ------------------------------------------------------------- интерфейс
    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Horizontal(id="task_body"):
            yield Markdown(self.current_task["statement"], id="statement")
            with Vertical(id="editor_column"):
                yield CompletionEditor(id="code")
                yield TextArea(id="stdin_area")
                with Horizontal(id="buttons"):
                    yield Button("Запустить", id="btn_run", variant="default")
                    yield Button("Проверить", id="btn_check", variant="success")
                    yield Button("Подсказка", id="btn_hint", variant="warning")
                    yield Button("Далее", id="btn_next", variant="primary", disabled=True)
                yield Static("", id="attempts_info")
                yield RichLog(id="output", markup=True, highlight=False)
        yield Footer()

    def on_mount(self) -> None:
        self.sub_title = self.current_task["title"]
        self._load_task()

    def _load_task(self) -> None:
        """Заполнить экран данными текущей задачи."""
        self.current_task = self.lesson["tasks"][self.task_index]
        self.solved_before_open = self.store.load().is_solved(self.current_task["id"])

        self.sub_title = f"Задача {self.task_index + 1} из {len(self.lesson['tasks'])}"

        statement = self.query_one("#statement", Markdown)
        statement.update(self.current_task["statement"])
        self._update_attempts_indicator()

        editor = self.query_one("#code", TextArea)
        editor.text = self.current_task.get("starter", "")
        _enable_syntax(editor)

        stdin_area = self.query_one("#stdin_area", TextArea)
        stdin_area.text = ""
        stdin_area.display = self.current_task.get("kind", "io") == "io"

        output = self.query_one("#output", RichLog)
        output.clear()

        if self.solved_before_open:
            output.write(
                "[green]Эта задача уже решена.[/] Можно потренироваться ещё раз — "
                "новые XP за повторное решение не начисляются."
            )

        self._update_buttons()

    def _update_attempts_indicator(self) -> None:
        """Мини-индикатор попыток в шапке блока условия задачи."""
        indicator = self.query_one("#attempts_info", Static)
        task_id = self.current_task["id"]
        progress = self.store.load()
        attempts = progress.attempts.get(task_id, 0)
        if self.solved_before_open:
            first = progress.solved.get(task_id, "")
            note = f"[green]✓ решена[/] {first}"
            if attempts <= 1:
                note += " · с первой попытки"
            else:
                note += f" · попыток: {attempts}"
        elif attempts:
            note = f"[yellow]◐ попыток проверок: {attempts}[/]"
        else:
            note = "[dim]попыток ещё не было — вперёд![/]"
        indicator.update(note)

    def _update_buttons(self) -> None:
        """Обновить доступность кнопки "Далее"."""
        next_button = self.query_one("#btn_next", Button)
        next_button.disabled = self.task_index + 1 >= len(self.lesson["tasks"])

    # ------------------------------------------------------------- действия
    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn_run":
            self.action_run()
        elif event.button.id == "btn_check":
            self.action_check()
        elif event.button.id == "btn_hint":
            self.action_hint()
        elif event.button.id == "btn_next":
            self.action_next_task()

    def action_back(self) -> None:
        self.app.pop_screen()

    def action_themes(self) -> None:
        self.app.push_screen(ThemeScreen(self.store))

    def action_next_task(self) -> None:
        if self.task_index + 1 < len(self.lesson["tasks"]):
            self.task_index += 1
            self._load_task()

    def action_hint(self) -> None:
        """Показать подсказку к задаче (не влияет на XP и попытки)."""
        output = self.query_one("#output", RichLog)
        text = hint_for(self.current_task["id"])
        if text:
            output.write("[magenta]Подсказка:[/]")
            output.write(text)
        else:
            output.write(
                "[dim]К этой задаче подсказки пока нет — перечитайте условие и примеры.[/]"
            )

    @work(thread=True, exclusive=True, group="run")
    def _run_worker(self, code: str, stdin_text: str) -> None:
        try:
            result = run_snippet(code, stdin_text=stdin_text)
            self.app.call_from_thread(self._show_run_result, result)
        except Exception as exc:  # защита интерфейса от падения воркера
            self.app.call_from_thread(self._show_worker_error, str(exc))

    @work(thread=True, exclusive=True, group="check")
    def _check_worker(self, code: str, task: Dict[str, Any]) -> None:
        try:
            # Учитываем попытку до проверки (для бонуса "с первой попытки")
            try:
                self.store.record_attempt(task["id"])
            except OSError:
                pass
            result = check_task(dict(task, code=code))
            self.app.call_from_thread(self._show_check_result, result, task)
        except Exception as exc:
            self.app.call_from_thread(self._show_worker_error, str(exc))

    def _set_busy(self, busy: bool) -> None:
        for button_id in ("#btn_run", "#btn_check"):
            self.query_one(button_id, Button).disabled = busy

    def action_run(self) -> None:
        editor = self.query_one("#code", TextArea)
        stdin_text = ""
        try:
            stdin_text = self.query_one("#stdin_area", TextArea).text
        except Exception:
            pass
        output = self.query_one("#output", RichLog)
        output.clear()
        output.write("[yellow]Запускаю код...[/]")
        self._set_busy(True)
        self._run_worker(editor.text, stdin_text)

    def action_check(self) -> None:
        editor = self.query_one("#code", TextArea)
        output = self.query_one("#output", RichLog)
        output.clear()
        output.write(f"[yellow]Проверяю задачу... (лимит времени: {TIME_LIMIT} с)[/]")
        self._set_busy(True)
        # Передаём снимок задачи — пользователь может нажать "Далее" во время проверки
        self._check_worker(editor.text, dict(self.current_task))

    def _on_paste(self, event: events.Paste) -> None:
        """Перетаскивание файла в редактор: терминал вставляет путь файла.

        Если вставленный текст — путь к .py-файлу, загружаем его
        содержимое в редактор кода вместо строки-пути.
        """
        code = _dropped_file_code(event.text)
        if code is None:
            # Обычная вставка текста — ничего не делаем, событие
            # само поднимется к встроенной обработке TextArea
            return
        event.stop()
        event.prevent_default()
        editor = self.query_one("#code", TextArea)
        editor.text = code
        output = self.query_one("#output", RichLog)
        output.write("[green]Код загружен из файла[/]")

    # -------------------------------------------------------------- вывод
    def _show_worker_error(self, message: str) -> None:
        output = self.query_one("#output", RichLog)
        self._set_busy(False)
        output.write(f"[red]Внутренняя ошибка тренажёра:[/] {message}")

    def _show_run_result(self, result: Any) -> None:
        output = self.query_one("#output", RichLog)
        output.clear()
        self._set_busy(False)
        if result.timed_out:
            output.write(
                f"[red]Превышен лимит времени ({TIME_LIMIT} с). "
                "Возможно, программа ждёт ввод или зациклилась.[/]"
            )
            return
        if result.stdout:
            output.write("[b]Вывод программы:[/]")
            output.write(result.stdout.rstrip("\n"))
        else:
            output.write("[dim]Программа ничего не вывела.[/]")
        if result.returncode != 0:
            output.write("[red]Программа завершилась с ошибкой:[/]")
            output.write(result.stderr.rstrip("\n"))

    def _show_check_result(self, result: Any, task: Dict[str, Any]) -> None:
        output = self.query_one("#output", RichLog)
        output.clear()
        self._set_busy(False)

        if result.error:
            output.write("[red]Не удалось проверить задачу[/]")
            output.write(result.error)
            self._update_attempts_indicator()
            return

        for case in result.cases:
            mark = "[green]✓[/]" if case.ok else "[red]×[/]"
            line = f"{mark} {case.name}"
            if not case.ok:
                if case.error:
                    line += f" — [red]{case.error}[/]"
                else:
                    line += f" — получено: {case.got!r}, ожидалось: {case.expected!r}"
            output.write(line)

        if result.ok:
            outcome = self.store.solve(task["id"], task["xp"])
            gained = outcome["gained"]
            if gained:
                lines = [
                    f"[green bold]Задача решена! +{gained} XP[/]",
                    f"Серия занятий: {outcome['streak']} дн.",
                ]
                if outcome["first_try"] and task["xp"] != gained:
                    lines.append("Бонус +10 XP за решение с первой попытки.")
                if outcome["level_up"]:
                    lines.append(f"[cyan]Новый уровень: {outcome['level_up']}[/]")
                for achievement in outcome.get("new_achievements", []):  # type: ignore[attr-defined]
                    lines.append(
                        f"[magenta]Достижение: {achievement['icon']} {achievement['title']}[/]"
                    )
                solved_ids = list(self.store.load().solved.keys())
                lesson_total = len(self.lesson["tasks"])
                solved_in_lesson = lesson_solved_count(self.lesson, solved_ids)
                if solved_in_lesson == lesson_total:
                    lines.append(f'[green]Урок "{self.lesson["title"]}" полностью пройден![/]')
                for line in lines:
                    output.write(line)
                self.app.notify(
                    f"+{gained} XP · уровень: {self.store.load().level_name}",
                    title="Задача решена",
                    severity="information",
                )
                for achievement in outcome.get("new_achievements", []):  # type: ignore[attr-defined]
                    self.app.notify(
                        f"{achievement['icon']} {achievement['description']}",
                        title=f"Достижение: {achievement['title']}",
                        severity="information",
                        timeout=6,
                    )
            else:
                output.write("[green]Верно![/] Задача уже была решена ранее, XP не начисляются.")
        else:
            output.write("[red]Задача пока не решена — попробуй ещё раз![/]")
        self._update_attempts_indicator()
