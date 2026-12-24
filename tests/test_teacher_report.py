"""HTML-отчёт преподавателя."""

from __future__ import annotations

from maestro7it_trainer.progress import ProgressStore
from maestro7it_trainer.teacher_report import build_teacher_report_html


def test_teacher_report_html_contains_lessons(tmp_path):
    store = ProgressStore(str(tmp_path / "progress.json"))
    store.save(store.load())
    html_doc = build_teacher_report_html(store, title="Report", meta_lines=[])
    assert "<table>" in html_doc
    assert "lesson" in html_doc.lower() or "урок" in html_doc.lower() or "<td>" in html_doc
    assert "<!DOCTYPE html>" in html_doc
