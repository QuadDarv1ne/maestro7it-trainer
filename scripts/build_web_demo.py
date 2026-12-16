#!/usr/bin/env python3
"""Собрать статическую read-only витрину уроков l01–l02 (без запуска кода).

Запуск из корня репозитория: ``python scripts/build_web_demo.py``
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from maestro7it_trainer import __site__, __title__, __version__
from maestro7it_trainer.content import LESSONS
from maestro7it_trainer.content.localized import lesson_intro, lesson_title
from maestro7it_trainer.i18n import set_language

SHOWCASE_IDS = ("l01", "l02")
OUT_DIR = ROOT / "web_demo"


def _lesson_by_id(lesson_id: str) -> dict:
    for lesson in LESSONS:
        if lesson["id"] == lesson_id:
            return lesson
    raise KeyError(lesson_id)


def _inline_markup(text: str) -> str:
    escaped = html.escape(text, quote=False)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    return escaped


def intro_to_html(intro: str) -> str:
    """Упрощённый Markdown: абзацы и блоки ```."""
    chunks: list[str] = []
    pos = 0
    while pos < len(intro):
        fence = intro.find("```", pos)
        if fence == -1:
            tail = intro[pos:]
            for para in tail.split("\n\n"):
                para = para.strip()
                if para:
                    chunks.append(f"<p>{_inline_markup(para)}</p>")
            break
        if fence > pos:
            block = intro[pos:fence].strip()
            for para in block.split("\n\n"):
                para = para.strip()
                if para:
                    chunks.append(f"<p>{_inline_markup(para)}</p>")
        end = intro.find("```", fence + 3)
        if end == -1:
            break
        code = intro[fence + 3 : end]
        if code.startswith("python"):
            code = code[6:]
        code = code.lstrip("\n")
        chunks.append(f"<pre><code>{html.escape(code)}</code></pre>")
        pos = end + 3
    return "\n".join(chunks)


def _page_shell(title: str, body: str, *, home: bool = False) -> str:
    nav = ""
    if not home:
        nav = '<p><a href="index.html">← К каталогу</a></p>'
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="style.css"/>
</head>
<body>
<header>
<h1>Maestro7IT Code Coach</h1>
<p class="tagline">{html.escape(__title__)} · v{html.escape(__version__)} · read-only</p>
</header>
<main>
{nav}
{body}
</main>
<footer>
<p>Тренажёр с автопроверкой: <a href="{html.escape(__site__)}">{html.escape(__site__)}</a></p>
<p><code>pip install maestro7it-trainer</code></p>
</footer>
</body>
</html>
"""


def build() -> None:
    set_language("ru")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    css = (ROOT / "web_demo" / "style.css")
    if not css.is_file():
        css.write_text(
            """
body { font-family: system-ui, sans-serif; line-height: 1.5; max-width: 48rem;
  margin: 0 auto; padding: 1rem 1.25rem; color: #1a1a1a; }
header { border-bottom: 1px solid #ddd; margin-bottom: 1.5rem; }
.tagline { color: #555; font-size: 0.95rem; }
pre { background: #f4f4f4; padding: 0.75rem; overflow-x: auto; border-radius: 6px; }
code { font-family: ui-monospace, Consolas, monospace; font-size: 0.92em; }
.lesson-list { list-style: none; padding: 0; }
.lesson-list li { margin: 0.5rem 0; }
footer { margin-top: 2rem; font-size: 0.9rem; color: #555; border-top: 1px solid #eee;
  padding-top: 1rem; }
""".strip()
            + "\n",
            encoding="utf-8",
        )

    links = []
    for lesson_id in SHOWCASE_IDS:
        lesson = _lesson_by_id(lesson_id)
        title = lesson_title(lesson)
        intro_html = intro_to_html(lesson_intro(lesson))
        filename = f"{lesson_id}.html"
        page = _page_shell(
            title,
            f"<h2>{html.escape(title)}</h2>\n{intro_html}\n"
            '<p class="note">Это только теория. Решать задачи — в терминале: '
            "<code>maestro7it-trainer</code>.</p>",
        )
        (OUT_DIR / filename).write_text(page, encoding="utf-8")
        links.append(f'<li><a href="{filename}">{html.escape(title)}</a></li>')

    index_body = (
        "<h2>Уроки-образцы</h2>"
        '<p>Фрагмент курса Python для ознакомления. Код не выполняется в браузере.</p>'
        f"<ul class=\"lesson-list\">{''.join(links)}</ul>"
    )
    (OUT_DIR / "index.html").write_text(
        _page_shell("Витрина курса", index_body, home=True),
        encoding="utf-8",
    )
    print(f"Written: {OUT_DIR}")


if __name__ == "__main__":
    build()