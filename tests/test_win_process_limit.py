"""Лимит памяти дочернего процесса на Windows (Job Object)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.win_process_limit import (
    assign_current_process_to_job,
    assign_pid_to_music_job,
    music_job_handle,
    subprocess_run_with_memory_limit,
)


def test_assign_job_noop_off_windows():
    if sys.platform == "win32":
        return
    assert assign_current_process_to_job(256 * 1024 * 1024) is False


def test_music_job_noop_off_windows():
    if sys.platform == "win32":
        return
    assert music_job_handle() is None
    assert assign_pid_to_music_job(1234) is False


def test_subprocess_run_delegates():
    result = subprocess_run_with_memory_limit(
        256 * 1024 * 1024,
        [sys.executable, "-c", "print(42)"],
        # stdin=DEVNULL: не дублировать stdin pytest (при fd-захвате его
        # дескриптор на Windows может оказаться уже закрытым — OSError).
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "42"
