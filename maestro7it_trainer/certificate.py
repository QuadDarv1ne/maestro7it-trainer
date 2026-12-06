"""Сертификат о прохождении курса "Python с нуля".

Выдаётся ученику, решившему все задачи курса. Формируется текстовая
версия (для терминала и файла ``.txt``) и HTML-версия (для печати
и сохранения в ``.html``).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import html
import os
from dataclasses import dataclass
from datetime import date
from typing import Optional

from . import __author__, __school__, __site__, __title__, __version__
from .content import LESSONS, TOTAL_TASKS
from .progress import Progress, ProgressStore

#: Заголовок сертификата.
CERTIFICATE_TITLE = "СЕРТИФИКАТ о прохождении курса"

#: Строка подписи школы.
SIGNATURE = f"{__school__} · {__site__}"


@dataclass
class CertificateResult:
    """Результат формирования сертификата."""

    #: Сформированный текст (для терминала или файла .txt)
    text: str
    #: Сформированный HTML (если запрошен формат html)
    html: Optional[str] = None
    #: Путь сохранённого файла (если сохраняли)
    saved_path: Optional[str] = None


def course_completed(progress: Progress) -> bool:
    """True, если решены все задачи курса."""
    return len(progress.solved) >= TOTAL_TASKS


def _student_name(store: ProgressStore, name: Optional[str]) -> str:
    """Имя ученика: явное, из прогресса или нейтральное обращение."""
    if name:
        return name.strip()
    progress = store.load()
    return progress.student_name or "Ученик Maestro7IT"


def certificate_text(
    store: ProgressStore,
    name: Optional[str] = None,
) -> str:
    """Сформировать текстовый сертификат (для терминала и .txt)."""
    progress = store.load()
    student = _student_name(store, name)
    stats = store.stats()
    today = date.today().strftime("%d.%m.%Y")

    width = 72
    line = "=" * width
    thin = "-" * width
    started = progress.first_run_date or "—"
    streak = stats["streak"]
    attempts_total = sum(progress.attempts.values())

    center = lambda text: text.center(width).rstrip()  # noqa: E731 — локальная утилита

    rows = [
        line,
        center(CERTIFICATE_TITLE),
        center(f'"{__title__}" · курс "Python с нуля"'),
        thin,
        center("вручается ученику"),
        "",
        center(f"**{student}**"),
        "",
        center(f"за успешное прохождение курса: {TOTAL_TASKS} задач в {len(LESSONS)} уроках"),
        center(f"решено: {len(progress.solved)} из {TOTAL_TASKS} · XP: {stats['xp']}"),
        center(
            f"уровень: {stats['level_name']} · серия занятий: {streak} дн. · "
            f"попыток проверки: {attempts_total}"
        ),
        "",
        center(f"занятия начаты: {started} · сертификат выдан: {today}"),
        thin,
        center(SIGNATURE),
        center(f"{__title__} {__version__} · автор {__author__}"),
        line,
    ]
    text = "\n".join(rows)
    return text


def certificate_html(
    store: ProgressStore,
    name: Optional[str] = None,
) -> str:
    """Сформировать HTML-сертификат (для печати из браузера)."""
    progress = store.load()
    student = _student_name(store, name)
    stats = store.stats()
    today = date.today().strftime("%d.%m.%Y")
    started = progress.first_run_date or "—"
    attempts_total = sum(progress.attempts.values())
    esc = html.escape

    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>{esc(CERTIFICATE_TITLE)} — {esc(student)}</title>
<style>
  body {{
    font-family: Georgia, "Times New Roman", serif;
    background: #f5f2ea;
    color: #2b2b2b;
    margin: 0;
    padding: 40px 16px;
    display: flex;
    justify-content: center;
  }}
  .certificate {{
    width: 720px;
    border: 6px double #8a6d3b;
    padding: 48px 56px;
    background: #fffdf7;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.12);
    text-align: center;
  }}
  h1 {{
    font-size: 34px;
    letter-spacing: 4px;
    margin: 0 0 4px 0;
  }}
  .subtitle {{
    font-size: 18px;
    color: #6b5a36;
    margin-bottom: 28px;
  }}
  .grant {{
    font-size: 16px;
    color: #555;
    margin: 24px 0 8px 0;
  }}
  .student {{
    font-size: 42px;
    font-weight: bold;
    margin: 8px 0 24px 0;
    border-bottom: 2px solid #8a6d3b;
    display: inline-block;
    padding: 0 24px 8px 24px;
  }}
  .facts {{
    font-size: 16px;
    line-height: 1.7;
    margin: 20px 0;
  }}
  .footer {{
    margin-top: 36px;
    font-size: 13px;
    color: #777;
  }}
  @media print {{
    body {{ background: #fff; padding: 0; }}
    .certificate {{ box-shadow: none; width: auto; }}
  }}
</style>
</head>
<body>
  <div class="certificate">
    <h1>СЕРТИФИКАТ</h1>
    <div class="subtitle">о прохождении курса "{esc(__title__)}" · "Python с нуля"</div>
    <div class="grant">вручается ученику</div>
    <div class="student">{esc(student)}</div>
    <div class="facts">
      Курс пройден полностью: {TOTAL_TASKS} задач в {len(LESSONS)} уроках.<br>
      Решено задач: {len(progress.solved)} из {TOTAL_TASKS} · XP: {stats["xp"]} ·
      уровень: {esc(str(stats["level_name"]))}.<br>
      Серия занятий: {stats["streak"]} дн. · попыток проверки: {attempts_total}.<br>
      Занятия начаты: {esc(started)} · сертификат выдан: {today}.
    </div>
    <div class="footer">
      {esc(SIGNATURE)}<br>
      {esc(__title__)} {__version__} · автор {esc(__author__)}
    </div>
  </div>
</body>
</html>
"""


def issue_certificate(
    store: ProgressStore,
    name: Optional[str] = None,
    save_as: Optional[str] = None,
) -> CertificateResult:
    """Сформировать (и при желании сохранить) сертификат.

    ``save_as`` — путь к файлу; формат определяется по расширению:
    ``.html``/``.htm`` — HTML, иначе текст. Возвращает результат
    с готовым текстом и (для HTML) путём сохранения.
    """
    if save_as and os.path.splitext(save_as)[1].lower() in (".html", ".htm"):
        body = certificate_html(store, name)
        directory = os.path.dirname(save_as)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(save_as, "w", encoding="utf-8") as fh:
            fh.write(body)
        return CertificateResult(text=certificate_text(store, name), html=body, saved_path=save_as)

    text = certificate_text(store, name)
    if save_as:
        directory = os.path.dirname(save_as)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(save_as, "w", encoding="utf-8") as fh:
            fh.write(text)
        return CertificateResult(text=text, saved_path=save_as)
    return CertificateResult(text=text)
