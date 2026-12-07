"""Чат с ИИ-ассистентом: OpenAI-совместимый API + TUI-экран.

Клиент использует только stdlib (urllib), чтобы не добавлять
зависимостей. Провайдер настраивается переменными окружения:

* ``MAESTRO7IT_AI_BASE_URL`` — базовый URL (по умолчанию Groq,
  ``https://api.groq.com/openai/v1``);
* ``MAESTRO7IT_AI_API_KEY`` — API-ключ (без него чат недоступен);
* ``MAESTRO7IT_AI_MODEL`` — модель (по умолчанию ``llama-3.3-70b-versatile``).

Экран чата поддерживает истории сообщений, системный промпт
"наставник по Python", заполнение через Enter и Esc-выход.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import ClassVar, List

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import Screen
from textual.widgets import Header, Input, Static

from .i18n import apply_app_binding_translations, apply_binding_translations, t
from .progress import ProgressStore
from .ui_widgets import M7TFooter

#: Базовый URL по умолчанию (OpenAI-совместимый).
DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
#: Модель по умолчанию (бесплатный тариф Groq).
DEFAULT_MODEL = "llama-3.3-70b-versatile"
#: Таймаут запроса, секунд.
REQUEST_TIMEOUT = 60
#: Максимум сообщений истории, отправляемых модели (без системного).
MAX_HISTORY = 20


@dataclass
class ChatMessage:
    """Одно сообщение чата (роль: system / user / assistant)."""

    role: str
    content: str


@dataclass
class AIConfig:
    """Настройки подключения к OpenAI-совместимому API."""

    base_url: str = DEFAULT_BASE_URL
    api_key: str = ""
    model: str = DEFAULT_MODEL

    @classmethod
    def from_env(cls, prefix: str = "MAESTRO7IT_AI") -> AIConfig:
        """Прочитать настройки из переменных окружения ``MAESTRO7IT_AI_*``."""
        base_url = (os.environ.get(f"{prefix}_BASE_URL", "").strip() or DEFAULT_BASE_URL).rstrip(
            "/"
        )
        api_key = os.environ.get(f"{prefix}_API_KEY", "").strip()
        model = os.environ.get(f"{prefix}_MODEL", "").strip() or DEFAULT_MODEL
        return cls(base_url=base_url, api_key=api_key, model=model)

    def is_configured(self) -> bool:
        """Чат доступен: задан ключ API."""
        return bool(self.api_key)


def _system_prompt() -> str:
    """Системный промпт наставника (переводится через i18n)."""
    return t("ai_system_prompt")


def chat_complete(
    config: AIConfig,
    messages: List[ChatMessage],
    timeout: int = REQUEST_TIMEOUT,
) -> str:
    """Отправить запрос в чат-комплеш и вернуть текст ответа.

    Поднимает ``RuntimeError`` с понятным сообщением при ошибке сети,
    авторизации или формате ответа.
    """
    if not config.is_configured():
        raise RuntimeError(t("ai_error_no_key"))
    payload = {
        "model": config.model,
        "messages": [{"role": m.role, "content": m.content} for m in messages],
        "stream": False,
        "temperature": 0.7,
    }
    request = urllib.request.Request(
        f"{config.base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {config.api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as error:
        detail = ""
        try:
            detail = error.read().decode("utf-8", errors="replace")[:300]
        except OSError:
            pass
        if error.code in (401, 403):
            raise RuntimeError(t("ai_error_auth", status=error.code)) from error
        raise RuntimeError(t("ai_error_http", status=error.code, detail=detail)) from error
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        raise RuntimeError(t("ai_error_network", error=str(error))) from error

    try:
        data = json.loads(body)
        content = data["choices"][0]["message"]["content"]
        if not isinstance(content, str):
            raise KeyError("content")
        return content
    except (KeyError, IndexError, TypeError, ValueError) as error:
        raise RuntimeError(t("ai_error_format", body=body[:200])) from error


def trimmed_history(history: List[ChatMessage]) -> List[ChatMessage]:
    """Последние ``MAX_HISTORY`` сообщений без системного промпта."""
    tail = [m for m in history if m.role != "system"][-MAX_HISTORY:]
    return [ChatMessage(role="system", content=_system_prompt()), *tail]


# -------------------------------------------------------------------
# Экран чата
# -------------------------------------------------------------------


class AIChatScreen(Screen):
    """Диалог с ИИ-наставником: ввод внизу, лента переписки выше.

    Клавиши: Enter — отправить, Esc — вернуться в меню. Ответы
    приходят синхронно в рабочем потоке Textual (``run_worker``),
    интерфейс не блокируется.
    """

    BINDINGS: ClassVar[list] = [
        Binding("escape", "back", "binding_esc", id="binding_esc"),
    ]

    DEFAULT_CSS = """
    #chat_log {
        height: 1fr;
        margin: 1 1 0 1;
        border: round $primary;
        background: $surface;
        padding: 1 2;
    }
    #chat_input_row {
        height: auto;
        margin: 0 1 1 1;
    }
    #chat_input {
        width: 1fr;
    }
    #chat_hint {
        height: auto;
        padding: 0 2;
        color: $text-muted;
    }
    """

    def __init__(self, store: ProgressStore) -> None:
        super().__init__()
        self.store = store
        self.config = AIConfig.from_env()
        self.history: List[ChatMessage] = []
        self._busy = False

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        with Vertical():
            yield Static(id="chat_log", markup=False)
            with Horizontal(id="chat_input_row"):
                yield Input(
                    placeholder=t("ai_input_placeholder"),
                    id="chat_input",
                )
            yield Static(id="chat_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("ai_chat_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        log = self.query_one("#chat_log", Static)
        log.update(t("ai_welcome", model=self.config.model))

    # ----------------------------------------------------------- отправка
    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Enter в поле ввода: отправить сообщение наставнику."""
        if event.input.id != "chat_input":
            return
        text = event.value.strip()
        if not text or self._busy:
            return
        if not self.config.is_configured():
            self._append(t("ai_error_no_key"), "red")
            return
        event.input.value = ""
        self._busy = True
        self._append(f"[b]{t('ai_you')}[/] {text}", "user")
        self.history.append(ChatMessage(role="user", content=text))
        self._append(t("ai_thinking"), "dim")
        # thread=True: _ask синхронный (блокирующий urllib-запрос) и должен
        # выполняться в отдельном потоке, иначе Textual пытается запустить
        # его как async-корутину и падает WorkerError.
        self.run_worker(self._ask, exclusive=True, thread=True)

    def _ask(self) -> None:
        """Запрос к API из рабочего потока; результат пишет в ленту."""
        try:
            reply = chat_complete(self.config, trimmed_history(self.history))
        except RuntimeError as error:
            self.app.call_from_thread(self._on_error, str(error))
        else:
            self.app.call_from_thread(self._on_reply, reply)

    def _on_reply(self, reply: str) -> None:
        """Ответ получен: убрать '…думаю' и показать текст."""
        self._busy = False
        self.history.append(ChatMessage(role="assistant", content=reply))
        log = self.query_one("#chat_log", Static)
        current = str(log.render())
        thinking = t("ai_thinking")
        if current.endswith(thinking):
            current = current[: -len(thinking)].rstrip("\n")
        log.update(current + "\n" + reply)

    def _on_error(self, message: str) -> None:
        """Ошибка запроса: показать в ленте красным."""
        self._busy = False
        self._append(message, "red")

    def _append(self, line: str, kind: str) -> None:
        """Добавить строку в ленту чата."""
        log = self.query_one("#chat_log", Static)
        current = str(log.render())
        if kind == "user":
            new_line = f"{line}"
        elif kind == "red":
            new_line = f"[red]{line}[/]"
        elif kind == "dim":
            new_line = f"[dim]{line}[/]"
        else:
            new_line = line
        log.update(f"{current}\n{new_line}" if current else new_line)

    def action_back(self) -> None:
        self.app.pop_screen()
