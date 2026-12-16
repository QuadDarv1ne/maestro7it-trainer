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

SHOWCASE_IDS = tuple(f"l{i:02d}" for i in range(1, 9))  # l01–l08: вводный модуль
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
        "footer_trainer": "Тренажёр с автопроверкой:",
        "lang_href": "en/index.html",
        "lang_label": "English",
        "cta_try": "Сайт школы",
        "cta_pypi": "PyPI",
        "pypi_url": "https://pypi.org/project/maestro7it-trainer/",
        "stat_lessons": "{n} уроков",
        "stat_tasks": "{n} задач",
        "lesson_id_label": "Урок {id}",
        "theory_callout": (
            "<strong>Только теория.</strong> Задачи с автопроверкой — в терминале: "
            "<code>maestro7it-trainer</code>."
        ),
    },
    "en": {
        "html_lang": "en",
        "back": "← Back to catalog",
        "catalog_title": "Course showcase",
        "samples_heading": "Sample lessons",
        "samples_blurb": (
            "A slice of the Python course for preview. Code does not run in the browser."
        ),
        "footer_trainer": "Interactive trainer:",
        "lang_href": "../index.html",
        "lang_label": "Русский",
        "cta_try": "School website",
        "cta_pypi": "PyPI",
        "pypi_url": "https://pypi.org/project/maestro7it-trainer/",
        "stat_lessons": "{n} lessons",
        "stat_tasks": "{n} tasks",
        "lesson_id_label": "Lesson {id}",
        "theory_callout": (
            "<strong>Theory only.</strong> Tasks with auto-check — in the terminal: "
            "<code>maestro7it-trainer</code>."
        ),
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


def _asset_prefix(ui: dict[str, str]) -> str:
    return "../" if ui["html_lang"] == "en" else ""


def _css_href(ui: dict[str, str]) -> str:
    cache = __version__.replace(".", "")
    return f"{_asset_prefix(ui)}style.css?v={cache}"


def _site_domain() -> str:
    url = __site__.rstrip("/")
    if url.startswith("https://"):
        return url.removeprefix("https://")
    if url.startswith("http://"):
        return url.removeprefix("http://")
    return url


def _page_shell(
    title: str,
    body: str,
    ui: dict[str, str],
    *,
    home: bool = False,
    meta_description: str = "",
) -> str:
    nav = ""
    if not home:
        nav = f'<a class="back-link" href="index.html">{html.escape(ui["back"])}</a>'
    index_href = "index.html" if ui["html_lang"] == "ru" else "index.html"
    desc = meta_description or ui["samples_blurb"]
    desc_esc = html.escape(desc)
    og_title = html.escape(f"{title} — Maestro7IT Code Coach")
    icon = f"{_asset_prefix(ui)}favicon.svg"
    domain = html.escape(_site_domain())
    return f"""<!DOCTYPE html>
<html lang="{html.escape(ui["html_lang"])}">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="color-scheme" content="light dark"/>
<meta name="description" content="{desc_esc}"/>
<meta property="og:title" content="{og_title}"/>
<meta property="og:description" content="{desc_esc}"/>
<meta property="og:type" content="website"/>
<title>{html.escape(title)} — Maestro7IT</title>
<link rel="icon" href="{icon}" type="image/svg+xml"/>
<link rel="stylesheet" href="{_css_href(ui)}"/>
</head>
<body>
<div class="layout">
<header class="site-header">
<a class="brand-link" href="{index_href}">
<h1 class="brand-title">Maestro<span>7IT</span> Code Coach</h1>
<span class="badge">read-only</span>
</a>
<p class="tagline">{html.escape(__title__)} · v{html.escape(__version__)}</p>
</header>
<main class="content panel">
{nav}
{body}
</main>
<footer class="site-footer">
<div class="footer-row">
<a class="lang-pill" href="{html.escape(ui["lang_href"])}">{html.escape(ui["lang_label"])}</a>
<span class="footer-actions">
<a class="btn-secondary" href="{html.escape(ui["pypi_url"])}">{html.escape(ui["cta_pypi"])}</a>
<a class="btn-primary" href="{html.escape(__site__)}">{html.escape(ui["cta_try"])}</a>
</span>
</div>
<p>{html.escape(ui["footer_trainer"])} <a class="site-domain" href="{html.escape(__site__)}">{domain}</a></p>
<p class="install-cta">pip install maestro7it-trainer</p>
</footer>
</div>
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
        blurb = lesson_intro(lesson).strip().split("\n\n", maxsplit=1)[0][:180]
        page = _page_shell(
            title,
            f"<h2>{html.escape(title)}</h2>\n"
            f'<div class="lesson-body">{intro_html}</div>\n'
            f'<aside class="callout"><span>{ui["theory_callout"]}</span>'
            f'<a class="btn-primary" href="{html.escape(__site__)}">{html.escape(ui["cta_try"])}</a></aside>',
            ui,
            meta_description=blurb,
        )
        (out / filename).write_text(page, encoding="utf-8")
        meta = html.escape(ui["lesson_id_label"].format(id=lesson_id))
        links.append(
            f'<li><a class="lesson-card" href="{filename}">'
            f'<span class="lesson-card__title">{html.escape(title)}</span>'
            f'<span class="lesson-card__meta">{meta}</span>'
            f'<span class="lesson-card__arrow">→</span></a></li>'
        )

    lesson_count = len(LESSONS)
    task_count = sum(len(lesson["tasks"]) for lesson in LESSONS)
    stats = (
        "<ul class=\"hero-stats\">"
        f"<li>{html.escape(ui['stat_lessons'].format(n=lesson_count))}</li>"
        f"<li>{html.escape(ui['stat_tasks'].format(n=task_count))}</li>"
        "</ul>"
    )
    index_body = (
        f"<h2>{html.escape(ui['samples_heading'])}</h2>"
        f"<p class=\"lead\">{html.escape(ui['samples_blurb'])}</p>"
        f"{stats}"
        f'<ul class="lesson-grid">{"".join(links)}</ul>'
    )
    (out / "index.html").write_text(
        _page_shell(
            ui["catalog_title"],
            index_body,
            ui,
            home=True,
            meta_description=ui["samples_blurb"],
        ),
        encoding="utf-8",
    )


def build(*, locales: tuple[str, ...] = ("ru",)) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if not (OUT_DIR / "style.css").is_file():
        raise FileNotFoundError(f"missing stylesheet: {OUT_DIR / 'style.css'}")
    (OUT_DIR / ".nojekyll").touch(exist_ok=True)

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