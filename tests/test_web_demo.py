"""Статическая веб-витрина read-only."""

from __future__ import annotations

import importlib.util
from pathlib import Path


def _build_module():
    root = Path(__file__).resolve().parents[1]
    path = root / "scripts" / "build_web_demo.py"
    spec = importlib.util.spec_from_file_location("build_web_demo", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_intro_to_html_code_fence():
    mod = _build_module()
    html = mod.intro_to_html("Intro.\n\n```python\nprint(1)\n```\n")
    assert "<pre><code>" in html
    assert "print(1)" in html


def test_web_demo_pages_exist():
    root = Path(__file__).resolve().parents[1]
    demo = root / "web_demo"
    for name in ("index.html", "l01.html", "l02.html", "style.css"):
        assert (demo / name).is_file(), name
    assert "maestro7it-trainer" in (demo / "index.html").read_text(encoding="utf-8")