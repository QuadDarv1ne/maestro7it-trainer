"""Статическая веб-витрина read-only."""

from __future__ import annotations

from pathlib import Path


def test_web_demo_pages_exist():
    root = Path(__file__).resolve().parents[1]
    demo = root / "web_demo"
    for name in ("index.html", "l01.html", "l02.html", "style.css"):
        assert (demo / name).is_file(), name
    assert "maestro7it-trainer" in (demo / "index.html").read_text(encoding="utf-8")