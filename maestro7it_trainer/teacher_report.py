"""HTML-отчёт для преподавателя (печать / сохранение в PDF из браузера).

Только stdlib — без внешних зависимостей.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import html
from typing import TYPE_CHECKING, List, cast

from .content import LESSONS, lesson_solved_count, lesson_unlocked
from .content.localized import lesson_title, task_title
from .reporting import tasks_in_progress

if TYPE_CHECKING:
    from .progress import ProgressStore


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def build_teacher_report_html(store: ProgressStore, title: str, meta_lines: List[str]) -> str:
    """Сводная таблица уроков и задач в одном HTML-документе."""
    from . import __author__, __email__, __school__, __site__, __title__
    from .i18n import t
    from .progress import format_time_spent

    progress = store.load()
    solved_ids = list(progress.solved.keys())
    stats = store.stats()

    head_meta = "".join(f"<p>{_esc(line)}</p>" for line in meta_lines)
    rows: List[str] = []
    for index, lesson in enumerate(LESSONS):
        total = len(lesson["tasks"])
        solved = lesson_solved_count(lesson, solved_ids)
        unlocked = lesson_unlocked(lesson, index, solved_ids)
        if solved == total:
            status = "✔"
        elif unlocked:
            status = t("cli_report_status_open")
        else:
            status = t("cli_report_status_locked")
        rows.append(
            "<tr>"
            f"<td>{index + 1}</td>"
            f"<td>{_esc(lesson_title(lesson))}</td>"
            f"<td>{solved}/{total}</td>"
            f"<td>{_esc(status)}</td>"
            "</tr>"
        )

    task_rows: List[str] = []
    for index, lesson in enumerate(LESSONS):
        for task_index, task in enumerate(lesson["tasks"]):
            attempts = progress.attempts.get(task["id"], 0)
            if task["id"] in solved_ids:
                mark = "✓"
                first = progress.solved.get(task["id"], "")
                note = t("cli_report_solved_at", date=first)
                if attempts <= 1:
                    note += t("cli_report_first_try")
            else:
                mark = "·"
                note = (
                    t("cli_report_attempts", n=attempts)
                    if attempts
                    else t("cli_report_not_started")
                )
                if task["id"] in progress.drafts:
                    note += t("cli_report_draft")
            task_rows.append(
                "<tr>"
                f"<td>{index + 1}.{task_index + 1}</td>"
                f"<td>{_esc(task_title(task))}</td>"
                f"<td>{mark}</td>"
                f"<td>{_esc(note)}</td>"
                "</tr>"
            )

    in_progress = tasks_in_progress(progress)
    work_rows: List[str] = []
    for row in in_progress:
        task = LESSONS[row.lesson_index]["tasks"][row.task_index]
        flags: List[str] = []
        if row.has_draft:
            flags.append(t("cli_report_flag_draft"))
        if row.attempts:
            flags.append(t("cli_report_attempts", n=row.attempts))
        detail = ", ".join(flags) if flags else t("cli_report_not_started")
        work_rows.append(
            "<tr>"
            f"<td>{row.lesson_index + 1}.{row.task_index + 1}</td>"
            f"<td>{_esc(task_title(task))}</td>"
            f"<td>{_esc(detail)}</td>"
            "</tr>"
        )

    work_section = ""
    if work_rows:
        work_section = (
            f"<h2>{_esc(t('cli_report_work_header'))}</h2>"
            "<table><thead><tr><th>#</th><th>"
            f"{_esc(t('cli_tasks_count'))}</th><th>"
            f"{_esc(t('cli_report_work_header'))}</th></tr></thead><tbody>"
            + "".join(work_rows)
            + "</tbody></table>"
        )

    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8"/>
<title>{_esc(title)}</title>
<style>
body {{ font-family: system-ui, sans-serif; margin: 1.5rem; color: #111; }}
h1 {{ font-size: 1.25rem; }}
table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.9rem; }}
th, td {{ border: 1px solid #ccc; padding: 0.35rem 0.5rem; text-align: left; }}
th {{ background: #f4f4f4; }}
@media print {{
  body {{ margin: 0.5rem; }}
  h1 {{ page-break-after: avoid; }}
  table {{ page-break-inside: auto; }}
  tr {{ page-break-inside: avoid; }}
}}
</style>
</head>
<body>
<h1>{_esc(title)}</h1>
<p>{_esc(__title__)} · {_esc(__author__)} · {_esc(__school__)}</p>
<p>{_esc(__site__)} · {_esc(__email__)}</p>
{head_meta}
<p><b>{_esc(t("cli_level"))}:</b> {stats["level"]} ({_esc(str(stats["level_name"]))}), {stats["xp"]} XP</p>
<p><b>{_esc(t("cli_solved"))}:</b> {stats["solved"]} {_esc(t("of"))} {stats["total_tasks"]}</p>
<p><b>{_esc(t("cli_time_spent"))}:</b> {_esc(format_time_spent(cast(int, stats["time_spent_seconds"])))}</p>
<h2>{_esc(t("cli_report_title"))}</h2>
<table>
<thead><tr><th>#</th><th>{_esc(t("cli_lessons_count"))}</th><th>✓</th><th></th></tr></thead>
<tbody>{"".join(rows)}</tbody>
</table>
<h2>{_esc(t("cli_tasks_count"))}</h2>
<table>
<thead><tr><th>#</th><th>{_esc(t("cli_tasks_count"))}</th><th></th><th></th></tr></thead>
<tbody>{"".join(task_rows)}</tbody>
</table>
{work_section}
<p><small>{_esc(t("cli_certificate_html_print"))}</small></p>
</body>
</html>
"""
