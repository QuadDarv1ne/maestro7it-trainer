"""Тесты модуля проверки кода (checker)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer import checker
from maestro7it_trainer.checker import (
    _same_output,
    _traceback_line,
    check_func_task,
    check_io_task,
    format_stderr_for_student,
    pip_install_command,
    run_snippet,
    syntax_error,
)


def test_syntax_error_before_run():
    assert syntax_error("print('ok')\n") is None
    problem = syntax_error("def f(\n")
    assert problem is not None
    line, message = problem
    assert line >= 1
    assert message


def test_same_output_tolerates_whitespace():
    assert _same_output("привет\n", "привет\n\n")
    assert _same_output("привет  \nмир", "привет\nмир\n")
    assert not _same_output("привет\nмир\n", "приветмир\n")


def test_same_output_tolerates_float_format():
    assert _same_output("10.0\n", "10\n")
    assert _same_output("4.50\n", "4.5\n")
    assert not _same_output("10.0\n", "11\n")


def test_io_task_right_and_wrong():
    task = {
        "kind": "io",
        "code": "n = int(input())\nprint(n * 2)\n",
        "tests": [
            {"stdin": "2\n", "stdout": "4\n"},
            {"stdin": "10\n", "stdout": "20\n"},
        ],
    }
    assert check_io_task(task).ok

    wrong = dict(task, code="n = int(input())\nprint(n)\n")
    result = check_io_task(wrong)
    assert not result.ok
    assert len(result.cases) == 2


def test_io_task_runtime_error():
    task = {
        "kind": "io",
        "code": "1 / 0\n",
        "tests": [{"stdout": "ok\n"}],
    }
    result = check_io_task(task)
    assert not result.ok
    assert "ZeroDivisionError" in result.cases[0].error
    assert result.cases[0].line == 1


def test_traceback_line_ignores_ansi_color_codes():
    stderr = (
        "Traceback (most recent call last):\n"
        '  File \x1b[35m"<string>\x1b[0m", line \x1b[1;32m2\x1b[0m, in <module>\n'
    )
    assert _traceback_line(stderr, 5) == 2


def test_io_error_points_at_student_line():
    task = {
        "kind": "io",
        "code": "x = 1\n1 / 0\n",
        "tests": [{"stdout": ""}],
    }
    result = check_io_task(task)
    assert result.cases[0].line == 2


def test_func_error_points_at_student_line():
    task = {
        "kind": "func",
        "target": "boom",
        "code": "def boom():\n    return 1 / 0\n",
        "tests": [{"args": [], "expected": 1}],
    }
    result = check_func_task(task)
    assert not result.ok
    assert result.cases[0].line == 2


def test_func_task_missing_target():
    task = {
        "kind": "func",
        "code": "x = 1\n",
        "target": "greet",
        "tests": [{"args": ["Мир"], "expected": "Привет"}],
    }
    result = check_func_task(task)
    assert not result.ok
    assert "greet" in (result.error or "")


def test_func_task_wrong_result_shows_got_expected():
    task = {
        "kind": "func",
        "code": "def square(x):\n    return x + 1\n",
        "target": "square",
        "tests": [{"args": [3], "expected": 9}],
    }
    result = check_func_task(task)
    assert not result.ok
    assert result.cases[0].got == "4"
    assert result.cases[0].expected == "9"


def test_func_task_float_tolerance():
    task = {
        "kind": "func",
        "code": "def avg(a, b):\n    return (a + b) / 2\n",
        "target": "avg",
        "tests": [{"args": [4, 7], "expected": 5.5}],
    }
    assert check_func_task(task).ok


def test_func_task_timeout(monkeypatch):
    monkeypatch.setattr(checker, "TIME_LIMIT", 1)
    task = {
        "kind": "func",
        "code": "def f(x):\n    while True:\n        x = x\n",
        "target": "f",
        "tests": [{"args": [1], "expected": 1}],
    }
    result = check_func_task(task)
    assert not result.ok
    assert "лимит" in (result.error or "")


def test_func_task_oop_construct_method():
    task = {
        "kind": "func",
        "code": (
            "class Rect:\n"
            "    def __init__(self, w, h):\n"
            "        self.w = w\n"
            "        self.h = h\n"
            "\n"
            "    def area(self):\n"
            "        return self.w * self.h\n"
        ),
        "target": "Rect",
        "tests": [
            {"construct": [3, 4], "method": "area", "args": [], "expected": 12},
        ],
    }
    assert check_func_task(task).ok


def test_func_task_stringify():
    task = {
        "kind": "func",
        "code": (
            "class Point:\n"
            "    def __init__(self, x, y):\n"
            "        self.x, self.y = x, y\n"
            "\n"
            "    def __str__(self):\n"
            '        return f"({self.x}, {self.y})"\n'
        ),
        "target": "Point",
        "tests": [{"construct": [1, 2], "stringify": True, "expected": "(1, 2)"}],
    }
    assert check_func_task(task).ok


def test_run_snippet():
    result = run_snippet('print("ок")')
    assert result.returncode == 0
    assert result.stdout.strip() == "ок"

    result = run_snippet("print('ждём'); import time; time.sleep(30)")
    assert result.timed_out


def test_format_stderr_adds_pip_hint_on_missing_module():
    stderr = (
        "Traceback (most recent call last):\n"
        '  File "<string>", line 1, in <module>\n'
        "ModuleNotFoundError: No module named 'psutil'\n"
    )
    text = format_stderr_for_student(stderr)
    assert "ModuleNotFoundError" in text
    assert "psutil" in text
    assert "pip install" in text
    assert pip_install_command("psutil").endswith("[monitoring]")


def test_pip_install_command_maps_pynvml_to_gpu_extra():
    assert pip_install_command("pynvml").endswith("[gpu]")


def test_format_stderr_plain_for_other_errors():
    stderr = "ValueError: bad\n"
    assert format_stderr_for_student(stderr) == "ValueError: bad"


def test_student_process_can_import_installed_packages():
    """Без python -I видны пакеты из site-packages того же интерпретатора."""
    result = run_snippet("import sys\nprint(sys.flags.isolated)\n")
    assert result.returncode == 0
    assert result.stdout.strip() == "0"
    result = run_snippet("import json\nprint(json.dumps({'ok': True}))\n")
    assert result.returncode == 0
    assert "true" in result.stdout.lower()
