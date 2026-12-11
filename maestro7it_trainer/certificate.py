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
from typing import List, Optional

from rich.cells import cell_len

from . import __author__, __school__, __site__, __title__, __version__
from .content import LESSONS, TOTAL_TASKS
from .content import course_completed as core_course_completed
from .i18n import get_language, t
from .progress import Progress, ProgressStore, secure_file_permissions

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


def _student_name(store: ProgressStore, name: Optional[str]) -> str:
    """Имя ученика: явное, из прогресса или нейтральное обращение."""
    if name:
        return name.strip()
    progress = store.load()
    return progress.student_name or t("certificate_student_default")


def course_completed(progress: Progress) -> bool:
    """True, если решены все задачи основного курса (бонус l41 не обязателен)."""
    return core_course_completed(list(progress.solved))


def certificate_text(
    store: ProgressStore,
    name: Optional[str] = None,
) -> str:
    """Сформировать текстовый сертификат (для терминала и .txt).

    Ширина рамки подбирается по самой длинной строке, а центрирование
    учитывает отображаемую ширину символов (``cell_len``), иначе китайские
    и другие полноширинные символы «разъезжались» бы с рамкой.
    """
    progress = store.load()
    student = _student_name(store, name)
    stats = store.stats()
    today = date.today().strftime("%d.%m.%Y")

    started = progress.first_run_date or "—"
    streak = stats["streak"]
    attempts_total = sum(progress.attempts.values())

    center_texts: List[str] = [
        t("certificate"),
        f'"{__title__}" · "{t("course_name")}"',
        t("certificate_awarded_to"),
        f"**{student}**",
        t("certificate_for_course", tasks=TOTAL_TASKS, lessons=len(LESSONS)),
        t(
            "certificate_solved",
            solved=len(progress.solved),
            total=TOTAL_TASKS,
            xp=stats["xp"],
        ),
        t(
            "certificate_level_streak",
            level=stats["level_name"],
            streak=streak,
            attempts=attempts_total,
        ),
        t("certificate_dates", started=started, today=today),
        f"{__school__} · {__site__}",
        f"{__title__} {__version__} · {t('certificate_author', author=__author__)}",
    ]

    width = max(72, max(cell_len(text) for text in center_texts))
    line = "=" * width
    thin = "-" * width

    def center(text: str) -> str:
        pad = width - cell_len(text)
        if pad <= 0:
            return text
        left = pad // 2
        return " " * left + text + " " * (pad - left)

    rows = [
        line,
        center(center_texts[0]),
        center(center_texts[1]),
        thin,
        center(center_texts[2]),
        "",
        center(center_texts[3]),
        "",
        center(center_texts[4]),
        center(center_texts[5]),
        center(center_texts[6]),
        "",
        center(center_texts[7]),
        thin,
        center(center_texts[8]),
        center(center_texts[9]),
        line,
    ]
    return "\n".join(rows)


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
<html lang="{get_language()}">
<head>
<meta charset="utf-8">
<title>{esc(t("certificate"))} — {esc(student)}</title>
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
    <h1>{esc(t("certificate"))}</h1>
    <div class="subtitle">"{esc(__title__)}" · "{esc(t("course_name"))}"</div>
    <div class="grant">{esc(t("certificate_awarded_to"))}</div>
    <div class="student">{esc(student)}</div>
    <div class="facts">
      {esc(t("certificate_for_course", tasks=TOTAL_TASKS, lessons=len(LESSONS)))}<br>
      {esc(t("certificate_solved", solved=len(progress.solved), total=TOTAL_TASKS, xp=stats["xp"]))}<br>
      {esc(t("certificate_level_streak", level=stats["level_name"], streak=stats["streak"], attempts=attempts_total))}<br>
      {esc(t("certificate_dates", started=started, today=today))}
    </div>
    <div class="footer">
      {esc(SIGNATURE)}<br>
      {esc(__title__)} {__version__} · {esc(t("certificate_author", author=__author__))}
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
        secure_file_permissions(save_as)
        return CertificateResult(text=certificate_text(store, name), html=body, saved_path=save_as)

    text = certificate_text(store, name)
    if save_as:
        directory = os.path.dirname(save_as)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(save_as, "w", encoding="utf-8") as fh:
            fh.write(text)
        secure_file_permissions(save_as)
        return CertificateResult(text=text, saved_path=save_as)
    return CertificateResult(text=text)
