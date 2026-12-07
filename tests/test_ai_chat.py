"""Тесты чата с ИИ: клиент API, обрезка истории, экран в TUI.

Сетевые вызовы не выполняются: urlopen подменяется заглушкой.
"""

import asyncio
import json
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.ai_chat import (
    AIChatScreen,
    AIConfig,
    ChatMessage,
    chat_complete,
    trimmed_history,
)
from maestro7it_trainer.progress import ProgressStore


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
    assert config.base_url.startswith("https://")
    assert config.model
    assert not config.is_configured()  # без ключа чат недоступен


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


def test_chat_complete_no_key_is_error():
    config = AIConfig(api_key="")
    try:
        chat_complete(config, [])
    except RuntimeError as error:
        assert "MAESTRO7IT_AI_API_KEY" in str(error)
    else:
        raise AssertionError("ожидалась RuntimeError без ключа")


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
    """Ctrl+G открывает чат; без ключа отправка даёт ошибку, запросов нет."""

    async def _scenario() -> dict:
        from textual.widgets import Input, Static

        from maestro7it_trainer.app import CoachApp

        tmpdir = tempfile.mkdtemp(prefix="m7t_ai_")
        store = ProgressStore(path=os.path.join(tmpdir, "progress.json"))
        app = CoachApp(store=store)
        facts = {}
        async with app.run_test(size=(100, 40)) as pilot:
            await pilot.press("ctrl+g")
            await pilot.pause()
            facts["is_chat"] = isinstance(app.screen, AIChatScreen)
            if facts["is_chat"]:
                log = app.screen.query_one("#chat_log", Static)
                facts["welcome"] = str(log.render())
                # Пустой ввод не отправляется
                await pilot.press("enter")
                await pilot.pause()
                facts["unchanged_after_empty"] = str(log.render()) == facts["welcome"]
                # Ввод текста без ключа — сообщение об ошибке, сеть не трогается
                app.screen.query_one("#chat_input", Input).value = "привет"
                with patch("maestro7it_trainer.ai_chat.urllib.request.urlopen") as mocked:
                    await pilot.press("enter")
                    await pilot.pause()
                    facts["no_network_calls"] = mocked.call_count == 0
                facts["log_after"] = str(log.render())
        return facts

    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        os.environ.pop(var, None)
    facts = asyncio.run(_scenario())
    assert facts["is_chat"] is True
    assert facts["unchanged_after_empty"] is True
    assert facts["no_network_calls"] is True
    assert "MAESTRO7IT_AI_API_KEY" in facts["log_after"]
