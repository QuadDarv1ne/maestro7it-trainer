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
    default_config_path,
    load_config_file,
    save_config_file,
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


def test_chat_complete_no_key_is_error():
    """Кастомный провайдер без ключа даёт понятную ошибку."""
    config = AIConfig(base_url="https://api.groq.com/openai/v1", api_key="")
    try:
        chat_complete(config, [])
    except RuntimeError as error:
        assert "MAESTRO7IT_AI_API_KEY" in str(error)
    else:
        raise AssertionError("ожидалась RuntimeError без ключа")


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
                # Кастомный провайдер без ключа: ввод текста даёт ошибку,
                # сеть не трогается
                app.screen.config.base_url = "https://api.groq.com/openai/v1"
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


def test_ai_chat_screen_slash_commands(tmp_path, monkeypatch):
    """/key сохраняет ключ в файл и включают чат; /status и /help в ленту."""
    monkeypatch.setenv("M7T_HOME", str(tmp_path))
    for var in ("MAESTRO7IT_AI_API_KEY", "MAESTRO7IT_AI_BASE_URL", "MAESTRO7IT_AI_MODEL"):
        monkeypatch.delenv(var, raising=False)

    async def _scenario() -> dict:
        from textual.widgets import Input, Static

        from maestro7it_trainer.app import CoachApp

        store = ProgressStore(path=os.path.join(str(tmp_path), "progress.json"))
        app = CoachApp(store=store)
        facts = {}
        async with app.run_test(size=(100, 40)) as pilot:
            await pilot.press("ctrl+g")
            await pilot.pause()
            screen = app.screen
            assert isinstance(screen, AIChatScreen)
            inp = screen.query_one("#chat_input", Input)
            log = screen.query_one("#chat_log", Static)
            # /status до настройки: ключ не задан
            inp.value = "/status"
            await pilot.press("enter")
            await pilot.pause()
            facts["status_before"] = str(log.render())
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
            facts["status_after"] = str(log.render())
            # /clear: история и лента очищаются
            screen.history.append(ChatMessage(role="user", content="черновик"))
            screen.history.append(ChatMessage(role="assistant", content="ответ"))
            inp.value = "/clear"
            await pilot.press("enter")
            await pilot.pause()
            facts["history_cleared"] = screen.history == []
            facts["log_cleared"] = str(log.render())
            # Неизвестная команда — справка
            inp.value = "/unknown"
            await pilot.press("enter")
            await pilot.pause()
            facts["help_shown"] = str(log.render())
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
