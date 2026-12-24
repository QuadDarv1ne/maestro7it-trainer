"""Лимит памяти дочернего процесса на Windows через Job Object.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import subprocess
import sys
from typing import Any, Optional

if sys.platform == "win32":
    import ctypes

    # getattr: у ctypes.windll нет заглушек на не-Windows, а mypy в CI идёт на Linux.
    kernel32 = ctypes.windll.kernel32

    JobObjectExtendedLimitInformation = 9
    JOB_OBJECT_LIMIT_PROCESS_MEMORY = 0x100
    #: Убить все процессы job, когда закрывается последний хэндл job.
    #: Именно это гасит фоновый плеер, если терминал закрыли крестиком.
    JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x2000
    PROCESS_SET_QUOTA = 0x0100
    PROCESS_TERMINATE = 0x0001

    class IO_COUNTERS(ctypes.Structure):
        _fields_ = [
            ("ReadOperationCount", ctypes.c_ulonglong),
            ("WriteOperationCount", ctypes.c_ulonglong),
            ("OtherOperationCount", ctypes.c_ulonglong),
            ("ReadTransferCount", ctypes.c_ulonglong),
            ("WriteTransferCount", ctypes.c_ulonglong),
            ("OtherTransferCount", ctypes.c_ulonglong),
        ]

    class JOBOBJECT_BASIC_LIMIT_INFORMATION(ctypes.Structure):
        _fields_ = [
            ("PerProcessUserTimeLimit", ctypes.c_int64),
            ("PerJobUserTimeLimit", ctypes.c_int64),
            ("LimitFlags", ctypes.c_uint32),
            ("MinimumWorkingSetSize", ctypes.c_size_t),
            ("MaximumWorkingSetSize", ctypes.c_size_t),
            ("ActiveProcessLimit", ctypes.c_uint32),
            ("Affinity", ctypes.c_size_t),
            ("PriorityClass", ctypes.c_uint32),
            ("SchedulingClass", ctypes.c_uint32),
        ]

    class JOBOBJECT_EXTENDED_LIMIT_INFORMATION(ctypes.Structure):
        _fields_ = [
            ("BasicLimitInformation", JOBOBJECT_BASIC_LIMIT_INFORMATION),
            ("IoInfo", IO_COUNTERS),
            ("ProcessMemoryLimit", ctypes.c_size_t),
            ("JobMemoryLimit", ctypes.c_size_t),
            ("PeakProcessMemoryUsed", ctypes.c_size_t),
            ("PeakJobMemoryUsed", ctypes.c_size_t),
        ]


_JOB_HANDLE: Optional[int] = None


def _job_handle(mem_bytes: int) -> Optional[int]:
    """Создать (один раз) job object с лимитом памяти процесса."""
    global _JOB_HANDLE
    if sys.platform != "win32":
        return None
    if _JOB_HANDLE is not None:
        return _JOB_HANDLE
    job = kernel32.CreateJobObjectW(None, None)
    if not job:
        return None
    info = JOBOBJECT_EXTENDED_LIMIT_INFORMATION()
    info.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_PROCESS_MEMORY
    info.ProcessMemoryLimit = mem_bytes
    if not kernel32.SetInformationJobObject(
        job,
        JobObjectExtendedLimitInformation,
        ctypes.byref(info),
        ctypes.sizeof(info),
    ):
        kernel32.CloseHandle(job)
        return None
    _JOB_HANDLE = job
    return job


def assign_current_process_to_job(mem_bytes: int) -> bool:
    """Привязать текущий процесс к job (дочерние Python наследуют лимит)."""
    if sys.platform != "win32":
        return False
    job = _job_handle(mem_bytes)
    if not job:
        return False
    current = kernel32.GetCurrentProcess()
    if kernel32.AssignProcessToJobObject(job, current):
        return True
    # Уже в другом job (часть CI/IDE) — не ломаем запуск.
    return False


def subprocess_run_with_memory_limit(
    mem_bytes: int,
    *args: Any,
    **kwargs: Any,
) -> subprocess.CompletedProcess[str]:
    """``subprocess.run`` с попыткой включить лимит памяти на Windows."""
    assign_current_process_to_job(mem_bytes)
    return subprocess.run(*args, **kwargs)


_MUSIC_JOB_HANDLE: Optional[int] = None


def music_job_handle() -> Optional[int]:
    """Job object с флагом KILL_ON_JOB_CLOSE для фонового плеера.

    Когда процесс тренажёра завершается (в том числе при закрытии окна
    терминала), ОС закрывает хэндл job — и все процессы внутри него
    получают SIGKILL. Так радио не остаётся играть сиротой.
    """
    global _MUSIC_JOB_HANDLE
    if sys.platform != "win32":
        return None
    if _MUSIC_JOB_HANDLE is not None:
        return _MUSIC_JOB_HANDLE
    job = kernel32.CreateJobObjectW(None, None)
    if not job:
        return None
    info = JOBOBJECT_EXTENDED_LIMIT_INFORMATION()
    info.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    if not kernel32.SetInformationJobObject(
        job,
        JobObjectExtendedLimitInformation,
        ctypes.byref(info),
        ctypes.sizeof(info),
    ):
        kernel32.CloseHandle(job)
        return None
    _MUSIC_JOB_HANDLE = job
    return job


def assign_pid_to_music_job(pid: int) -> bool:
    """Привязать уже запущенный процесс плеера к job с KILL_ON_JOB_CLOSE."""
    if sys.platform != "win32" or pid <= 0:
        return False
    job = music_job_handle()
    if not job:
        return False
    access = PROCESS_SET_QUOTA | PROCESS_TERMINATE
    handle = kernel32.OpenProcess(access, False, pid)
    if not handle:
        return False
    try:
        return bool(kernel32.AssignProcessToJobObject(job, handle))
    except OSError:
        return False
    finally:
        kernel32.CloseHandle(handle)


__all__ = [
    "assign_current_process_to_job",
    "assign_pid_to_music_job",
    "music_job_handle",
    "subprocess_run_with_memory_limit",
]
