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
import math
import os
import tempfile
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Callable, ClassVar, List, Optional, Tuple

from rich.syntax import Syntax
from rich.text import Text
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.css.query import NoMatches
from textual.screen import Screen
from textual.widget import Widget
from textual.widgets import Button, Header, Input, Static

from .i18n import apply_app_binding_translations, apply_binding_translations, t
from .progress import ProgressStore
from .ui_widgets import ContextMenuInput, M7TFooter, escape_markup

#: Базовый URL по умолчанию (бесплатный, без ключа; OpenAI-совместимый).
DEFAULT_BASE_URL = "https://text.pollinations.ai/openai"
#: Модель по умолчанию (бесплатный анонимный доступ Pollinations).
DEFAULT_MODEL = "openai"
#: Таймаут запроса, секунд.
REQUEST_TIMEOUT = 60
#: Максимум сообщений истории, отправляемых модели (без системного).
MAX_HISTORY = 20
#: Минимальный интервал между запросами к бесплатному анонимному
#: провайдеру, секунд (реальный лимит Pollinations: 1 ответ в 45 с на IP).
FREE_MIN_INTERVAL = 45.0


class RateLimitError(RuntimeError):
    """Провайдер просит подождать: у ошибки есть ``retry_after`` секунд."""

    def __init__(self, message: str, retry_after: float) -> None:
        super().__init__(message)
        self.retry_after = retry_after


class RetryableProviderError(RuntimeError):
    """Временная ошибка провайдера — можно попробовать fallback URL."""


def _parse_retry_after(detail: str, error: urllib.error.HTTPError | None) -> float | None:
    """Извлечь сколько секунд ждать из ответа API (Pollinations FREE_LIMIT).

    Понимает "Retry after 16s" в теле ошибки и заголовок Retry-After.
    """
    import re

    if error is not None:
        try:
            header = error.headers.get("Retry-After") if error.headers else None
            if header and header.strip().isdigit():
                return float(header)
        except (OSError, ValueError):
            pass
    match = re.search(r"[Rr]etry after (\d+)s", detail)
    if match:
        return float(match.group(1))
    return None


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
    if config.fallback_urls:
        data["fallback_urls"] = list(config.fallback_urls)
    elif not existing.get("fallback_urls"):
        data.pop("fallback_urls", None)
    from .progress import ensure_private_dir, secure_file_permissions

    parent = os.path.dirname(path)
    if parent:
        ensure_private_dir(parent)
    # Атомарная запись: сбой питания или облачная синхронизация не должны
    # оставить обрезанный ai_config.json.
    fd, tmp_path = tempfile.mkstemp(prefix=".ai_config-", suffix=".tmp", dir=parent or ".")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
    except OSError:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    secure_file_permissions(path)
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
    #: Запасные OpenAI-совместимые base_url (тот же ключ и модель).
    fallback_urls: List[str] = field(default_factory=list)

    def endpoint_configs(self) -> List[AIConfig]:
        """Основной провайдер и fallback_urls по порядку."""
        configs = [self]
        seen = {self.base_url.rstrip("/")}
        for url in self.fallback_urls:
            clean = url.strip().rstrip("/")
            if not clean or clean in seen:
                continue
            seen.add(clean)
            configs.append(
                AIConfig(
                    base_url=clean,
                    api_key=self.api_key,
                    model=self.model,
                    fallback_urls=[],
                )
            )
        return configs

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
        fb = raw.get("fallback_urls")
        if isinstance(fb, list) and not self.fallback_urls:
            self.fallback_urls = [
                str(item).strip().rstrip("/")
                for item in fb
                if isinstance(item, str) and str(item).strip()
            ]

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
    on_chunk: Callable[[str], None] | None = None,
) -> str:
    """Отправить запрос в чат-комплеш и вернуть текст ответа.

    При ``fallback_urls`` в конфиге пробует следующий URL после
    лимита или 5xx/429. Поднимает ``RuntimeError`` при окончательной ошибке.
    """
    if not config.is_configured():
        raise RuntimeError(t("ai_error_no_key"))
    last_error: Optional[BaseException] = None
    for endpoint in config.endpoint_configs():
        try:
            return _chat_complete_once(endpoint, messages, timeout=timeout, on_chunk=on_chunk)
        except (
            RateLimitError,
            RetryableProviderError,
            urllib.error.URLError,
            TimeoutError,
            OSError,
        ) as exc:
            last_error = exc
            continue
    if isinstance(last_error, RateLimitError):
        raise last_error
    if isinstance(last_error, BaseException):
        if isinstance(last_error, (urllib.error.URLError, TimeoutError, OSError)):
            raise RuntimeError(t("ai_error_network", error=str(last_error))) from last_error
        raise last_error
    raise RuntimeError(t("ai_error_no_key"))


def _chat_complete_once(
    config: AIConfig,
    messages: List[ChatMessage],
    timeout: int = REQUEST_TIMEOUT,
    on_chunk: Callable[[str], None] | None = None,
) -> str:
    """Один запрос к конкретному base_url."""
    payload = {
        "model": config.model,
        "messages": [{"role": m.role, "content": m.content} for m in messages],
        "stream": on_chunk is not None,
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
            if on_chunk is None:
                body = response.read().decode("utf-8", errors="replace")
            else:
                chunks: List[str] = []
                body = ""
                for raw_line in response:
                    line = raw_line.decode("utf-8", errors="replace").strip()
                    if not line.startswith("data:"):
                        if line:
                            body += line
                        continue
                    data = line[5:].strip()
                    if not data or data == "[DONE]":
                        continue
                    try:
                        event = json.loads(data)
                        content = event["choices"][0].get("delta", {}).get("content")
                        if content is None:
                            content = event["choices"][0].get("message", {}).get("content")
                        if isinstance(content, str) and content:
                            chunks.append(content)
                            on_chunk(content)
                    except (KeyError, IndexError, TypeError, ValueError):
                        continue
                if chunks:
                    return "".join(chunks)
                body = ""
    except urllib.error.HTTPError as error:
        detail = ""
        try:
            detail = error.read().decode("utf-8", errors="replace")[:300]
        except OSError:
            pass
        if error.code in (401, 403):
            raise RuntimeError(t("ai_error_auth", status=error.code)) from error
        if error.code == 402 or "FREE_LIMIT" in detail or "free limit" in detail.lower():
            retry = _parse_retry_after(detail, error) or FREE_MIN_INTERVAL
            raise RateLimitError(
                t("ai_error_rate_limit", seconds=math.ceil(retry)), retry
            ) from error
        if error.code == 429 or error.code >= 500:
            raise RetryableProviderError(
                t("ai_error_http", status=error.code, detail=detail)
            ) from error
        raise RuntimeError(t("ai_error_http", status=error.code, detail=detail)) from error
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        raise error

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


def build_task_context(title: str, statement: str, code: str) -> str:
    """Собрать контекст задачи для отправки наставнику (заголовок + условие + код)."""
    return t("ai_context_message", title=title, statement=statement, code=code)


def build_failure_context(title: str, statement: str, code: str, failure: str) -> str:
    """Собрать контекст провала проверки: задача + код + результаты тестов."""
    from .traceback_short import shorten_trace_text

    compact = shorten_trace_text(failure)
    return t("ai_failure_message", title=title, statement=statement, code=code, failure=compact)


def _split_code_fences(text: str) -> List[Tuple[bool, str, str]]:
    """Разбить текст на сегменты: (code_block, lang, content).

    Разделители — строки, начинающиеся с ````` (опционально с языком).
    Возвращает список кортежей ``(is_code, lang, lines_text)``.
    """
    lines = text.split("\n")
    segments: list[tuple[bool, str, str]] = []
    buf: list[str] = []
    in_code = False
    lang = "python"
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            if not in_code:
                if buf:
                    segments.append((False, "", "\n".join(buf)))
                buf = []
                in_code = True
                lang = stripped[3:].strip() or "python"
            else:
                segments.append((True, lang, "\n".join(buf)))
                buf = []
                in_code = False
        else:
            buf.append(line)
    if buf:
        segments.append((in_code, lang if in_code else "", "\n".join(buf)))
    return segments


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
        Binding("ctrl+c", "copy_last", "binding_copy", id="binding_copy"),
    ]

    DEFAULT_CSS = """
    #chat_log {
        height: 1fr;
        margin: 1 1 0 1;
        border: round $primary;
        background: $surface;
        padding: 0 2;
    }
    .chat-line {
        height: auto;
    }
    #chat_code_row {
        height: auto;
        width: 1fr;
    }
    #chat_code_row Vertical {
        width: 1fr;
        max-height: 18;
        overflow-y: auto;
    }
    .chat-code {
        margin: 0;
        padding: 0 1;
        background: $panel;
        border: none;
    }
    .chat-copy {
        width: auto;
        min-width: 3;
        margin: 0 0 0 1;
        background: $panel;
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

    def __init__(
        self,
        store: ProgressStore,
        initial_context: str | None = None,
        task_id: str | None = None,
    ) -> None:
        super().__init__()
        self.store = store
        self.config = AIConfig.from_env()
        self.history: List[ChatMessage] = []
        self.initial_context = initial_context
        self.task_id = task_id
        self._busy = False
        self._last_request_ts: float | None = None
        self._stream_widget: Static | None = None
        self._stream_reply = ""

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False)
        yield VerticalScroll(id="chat_log")
        with Horizontal(id="chat_input_row"):
            yield ContextMenuInput(
                placeholder=t("ai_input_placeholder"),
                id="chat_input",
            )
        yield Static(id="chat_hint")
        yield M7TFooter()

    def on_mount(self) -> None:
        self.sub_title = t("ai_chat_title")
        apply_binding_translations(self)
        apply_app_binding_translations(self.app)
        self._append(t("ai_welcome", model=self.config.model), "dim")
        self._restore_history()
        if self.initial_context:
            self._start_with_context()
        self.query_one("#chat_input", Input).focus()

    def _restore_history(self) -> None:
        """Восстановить сохранённый диалог для привязанной задачи."""
        if not self.task_id:
            return
        saved = self.store.load_ai_chat(self.task_id)
        for message in saved:
            role = message.get("role")
            content = message.get("content")
            if role not in ("user", "assistant") or not isinstance(content, str):
                continue
            self.history.append(ChatMessage(role=role, content=content))
            kind = "user" if role == "user" else ""
            prefix = t("ai_you") if role == "user" else ""
            self._append(f"{prefix} {content}".strip(), kind)

    def _persist_history(self) -> None:
        """Сохранить только данные привязанного к задаче диалога."""
        if not self.task_id:
            return
        messages = [
            {"role": message.role, "content": message.content}
            for message in self.history
            if message.role in ("user", "assistant")
        ]
        try:
            self.store.save_ai_chat(self.task_id, messages)
        except OSError:
            pass

    def _start_with_context(self) -> None:
        """Отправить наставнику контекст задачи/ошибки без ввода пользователя."""
        assert self.initial_context is not None
        self._append(t("ai_context_attached"), "dim")
        # Показать ученику сам прикреплённый контекст (условие + его код),
        # а не только пометку — иначе непонятно, что видит наставник.
        self._write_context(self.initial_context)
        self.history.append(ChatMessage(role="user", content=self.initial_context))
        self._persist_history()
        if not self.config.is_configured():
            self._append(t("ai_error_no_key"), "red")
            return
        self._dispatch()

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
        self._append(f"{t('ai_you')} {text}", "user")
        self.history.append(ChatMessage(role="user", content=text))
        self._persist_history()
        self._dispatch()

    def _dispatch(self) -> None:
        """Отправить с проверкой rate-limit бесплатного провайдера."""
        now = time.monotonic()
        if not self.config.api_key and self.config.base_url == DEFAULT_BASE_URL:
            if self._last_request_ts is not None:
                elapsed = now - self._last_request_ts
                if elapsed < FREE_MIN_INTERVAL:
                    wait = math.ceil(FREE_MIN_INTERVAL - elapsed)
                    self._busy = True  # блокируем ввод до отправки после паузы
                    self._set_status(t("ai_rate_wait", seconds=wait))
                    self.set_timer(wait, lambda: self._start_request())
                    return
        self._start_request()

    def _start_request(self) -> None:
        """Начать запрос к API: показать «думаю» и запустить воркер."""
        self._busy = True
        self._last_request_ts = time.monotonic()
        self._set_status(t("ai_thinking"))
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
            if self.task_id:
                try:
                    self.store.clear_ai_chat(self.task_id)
                except OSError:
                    pass
            self._clear_log()
            self._set_status("")
            self._append(t("ai_cmd_cleared"), "dim")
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
        self.app.call_from_thread(self._on_stream_begin)
        try:
            try:
                reply = chat_complete(
                    self.config,
                    trimmed_history(self.history),
                    on_chunk=lambda chunk: self.app.call_from_thread(self._on_stream_chunk, chunk),
                )
            except TypeError:
                # Совместимость с тестовыми заглушками chat_complete
                # старого сигнатурного вида.
                reply = chat_complete(self.config, trimmed_history(self.history))
        except RateLimitError as error:
            # Бесплатный провайдер просит подождать: ждём и повторяем сами
            wait = max(1.0, error.retry_after)
            self.app.call_from_thread(self._on_rate_limited, math.ceil(wait))
        except RuntimeError as error:
            self.app.call_from_thread(self._on_error, str(error))
        else:
            self.app.call_from_thread(self._on_reply, reply)

    def _chat_log(self) -> Optional[VerticalScroll]:
        """Лента чата, если экран ещё на экране; иначе None.

        Колбэки воркера приходят через call_from_thread и могут дойти
        после Esc (экран закрыт, а запрос ещё выполняется) — тогда
        ``query_one`` бросил бы NoMatches в рабочем потоке.
        """
        try:
            return self.query_one("#chat_log", VerticalScroll)
        except NoMatches:
            return None

    def _on_stream_begin(self) -> None:
        """Создать строку ответа и обновлять её по мере поступления чанков."""
        self._stream_reply = ""
        self._stream_widget = Static(Text("", style=""), classes="chat-line")
        log = self._chat_log()
        if log is None:
            self._stream_widget = None
            return
        log.mount(self._stream_widget)
        self._scroll_to_bottom()

    def _on_stream_chunk(self, chunk: str) -> None:
        """Добавить очередную часть ответа в placeholder."""
        if self._stream_widget is None:
            return
        self._stream_reply += chunk
        self._stream_widget.update(Text(self._stream_reply))
        self._scroll_to_bottom()

    def _on_rate_limited(self, seconds: int) -> None:
        """Провайдер просит паузу: показываем подсказку и повторяем после неё."""
        self._busy = True
        self._remove_stream_placeholder()
        self._set_status(t("ai_rate_wait", seconds=seconds))
        self.set_timer(float(seconds), self._retry_after_limit)

    def _retry_after_limit(self) -> None:
        """Повторить запрос после паузы провайдера (в рабочем потоке)."""
        self.run_worker(self._ask, exclusive=True, thread=True)

    def _on_reply(self, reply: str) -> None:
        """Ответ получен: убрать статус и показать текст с подсветкой кода."""
        self._busy = False
        self._set_status("")
        self.history.append(ChatMessage(role="assistant", content=reply))
        self._persist_history()
        self._remove_stream_placeholder()
        self._write_reply(reply)

    def _on_error(self, message: str) -> None:
        """Ошибка запроса: показать в ленте красным."""
        self._busy = False
        self._set_status("")
        self._remove_stream_placeholder()
        self._append(message, "red")

    def _remove_stream_placeholder(self) -> None:
        """Убрать временную строку потока перед форматированным выводом."""
        if self._stream_widget is not None:
            # Экран мог быть закрыт: удалять виджет вне DOM не нужно
            if self._stream_widget.is_mounted:
                self._stream_widget.remove()
            self._stream_widget = None
        self._stream_reply = ""

    def _write_reply(self, reply: str) -> None:
        """Вывести ответ наставника: текст обычным, кодовые блоки — с подсветкой."""
        for is_code, lang, content in _split_code_fences(reply):
            if is_code:
                self._write_code_block(content, lang or "python")
            elif content.strip():
                self._append(content)
        self._scroll_to_bottom()

    def _write_context(self, context: str) -> None:
        """Показать прикреплённый контекст задачи в ленте.

        Текстовые части — как сообщение ученика (полужирным), кодовые
        блоки — с подсветкой и кнопкой копирования: ученику видно, что
        именно ушло наставнику, и его код можно скопировать обратно.
        """
        for is_code, lang, content in _split_code_fences(context):
            if is_code:
                self._write_code_block(content, lang or "python")
            elif content.strip():
                self._append(content, "user")
        self._scroll_to_bottom()

    def _write_code_block(self, code: str, lang: str) -> None:
        """Кодовый блок: подсветка + кнопка копирования в правом углу."""
        try:
            renderable: Syntax | Text = Syntax(
                code,
                lang,
                theme="monokai",
                line_numbers=False,
                word_wrap=True,
            )
        except Exception:
            # Неизвестный язык подсветки — показать как обычный текст
            renderable = Text(code, style="cyan")
        code_view = Vertical(Static(renderable, classes="chat-code"))
        code_view.styles.height = max(1, code.count("\n") + 1)
        code_view.can_focus = False
        button = Button("⧉", classes="chat-copy", tooltip=t("ai_copy_code_tip"))
        button.chat_code = code  # type: ignore[attr-defined]
        self._mount(Horizontal(code_view, button, classes="chat-line"))

    def _append(self, line: str, kind: str = "") -> None:
        """Добавить строку в ленту чата с оформлением по типу."""
        style = {"user": "bold", "red": "red", "dim": "dim"}.get(kind, "")
        self._mount(Static(Text(line, style=style), classes="chat-line"))

    def _mount(self, widget: Widget) -> None:
        """Добавить виджет в конец ленты и прокрутить вниз."""
        log = self._chat_log()
        if log is None:
            return
        log.mount(widget)
        self._scroll_to_bottom()

    def _scroll_to_bottom(self) -> None:
        log = self._chat_log()
        if log is None:
            return
        log.scroll_end(animate=False, force=True)

    def _clear_log(self) -> None:
        """Очистить ленту переписки."""
        log = self._chat_log()
        if log is not None:
            log.remove_children()

    def _set_status(self, message: str) -> None:
        """Показать служебный статус под полем ввода (пусто — очистить)."""
        try:
            hint = self.query_one("#chat_hint", Static)
        except NoMatches:
            return
        hint.update(f"[dim]{escape_markup(message)}[/]" if message else "")

    def action_back(self) -> None:
        self.app.pop_screen()

    def action_copy_last(self) -> None:
        """Ctrl+C: скопировать последний ответ наставника в буфер обмена."""
        if self._busy:
            return
        last_reply = next(
            (m.content for m in reversed(self.history) if m.role == "assistant"), None
        )
        if not last_reply:
            self._append(t("ai_copy_nothing"), "dim")
            return
        self.app.copy_to_clipboard(last_reply)
        self._append(t("ai_copied"), "dim")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Кнопка ⧉ на кодовом блоке: скопировать код в буфер обмена."""
        code = getattr(event.button, "chat_code", None)
        if not code:
            return
        self.app.copy_to_clipboard(code)
        self._set_status(t("ai_copied_code"))
