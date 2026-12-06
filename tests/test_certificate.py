"""Тесты сертификата о прохождении курса.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import json
import os
import tempfile
import unittest

from maestro7it_trainer.certificate import (
    certificate_html,
    certificate_text,
    course_completed,
    issue_certificate,
)
from maestro7it_trainer.content import LESSONS, TOTAL_TASKS
from maestro7it_trainer.progress import Progress, ProgressStore


def _fill_store(tmpdir: str) -> ProgressStore:
    """Создать хранилище с решёнными всеми задачами курса."""
    store = ProgressStore(os.path.join(tmpdir, "progress.json"))
    progress = Progress(first_run_date="2026-01-10", student_name="Аня")
    for lesson in LESSONS:
        for task in lesson["tasks"]:
            progress.solved[task["id"]] = "2026-02-01"
            progress.attempts[task["id"]] = 2
    store.save(progress)
    return store


class TestCourseCompleted(unittest.TestCase):
    """Проверка условия полного прохождения курса."""

    def test_empty_progress_not_completed(self) -> None:
        self.assertFalse(course_completed(Progress()))

    def test_full_progress_completed(self) -> None:
        progress = Progress()
        for lesson in LESSONS:
            for task in lesson["tasks"]:
                progress.solved[task["id"]] = "2026-02-01"
        self.assertTrue(course_completed(progress))

    def test_partial_progress_not_completed(self) -> None:
        progress = Progress()
        first_task = LESSONS[0]["tasks"][0]["id"]
        progress.solved[first_task] = "2026-02-01"
        self.assertFalse(course_completed(progress))


class TestCertificateText(unittest.TestCase):
    """Текстовый сертификат: имя, факт решения, статистика."""

    def test_contains_student_name(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            text = certificate_text(store, name="Максим")
        self.assertIn("Максим", text)
        self.assertIn("СЕРТИФИКАТ", text)

    def test_contains_totals(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            text = certificate_text(store)
        self.assertIn(f"{TOTAL_TASKS}", text)
        self.assertIn(f"решено: {TOTAL_TASKS}", text)

    def test_name_from_progress(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            text = certificate_text(store)
        self.assertIn("Аня", text)


class TestCertificateHtml(unittest.TestCase):
    """HTML-сертификат: структура и экранирование имени."""

    def test_html_structure(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            html = certificate_html(store, name="Оля")
        self.assertIn("<!DOCTYPE html>", html)
        self.assertIn("Оля", html)
        self.assertIn("СЕРТИФИКАТ", html)

    def test_html_escapes_name(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            html = certificate_html(store, name='<script>"x"</script>')
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)


class TestIssueCertificate(unittest.TestCase):
    """Выдача сертификата: терминал, сохранение .txt и .html."""

    def test_issue_to_terminal(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            result = issue_certificate(store, name="Тест")
        self.assertIsNone(result.saved_path)
        self.assertIn("Тест", result.text)

    def test_save_txt(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            path = os.path.join(tmpdir, "cert.txt")
            result = issue_certificate(store, save_as=path)
            self.assertEqual(result.saved_path, path)
            with open(path, encoding="utf-8") as fh:
                content = fh.read()
            self.assertIn("СЕРТИФИКАТ", content)

    def test_save_html(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            path = os.path.join(tmpdir, "cert.html")
            result = issue_certificate(store, name="Борис", save_as=path)
            self.assertEqual(result.saved_path, path)
            self.assertIsNotNone(result.html)
            with open(path, encoding="utf-8") as fh:
                content = fh.read()
            self.assertIn("<!DOCTYPE html>", content)
            self.assertIn("Борис", content)

    def test_save_html_creates_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = _fill_store(tmpdir)
            path = os.path.join(tmpdir, "sub", "dir", "cert.html")
            result = issue_certificate(store, save_as=path)
            self.assertEqual(result.saved_path, path)
            self.assertTrue(os.path.isfile(path))


class TestStudentNameStorage(unittest.TestCase):
    """Имя ученика хранится в прогрессе и переносится экспортом."""

    def test_student_name_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = ProgressStore(os.path.join(tmpdir, "progress.json"))
            progress = store.load()
            progress.student_name = "Мария"
            store.save(progress)
            self.assertEqual(store.load().student_name, "Мария")

    def test_student_name_export_import(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = ProgressStore(os.path.join(tmpdir, "a.json"))
            progress = store.load()
            progress.student_name = "Мария"
            store.save(progress)
            export_path = os.path.join(tmpdir, "export.json")
            store.export_progress(export_path)
            other = ProgressStore(os.path.join(tmpdir, "b.json"))
            other.import_progress(export_path)
            self.assertEqual(other.load().student_name, "Мария")

    def test_merge_keeps_existing_name(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            source = ProgressStore(os.path.join(tmpdir, "s.json"))
            progress = source.load()
            progress.student_name = "Импортированное"
            source.save(progress)
            export_path = os.path.join(tmpdir, "export.json")
            source.export_progress(export_path)
            target = ProgressStore(os.path.join(tmpdir, "t.json"))
            progress = target.load()
            progress.student_name = "Текущее"
            target.save(progress)
            target.import_progress(export_path, merge=True)
            self.assertEqual(target.load().student_name, "Текущее")

    def test_export_payload_contains_student_name(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            store = ProgressStore(os.path.join(tmpdir, "a.json"))
            progress = store.load()
            progress.student_name = "Мария"
            store.save(progress)
            export_path = os.path.join(tmpdir, "export.json")
            store.export_progress(export_path)
            with open(export_path, encoding="utf-8") as fh:
                raw = json.load(fh)
            self.assertEqual(raw["data"]["student_name"], "Мария")


if __name__ == "__main__":
    unittest.main()
