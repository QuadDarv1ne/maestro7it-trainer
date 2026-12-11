"""Запуск и проверка кода ученика в изолированных процессах.

Два вида проверки задач:

* ``io``   — задачам подаётся ввод (stdin), сравнивается вывод (stdout);
* ``func`` — ученик реализует функцию или класс, тесты вызывают её
  в отдельном процессе и сравнивают возвращаемое значение.

Код ученика всегда запускается в отдельном процессе с лимитом времени,
поэтому зависший код не блокирует интерфейс. Каталог запуска — временный,
чтобы не подхватить случайный локальный модуль. Установленные пакеты
(site-packages и ``pip install --user``) импортируются как обычно:
``import psutil``.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from .i18n import t

#: Лимит времени на один запуск кода ученика, секунд.
TIME_LIMIT = 6

#: Лимит памяти дочернего процесса на Unix (байт виртуальной памяти). На
#: Windows не применяется — там нет простого аналога ``RLIMIT_AS``.
_CHILD_MEM_BYTES = 256 * 1024 * 1024

#: Маркер строки с результатами автотестов (для проверки ``func``).
RESULT_MARKER = "M7RES:"


@dataclass
class CaseResult:
    """Итог одного тест-кейса."""

    name: str
    ok: bool
    got: str = ""
    expected: str = ""
    error: Optional[str] = None
    #: Номер строки в коде ученика (1-based), если его удалось извлечь.
    line: Optional[int] = None


@dataclass
class RunResult:
    """Результат простого запуска кода (кнопка "Запустить")."""

    stdout: str
    stderr: str
    returncode: int
    timed_out: bool


@dataclass
class CheckResult:
    """Итог проверки задачи."""

    ok: bool
    cases: List[CaseResult] = field(default_factory=list)
    kind: str = "io"
    error: Optional[str] = None
    #: Строка кода ученика при ошибке загрузки или запуска (1-based).
    line: Optional[int] = None


def _run_python(code: str, stdin_text: str = "") -> RunResult:
    """Запустить код ученика в отдельном процессе.

    Флаг ``-X utf8`` включает UTF-8 для ввода-вывода. Изолированный режим
    ``-I`` не используется: иначе недоступны пакеты, установленные через pip
    (psutil и другие). Рабочий каталог — временная папка.
    """
    workdir = tempfile.mkdtemp(prefix="m7t_run_")
    run_kw: dict[str, Any] = {}
    if sys.platform != "win32":
        run_kw["preexec_fn"] = _limit_child_resources
        run_kw["start_new_session"] = True
    try:
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", code],
            input=stdin_text,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=TIME_LIMIT,
            cwd=workdir,
            env=_student_run_env(),
            **run_kw,
        )
        return RunResult(proc.stdout, proc.stderr, proc.returncode, False)
    except subprocess.TimeoutExpired as exc:
        stdout = (
            exc.stdout
            if isinstance(exc.stdout, str)
            else (exc.stdout or b"").decode("utf-8", "replace")
        )
        stderr = (
            exc.stderr
            if isinstance(exc.stderr, str)
            else (exc.stderr or b"").decode("utf-8", "replace")
        )
        return RunResult(stdout, stderr, -1, True)
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def _normalize(text: str) -> List[str]:
    """Нормализовать вывод: без хвостовых пробелов и пустых строк в конце."""
    lines = [line.rstrip() for line in text.strip("\n").splitlines()]
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def _same_output(a: str, b: str) -> bool:
    """Сравнить вывод с допуском по пробелам и точности дробных чисел."""
    lines_a, lines_b = _normalize(a), _normalize(b)
    if len(lines_a) != len(lines_b):
        return False
    for la, lb in zip(lines_a, lines_b):
        if la == lb:
            continue
        # Дробные числа сравниваем с допуском: 4.50 == 4.5
        try:
            if abs(float(la) - float(lb)) <= 1e-9:
                continue
        except ValueError:
            pass
        return False
    return True


def _code_line_count(code: str) -> int:
    """Число строк кода так, как их нумерует интерпретатор."""
    if not code:
        return 0
    return code.count("\n") + (0 if code.endswith("\n") else 1)


_ANSI_ESCAPE = re.compile(r"\x1b(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])")
_TRACE_LINE = re.compile(r'File "<string>", line (\d+)')


def _strip_ansi(text: str) -> str:
    return _ANSI_ESCAPE.sub("", text)


def _student_run_env() -> dict[str, str]:
    """Окружение дочернего Python: без ANSI в трассировках, UTF-8 через -X utf8."""
    env = os.environ.copy()
    env["PYTHON_COLORS"] = "0"
    env["NO_COLOR"] = "1"
    env.setdefault("PYTHONUTF8", "1")
    if sys.platform != "win32":
        # Минимальные SSH-сессии без LANG часто ломают кириллицу в print/input.
        env.setdefault("LANG", "C.UTF-8")
        env.setdefault("LC_ALL", "C.UTF-8")
    return env


def _limit_child_resources() -> None:
    """Сузить ресурсы в дочернем процессе (только Unix, до exec интерпретатора)."""
    if sys.platform == "win32":
        return
    try:
        import resource

        limit = (_CHILD_MEM_BYTES, _CHILD_MEM_BYTES)
        if sys.platform == "darwin":
            # macOS надёжнее ограничивает сегмент данных, чем RLIMIT_AS.
            resource.setrlimit(resource.RLIMIT_DATA, limit)
        else:
            resource.setrlimit(resource.RLIMIT_AS, limit)
    except (OSError, ValueError, AttributeError):
        pass


def _traceback_line(stderr: str, user_lines: int) -> Optional[int]:
    """Последняя строка трассировки, попадающая в код ученика."""
    if user_lines <= 0:
        return None
    found: Optional[int] = None
    for match in _TRACE_LINE.finditer(_strip_ansi(stderr or "")):
        number = int(match.group(1))
        if 1 <= number <= user_lines:
            found = number
    return found


def _short_error(stderr: str, limit: int = 6) -> str:
    """Последние строки трассировки ошибки — для показа ученику."""
    plain = _strip_ansi(stderr or "")
    lines = [line for line in plain.strip().splitlines() if line.strip()]
    tail = lines[-limit:]
    return "\n".join(tail)


#: Известные модули → extra для pip (остальные ставятся по имени пакета).
_PIP_EXTRA_BY_MODULE: dict[str, str] = {
    "psutil": "maestro7it-trainer[monitoring]",
}

_MISSING_MODULE_RE = re.compile(
    r"ModuleNotFoundError: No module named ['\"]([^'\"]+)['\"]"
)


def student_python_executable() -> str:
    """Интерпретатор, в котором выполняется код ученика."""
    return sys.executable


def pip_install_command(top_level_module: str) -> str:
    """Команда pip для установки модуля в тот же Python, что и тренажёр."""
    extra = _PIP_EXTRA_BY_MODULE.get(top_level_module)
    package = extra if extra is not None else top_level_module
    return f'"{sys.executable}" -m pip install {package}'


def _import_install_hint(stderr: str) -> Optional[str]:
    """Подсказка pip, если в трассировке есть ModuleNotFoundError."""
    match = _MISSING_MODULE_RE.search(_strip_ansi(stderr or ""))
    if not match:
        return None
    from .i18n import t

    top = match.group(1).split(".", 1)[0]
    return t(
        "checker_pip_install_hint",
        module=top,
        command=pip_install_command(top),
    )


def format_stderr_for_student(stderr: str) -> str:
    """Трассировка для ученика; при отсутствии модуля добавляет подсказку pip."""
    body = _short_error(stderr)
    hint = _import_install_hint(stderr)
    if hint:
        return f"{body}\n\n{hint}" if body else hint
    return body


# --------------------------------------------------------------------- func
HARNESS = """
# ==== Maestro7IT Code Coach: автотесты ====
import sys as _m7_sys
import json as _m7_json


def _m7_eq(a, b):
    if isinstance(a, float) or isinstance(b, float):
        try:
            fa, fb = float(a), float(b)
            return abs(fa - fb) <= 1e-6 * max(1.0, abs(fa), abs(fb))
        except (TypeError, ValueError):
            return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_m7_eq(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a.keys()) == set(b.keys()) and all(
            _m7_eq(a[k], b[k]) for k in a
        )
    if isinstance(a, set) and isinstance(b, set):
        return a == b
    return a == b


def _m7_run():
    tests = _m7_json.load(_m7_sys.stdin)
    target = globals().get("__M7_TARGET__")
    if target is None:
        raise NameError("__M7_TARGET__")
    out = []
    for t in tests:
        name = t.get("name") or "#" + str(len(out) + 1)
        entry = {"name": name, "ok": False, "got": None, "expected": None,
                 "error": None}
        out.append(entry)
        try:
            setup = t.get("setup_write")
            if setup is not None:
                with open(setup[0], "w", encoding="utf-8") as _m7_f:
                    _m7_f.write(setup[1])
            construct = t.get("construct")
            if construct is not None:
                obj = target(*construct)
            else:
                obj = None
            if t.get("stringify"):
                got = str(obj)
            elif t.get("method"):
                got = getattr(obj, t["method"])(*t.get("args", []))
            elif obj is not None:
                got = obj
            else:
                got = target(*t.get("args", []))
        except Exception as exc:  # noqa: BLE001 — ученический код
            entry["error"] = type(exc).__name__ + ": " + str(exc)
            _line = None
            _tb = exc.__traceback__
            while _tb is not None:
                if _tb.tb_lineno <= __M7_USER_LINES__:
                    _line = _tb.tb_lineno
                _tb = _tb.tb_next
            entry["line"] = _line
            continue
        entry["got"] = repr(got)
        entry["expected"] = repr(t["expected"])
        entry["ok"] = bool(_m7_eq(got, t["expected"]))
    _m7_sys.stdout.write("M7RES:" + _m7_json.dumps(
        out, ensure_ascii=False) + "\\n")


_m7_run()
"""


def _build_func_script(task: Dict[str, Any]) -> str:
    """Собрать проверочный скрипт: код ученика + автотесты.

    Код ученика идёт первым, затем добавляется шаблон автотестов,
    в котором токен ``__M7_TARGET__`` заменяется именем функции или класса.
    """
    starter = task.get("starter") or ""
    user_code = task.get("code") or starter
    user_lines = _code_line_count(user_code)
    return (
        user_code
        + "\n__M7_USER_LINES__ = "
        + str(user_lines)
        + "\n\n"
        + HARNESS.replace("__M7_TARGET__", task["target"])
    )


def check_func_task(task: Dict[str, Any]) -> CheckResult:
    """Проверить задачу вида ``func`` (функция или класс)."""
    script = _build_func_script(task)
    tests_json = json.dumps(task["tests"], ensure_ascii=False)
    result = _run_python(script, stdin_text=tests_json)

    if result.timed_out:
        return CheckResult(
            ok=False,
            kind="func",
            error=t("checker_timeout_loop", limit=TIME_LIMIT),
        )

    marker_line = None
    for line in result.stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            marker_line = line[len(RESULT_MARKER) :]
            break

    if marker_line is None:
        if "NameError" in result.stderr:
            error = t("checker_name_not_found", name=task["target"])
        elif result.returncode != 0:
            error = t("checker_run_error", error=format_stderr_for_student(result.stderr))
        else:
            error = t("checker_check_failed")
        user_code = task.get("code") or task.get("starter") or ""
        return CheckResult(
            ok=False,
            kind="func",
            error=error,
            line=_traceback_line(result.stderr, _code_line_count(user_code)),
        )

    cases: List[CaseResult] = []
    try:
        raw_cases = json.loads(marker_line)
    except ValueError:
        return CheckResult(ok=False, kind="func", error=t("checker_tests_failed"))
    for raw in raw_cases:
        cases.append(
            CaseResult(
                name=raw["name"],
                ok=bool(raw["ok"]),
                got=raw["got"] if raw["got"] is not None else "",
                expected=raw["expected"] if raw["expected"] is not None else "",
                error=raw.get("error"),
                line=raw.get("line"),
            )
        )
    ok = all(case.ok for case in cases) and bool(cases)
    return CheckResult(ok=ok, cases=cases, kind="func")


def check_io_task(task: Dict[str, Any]) -> CheckResult:
    """Проверить задачу вида ``io`` (ввод/вывод, несколько тест-кейсов)."""
    code = task.get("code") or task.get("starter") or ""
    cases: List[CaseResult] = []
    for index, case in enumerate(task["tests"], start=1):
        stdin_text = case.get("stdin", "")
        expected = case.get("stdout", "")
        name = case.get("name") or t("test_default_name", n=index)
        run = _run_python(code, stdin_text=stdin_text)
        if run.timed_out:
            cases.append(
                CaseResult(
                    name=name,
                    ok=False,
                    error=t("checker_timeout_stuck", limit=TIME_LIMIT),
                )
            )
            continue
        if run.returncode != 0:
            cases.append(
                CaseResult(
                    name=name,
                    ok=False,
                    error=format_stderr_for_student(run.stderr),
                    line=_traceback_line(run.stderr, _code_line_count(code)),
                )
            )
            continue
        ok = _same_output(run.stdout, expected)
        got_lines = "\n".join(_normalize(run.stdout))
        exp_lines = "\n".join(_normalize(expected))
        cases.append(
            CaseResult(
                name=name,
                ok=ok,
                got=got_lines if not ok else exp_lines,
                expected=exp_lines,
            )
        )
    ok = all(case.ok for case in cases) and bool(cases)
    return CheckResult(ok=ok, cases=cases, kind="io")


def check_task(task: Dict[str, Any]) -> CheckResult:
    """Проверить задачу любым способом: по значению поля ``kind``."""
    kind = task.get("kind", "io")
    if kind == "func":
        return check_func_task(task)
    return check_io_task(task)


def run_snippet(code: str, stdin_text: str = "") -> RunResult:
    """Простой запуск кода без проверки (кнопка "Запустить")."""
    return _run_python(code, stdin_text=stdin_text)
