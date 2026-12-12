"""Проверки окружения терминала перед запуском TUI (Linux, macOS, SSH).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import os
import sys
from typing import Optional


def interactive_terminal_issue() -> Optional[str]:
    """Вернуть код проблемы или ``None``, если TUI можно запускать.

    Коды: ``no_tty`` — stdin/stdout не терминал (pipe, CI без TTY);
    ``bad_term`` — ``TERM`` пустой или ``dumb`` (часто SSH без ``-t``).

    Переменная ``M7T_ALLOW_NON_TTY=1`` отключает проверку (tmux, автоматизация).
    """
    flag = os.environ.get("M7T_ALLOW_NON_TTY", "").strip().lower()
    if flag in ("1", "true", "yes", "on"):
        return None
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        return "no_tty"
    # В PowerShell/CMD переменная TERM обычно не задана — это нормально.
    if sys.platform == "win32":
        return None
    term = os.environ.get("TERM", "")
    if not term or term.lower() == "dumb":
        return "bad_term"
    return None


__all__ = ["interactive_terminal_issue"]
