#!/usr/bin/env python3
"""Собрать статическую read-only витрину уроков (без запуска кода).

Запуск из корня репозитория::

    python scripts/build_web_demo.py
    python scripts/build_web_demo.py --locale en
    python scripts/build_web_demo.py --locale all
"""

from __future__ import annotations

import argparse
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

SHOWCASE_IDS = ("l01", "l02", "l03")
OUT_DIR = ROOT / "web_demo"

_LOCALE_UI: dict[str, dict[str, str]] = {
    "ru": {
        "html_lang": "ru",
        "back": "← К каталогу",
        "catalog_title": "Витрина курса",
        "samples_heading": "Уроки-образцы",
        "samples_blurb": (
            "Фрагмент курса Python для ознакомления. Код не выполняется в браузере."
        ),
        "theory_only": (
            "Это только теория. Решать задачи — в терминале: "
            "<code>maestro7it-trainer</code>."
        ),
        "footer_trainer": "Тренажёр с автопроверкой:",
        "lang_link": 'English: <a href="en/index.html">sample pages</a>',
    },
    "en": {
        "html_lang": "en",
        "back": "← Back to catalog",
        "catalog_title": "Course showcase",
        "samples_heading": "Sample lessons",
        "samples_blurb": (
            "A slice of the Python course for preview. Code does not run in the browser."
        ),
        "theory_only": (
            "Theory only. Solve tasks in the terminal: <code>maestro7it-trainer</code>."
        ),
        "footer_trainer": "Interactive trainer:",
        "lang_link": 'Русский: <a href="../index.html">витрина</a>',
    },
}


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


def _page_shell(title: str, body: str, ui: dict[str, str], *, home: bool = False) -> str:
    nav = ""
    if not home:
        nav = f'<p><a href="index.html">{html.escape(ui["back"])}</a></p>'
    lang_line = f'<p class="lang-switch">{ui["lang_link"]}</p>'
    return f"""<!DOCTYPE html>
<html lang="{html.escape(ui["html_lang"])}">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{ "../style.css" if ui["html_lang"] == "en" else "style.css"}"/>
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
{lang_line}
<p>{html.escape(ui["footer_trainer"])} <a href="{html.escape(__site__)}">{html.escape(__site__)}</a></p>
<p><code>pip install maestro7it-trainer</code></p>
</footer>
</body>
</html>
"""


def _out_dir_for_locale(locale: str) -> Path:
    return OUT_DIR / "en" if locale == "en" else OUT_DIR


def build_locale(locale: str) -> None:
    if locale not in _LOCALE_UI:
        raise ValueError(f"unsupported locale: {locale}")
    ui = _LOCALE_UI[locale]
    set_language(locale)
    out = _out_dir_for_locale(locale)
    out.mkdir(parents=True, exist_ok=True)

    links = []
    for lesson_id in SHOWCASE_IDS:
        lesson = _lesson_by_id(lesson_id)
        title = lesson_title(lesson)
        intro_html = intro_to_html(lesson_intro(lesson))
        filename = f"{lesson_id}.html"
        page = _page_shell(
            title,
            f"<h2>{html.escape(title)}</h2>\n{intro_html}\n"
            f'<p class="note">{ui["theory_only"]}</p>',
            ui,
        )
        (out / filename).write_text(page, encoding="utf-8")
        links.append(f'<li><a href="{filename}">{html.escape(title)}</a></li>')

    index_body = (
        f"<h2>{html.escape(ui['samples_heading'])}</h2>"
        f"<p>{html.escape(ui['samples_blurb'])}</p>"
        f'<ul class="lesson-list">{"".join(links)}</ul>'
    )
    (out / "index.html").write_text(
        _page_shell(ui["catalog_title"], index_body, ui, home=True),
        encoding="utf-8",
    )


def build(*, locales: tuple[str, ...] = ("ru",)) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    css = OUT_DIR / "style.css"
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
.lang-switch { font-size: 0.9rem; margin-bottom: 0.5rem; }
footer { margin-top: 2rem; font-size: 0.9rem; color: #555; border-top: 1px solid #eee;
  padding-top: 1rem; }
""".strip()
            + "\n",
            encoding="utf-8",
        )

    for locale in locales:
        build_locale(locale)
    print(f"Written: {OUT_DIR} (locales: {', '.join(locales)})")


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build static web_demo pages.")
    parser.add_argument(
        "--locale",
        choices=("ru", "en", "all"),
        default="ru",
        help="Language for lesson text (all = ru + en)",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = _parse_args()
    if args.locale == "all":
        build(locales=("ru", "en"))
    else:
        build(locales=(args.locale,))