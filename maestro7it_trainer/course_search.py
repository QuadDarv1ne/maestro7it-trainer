"""Поиск по курсу: уроки и задачи (локализованные названия и id).

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import List, Optional

from .content import LESSONS
from .content.localized import lesson_intro, lesson_title, task_statement, task_title

_MD_STRIP = re.compile(r"[#*`\[\]_>]+")


def _norm(text: str) -> str:
    return _MD_STRIP.sub(" ", text).casefold()


@dataclass(frozen=True)
class SearchHit:
    """Результат поиска: задача или урок без конкретной задачи."""

    lesson_index: int
    task_index: Optional[int]
    score: int
    label: str


def search_course(query: str, *, limit: int = 40) -> List[SearchHit]:
    """Найти уроки и задачи по фрагменту названия, id или теории."""
    needle = query.strip()
    if not needle:
        return []
    needle_fold = needle.casefold()
    needle_norm = _norm(needle)
    hits: List[SearchHit] = []

    for lesson_index, lesson in enumerate(LESSONS):
        lesson_id = str(lesson["id"])
        title = lesson_title(lesson)
        intro = lesson_intro(lesson)
        title_fold = title.casefold()
        intro_fold = _norm(intro)

        lesson_match = (
            needle_fold == lesson_id.casefold()
            or needle_fold in lesson_id.casefold()
            or needle_fold in title_fold
            or (needle_norm and needle_norm in intro_fold)
        )
        if lesson_match and not any(h.lesson_index == lesson_index and h.task_index is None for h in hits):
            score = 80 if needle_fold in title_fold else 40
            hits.append(
                SearchHit(
                    lesson_index=lesson_index,
                    task_index=None,
                    score=score,
                    label=f"{lesson_index + 1}. {title}",
                )
            )

        for task_index, task in enumerate(lesson["tasks"]):
            task_id = str(task["id"])
            t_title = task_title(task)
            statement = task_statement(task)
            tid_fold = task_id.casefold()
            tt_fold = t_title.casefold()
            st_fold = _norm(statement)

            score = 0
            if needle_fold == tid_fold:
                score = 200
            elif needle_fold in tid_fold:
                score = 150
            elif needle_fold in tt_fold:
                score = 100
            elif needle_norm and needle_norm in st_fold:
                score = 60
            else:
                continue

            hits.append(
                SearchHit(
                    lesson_index=lesson_index,
                    task_index=task_index,
                    score=score,
                    label=(
                        f"{lesson_index + 1}.{task_index + 1} "
                        f"{t_title}  [dim]{task_id}[/]"
                    ),
                )
            )

    hits.sort(key=lambda row: (-row.score, row.lesson_index, row.task_index or -1))
    return hits[:limit]