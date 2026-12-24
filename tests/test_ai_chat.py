"""Тесты чата с ИИ: клиент API, обрезка истории, экран в TUI.

Сетевые вызовы не выполняются: urlopen подменяется заглушкой.
"""

import asyncio
import io
import json
import os
import sys
import tempfile
import urllib.error
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.ai_chat import (
    AIChatScreen,
    AIConfig,
    ChatMessage,
    RateLimitError,
    _parse_retry_after,
    _split_code_fences,
    build_failure_context,
    build_task_context,
    chat_complete,
    default_config_path,
    load_config_file,
    save_config_file,
    trimmed_history,
)
from maestro7it_trainer.progress import ProgressStore


def _log_text(log) -> str:
    """Собрать текст ленты чата (вертикальный список Static) в одну строку."""
    from textual.widgets import Static

    parts = []
    for child in log.children:
        if isinstance(child, Static):
            content = child.render()
            text = getattr(content, "plain", None)
            if text is None:
                text = getattr(content, "text", "")
            parts.append(text)
    return "\n".join(parts)


def _response(payload: dict):
    """Заглушка результата urlopen (контекстный менеджер)."""
    import io

    class _FakeResponse(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.close()

    return _FakeResponse(json.dumps(payload).encode("utf-8"))


def test_config_from_env(monkeypatch):
    monkeypatch.setenv("MAESTRO7IT_AI_BASE_URL", "https://example.com/v1/")
    monkeypatch.setenv("MAESTRO7IT_AI_API_KEY", "  secret  ")
    monkeypatch.setenv("MAESTRO7IT_AI_MODEL", "test-model")
    config = AIConfig.from_env()
    assert config.base_url == "https://example.com/v1"  # слэш срезан
    assert config.api_key == "secret"  # пробелы срезаны
    assert config.model == "test-model"
    assert config.is_configured()


def test_config_defaults_without_env(monkeypatch):
    for var in ("MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)
    config = AIConfig.from_env()
    assert config.base_url == "https://text.pollinations.ai/openai"
    assert config.model == "openai"
    assert config.is_configured()  # дефолтный провайдер бесплатный, без ключа


def test_config_requires_key_for_custom_provider(monkeypatch):
    """Кастомный провайдер без ключа недоступен; /key включает чат."""
    config = AIConfig(base_url="https://api.groq.com/openai/v1", api_key="")
    assert not config.is_configured()
    config.api_key = "k"
    assert config.is_configured()
    # Дефолтный провайдер работает и с ключом, и без
    free = AIConfig(api_key="")
    assert free.is_configured()
    free.api_key = "k"
    assert free.is_configured()


def test_config_file_fallback_and_env_priority(monkeypatch, tmp_path):
    """ai_config.json дополняет настройки; env приоритетнее файла."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    for var in ("MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)
    # Файл с ключом и моделью; env задает только base_url
    save_config_file(
        AIConfig(base_url="https://file.example/v1", api_key="file-key", model="file-model")
    )
    monkeypatch.setenv("MAESTRO7IT_AI_BASE_URL", "https://env.example/v1/")
    config = AIConfig.from_env()
    assert config.api_key == "file-key"  # из файла
    assert config.model == "file-model"  # из файла
    assert config.base_url == "https://env.example/v1"  # env победил
    # Теперь env задает и ключ — файл игнорируется по ключу
    monkeypatch.setenv("MAESTRO7IT_AI_API_KEY", "env-key")
    config = AIConfig.from_env()
    assert config.api_key == "env-key"
    # Битый JSON молча игнорируется
    (tmp_path / "ai_config.json").write_text("{broken", encoding="utf-8")
    config = AIConfig.from_env()
    assert config.api_key == "env-key"


def test_save_config_file_keeps_existing_and_skips_empty_key(tmp_path, monkeypatch):
    """Пустой ключ не затирает сохранённый; не-дефолтные поля пишутся."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    save_config_file(AIConfig(api_key="secret", base_url="https://a.example/v1"))
    data = load_config_file()
    assert data == {"api_key": "secret", "base_url": "https://a.example/v1"}
    # Сохранение конфига без ключа не должно удалить существующий ключ
    save_config_file(AIConfig(base_url="https://b.example/v1", model="custom"))
    data = load_config_file()
    assert data["api_key"] == "secret"
    assert data["base_url"] == "https://b.example/v1"
    assert data["model"] == "custom"
    assert default_config_path().endswith("ai_config.json")


def test_chat_complete_parses_reply(monkeypatch):
    config = AIConfig(base_url="https://example.com/v1", api_key="k", model="m")
    captured = {}

    def fake_urlopen(request, timeout):
        captured["url"] = request.full_url
        captured["headers"] = dict(request.header_items())
        captured["payload"] = json.loads(request.data.decode("utf-8"))
        return _response({"choices": [{"message": {"role": "assistant", "content": "Привет!"}}]})

    with patch("maestro7it_trainer.ai_chat.urllib.request.urlopen", fake_urlopen):
        reply = chat_complete(
            config,
            [ChatMessage(role="user", content="вопрос")],
            timeout=5,
        )
    assert reply == "Привет!"
    assert captured["url"] == "https://example.com/v1/chat/completions"
    assert captured["payload"]["model"] == "m"
    assert captured["payload"]["messages"][0]["content"] == "вопрос"
    headers = {k.lower(): v for k, v in captured["headers"].items()}
    assert headers["authorization"] == "Bearer k"


def test_endpoint_configs_skips_duplicate_urls():
    config = AIConfig(
        base_url="https://primary/v1",
        api_key="k",
        model="m",
        fallback_urls=["https://backup/v1", "https://primary/v1", "   "],
    )
    endpoints = config.endpoint_configs()
    assert len(endpoints) == 2
    assert endpoints[1].base_url == "https://backup/v1"
    assert endpoints[1].api_key == "k"


def test_chat_complete_fallback_on_503(monkeypatch):
    config = AIConfig(
        base_url="https://primary/v1",
        api_key="k",
        model="m",
        fallback_urls=["https://backup/v1"],
    )
    calls: list[str] = []

    def fake_urlopen(request, timeout):
        calls.append(request.full_url)
        if len(calls) == 1:
            raise urllib.error.HTTPError(
                request.full_url,
                503,
                "bad",
                None,
                io.BytesIO(b""),
            )
        return _response({"choices": [{"message": {"content": "backup ok"}}]})

    with patch("maestro7it_trainer.ai_chat.urllib.request.urlopen", fake_urlopen):
        reply = chat_complete(config, [ChatMessage(role="user", content="q")], timeout=5)
    assert reply == "backup ok"
    assert len(calls) == 2


def test_build_failure_context_trims_long_trace():
    failure = "\n".join(f"line {index}" for index in range(40))
    text = build_failure_context("T", "S", "print()", failure)
    assert "omitted" in text


def test_chat_complete_no_key_is_error():
    """Кастомный провайдер без ключа даёт понятную ошибку."""
    config = AIConfig(base_url="https://api.groq.com/openai/v1", api_key="")
    try:
        chat_complete(config, [])
    except RuntimeError as error:
        assert "MAESTRO7IT_AI_API_KEY" in str(error)
    else:
        raise AssertionError("ожидалась RuntimeError без ключа")


def test_chat_complete_streams_sse_chunks():
    config = AIConfig()
    chunks = []

    class _SseResponse(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.close()

    body = (
        'data: {"choices":[{"delta":{"content":"Привет"}}]}\n'
        'data: {"choices":[{"delta":{"content":"!"}}]}\n'
        "data: [DONE]\n"
    ).encode()

    with patch(
        "maestro7it_trainer.ai_chat.urllib.request.urlopen",
        lambda request, timeout: _SseResponse(body),
    ):
        reply = chat_complete(
            config, [ChatMessage(role="user", content="x")], on_chunk=chunks.append
        )

    assert reply == "Привет!"
    assert chunks == ["Привет", "!"]


def test_chat_complete_anonymous_default_provider(monkeypatch):
    """Дефолтный провайдер: запрос без заголовка Authorization."""
    config = AIConfig()
    captured = {}

    def fake_urlopen(request, timeout):
        captured["headers"] = {k.lower(): v for k, v in request.header_items()}
        return _response({"choices": [{"message": {"role": "assistant", "content": "OK"}}]})

    with patch("maestro7it_trainer.ai_chat.urllib.request.urlopen", fake_urlopen):
        reply = chat_complete(config, [ChatMessage(role="user", content="вопрос")])
    assert reply == "OK"
    assert "authorization" not in captured["headers"]


def test_chat_complete_http_error(monkeypatch):
    import urllib.error

    config = AIConfig(base_url="https://x", api_key="k", model="m")

    def fake_urlopen(request, timeout):
        raise urllib.error.HTTPError(request.full_url, 401, "Unauthorized", hdrs=None, fp=None)

    with patch("maestro7it_trainer.ai_chat.urllib.request.urlopen", fake_urlopen):
        try:
            chat_complete(config, [ChatMessage(role="user", content="x")])
        except RuntimeError as error:
            assert "401" in str(error)
        else:
            raise AssertionError("ожидалась RuntimeError при 401")


def test_parse_retry_after_variants():
    """Парсер понимает тело Pollinations и заголовок Retry-After."""
    assert (
        _parse_retry_after(
            "Free limit reached: 1 reply every 45 seconds per IP. Retry after 16s", None
        )
        == 16.0
    )
    assert _parse_retry_after("nothing useful here", None) is None
    import email.message
    import urllib.error

    headers = email.message.Message()
    headers["Retry-After"] = "23"
    error = urllib.error.HTTPError("https://x", 402, "Payment Required", hdrs=headers, fp=None)
    assert _parse_retry_after("", error) == 23.0
    # Заголовок без числа — парсим только тело
    empty = email.message.Message()
    err2 = urllib.error.HTTPError("https://x", 402, "Payment Required", hdrs=empty, fp=None)
    assert _parse_retry_after("Retry after 7s", err2) == 7.0


def test_chat_complete_rate_limit_402(monkeypatch):
    """HTTP 402 FREE_LIMIT поднимает RateLimitError с секундами ожидания."""
    import urllib.error

    config = AIConfig()  # дефолтный бесплатный провайдер
    body = (
        b'{"code": "FREE_LIMIT", "message": "Free limit reached: 1 reply '
        b'every 45 seconds per IP. Retry after 16s"}'
    )

    def fake_urlopen(request, timeout):
        import io

        raise urllib.error.HTTPError(
            request.full_url, 402, "Payment Required", hdrs=None, fp=io.BytesIO(body)
        )

    with patch("maestro7it_trainer.ai_chat.urllib.request.urlopen", fake_urlopen):
        try:
            chat_complete(config, [ChatMessage(role="user", content="x")])
        except RateLimitError as error:
            assert error.retry_after == 16.0
            assert "45" in str(error) or "16" in str(error)
        else:
            raise AssertionError("ожидалась RateLimitError при 402 FREE_LIMIT")


def test_chat_complete_rate_limit_without_detail_uses_default(monkeypatch):
    """402 без тела ошибки — берём FREE_MIN_INTERVAL (45 с)."""
    import urllib.error

    config = AIConfig()

    def fake_urlopen(request, timeout):
        raise urllib.error.HTTPError(request.full_url, 402, "Payment Required", hdrs=None, fp=None)

    with patch("maestro7it_trainer.ai_chat.urllib.request.urlopen", fake_urlopen):
        try:
            chat_complete(config, [ChatMessage(role="user", content="x")])
        except RateLimitError as error:
            assert error.retry_after == 45.0
        else:
            raise AssertionError("ожидалась RateLimitError при голом 402")


def test_chat_complete_bad_format():
    config = AIConfig(base_url="https://x", api_key="k", model="m")
    with patch(
        "maestro7it_trainer.ai_chat.urllib.request.urlopen",
        lambda request, timeout: _response({"nope": 1}),
    ):
        try:
            chat_complete(config, [])
        except RuntimeError as error:
            assert "nope" in str(error) or "{" in str(error)
        else:
            raise AssertionError("ожидалась RuntimeError при битом ответе")


def test_trimmed_history_keeps_tail_and_system():
    history = [ChatMessage(role="user", content=f"msg{i}") for i in range(30)]
    trimmed = trimmed_history(history)
    assert trimmed[0].role == "system"
    assert len(trimmed) == 21  # system + последние 20
    assert trimmed[-1].content == "msg29"


def test_ai_chat_screen_opens_and_rejects_empty_key():
    """Ctrl+G открывает чат; кастомный провайдер без ключа даёт ошибку."""

    async def _scenario() -> dict:
        from textual.containers import VerticalScroll
        from textual.widgets import Input

        from maestro7it_trainer.app import CoachApp

        tmpdir = tempfile.mkdtemp(prefix="m7t_ai_")
        store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
        app = CoachApp(store=store, no_update_check=True)
        facts = {}
        async with app.run_test(size=(100, 40)) as pilot:
            await pilot.press("ctrl+g")
            await pilot.pause()
            facts["is_chat"] = isinstance(app.screen, AIChatScreen)
            if facts["is_chat"]:
                log = app.screen.query_one("#chat_log", VerticalScroll)
                facts["welcome"] = _log_text(log)
                # Пустой ввод не отправляется
                await pilot.press("enter")
                await pilot.pause()
                facts["unchanged_after_empty"] = _log_text(log) == facts["welcome"]
                # Кастомный провайдер без ключа: ввод текста даёт ошибку,
                # сеть не трогается
                app.screen.config.base_url = "https://api.groq.com/openai/v1"
                app.screen.query_one("#chat_input", Input).value = "привет"
                with patch("maestro7it_trainer.ai_chat.urllib.request.urlopen") as mocked:
                    await pilot.press("enter")
                    await pilot.pause()
                    facts["no_network_calls"] = mocked.call_count == 0
                facts["log_after"] = _log_text(log)
        return facts

    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        os.environ.pop(var, None)
    facts = asyncio.run(_scenario())
    assert facts["is_chat"] is True
    assert facts["unchanged_after_empty"] is True
    assert facts["no_network_calls"] is True
    assert "MAESTRO7IT_AI_API_KEY" in facts["log_after"]


def test_ai_chat_screen_slash_commands(tmp_path, monkeypatch):
    """/key сохраняет ключ в файл и включают чат; /status и /help в ленту."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)

    async def _scenario() -> dict:
        from textual.containers import VerticalScroll
        from textual.widgets import Input

        from maestro7it_trainer.app import CoachApp

        store = ProgressStore(path=os.path.join(str(tmp_path), "progress.json"))
        app = CoachApp(store=store, no_update_check=True)
        facts = {}
        async with app.run_test(size=(100, 40)) as pilot:
            await pilot.press("ctrl+g")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, AIChatScreen)
            inp = screen.query_one("#chat_input", Input)
            log = screen.query_one("#chat_log", VerticalScroll)
            # /status до настройки: ключ не задан
            inp.value = "/status"
            await pilot.press("enter")
            await pilot.pause()
            facts["status_before"] = _log_text(log)
            # /key с сохранением: файл должен появиться
            inp.value = "/key test-key-123"
            await pilot.press("enter")
            await pilot.pause()
            facts["saved"] = load_config_file().get("api_key") == "test-key-123"
            facts["configured"] = screen.config.is_configured()
            # /model и /status после настройки
            inp.value = "/model my-model"
            await pilot.press("enter")
            await pilot.pause()
            inp.value = "/status"
            await pilot.press("enter")
            await pilot.pause()
            facts["status_after"] = _log_text(log)
            # /clear: история и лента очищаются
            screen.history.append(ChatMessage(role="user", content="черновик"))
            screen.history.append(ChatMessage(role="assistant", content="ответ"))
            inp.value = "/clear"
            await pilot.press("enter")
            await pilot.pause()
            facts["history_cleared"] = screen.history == []
            facts["log_cleared"] = _log_text(log)
            # Неизвестная команда — справка
            inp.value = "/unknown"
            await pilot.press("enter")
            await pilot.pause()
            facts["help_shown"] = _log_text(log)
            # Слэш-команды не уходят в историю и не вызывают сеть
            facts["no_user_messages"] = screen.history == []
        return facts

    facts = asyncio.run(_scenario())
    assert facts["saved"] is True
    assert facts["configured"] is True
    assert "не задан" in facts["status_before"]
    assert "бесплатный" in facts["status_before"]  # дефолтный провайдер без ключа
    assert "my-model" in facts["status_after"]
    assert "задан" in facts["status_after"]
    assert facts["history_cleared"] is True
    assert "очищена" in facts["log_cleared"]
    assert "/key КЛЮЧ" in facts["help_shown"]
    assert facts["no_user_messages"] is True


def test_split_code_fences():
    """_split_code_fences отделяет кодовые блоки от обычного текста."""
    text = "Идея такая:\n```python\nprint(1)\n```\nПопробуй сам."
    segments = _split_code_fences(text)
    assert [s[0] for s in segments] == [False, True, False]
    assert segments[1][1] == "python"
    assert segments[1][2] == "print(1)"
    assert "Попробуй сам." in segments[2][2]
    # Незакрытый блок — всё содержимое до конца считается кодом
    opened = _split_code_fences("текст\n```\ncode_line")
    assert opened == [(False, "", "текст"), (True, "python", "code_line")]
    # Без блоков — один текстовый сегмент
    assert _split_code_fences("просто текст") == [(False, "", "просто текст")]


def test_build_task_and_failure_context():
    """Контекст задачи и провала содержит условие, код и результаты."""
    context = build_task_context(
        title="Задача А", statement="Выведи привет", code="print('привет')"
    )
    assert "Задача А" in context
    assert "Выведи привет" in context
    assert "print('привет')" in context
    failure = build_failure_context(
        title="Задача А",
        statement="Выведи привет",
        code="print('пока')",
        failure="t1: ожидается 'привет'",
    )
    assert "Задача А" in failure
    assert "print('пока')" in failure
    assert "t1: ожидается 'привет'" in failure


def test_ai_chat_screen_rate_limit_and_context(tmp_path, monkeypatch):
    """initial_context отправляется наставнику; throttle ждёт между запросами."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)

    async def _scenario() -> dict:
        from textual.containers import VerticalScroll
        from textual.widgets import Input, Static

        from maestro7it_trainer import ai_chat
        from maestro7it_trainer.app import CoachApp

        store = ProgressStore(path=os.path.join(str(tmp_path), "progress.json"))
        app = CoachApp(store=store, no_update_check=True)
        facts = {}
        replies = ["ответ-1", "ответ-2"]

        def fake_chat_complete(config, messages, timeout=60):
            return replies.pop(0)

        with patch.object(ai_chat, "chat_complete", fake_chat_complete):
            async with app.run_test(size=(100, 40)) as pilot:
                screen = AIChatScreen(store, initial_context="условие задачи X")
                app.push_screen(screen)
                await pilot.pause()
                log = screen.query_one("#chat_log", VerticalScroll)
                facts["context_in_history"] = screen.history[0].content == "условие задачи X"
                await pilot.pause(0.5)
                text = _log_text(log)
                facts["auto_sent"] = "ответ-1" in text
                facts["attached_shown"] = "Прикрепил" in text or "📎" in text
                # Сам контекст задачи тоже должен быть виден в ленте
                facts["context_shown"] = "условие задачи X" in text
                # Второй запрос сразу: должен попасть в rate-limit ожидание
                inp = screen.query_one("#chat_input", Input)
                inp.value = "второй вопрос"
                await pilot.press("enter")
                await pilot.pause()
                hint = screen.query_one("#chat_hint", Static)
                facts["rate_wait_shown"] = "подождите" in str(hint.render())
                # Ответ-2 ещё не пришёл (таймер не истёк)
                facts["second_not_yet"] = "ответ-2" not in _log_text(log)
        return facts

    facts = asyncio.run(_scenario())
    assert facts["context_in_history"] is True
    assert facts["auto_sent"] is True
    assert facts["attached_shown"] is True
    assert facts["context_shown"] is True
    assert facts["rate_wait_shown"] is True
    assert facts["second_not_yet"] is True


def test_context_menu_works_in_chat_input(tmp_path, monkeypatch):
    """Общее меню поддерживает выделение, вырезание, копирование и вставку в Input."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))

    async def _scenario() -> None:
        from textual.widgets import Input

        from maestro7it_trainer.app import CoachApp
        from maestro7it_trainer.editor import EditorContextMenu

        store = ProgressStore(path=os.path.join(str(tmp_path), "progress.json"))
        app = CoachApp(store=store, no_update_check=True)
        async with app.run_test(size=(100, 40)) as pilot:
            screen = AIChatScreen(store)
            app.push_screen(screen)
            await pilot.pause()
            field = screen.query_one("#chat_input", Input)
            field.value = "context menu"

            await pilot.click(field, offset=(1, 0), button=3)
            await pilot.pause()
            assert screen.query_one(EditorContextMenu).is_open()
            await pilot.click("#mi_select_all")
            await pilot.pause()
            assert field.selected_text == "context menu"

            await pilot.click(field, offset=(1, 0), button=3)
            await pilot.pause()
            await pilot.click("#mi_copy")
            await pilot.pause()
            assert app.clipboard == "context menu"

            await pilot.click(field, offset=(1, 0), button=3)
            await pilot.pause()
            await pilot.click("#mi_cut")
            await pilot.pause()
            assert field.value == ""

            await pilot.click(field, offset=(1, 0), button=3)
            await pilot.pause()
            await pilot.click("#mi_paste")
            await pilot.pause()
            assert field.value == "context menu"

    asyncio.run(_scenario())


def test_task_screen_ask_mentor_binding(tmp_path, monkeypatch):
    """Ctrl+G на экране задачи открывает чат с контекстом задачи и кода.

    Ответ наставника приходит уже после Esc: воркер обязан пережить
    закрытый экран без NoMatches/WorkerFailed (регрессия ai_chat._chat_log).
    """
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)

    async def _scenario() -> dict:
        import time

        from maestro7it_trainer import ai_chat
        from maestro7it_trainer.app import CoachApp
        from maestro7it_trainer.screens import TaskScreen

        store = ProgressStore(path=os.path.join(str(tmp_path), "progress.json"))
        # сетевые запросы обновления не нужны, а тест и так под нагрузкой
        app = CoachApp(store=store, no_update_check=True)
        facts = {}

        def slow_chat_complete(config, messages, on_chunk=None, timeout=60):
            time.sleep(0.5)
            if on_chunk is not None:
                on_chunk("ответ")
            return "ответ"

        with patch.object(ai_chat, "chat_complete", slow_chat_complete):
            async with app.run_test(size=(100, 40)) as pilot:
                await pilot.pause()
                from nav_helpers import open_first_task_from_menu

                await open_first_task_from_menu(pilot)
                await pilot.pause()
                assert isinstance(app.screen, TaskScreen)
                task_screen = app.screen
                assert isinstance(task_screen, TaskScreen)
                editor = task_screen.query_one("#code")
                editor.text = "print('мой код')"
                await pilot.press("ctrl+g")
                await pilot.pause()
                facts["is_chat"] = isinstance(app.screen, AIChatScreen)
                if facts["is_chat"]:
                    chat = app.screen
                    assert isinstance(chat, AIChatScreen)
                    facts["context"] = chat.initial_context or ""
                    await pilot.pause(0.2)
                await pilot.press("escape")
                await pilot.pause()
                # Дождаться воркера при закрытом экране: он не должен упасть
                await pilot.pause(0.8)
        return facts

    facts = asyncio.run(_scenario())
    assert facts["is_chat"] is True
    assert "print('мой код')" in facts["context"]


def test_ai_chat_screen_copy_last_reply(tmp_path, monkeypatch):
    """Ctrl+C копирует последний ответ наставника; без ответов — подсказка."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)

    async def _scenario() -> dict:
        from textual.containers import VerticalScroll

        from maestro7it_trainer.app import CoachApp

        store = ProgressStore(path=os.path.join(str(tmp_path), "progress.json"))
        app = CoachApp(store=store, no_update_check=True)
        facts = {}
        async with app.run_test(size=(100, 40)) as pilot:
            await pilot.press("ctrl+g")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, AIChatScreen)
            log = screen.query_one("#chat_log", VerticalScroll)
            # Пока нет ответов: подсказка, буфер не трогается
            with patch.object(app, "copy_to_clipboard") as mocked_copy:
                await pilot.press("ctrl+c")
                await pilot.pause()
                facts["no_copy_call"] = mocked_copy.call_count == 0
            facts["nothing_text"] = _log_text(log)
            # После ответа наставника Ctrl+C кладёт его в буфер
            screen.history.append(ChatMessage(role="assistant", content="целебный ответ"))
            with patch.object(app, "copy_to_clipboard") as mocked_copy:
                await pilot.press("ctrl+c")
                await pilot.pause()
                facts["copied_value"] = (
                    mocked_copy.call_args[0][0] if mocked_copy.call_args else None
                )
            facts["copied_text"] = _log_text(log)
        return facts

    facts = asyncio.run(_scenario())
    assert facts["no_copy_call"] is True
    assert "нечего копировать" in facts["nothing_text"].lower()
    assert facts["copied_value"] == "целебный ответ"
    assert "скопирован" in facts["copied_text"].lower()


def test_ai_chat_screen_code_copy_button(tmp_path, monkeypatch):
    """Кнопка ⧉ на кодовом блоке копирует код; текстовые строки без кнопок."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)

    async def _scenario() -> dict:
        from textual.containers import VerticalScroll
        from textual.widgets import Button, Static

        from maestro7it_trainer.app import CoachApp

        store = ProgressStore(path=os.path.join(str(tmp_path), "progress.json"))
        app = CoachApp(store=store, no_update_check=True)
        facts = {}
        reply = "Идея:\n```python\nprint('привет')\n```\nПопробуй."
        async with app.run_test(size=(100, 40)) as pilot:
            await pilot.press("ctrl+g")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, AIChatScreen)
            screen._write_reply(reply)
            await pilot.pause()
            log = screen.query_one("#chat_log", VerticalScroll)
            buttons = list(log.query(Button))
            facts["buttons"] = len(buttons)
            if facts["buttons"]:
                button = buttons[0]
                facts["code"] = getattr(button, "chat_code", None)
                facts["tooltip"] = str(button.tooltip) if button.tooltip else ""
                with patch.object(app, "copy_to_clipboard") as mocked_copy:
                    await pilot.click(button)
                    await pilot.pause()
                    facts["copied"] = mocked_copy.call_args[0][0] if mocked_copy.call_args else None
            facts["text"] = _log_text(log)
            facts["hint"] = str(screen.query_one("#chat_hint", Static).render())
        return facts

    facts = asyncio.run(_scenario())
    assert facts["buttons"] == 1  # один кодовый блок — одна кнопка
    assert facts["code"] == "print('привет')"
    assert "Скопировать код" in facts["tooltip"] or "копировать" in facts["tooltip"].lower()
    assert facts["copied"] == "print('привет')"
    assert "Идея:" in facts["text"]
    assert "скопирован" in facts["hint"].lower()


def test_ai_chat_screen_retries_after_402(tmp_path, monkeypatch):
    """402 от провайдера: статус ожидания, авто-повтор приносит ответ."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)

    async def _scenario() -> dict:
        from textual.containers import VerticalScroll
        from textual.widgets import Input, Static

        from maestro7it_trainer import ai_chat
        from maestro7it_trainer.app import CoachApp

        store = ProgressStore(path=os.path.join(str(tmp_path), "progress.json"))
        app = CoachApp(store=store, no_update_check=True)
        facts = {}
        calls = {"n": 0}

        def fake_chat_complete(config, messages, timeout=60):
            calls["n"] += 1
            if calls["n"] == 1:
                raise RateLimitError("лимит", retry_after=1.0)
            return "ответ после ожидания"

        with patch.object(ai_chat, "chat_complete", fake_chat_complete):
            async with app.run_test(size=(100, 40)) as pilot:
                screen = AIChatScreen(store)
                app.push_screen(screen)
                await pilot.pause()
                log = screen.query_one("#chat_log", VerticalScroll)
                hint = screen.query_one("#chat_hint", Static)
                inp = screen.query_one("#chat_input", Input)
                inp.value = "вопрос"
                await pilot.press("enter")
                await pilot.pause()
                facts["wait_status"] = str(hint.render())
                facts["busy_held"] = screen._busy is True
                # Таймер retry_after=1с: ждём чуть больше
                await pilot.pause(1.6)
                facts["retried"] = calls["n"] >= 2
                facts["final_reply"] = "ответ после ожидания" in _log_text(log)
                facts["busy_released"] = screen._busy is False
                # После успеха Ctrl+C копирует финальный ответ
                with patch.object(app, "copy_to_clipboard") as mocked_copy:
                    await pilot.press("ctrl+c")
                    await pilot.pause()
                    facts["copy_after_retry"] = (
                        mocked_copy.call_args[0][0] if mocked_copy.call_args else None
                    )
        return facts

    facts = asyncio.run(_scenario())
    assert "подождите" in facts["wait_status"].lower()
    assert facts["busy_held"] is True
    assert facts["retried"] is True
    assert facts["final_reply"] is True
    assert facts["busy_released"] is True
    assert facts["copy_after_retry"] == "ответ после ожидания"
