"""Статическая веб-витрина read-only."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from maestro7it_trainer import __version__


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
    lesson_pages = [f"l{i:02d}.html" for i in range(1, 13)]
    for name in ("index.html", *lesson_pages, "style.css", "favicon.svg", ".nojekyll"):
        assert (demo / name).is_file(), name
    index = (demo / "index.html").read_text(encoding="utf-8")
    assert "maestro7it-trainer" in index
    assert "lesson-grid" in index
    assert "lesson-card" in index
    assert "hero-stats" in index
    assert "panel" in index
    cache = __version__.replace(".", "")
    assert f"style.css?v={cache}" in index
    assert f"v{__version__}" in index
    en_index = demo / "en" / "index.html"
    if en_index.is_file():
        assert "Sample lessons" in en_index.read_text(encoding="utf-8")


def test_build_web_demo_all_locales(tmp_path, monkeypatch):
    mod = _build_module()
    root = Path(__file__).resolve().parents[1]
    out = tmp_path / "web_demo"
    monkeypatch.setattr(mod, "OUT_DIR", out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "style.css").write_text(
        (root / "web_demo" / "style.css").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    mod.build(locales=("ru", "en"))
    assert (mod.OUT_DIR / "l03.html").is_file()
    assert (mod.OUT_DIR / "en" / "l01.html").is_file()
