"""Поиск по курсу."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.course_search import search_course


def test_search_by_task_id():
    hits = search_course("l01t1")
    assert hits
    assert hits[0].task_index == 0
    assert hits[0].lesson_index == 0


def test_search_empty_query():
    assert search_course("") == []
    assert search_course("   ") == []


def test_search_title_fragment():
    hits = search_course("print")
    assert len(hits) >= 1
    assert any(hit.task_index is not None for hit in hits)
