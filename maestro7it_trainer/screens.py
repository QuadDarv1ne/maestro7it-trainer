"""Экран урока и экран задачи: теория, редактор кода, запуск и проверка.

Поддержка мыши: перетаскивание файла с кодом в редактор (терминал
вставляет путь файла как текст — тренажёр распознаёт его и загружает
содержимое файла в редактор).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import os
import time
from typing import Any, ClassVar, Dict, List, Optional

from textual import events, work
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.css.query import NoMatches
from textual.screen import Screen
from textual.timer import Timer
from textual.widgets import (
    Button,
    Header,
    ListItem,
    ListView,
    Markdown,
    RichLog,
    Static,
    TextArea,
)

from .achievements import achievement_description, achievement_title
from .ai_chat import AIChatScreen, build_failure_context, build_task_context
from .checker import TIME_LIMIT, check_task, format_stderr_for_student, run_snippet, syntax_error
from .code_export import export_task_code
from .content import LESSONS, lesson_solved_count
from .content.localized import (
    hint_text,
    lesson_intro,
    lesson_title,
    task_starter,
    task_statement,
    task_tests,
    task_title,
)
from .difficulty import difficulty_stars
from .editor import CompletionEditor
from .extra_screens import (
    AchievementsScreen,
    BookmarksScreen,
    CheatSheetScreen,
    CourseSearchScreen,
    HelpScreen,
    LanguageScreen,
)
from .i18n import apply_app_binding_translations, apply_binding_translations, t
from .lesson_quizzes import QuizQuestion, lesson_quiz_questions
from .progress import ProgressStore
from .session_prefs import success_bell_enabled
from .theme_screen import ThemeScreen
from .ui_widgets import (
    ContextMenuTextArea,
    CopyableMarkdown,
    CopyableRichLog,
    CopyableStatic,
    M7TFooter,
    NonWrappingListView,
    escape_markup,
)

#: Максимальный размер файла с кодом, который можно перетащить в редактор.
MAX_DROPPED_FILE_SIZE = 64 * 1024

#: Расширения файлов, которые считаем кодом для загрузки в редактор.
CODE_EXTENSIONS = (".py",)


def _path_from_drop_text(text: str) -> str:
    """Путь из вставки терминала: plain path, кавычки или ``file://`` (Linux/macOS)."""
    from urllib.parse import unquote, urlparse

    candidate = text.strip().strip("'\"")
    if not candidate.lower().startswith("file:"):
        return candidate
    parsed = urlparse(candidate)
    if parsed.scheme != "file":
        return candidate
    path = unquote(parsed.path)
    # file:///C:/… на Windows
    if len(path) >= 3 and path[0] == "/" and path[1].isalpha() and path[2] == ":":
        path = path[1:]
    return path


def _dropped_file_code(text: str) -> Optional[str]:
    """Распознать вставленный путь файла с кодом и вернуть его содержимое.

    При перетаскивании файла в терминал большинство оболочек вставляют
    путь как обычный текст. На Linux и macOS часто приходит URI ``file://``.
    Если это путь к существующему файлу с расширением .py, читаем содержимое.
    Иначе возвращаем None — это обычная вставка текста.
    """
    candidate = _path_from_drop_text(text)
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
    # В pytest на Windows + Python 3.14 tree-sitter иногда падает с AV в headless.
    if os.environ.get("PYTEST_CURRENT_TEST"):
        return
    try:
        editor.language = "python"
    except Exception:
        # tree-sitter не установлен — редактор работает без подсветки
        pass


class LessonScreen(Screen):
    """Экран урока: краткая теория и список задач."""

    BINDINGS: ClassVar[list] = [
        Binding("escape", "back", "binding_back_lessons", id="binding_back_lessons"),
        Binding("ctrl+t", "themes", "binding_themes", id="binding_themes"),
        Binding("ctrl+l", "language", "binding_language", id="binding_language"),
        Binding("ctrl+a", "achievements", "binding_achievements", id="binding_achievements"),
        Binding("ctrl+?", "help", "binding_help", id="binding_help"),
        Binding("f1", "help", "binding_help", id="binding_help"),
        Binding("ctrl+f", "search", "binding_search", id="binding_search"),
        Binding("ctrl+b", "bookmarks", "binding_bookmarks", id="binding_bookmarks"),
        Binding("ctrl+k", "cheatsheet", "binding_cheatsheet", id="binding_cheatsheet"),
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
        height: auto;
        max-height: 55%;
        overflow-y: auto;
        border: round $secondary;
        background: $surface;
        padding: 0 2;
        margin: 0 1;
    }
    #lesson_quiz {
        height: auto;
        max-height: 14;
        border: round $warning;
        background: $surface;
        padding: 0 1;
        margin: 0 1;
    }
    #lesson_quiz ListView {
        height: auto;
        max-height: 5;
        border: none;
        margin: 0 0 1 0;
    }
    #task_list {
        height: 1fr;
        min-height: 10;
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
        yield CopyableStatic(id="lesson_title")
        yield CopyableMarkdown(lesson_intro(self.lesson), id="lesson_intro")
        yield Vertical(id="lesson_quiz")
        yield NonWrappingListView(id="task_list")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = lesson_title(self.lesson)
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self.refresh_tasks()
        self.refresh_quiz()

    def on_screen_resume(self) -> None:
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self.refresh_tasks()
        self.refresh_quiz()

    def refresh_quiz(self) -> None:
        """Микро-квизы под теорией (не блокируют задачи)."""
        container = self.query_one("#lesson_quiz", Vertical)
        container.remove_children()
        lesson_id = str(self.lesson["id"])
        questions = lesson_quiz_questions(lesson_id)
        if not questions:
            container.display = False
            return
        container.display = True
        header = (
            f"[bold]{escape_markup(t('lesson_quiz_header'))}[/]"
            f"  [dim]({escape_markup(t('lesson_quiz_no_xp'))})[/]"
        )
        container.mount(Static(header, markup=True))
        for question in questions:
            self._mount_quiz_question(container, lesson_id, question)

    def _mount_quiz_question(
        self,
        parent: Vertical,
        lesson_id: str,
        question: QuizQuestion,
    ) -> None:
        chosen = self.store.lesson_quiz_choice(lesson_id, question.id)
        parent.mount(
            Static(f"• {escape_markup(question.prompt)}", markup=True),
        )
        if chosen is not None:
            if chosen == question.correct:
                feedback = f"[green]{escape_markup(t('lesson_quiz_correct'))}[/]"
            else:
                text = t("lesson_quiz_wrong", answer=question.choices[question.correct])
                feedback = f"[yellow]{escape_markup(text)}[/]"
            parent.mount(Static(feedback, markup=True))

        choice_list = NonWrappingListView(classes="lesson-quiz-choices")
        parent.mount(choice_list)
        for index, choice in enumerate(question.choices):
            marker = ""
            if chosen == index:
                marker = "[green]▸[/] " if index == question.correct else "[red]▸[/] "
            label = f"{marker}{escape_markup(choice)}"
            item = ListItem(Static(label, markup=True))
            item.quiz_question_id = question.id  # type: ignore[attr-defined]
            item.quiz_choice_index = index  # type: ignore[attr-defined]
            choice_list.append(item)

    def refresh_tasks(self) -> None:
        solved_ids = list(self.store.load().solved.keys())
        task_list = self.query_one("#task_list", NonWrappingListView)
        title = self.query_one("#lesson_title", Static)

        solved = lesson_solved_count(self.lesson, solved_ids)
        total = len(self.lesson["tasks"])
        safe_title = escape_markup(lesson_title(self.lesson))
        title.update(
            f"[b]{t('lesson_number', n=self.lesson_index + 1, title=safe_title)}[/]"
            f"   [dim]{t('lesson_done_in', solved=solved, total=total)}[/]"
        )

        # Запомнить выбранную задачу и прокрутку: перестройка списка при
        # возврате с экрана задачи не должна сбрасывать курсор к первой.
        previous_task = None
        if task_list.index is not None and task_list.children:
            previous_task = getattr(task_list.children[task_list.index], "task_index", None)
        previous_scroll = task_list.scroll_offset.y

        task_list.clear()
        for task_index, task in enumerate(self.lesson["tasks"]):
            if task["id"] in solved_ids:
                marker = "[green]✔[/]"
            else:
                marker = "[cyan]•[/]"
            label = (
                f"{marker} {t('task_n', n=task_index + 1)}. {escape_markup(task_title(task))}"
                f"  [dim]{difficulty_stars(task)} {task['xp']} XP[/]"
            )
            item = ListItem(Static(label, markup=True))
            item.task_index = task_index  # type: ignore[attr-defined]
            task_list.append(item)

        # Восстановить курсор на ту же задачу; если её нет — первый элемент,
        # иначе Enter не сработает, пока пользователь не нажмёт стрелку.
        restore = 0
        if previous_task is not None:
            for pos, candidate in enumerate(task_list.children):
                if getattr(candidate, "task_index", None) == previous_task:
                    restore = pos
                    break
        if task_list.children:
            task_list.index = restore
            if previous_scroll:
                task_list.scroll_to(y=previous_scroll, animate=False)

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        question_id = getattr(event.item, "quiz_question_id", None)
        if question_id is not None:
            choice_index = getattr(event.item, "quiz_choice_index", None)
            if choice_index is None:
                return
            lesson_id = str(self.lesson["id"])
            self.store.save_lesson_quiz_answer(lesson_id, question_id, int(choice_index))
            by_id = {q.id: q for q in lesson_quiz_questions(lesson_id)}
            question = by_id.get(question_id)
            if question is not None:
                if int(choice_index) == question.correct:
                    self.app.notify(
                        t("lesson_quiz_correct"),
                        severity="information",
                    )
                else:
                    self.app.notify(
                        t("lesson_quiz_wrong", answer=question.choices[question.correct]),
                        severity="warning",
                    )
            self.refresh_quiz()
            return
        task_index = getattr(event.item, "task_index", None)
        if task_index is None:
            return
        self.app.push_screen(TaskScreen(self.store, self.lesson_index, task_index))

    def action_back(self) -> None:
        self.app.pop_screen()

    def action_themes(self) -> None:
        self.app.push_screen(ThemeScreen(self.store))

    def action_help(self) -> None:
        self.app.push_screen(HelpScreen())

    def action_search(self) -> None:
        self.app.push_screen(CourseSearchScreen(self.store))

    def action_bookmarks(self) -> None:
        self.app.push_screen(BookmarksScreen(self.store))

    def action_cheatsheet(self) -> None:
        self.app.push_screen(CheatSheetScreen())


class TaskScreen(Screen):
    """Экран задачи: условие, редактор кода, запуск и проверка."""

    BINDINGS: ClassVar[list] = [
        Binding("ctrl+r", "run", "binding_run", id="binding_run"),
        Binding("ctrl+s", "check", "binding_check", id="binding_check"),
        Binding("ctrl+h", "hint", "binding_hint", id="binding_hint"),
        Binding("ctrl+o", "reset_code", "binding_reset_code", id="binding_reset_code"),
        Binding("ctrl+g", "ask_mentor", "binding_ask_mentor", id="binding_ask_mentor"),
        Binding("ctrl+t", "themes", "binding_themes", id="binding_themes"),
        Binding("ctrl+l", "language", "binding_language", id="binding_language"),
        Binding("ctrl+a", "achievements", "binding_achievements", id="binding_achievements"),
        Binding("ctrl+?", "help", "binding_help", id="binding_help"),
        Binding("f1", "help", "binding_help", id="binding_help"),
        Binding("alt+left", "previous_task", "binding_previous", id="binding_previous"),
        Binding("alt+right", "next_task", "binding_next", id="binding_next"),
        Binding("escape", "back", "binding_back_tasks", id="binding_back_tasks"),
        Binding("ctrl+f", "search", "binding_search", id="binding_search"),
        Binding(
            "ctrl+b", "toggle_bookmark", "binding_toggle_bookmark", id="binding_toggle_bookmark"
        ),
        Binding("ctrl+k", "cheatsheet", "binding_cheatsheet", id="binding_cheatsheet"),
        Binding(
            "ctrl+shift+s",
            "export_code",
            "binding_export_code",
            id="binding_export_code",
        ),
    ]

    DEFAULT_CSS = """
    #task_body {
        height: 1fr;
        margin: 1 0 0 0;
    }
    #statement {
        width: 42%;
        height: 100%;
        overflow-y: auto;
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
    #code:focus {
        border: tall $accent;
    }
    #stdin_area {
        height: 6;
        border: tall $secondary;
        margin: 0 1;
    }
    #stdin_area:focus {
        border: tall $primary;
    }
    #buttons {
        layout: grid;
        grid-size: 3;
        grid-columns: 1fr 1fr 1fr;
        height: 6;
        padding: 0 1;
        align: left middle;
    }
    #buttons Button {
        margin: 0 0 0 1;
    }
    #buttons Button:focus {
        border: tall $primary;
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
        self.last_failure: Optional[str] = None
        #: Момент открытия текущей задачи (для секундомера времени)
        self._task_opened_ts: float = time.monotonic()
        self._draft_save_timer: Optional[Timer] = None
        #: Код редактора (на случай unmount, когда виджет уже снят с экрана)
        self._code_snapshot: str = ""
        self._draft_persisted: bool = False
        self._opened_from_draft: bool = False

    # ------------------------------------------------------------- интерфейс
    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Horizontal(id="task_body"):
            yield CopyableMarkdown(self.current_task["statement"], id="statement")
            with Vertical(id="editor_column"):
                yield CompletionEditor(id="code")
                yield ContextMenuTextArea(id="stdin_area")
                with Horizontal(id="buttons"):
                    yield Button(
                        t("previous"),
                        id="btn_previous",
                        variant="default",
                        disabled=True,
                        tooltip=f"{t('binding_previous')} · Alt+←",
                    )
                    yield Button(
                        t("run"),
                        id="btn_run",
                        variant="default",
                        tooltip=f"{t('binding_run')} · Ctrl+R",
                    )
                    yield Button(
                        t("check"),
                        id="btn_check",
                        variant="success",
                        tooltip=f"{t('binding_check')} · Ctrl+S",
                    )
                    yield Button(
                        t("hint"),
                        id="btn_hint",
                        variant="warning",
                        tooltip=f"{t('binding_hint')} · Ctrl+H",
                    )
                    yield Button(
                        t("explain_error"),
                        id="btn_explain",
                        variant="default",
                        disabled=True,
                        tooltip=f"{t('explain_error')} · Ctrl+G",
                    )
                    yield Button(
                        t("next"),
                        id="btn_next",
                        variant="primary",
                        disabled=True,
                        tooltip=f"{t('binding_next')} · Alt+→",
                    )
                yield CopyableStatic("", id="attempts_info")
                yield CopyableRichLog(id="output", markup=True, highlight=False)
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = task_title(self.current_task)
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        try:
            self.store.record_last_task(self.current_task["id"])
        except OSError:
            pass
        self._load_task()

    def _load_task(self) -> None:
        """Заполнить экран данными текущей задачи."""
        self._draft_persisted = False
        self._opened_from_draft = False
        self.current_task = self.lesson["tasks"][self.task_index]
        self.solved_before_open = self.store.load().is_solved(self.current_task["id"])
        self.last_failure = None

        bookmark_mark = "★ " if self.store.is_bookmarked(self.current_task["id"]) else ""
        self.sub_title = (
            f"{bookmark_mark}"
            f"{t('task_n_of_m', n=self.task_index + 1, m=len(self.lesson['tasks']))}"
            f"  ·  {difficulty_stars(self.current_task)} {self.current_task['xp']} XP"
        )

        statement = self.query_one("#statement", Markdown)
        statement.update(task_statement(self.current_task))
        self._update_attempts_indicator()

        editor = self.query_one("#code", TextArea)
        starter = task_starter(self.current_task)
        draft = self.store.task_draft(self.current_task["id"])
        code = draft if draft is not None else starter
        editor.text = code
        _enable_syntax(editor)
        if draft is not None:
            self._opened_from_draft = True
            self._normalize_editor_text(editor, code)
            self.call_after_refresh(self._sync_draft_editor, editor, code)
        else:
            self._code_snapshot = editor.text
        self.call_after_refresh(editor.focus)
        if isinstance(editor, CompletionEditor):
            editor.set_task_context(self.current_task)

        stdin_area = self.query_one("#stdin_area", TextArea)
        stdin_area.text = ""
        stdin_area.display = self.current_task.get("kind", "io") == "io"

        output = self.query_one("#output", RichLog)
        output.clear()

        if self.solved_before_open:
            output.write("[green]" + t("already_solved_note"))

        self._update_buttons()

    def _update_attempts_indicator(self) -> None:
        """Мини-индикатор попыток в шапке блока условия задачи."""
        try:
            indicator = self.query_one("#attempts_info", Static)
        except NoMatches:
            return
        task_id = self.current_task["id"]
        progress = self.store.load()
        attempts = progress.attempts.get(task_id, 0)
        if self.solved_before_open:
            first = progress.solved.get(task_id, "")
            note = f"[green]{t('attempts_solved', date=first)}[/]"
            if attempts <= 1:
                note += f" {t('attempts_first_try')}"
            else:
                note += f" {t('attempts_count', n=attempts)}"
        elif attempts:
            note = f"[yellow]{t('attempts_checks', n=attempts)}[/]"
        else:
            note = f"[dim]{t('attempts_none')}[/]"
        note += self._draft_indicator_suffix(starter=task_starter(self.current_task))
        indicator.update(note)

    def _draft_indicator_suffix(self, starter: str) -> str:
        """Подпись о черновике (не путать с «решено»)."""
        if self.solved_before_open:
            return ""
        try:
            editor = self.query_one("#code", TextArea)
            code = editor.text
        except NoMatches:
            code = self._code_snapshot
        if code == starter:
            return ""
        if self._opened_from_draft:
            return f"  [cyan]· {t('draft_restored')}[/]"
        if not self._draft_persisted:
            return f"  [yellow]· {t('draft_unsaved')}[/]"
        return f"  [cyan]· {t('draft_in_progress')}[/]"

    def _exam_active(self) -> bool:
        return bool(getattr(self.app, "exam_mode", False))

    def _update_buttons(self) -> None:
        """Обновить доступность кнопки "Далее"."""
        previous_button = self.query_one("#btn_previous", Button)
        previous_button.disabled = self.task_index <= 0
        next_button = self.query_one("#btn_next", Button)
        next_button.disabled = self.task_index + 1 >= len(self.lesson["tasks"])
        try:
            hint_button = self.query_one("#btn_hint", Button)
            hint_button.disabled = self._exam_active()
        except NoMatches:
            pass
        self._update_explain_button()

    def _update_explain_button(self) -> None:
        """Кнопка «Объяснить ошибку» активна только после неудачной проверки."""
        try:
            button = self.query_one("#btn_explain", Button)
        except NoMatches:
            return
        button.disabled = self.last_failure is None or self._exam_active()

    # ------------------------------------------------------------- действия
    def _normalize_editor_text(self, editor: TextArea, desired: str) -> None:
        """Выровнять текст редактора с сохранённым черновиком (TextArea иногда добавляет «\\n»)."""
        if editor.text != desired and editor.text.lstrip("\n") == desired.lstrip("\n"):
            editor.text = desired

    def _sync_draft_editor(self, editor: TextArea, desired: str) -> None:
        self._normalize_editor_text(editor, desired)
        self._code_snapshot = editor.text

    @staticmethod
    def _align_draft_code(code: str, snapshot: str) -> str:
        """Согласовать текст редактора со снимком (без лишнего «\\n» в начале)."""
        if snapshot and code.lstrip("\n") == snapshot.lstrip("\n"):
            return snapshot
        return code

    def _flush_task_time(self) -> None:
        """Записать время, проведённое на текущей задаче, в прогресс."""
        elapsed = time.monotonic() - self._task_opened_ts
        if elapsed >= 10:  # короткие показы не учитываем
            try:
                self.store.add_time_spent(int(elapsed))
            except OSError:
                pass
        self._task_opened_ts = time.monotonic()

    def _save_code_draft(self) -> None:
        """Сохранить код редактора в progress.json (если отличается от starter)."""
        self._cancel_draft_timer()
        code = self._code_snapshot
        try:
            editor_text = self.query_one("#code", TextArea).text
        except NoMatches:
            editor_text = None
        # При размонтировании Textual может очистить редактор до одного «\n» —
        # тогда берём последний снимок из on_text_area_changed.
        if editor_text is not None and editor_text.strip():
            code = editor_text
        code = self._align_draft_code(code, self._code_snapshot)
        self._code_snapshot = code
        try:
            self.store.save_task_draft(
                self.current_task["id"],
                code,
                task_starter(self.current_task),
            )
            self._draft_persisted = True
            self._update_attempts_indicator()
        except OSError:
            pass

    def _cancel_draft_timer(self) -> None:
        if self._draft_save_timer is not None:
            self._draft_save_timer.stop()
            self._draft_save_timer = None

    def _schedule_draft_save(self) -> None:
        """Отложенное сохранение: не пишем на диск после каждой клавиши."""
        self._cancel_draft_timer()
        self._draft_save_timer = self.set_timer(1.0, self._save_code_draft, name="draft_save")

    def on_text_area_changed(self, event: TextArea.Changed) -> None:
        if event.text_area.id != "code":
            return
        self._code_snapshot = event.text_area.text
        self._opened_from_draft = False
        self._schedule_draft_save()
        self._update_attempts_indicator()

    def on_unmount(self) -> None:
        """Уход с экрана задачи: черновик кода и время сессии."""
        if not self._draft_persisted:
            self._save_code_draft()
        self._draft_persisted = False
        self._flush_task_time()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn_run":
            self.action_run()
        elif event.button.id == "btn_check":
            self.action_check()
        elif event.button.id == "btn_hint":
            self.action_hint()
        elif event.button.id == "btn_explain":
            self.action_explain_error()
        elif event.button.id == "btn_previous":
            self.action_previous_task()
        elif event.button.id == "btn_next":
            self.action_next_task()

    def action_back(self) -> None:
        self._save_code_draft()
        self.app.pop_screen()

    def action_themes(self) -> None:
        self.app.push_screen(ThemeScreen(self.store))

    def action_language(self) -> None:
        self.app.push_screen(LanguageScreen(self.store))

    def action_achievements(self) -> None:
        self.app.push_screen(AchievementsScreen(self.store))

    def action_help(self) -> None:
        self.app.push_screen(HelpScreen())

    def action_search(self) -> None:
        self.app.push_screen(CourseSearchScreen(self.store))

    def action_cheatsheet(self) -> None:
        self.app.push_screen(CheatSheetScreen())

    def action_export_code(self) -> None:
        editor = self.query_one("#code", TextArea)
        task_id = self.current_task["id"]
        try:
            path = export_task_code(
                task_id,
                editor.text,
                title=task_title(self.current_task),
            )
        except OSError as exc:
            self.app.notify(
                t("export_code_failed", error=str(exc)),
                title=t("export_code_title"),
                severity="error",
            )
            return
        self.app.notify(
            t("export_code_saved", path=str(path)),
            title=t("export_code_title"),
            severity="information",
            timeout=8,
        )

    def action_toggle_bookmark(self) -> None:
        task_id = self.current_task["id"]
        try:
            added = self.store.toggle_bookmark(task_id)
        except OSError:
            return
        if added:
            self.app.notify(t("bookmark_added"), title=t("bookmarks_title"), severity="information")
        else:
            self.app.notify(
                t("bookmark_removed"), title=t("bookmarks_title"), severity="information"
            )
        bookmark_mark = "★ " if added else ""
        self.sub_title = (
            f"{bookmark_mark}"
            f"{t('task_n_of_m', n=self.task_index + 1, m=len(self.lesson['tasks']))}"
            f"  ·  {difficulty_stars(self.current_task)} {self.current_task['xp']} XP"
        )

    def action_next_task(self) -> None:
        if self.task_index + 1 < len(self.lesson["tasks"]):
            self._save_code_draft()
            self._flush_task_time()
            self.task_index += 1
            self._load_task()

    def action_previous_task(self) -> None:
        if self.task_index > 0:
            self._save_code_draft()
            self._flush_task_time()
            self.task_index -= 1
            self._load_task()

    def action_reset_code(self) -> None:
        """Вернуть редактор к стартовому коду задачи."""
        editor = self.query_one("#code", TextArea)
        starter = task_starter(self.current_task)
        editor.text = starter
        self._code_snapshot = starter
        try:
            self.store.save_task_draft(self.current_task["id"], starter, starter)
        except OSError:
            pass
        output = self.query_one("#output", RichLog)
        output.write(f"[dim]{t('code_reset')}[/]")
        self.last_failure = None
        self._opened_from_draft = False
        self._update_attempts_indicator()
        self._update_explain_button()

    def action_hint(self) -> None:
        """Показать подсказку к задаче (не влияет на XP и попытки)."""
        if self._exam_active():
            self.app.notify(
                t("exam_mode_blocked"),
                title=t("exam_mode_title"),
                severity="warning",
            )
            return
        output = self.query_one("#output", RichLog)
        text = hint_text(self.current_task["id"])
        if text:
            output.write(f"[magenta]{t('hint_prefix')}[/]")
            output.write(escape_markup(text))
        else:
            output.write(f"[dim]{t('no_hint')}[/]")

    def action_ask_mentor(self) -> None:
        """Открыть чат с наставником с контекстом текущей задачи и кода."""
        if self._exam_active():
            self.app.notify(
                t("exam_mode_blocked"),
                title=t("exam_mode_title"),
                severity="warning",
            )
            return
        editor = self.query_one("#code", TextArea)
        code = editor.text
        statement = task_statement(self.current_task)
        title = task_title(self.current_task)
        context = build_task_context(title=title, statement=statement, code=code)
        self.app.push_screen(
            AIChatScreen(
                self.store,
                initial_context=context,
                task_id=self.current_task["id"],
            )
        )

    def action_explain_error(self) -> None:
        """Открыть чат с наставником с контекстом ошибки проверки."""
        if self._exam_active():
            self.app.notify(
                t("exam_mode_blocked"),
                title=t("exam_mode_title"),
                severity="warning",
            )
            return
        assert self.last_failure is not None
        editor = self.query_one("#code", TextArea)
        code = editor.text
        statement = task_statement(self.current_task)
        title = task_title(self.current_task)
        context = build_failure_context(
            title=title, statement=statement, code=code, failure=self.last_failure
        )
        self.app.push_screen(
            AIChatScreen(
                self.store,
                initial_context=context,
                task_id=self.current_task["id"],
            )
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

    def _abort_on_syntax_error(self, code: str) -> bool:
        """Показать синтаксическую ошибку без запуска процесса."""
        problem = syntax_error(code)
        if problem is None:
            return False
        line, message = problem
        output = self.query_one("#output", RichLog)
        output.clear()
        output.write(f"[red]{t('syntax_error_title', line=line)}[/] {escape_markup(message)}")
        self._focus_error_line(line)
        return True

    def action_run(self) -> None:
        editor = self.query_one("#code", TextArea)
        if self._abort_on_syntax_error(editor.text):
            return
        stdin_text = ""
        try:
            stdin_text = self.query_one("#stdin_area", TextArea).text
        except NoMatches:
            pass
        output = self.query_one("#output", RichLog)
        output.clear()
        output.write(f"[yellow]{t('running_code')}[/]")
        self._set_busy(True)
        self._run_worker(editor.text, stdin_text)

    def action_check(self) -> None:
        editor = self.query_one("#code", TextArea)
        if self._abort_on_syntax_error(editor.text):
            return
        output = self.query_one("#output", RichLog)
        output.clear()
        output.write(f"[yellow]{t('checking_task', limit=TIME_LIMIT)}[/]")
        self._set_busy(True)
        # Передаём снимок задачи — пользователь может нажать "Далее" во время
        # проверки. Тесты берём локализованные (ожидаемый вывод совпадает
        # с тем, что напечатает переведённое решение).
        snapshot = dict(self.current_task, tests=task_tests(self.current_task))
        self._check_worker(editor.text, snapshot)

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
        self._code_snapshot = code
        self._save_code_draft()
        output = self.query_one("#output", RichLog)
        output.write(f"[green]{t('code_from_file')}[/]")

    # -------------------------------------------------------------- вывод
    def _show_worker_error(self, message: str) -> None:
        output = self.query_one("#output", RichLog)
        self._set_busy(False)
        output.write(f"[red]{t('internal_error')}[/] {escape_markup(message)}")

    def _first_error_line(self, result: Any) -> Optional[int]:
        """Первая строка кода из провальных кейсов или общей ошибки запуска."""
        for case in result.cases:
            if not case.ok and case.line:
                return int(case.line)
        if getattr(result, "line", None):
            return int(result.line)
        return None

    def _focus_error_line(self, line: Optional[int]) -> None:
        """Поставить курсор на строку ошибки в редакторе."""
        if not line or line < 1:
            return
        try:
            editor = self.query_one("#code", TextArea)
            output = self.query_one("#output", RichLog)
        except NoMatches:
            return
        row = line - 1
        line_count = getattr(editor.document, "line_count", line)
        if line_count:
            row = min(row, line_count - 1)
        editor.cursor_location = (row, 0)
        editor.focus()
        output.write(f"[yellow]{t('error_at_line', n=line)}[/]")

    def _show_run_result(self, result: Any) -> None:
        output = self.query_one("#output", RichLog)
        output.clear()
        self._set_busy(False)
        if result.timed_out:
            output.write(f"[red]{t('timeout_error', limit=TIME_LIMIT)}[/]")
            return
        if result.stdout:
            output.write(f"[b]{t('program_output')}[/]")
            output.write(escape_markup(result.stdout.rstrip("\n")))
        else:
            output.write(f"[dim]{t('program_no_output')}[/]")
        if result.returncode != 0:
            output.write(f"[red]{t('program_error')}[/]")
            output.write(escape_markup(format_stderr_for_student(result.stderr)))

    def _show_check_result(self, result: Any, task: Dict[str, Any]) -> None:
        output = self.query_one("#output", RichLog)
        output.clear()
        self._set_busy(False)

        if result.error:
            output.write(f"[red]{t('check_failed')}[/]")
            output.write(escape_markup(result.error))
            self.last_failure = t("check_failed") + "\n" + result.error
            self._update_attempts_indicator()
            self._update_explain_button()
            self._focus_error_line(getattr(result, "line", None))
            return

        failures: List[str] = []
        for case in result.cases:
            mark = "[green]✓[/]" if case.ok else "[red]×[/]"
            line = f"{mark} {escape_markup(case.name)}"
            if not case.ok:
                if case.error:
                    line += f" — [red]{escape_markup(case.error)}[/]"
                    failures.append(f"{case.name}: {case.error}")
                else:
                    detail = t("got_expected", got=case.got, expected=case.expected)
                    # В ленту — экранированный текст, наставнику — исходный.
                    line += " — " + escape_markup(detail)
                    failures.append(f"{case.name}: {detail}")
            output.write(line)

        self.last_failure = "\n".join(failures) if failures else None
        self._update_explain_button()
        if not result.ok:
            self._focus_error_line(self._first_error_line(result))

        if result.ok:
            try:
                outcome = self.store.solve(task["id"], task["xp"])
            except OSError as exc:
                # Диск недоступен или переполнен — не роняем экран проверки.
                output.write(f"[red]{t('progress_save_failed', error=exc)}[/]")
                return
            gained = outcome["gained"]
            if gained:
                lines = [
                    f"[green bold]{t('task_solved', xp=gained)}[/]",
                    f"{t('streak')}: {outcome['streak']} {t('days')}",
                ]
                if outcome.get("new_record"):
                    lines.append(
                        f"[yellow]🔥 {t('new_streak_record', days=outcome['best_streak'])}[/]"
                    )
                if outcome["first_try"] and task["xp"] != gained:
                    lines.append(t("first_try_bonus"))
                if outcome["level_up"]:
                    lines.append(f"[cyan]{t('new_level', level=outcome['level_up'])}[/]")
                for achievement in outcome.get("new_achievements", []):  # type: ignore[attr-defined]
                    lines.append(
                        f"[magenta]{t('achievement_word')}: {achievement['icon']} "
                        f"{escape_markup(achievement_title(achievement))}[/]"
                    )
                solved_ids = list(self.store.load().solved.keys())
                lesson_total = len(self.lesson["tasks"])
                solved_in_lesson = lesson_solved_count(self.lesson, solved_ids)
                if solved_in_lesson == lesson_total:
                    done_title = escape_markup(lesson_title(self.lesson))
                    lines.append(f"[green]{t('lesson_completed', title=done_title)}[/]")
                for line in lines:
                    output.write(line)
                self.app.notify(
                    t(
                        "task_solved_notify",
                        xp=gained,
                        level=self.store.load().level_name,
                    ),
                    title=t("task_solved_title"),
                    severity="information",
                )
                if success_bell_enabled(self.store):
                    self.app.bell()
                for achievement in outcome.get("new_achievements", []):  # type: ignore[attr-defined]
                    self.app.notify(
                        f"{achievement['icon']} {achievement_description(achievement)}",
                        title=f"{t('achievement_word')}: {achievement_title(achievement)}",
                        severity="information",
                        timeout=6,
                    )
                progress = self.store.load()
                if progress.daily_goal and progress.solved_today() == progress.daily_goal:
                    self.app.notify(
                        t("daily_goal_reached", goal=progress.daily_goal),
                        title=t("daily_goal_title"),
                        severity="information",
                        timeout=6,
                    )
            else:
                try:
                    self.store.record_review(self.current_task["id"])
                    from .repetition_path import advance_repetition_path

                    advance_repetition_path(self.store, self.current_task["id"])
                except OSError:
                    pass
                output.write(f"[green]{t('already_solved')}[/]")
        else:
            output.write(f"[red]{t('task_not_solved')}[/]")
        self._update_attempts_indicator()
