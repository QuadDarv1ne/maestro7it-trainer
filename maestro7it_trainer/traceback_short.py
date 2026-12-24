"""Укорочение длинных traceback для контекста ИИ.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations


def shorten_trace_text(text: str, *, head: int = 5, tail: int = 8, max_lines: int = 20) -> str:
    """Оставить начало и конец длинного вывода ошибки."""
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) <= max_lines:
        return text.strip()
    omitted = len(lines) - head - tail
    if omitted < 1:
        return text.strip()
    snippet = [*lines[:head], f"... ({omitted} lines omitted) ...", *lines[-tail:]]
    return "\n".join(snippet)
