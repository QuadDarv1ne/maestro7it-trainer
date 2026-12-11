"""Проверка предупреждений о терминале перед TUI."""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.terminal_env import interactive_terminal_issue


def test_interactive_terminal_ok(monkeypatch):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: True)
    monkeypatch.setattr(sys.stdout, "isatty", lambda: True)
    monkeypatch.setenv("TERM", "xterm-256color")
    assert interactive_terminal_issue() is None


def test_no_tty_detected(monkeypatch):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: False)
    monkeypatch.setattr(sys.stdout, "isatty", lambda: True)
    monkeypatch.setenv("TERM", "linux")
    assert interactive_terminal_issue() == "no_tty"


def test_dumb_term_detected_on_unix(monkeypatch):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: True)
    monkeypatch.setattr(sys.stdout, "isatty", lambda: True)
    monkeypatch.setenv("TERM", "dumb")
    monkeypatch.setattr(sys, "platform", "linux")
    assert interactive_terminal_issue() == "bad_term"


def test_missing_term_detected_on_unix(monkeypatch):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: True)
    monkeypatch.setattr(sys.stdout, "isatty", lambda: True)
    monkeypatch.delenv("TERM", raising=False)
    monkeypatch.setattr(sys, "platform", "linux")
    assert interactive_terminal_issue() == "bad_term"


def test_windows_allows_empty_term(monkeypatch):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: True)
    monkeypatch.setattr(sys.stdout, "isatty", lambda: True)
    monkeypatch.delenv("TERM", raising=False)
    monkeypatch.setattr(sys, "platform", "win32")
    assert interactive_terminal_issue() is None


def test_allow_non_tty_override(monkeypatch):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: False)
    monkeypatch.setattr(sys.stdout, "isatty", lambda: False)
    monkeypatch.delenv("TERM", raising=False)
    monkeypatch.setenv("M7T_ALLOW_NON_TTY", "1")
    assert interactive_terminal_issue() is None