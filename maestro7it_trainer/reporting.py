"""Сводки для преподавателя: задачи в работе, черновики."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

from .content import LESSONS
from .progress import Progress


@dataclass(frozen=True)
class TaskInProgress:
    task_id: str
    lesson_index: int
    task_index: int
    attempts: int
    has_draft: bool


def tasks_in_progress(progress: Progress) -> List[TaskInProgress]:
    """Нерешённые задачи с черновиком и/или хотя бы одной попыткой проверки."""
    rows: List[TaskInProgress] = []
    for lesson_index, lesson in enumerate(LESSONS):
        for task_index, task in enumerate(lesson["tasks"]):
            task_id = task["id"]
            if progress.is_solved(task_id):
                continue
            attempts = int(progress.attempts.get(task_id, 0))
            has_draft = task_id in progress.drafts
            if has_draft or attempts:
                rows.append(
                    TaskInProgress(
                        task_id=task_id,
                        lesson_index=lesson_index,
                        task_index=task_index,
                        attempts=attempts,
                        has_draft=has_draft,
                    )
                )
    return rows


def count_open_drafts(progress: Progress) -> int:
    """Черновики по нерешённым задачам."""
    return sum(1 for tid in progress.drafts if not progress.is_solved(tid))
