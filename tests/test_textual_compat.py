"""Совместимость с Textual (Selection)."""

from __future__ import annotations


def test_selection_import():
    from maestro7it_trainer.textual_compat import Selection

    sel = Selection(None, None)
    assert sel is not None
