"""Совместимость с разными версиями Textual (Selection)."""

from __future__ import annotations

try:
    from textual.selection import Selection
except ModuleNotFoundError:  # Textual 1.x
    from textual.widgets.text_area import Selection  # type: ignore[assignment]

__all__ = ["Selection"]
