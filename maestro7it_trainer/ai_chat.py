"""Чат с ИИ-ассистентом: OpenAI-совместимый API + TUI-экран.

Клиент использует только stdlib (urllib), чтобы не добавлять
зависимостей. Работает сразу после установки: провайдером по
умолчанию служит бесплатный Pollinations (без ключа и регистрации).
Свой провайдер настраивается переменными окружения:

* ``MAESTRO7IT_AI_BASE_URL`` — базовый URL (по умолчанию Pollinations,
  ``https://text.pollinations.ai/openai``);
* ``MAESTRO7IT_AI_API_KEY`` — API-ключ (нужен для Groq, Google AI
  Studio, Cerebras, Mistral и других требующих ключ сервисов);
* ``MAESTRO7IT_AI_MODEL`` — модель (по умолчанию ``openai``).

Отсутствующие значения дополняются из файла ``ai_config.json`` в
каталоге данных; задать ключ и параметры можно и прямо в чате
слэш-командами ``/key``, ``/url``, ``/model``, ``/status`` — они
сохраняются в тот же файл.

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

#: Базовый URL по умолчанию (бесплатный, без ключа; OpenAI-совместимый).
DEFAULT_BASE_URL = "https://text.pollinations.ai/openai"
#: Модель по умолчанию (бесплатный анонимный доступ Pollinations).
DEFAULT_MODEL = "openai"
#: Таймаут запроса, секунд.
REQUEST_TIMEOUT = 60
#: Максимум сообщений истории, отправляемых модели (без системного).
MAX_HISTORY = 20


def default_config_path() -> str:
    """Путь к файлу настроек чата (в каталоге данных тренажёра)."""
    from .progress import default_data_dir

    return os.path.join(default_data_dir(), "ai_config.json")


def load_config_file(path: str | None = None) -> dict:
    """Прочитать ai_config.json; отсутствие или битый JSON — пустой dict."""
    path = path or default_config_path()
    try:
        with open(path, encoding="utf-8") as fh:
            raw = json.load(fh)
        return raw if isinstance(raw, dict) else {}
    except (OSError, ValueError):
        return {}


def save_config_file(config: AIConfig, path: str | None = None) -> str:
    """Сохранить настройки в ai_config.json; вернуть путь или поднять OSError.

    Записываются только фактически заданные значения: пустой ключ не
    сохраняется, чтобы не затирать ключ из env.
    """
    path = path or default_config_path()
    data: dict = {}
    existing = load_config_file(path)
    if existing:
        data.update(existing)
    if config.base_url != DEFAULT_BASE_URL:
        data["base_url"] = config.base_url
    if config.model != DEFAULT_MODEL:
        data["model"] = config.model
    if config.api_key:
        data["api_key"] = config.api_key
    elif not existing.get("api_key"):
        data.pop("api_key", None)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    return path


@dataclass
class ChatMessage:
    """Одно сообщение чата (роль: system / user / assistant)."""

    role: str
    content: str


@dataclass
class AIConfig:
    """Настройки подключения к OpenAI-совместимому API.

    Читаются из переменных окружения ``MAESTRO7IT_AI_*``; отсутствующие
    значения дополняются из файла ``ai_config.json`` в каталоге данных
    (см. ``default_config_path``) — ключ, URL и модель в формате::

        {"api_key": "...", "base_url": "https://...", "model": "..."}
    """

    base_url: str = DEFAULT_BASE_URL
    api_key: str = ""
    model: str = DEFAULT_MODEL

    @classmethod
    def from_env(cls, prefix: str = "MAESTRO7IT_AI") -> AIConfig:
        """Переменные окружения имеют приоритет над файлом конфигурации."""
        base_url = (os.environ.get(f"{prefix}_BASE_URL", "").strip() or DEFAULT_BASE_URL).rstrip(
            "/"
        )
        api_key = os.environ.get(f"{prefix}_API_KEY", "").strip()
        model = os.environ.get(f"{prefix}_MODEL", "").strip() or DEFAULT_MODEL
        config = cls(base_url=base_url, api_key=api_key, model=model)
        config._load_file_fallback()
        return config

    def _load_file_fallback(self) -> None:
        """Дополнить настройки из ai_config.json (env приоритетнее)."""
        raw = load_config_file()
        if not self.api_key and isinstance(raw.get("api_key"), str):
            self.api_key = raw["api_key"].strip()
        if self.base_url == DEFAULT_BASE_URL and isinstance(raw.get("base_url"), str):
            self.base_url = raw["base_url"].strip().rstrip("/") or DEFAULT_BASE_URL
        if self.model == DEFAULT_MODEL and isinstance(raw.get("model"), str):
            self.model = raw["model"].strip() or DEFAULT_MODEL

    def is_configured(self) -> bool:
        """Чат доступен: ключ не нужен для дефолтного провайдера.

        Дефолтный Pollinations принимает анонимные запросы без
        Authorization; для остальных провайдеров требуется ключ.
        """
        return bool(self.api_key) or self.base_url == DEFAULT_BASE_URL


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
    headers = {"Content-Type": "application/json"}
    if config.api_key:
        # Дефолтный Pollinations принимает анонимные запросы: заголовок
        # Authorization добавляется только при заданном ключе.
        headers["Authorization"] = f"Bearer {config.api_key}"
    request = urllib.request.Request(
        f"{config.base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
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
        if text.startswith("/"):
            event.input.value = ""
            self._handle_command(text)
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

    # ------------------------------------------------------ slash-команды
    def _handle_command(self, text: str) -> None:
        """Настройка чата без выхода: /key, /url, /model, /status, /clear.

        Сохранение идёт в ai_config.json (см. ``save_config_file``); при
        ошибке записи настройки остаются только для текущей сессии.
        """
        parts = text.split()
        command = parts[0].lower()
        argument = parts[1].strip() if len(parts) > 1 and parts[1].strip() else ""
        if command == "/key" and argument:
            self.config.api_key = argument
            self._save_settings(success_key="ai_cmd_key_saved")
        elif command == "/url" and argument:
            self.config.base_url = argument.rstrip("/")
            self._save_settings(success_key="ai_cmd_url_saved")
        elif command == "/model" and argument:
            self.config.model = argument
            self._save_settings(success_key="ai_cmd_model_saved")
        elif command == "/clear":
            # Очистить и историю для модели, и ленту переписки
            self.history.clear()
            log = self.query_one("#chat_log", Static)
            log.update(t("ai_cmd_cleared"))
        elif command == "/status":
            key_state = t("ai_cmd_key_set" if self.config.api_key else "ai_cmd_key_missing")
            mode = t("ai_cmd_mode_free" if self.config.is_configured() else "ai_cmd_mode_key")
            self._append(
                t(
                    "ai_cmd_status",
                    model=self.config.model,
                    base_url=self.config.base_url,
                    key_state=key_state,
                    mode=mode,
                ),
                "dim",
            )
        else:
            self._append(t("ai_cmd_help"), "dim")

    def _save_settings(self, success_key: str) -> None:
        """Сохранить текущие настройки; успех или предупреждение в ленту."""
        try:
            save_config_file(self.config)
        except OSError as error:
            self._append(t("ai_cmd_save_error", error=str(error)), "red")
            self._append(t(success_key), "dim")
        else:
            self._append(t(success_key), "dim")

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
