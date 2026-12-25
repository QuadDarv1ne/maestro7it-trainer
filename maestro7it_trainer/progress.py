"""Модуль прогресса ученика: XP, уровни, серия занятий, статистика.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import threading
import time as _time
from dataclasses import dataclass, field
from datetime import date, time, timedelta
from typing import Dict, List, Optional, Tuple

from .achievements import ACHIEVEMENTS_TOTAL, new_achievements
from .content import TOTAL_TASKS
from .i18n import DEFAULT_LANGUAGE, LANGUAGES, detect_system_language, t
from .theme_mode import DEFAULT_DARK_FROM, DEFAULT_DARK_TO, MODE_MANUAL, parse_schedule

#: Таблица уровней: (порог XP, ключ названия уровня в i18n).
#: В курсе базовые XP за все задачи и бонус за первую попытку;
#: полное core-прохождение (142 задачи, 4270 XP) тоже достигает "Маэстро".
LEVELS: List[Tuple[int, str]] = [
    (0, "level_novice"),
    (100, "level_student"),
    (250, "level_practitioner"),
    (450, "level_coder"),
    (700, "level_engineer"),
    (1000, "level_master"),
    (1400, "level_expert"),
    (1900, "level_guru"),
    (2500, "level_maestro"),
]

#: Бонус XP за задачу, решённую с первой попытки.
FIRST_TRY_BONUS = 10

#: Максимальная длительность одной сессии задачи, секунд (4 часа).
#: Сессии длиннее считаются артефактом (простой терминала на ночь,
#: сон ОС) и не записываются в статистику времени.
MAX_SESSION_SECONDS = 4 * 3600

#: Потолок суммарного времени в прогрессе (2000 часов). Большие значения
#: остаются от старого бага секундомера и подрезаются при чтении файла.
MAX_TOTAL_SECONDS = 2000 * 3600

#: Максимальное число сообщений ИИ-чата для одной задачи.
MAX_AI_CHAT_MESSAGES = 20


def clamp_time_spent(seconds: int) -> tuple[int, bool]:
    """Вернуть (секунды, нужно_ли_перезаписать_файл)."""
    value = int(seconds)
    if value < 0:
        return 0, True
    if value > MAX_TOTAL_SECONDS:
        return MAX_TOTAL_SECONDS, True
    return value, False


def level_for_xp(xp: int) -> Tuple[int, str]:
    """Вернуть (номер уровня, локализованное название уровня) для XP."""
    level = 1
    key = LEVELS[0][1]
    for i, (threshold, level_key) in enumerate(LEVELS, start=1):
        if xp >= threshold:
            level, key = i, level_key
    return level, t(key)


def level_key_for_xp(xp: int) -> str:
    """Ключ названия уровня (для сравнения при повышении уровня)."""
    key = LEVELS[0][1]
    for threshold, level_key in LEVELS:
        if xp >= threshold:
            key = level_key
    return key


def next_level_progress(xp: int) -> Optional[Tuple[str, int, int]]:
    """Вернуть (локализованное название следующего уровня, порог, сколько XP не хватает).

    Если все уровни пройдены, вернуть ``None``.
    """
    for threshold, key in LEVELS:
        if xp < threshold:
            return t(key), threshold, threshold - xp
    return None


def ensure_private_dir(directory: str) -> None:
    """Создать каталог данных; на Unix — права только для владельца (0700)."""
    if not directory:
        return
    if sys.platform == "win32":
        os.makedirs(directory, exist_ok=True)
    else:
        os.makedirs(directory, mode=0o700, exist_ok=True)


def secure_file_permissions(path: str) -> None:
    """Ограничить чтение/запись файла владельцем (0600) на Unix."""
    if sys.platform == "win32":
        return
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


def default_data_dir() -> str:
    """Каталог хранения прогресса (переопределяется переменной окружения)."""
    override = os.environ.get("M7T_HOME")
    if override:
        return override
    try:
        from platformdirs import user_data_dir

        return user_data_dir("maestro7it-trainer", "Maestro7IT")
    except Exception:  # pragma: no cover — страховка для редких систем
        return os.path.expanduser("~/.maestro7it-trainer")


def format_time_spent(seconds: int) -> str:
    """Человеческое представление времени: "1 ч 23 мин", "5 мин", "42 с"."""
    seconds = max(0, int(seconds))
    if seconds < 60:
        return f"{seconds} {t('cli_time_sec')}"
    minutes = seconds // 60
    if minutes < 60:
        return f"{minutes} {t('cli_time_min')}"
    hours = minutes // 60
    rest = minutes % 60
    if rest:
        return f"{hours} {t('cli_time_hour')} {rest} {t('cli_time_min')}"
    return f"{hours} {t('cli_time_hour')}"


#: Интервалы повторения в днях: 1 → 3 → 7 → 14.
REVIEW_INTERVALS: Tuple[int, ...] = (1, 3, 7, 14)


def schedule_review(progress: Progress, task_id: str, *, first: bool) -> None:
    """Поставить или сдвинуть срок повторения решённой задачи."""
    today = date.today()
    if first or task_id not in progress.reviews:
        step = 0
    else:
        raw = progress.reviews.get(task_id) or {}
        stored_step_raw = raw.get("step", 0)
        try:
            stored_step = int(str(stored_step_raw))
        except (TypeError, ValueError):
            stored_step = 0
        step = min(stored_step + 1, len(REVIEW_INTERVALS) - 1)
    days = REVIEW_INTERVALS[step]
    progress.reviews[task_id] = {
        "due": (today + timedelta(days=days)).isoformat(),
        "step": step,
    }


@dataclass
class Progress:
    """Состояние прогресса, сохраняемое на диск в формате JSON."""

    xp: int = 0
    #: task_id -> дата первого решения (ISO)
    solved: Dict[str, str] = field(default_factory=dict)
    #: task_id -> количество попыток проверки
    attempts: Dict[str, int] = field(default_factory=dict)
    #: achievement_id -> дата открытия (ISO)
    achievements: Dict[str, str] = field(default_factory=dict)
    streak_days: int = 0
    #: Рекорд серии занятий (серия может обнулиться, рекорд — никогда)
    best_streak_days: int = 0
    last_solved_date: Optional[str] = None
    first_run_date: Optional[str] = None
    #: Идентификатор выбранной темы оформления (см. themes.py)
    theme: Optional[str] = None
    #: Режим темы: manual / system / schedule (см. theme_mode.py)
    theme_mode: str = MODE_MANUAL
    #: Интервал тёмной темы для режима schedule: "ЧЧ:ММ-ЧЧ:ММ"
    theme_schedule: Optional[str] = None
    #: Имя ученика для сертификата (заполняется флагом --name)
    student_name: Optional[str] = None
    #: Псевдоним для отчёта класса (без ФИО)
    student_label: Optional[str] = None
    #: Язык интерфейса: ru / en / zh (см. i18n.py)
    language: str = DEFAULT_LANGUAGE
    #: Дневная цель: сколько задач решать в день (0 — выключено)
    daily_goal: int = 0
    #: Суммарное время на задачах, секунд (секундомер задачи)
    time_spent_seconds: int = 0
    #: task_id -> последний код в редакторе (черновик, если отличается от starter)
    drafts: Dict[str, str] = field(default_factory=dict)
    #: Последняя открытая задача (для «продолжить с места»)
    last_task_id: Optional[str] = None
    #: task_id -> {"due": "YYYY-MM-DD", "step": int} — очередь повторения
    reviews: Dict[str, Dict[str, object]] = field(default_factory=dict)
    #: task_id -> список {"role": "user"|"assistant", "content": str}
    ai_chats: Dict[str, List[Dict[str, str]]] = field(default_factory=dict)
    #: Дата последней проверки обновления на PyPI (ISO, локально на машине)
    pypi_check_date: Optional[str] = None
    #: task_id с закладкой (порядок как у ученика)
    bookmarks: List[str] = field(default_factory=list)
    #: Bell после успешной проверки (или ``M7T_BELL=1``)
    success_bell: bool = False
    #: Индекс в curated-пути повторения (см. repetition_path.py)
    repetition_path_index: int = 0
    #: lesson_id -> question_id -> выбранный индекс варианта (микро-квиз)
    lesson_quizzes: Dict[str, Dict[str, int]] = field(default_factory=dict)

    @property
    def theme_schedule_times(self) -> Tuple[time, time]:
        """Интервал тёмной темы; по умолчанию 19:00-07:00."""
        if self.theme_schedule:
            parsed = parse_schedule(self.theme_schedule)
            if parsed:
                return parsed
        return DEFAULT_DARK_FROM, DEFAULT_DARK_TO

    @property
    def level(self) -> int:
        return level_for_xp(self.xp)[0]

    @property
    def level_name(self) -> str:
        return level_for_xp(self.xp)[1]

    def is_solved(self, task_id: str) -> bool:
        return task_id in self.solved

    def solved_today(self) -> int:
        """Сколько задач решено сегодня (по дате первого решения)."""
        today = date.today().isoformat()
        return sum(1 for solved_date in self.solved.values() if solved_date == today)

    def solved_last_days(self, days: int = 7) -> int:
        """Задачи, решённые впервые за последние ``days`` дней (включая сегодня).

        Даты в ``solved`` хранятся в ISO-формате, поэтому сравниваются как строки.
        """
        cutoff = (date.today() - timedelta(days=days - 1)).isoformat()
        return sum(1 for solved_date in self.solved.values() if solved_date >= cutoff)


class ProgressStore:
    """Загрузка и сохранение прогресса в JSON-файл."""

    def __init__(self, path: Optional[str] = None) -> None:
        if path is None:
            path = os.path.join(default_data_dir(), "progress.json")
        self.path = path
        #: Один store могут трогать и основной поток, и воркеры (проверка
        #: обновлений, автосохранение черновиков). Замок не даёт двум
        #: записям идти одновременно.
        self._lock = threading.RLock()

    @property
    def backup_path(self) -> str:
        """Путь резервной копии последней удачной записи."""
        return self.path + ".bak"

    @property
    def corrupt_path(self) -> str:
        """Путь, куда переезжает повреждённый файл (данные не теряем)."""
        return self.path + ".corrupt"

    @staticmethod
    def _load_bookmarks(raw: object) -> List[str]:
        if not isinstance(raw, list):
            return []
        result: List[str] = []
        for item in raw:
            if isinstance(item, str) and item and item not in result:
                result.append(item)
        return result

    @staticmethod
    def _load_lesson_quizzes(raw: object) -> Dict[str, Dict[str, int]]:
        if not isinstance(raw, dict):
            return {}
        result: Dict[str, Dict[str, int]] = {}
        for lesson_id, answers in raw.items():
            if not isinstance(lesson_id, str) or not isinstance(answers, dict):
                continue
            cleaned: Dict[str, int] = {}
            for question_id, choice in answers.items():
                if isinstance(question_id, str) and isinstance(choice, int):
                    cleaned[question_id] = choice
            if cleaned:
                result[lesson_id] = cleaned
        return result

    @staticmethod
    def _load_ai_chats(raw: object) -> Dict[str, List[Dict[str, str]]]:
        """Проверить и подрезать сохранённые диалоги при загрузке."""
        if not isinstance(raw, dict):
            return {}
        result: Dict[str, List[Dict[str, str]]] = {}
        for task_id, messages in raw.items():
            if not isinstance(task_id, str) or not isinstance(messages, list):
                continue
            cleaned: List[Dict[str, str]] = []
            for message in messages[-MAX_AI_CHAT_MESSAGES:]:
                if not isinstance(message, dict):
                    continue
                role = message.get("role")
                content = message.get("content")
                if role in ("user", "assistant") and isinstance(content, str):
                    cleaned.append({"role": role, "content": content})
            if cleaned:
                result[task_id] = cleaned
        return result

    # ------------------------------------------------------------------ I/O
    def _read_raw(self, path: str) -> Optional[dict]:
        """Прочитать JSON-словарь; None если файла нет или он битый."""
        try:
            with open(path, encoding="utf-8") as fh:
                raw = json.load(fh)
        except (OSError, ValueError):
            return None
        return raw if isinstance(raw, dict) else None

    def _quarantine(self, path: str) -> None:
        """Убрать битый файл в сторону, чтобы следующий save его не затёр."""
        try:
            os.replace(path, self.corrupt_path)
        except OSError:
            pass

    def load(self) -> Progress:
        """Прочитать прогресс с диска; при ошибке вернуть свежий.

        Если основной файл повреждён (сбой ОС, антивирус, облачная
        синхронизация), восстанавливаем резервную копию .bak, а битый файл
        сохраняем как .corrupt — иначе прогресс ученика пропадал бы молча.
        """
        with self._lock:
            raw = self._read_raw(self.path)
            if raw is None and os.path.exists(self.path):
                backup = self._read_raw(self.backup_path)
                self._quarantine(self.path)
                if backup is not None:
                    try:
                        self._write_json(self.path, backup)
                    except OSError:
                        pass
                    raw = backup
            if raw is None:
                return Progress()
            try:
                spent, repaired = clamp_time_spent(int(raw.get("time_spent_seconds", 0)))
                progress = Progress(
                    xp=int(raw.get("xp", 0)),
                    solved=dict(raw.get("solved", {})),
                    attempts=dict(raw.get("attempts", {})),
                    achievements=dict(raw.get("achievements", {})),
                    streak_days=int(raw.get("streak_days", 0)),
                    best_streak_days=int(raw.get("best_streak_days", 0)),
                    last_solved_date=raw.get("last_solved_date"),
                    first_run_date=raw.get("first_run_date"),
                    theme=raw.get("theme"),
                    theme_mode=raw.get("theme_mode") or MODE_MANUAL,
                    theme_schedule=raw.get("theme_schedule"),
                    student_name=raw.get("student_name"),
                    student_label=raw.get("student_label"),
                    language=raw.get("language") or DEFAULT_LANGUAGE,
                    daily_goal=int(raw.get("daily_goal", 0)),
                    time_spent_seconds=spent,
                    drafts=dict(raw.get("drafts", {})),
                    last_task_id=raw.get("last_task_id"),
                    reviews=dict(raw.get("reviews", {})),
                    ai_chats=self._load_ai_chats(raw.get("ai_chats", {})),
                    pypi_check_date=raw.get("pypi_check_date"),
                    bookmarks=self._load_bookmarks(raw.get("bookmarks")),
                    success_bell=bool(raw.get("success_bell", False)),
                    repetition_path_index=int(raw.get("repetition_path_index", 0)),
                    lesson_quizzes=self._load_lesson_quizzes(raw.get("lesson_quizzes", {})),
                )
            except (ValueError, TypeError):
                return Progress()
            if repaired:
                try:
                    self.save(progress)
                except OSError:
                    pass
            return progress

    def add_time_spent(self, seconds: int) -> None:
        """Добавить секунды, проведённые на текущей задаче (секундомер).

        Сессии длиннее MAX_SESSION_SECONDS отбрасываются: терминал мог
        простоять открытым на ночь (сон ОС, зависание) — такое время
        искажает статистику до абсурдных значений.
        """
        if seconds <= 0 or seconds > MAX_SESSION_SECONDS:
            return
        progress = self.load()
        progress.time_spent_seconds += int(seconds)
        self.save(progress)

    def save(self, progress: Progress) -> None:
        """Записать прогресс на диск (каталог создаётся при необходимости)."""
        directory = os.path.dirname(self.path)
        if directory:
            ensure_private_dir(directory)
        payload = {
            "xp": progress.xp,
            "solved": progress.solved,
            "attempts": progress.attempts,
            "achievements": progress.achievements,
            "streak_days": progress.streak_days,
            "best_streak_days": progress.best_streak_days,
            "last_solved_date": progress.last_solved_date,
            "first_run_date": progress.first_run_date,
            "theme": progress.theme,
            "theme_mode": progress.theme_mode,
            "theme_schedule": progress.theme_schedule,
            "student_name": progress.student_name,
            "student_label": progress.student_label,
            "language": progress.language,
            "daily_goal": progress.daily_goal,
            "time_spent_seconds": progress.time_spent_seconds,
            "drafts": progress.drafts,
            "last_task_id": progress.last_task_id,
            "reviews": progress.reviews,
            "ai_chats": progress.ai_chats,
            "pypi_check_date": progress.pypi_check_date,
            "bookmarks": list(progress.bookmarks),
            "success_bell": progress.success_bell,
            "repetition_path_index": progress.repetition_path_index,
            "lesson_quizzes": progress.lesson_quizzes,
        }
        with self._lock:
            self._write_json(self.path, payload)
        secure_file_permissions(self.path)

    def _write_json(self, path: str, payload: dict) -> None:
        """Атомарная запись: уникальный .tmp + fsync + replace с повтором.

        Прежнее фиксированное имя ".tmp" ломалось при одновременной записи
        из двух потоков (проверка обновлений и сохранение решения): файл
        превращался в битый JSON, и прогресс сбрасывался в ноль.
        """
        directory = os.path.dirname(path) or "."
        ensure_private_dir(directory)
        fd, tmp_path = tempfile.mkstemp(prefix=".progress-", suffix=".tmp", dir=directory)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                json.dump(payload, fh, ensure_ascii=False, indent=2)
                fh.flush()
                os.fsync(fh.fileno())
            self._replace_with_retry(tmp_path, path)
            # Резервная копия актуального состояния: если основной файл
            # потом повредят (антивирус, сбой ОС), восстановим его.
            try:
                shutil.copyfile(path, self.backup_path)
            except OSError:
                pass
        finally:
            if os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except OSError:
                    pass

    @staticmethod
    def _replace_with_retry(tmp_path: str, path: str, attempts: int = 5) -> None:
        """os.replace с повтором: антивирус и индексация держат файл."""
        for attempt in range(attempts):
            try:
                os.replace(tmp_path, path)
                return
            except OSError:
                if attempt >= attempts - 1:
                    raise
                _time.sleep(0.02 * (attempt + 1))

    def reset(self) -> None:
        """Полностью сбросить прогресс."""
        for path in (self.path, self.backup_path, self.corrupt_path):
            try:
                os.remove(path)
            except OSError:
                pass

    def set_success_bell(self, enabled: bool) -> None:
        progress = self.load()
        progress.success_bell = bool(enabled)
        self.save(progress)

    def is_bookmarked(self, task_id: str) -> bool:
        return task_id in self.load().bookmarks

    def toggle_bookmark(self, task_id: str) -> bool:
        """Переключить закладку; вернуть новое состояние (в закладках или нет)."""
        progress = self.load()
        if task_id in progress.bookmarks:
            progress.bookmarks = [tid for tid in progress.bookmarks if tid != task_id]
            added = False
        else:
            progress.bookmarks = [*progress.bookmarks, task_id]
            added = True
        self.save(progress)
        return added

    def mark_pypi_checked(self) -> None:
        """Запомнить дату проверки обновления (не чаще раза в сутки)."""
        today = date.today().isoformat()
        progress = self.load()
        if progress.pypi_check_date == today:
            return
        progress.pypi_check_date = today
        try:
            self.save(progress)
        except OSError:
            pass

    # ---------------------------------------------------- экспорт/импорт
    #: Локальные настройки рядом с ``progress.json``, копируемые при ``--export``.
    _EXPORT_SIDECARS: Tuple[str, ...] = ("music.json", "ai_config.json")
    #: Имя файла прогресса внутри каталога ``--export-bundle``.
    BUNDLE_PROGRESS_FILENAME: str = "progress.export.json"
    BUNDLE_README_FILENAME: str = "README-transfer.txt"

    @staticmethod
    def _sidecar_prefix(export_or_import_path: str) -> Tuple[str, str]:
        """Каталог и имя (без расширения) JSON-файла экспорта/импорта."""
        path_abs = os.path.abspath(export_or_import_path)
        directory = os.path.dirname(path_abs) or os.getcwd()
        stem = os.path.splitext(os.path.basename(path_abs))[0]
        return directory, stem

    def copy_export_sidecars(self, export_destination: str) -> List[str]:
        """Скопировать ``music.json`` / ``ai_config.json`` к файлу экспорта.

        Имя: ``<stem экспорта>.music.json`` в том же каталоге, что и экспорт.
        Отсутствующие файлы пропускаются без ошибки.
        """
        data_dir = os.path.dirname(os.path.abspath(self.path))
        dest_dir, stem = self._sidecar_prefix(export_destination)
        copied: List[str] = []
        for name in self._EXPORT_SIDECARS:
            source = os.path.join(data_dir, name)
            if not os.path.isfile(source):
                continue
            target = os.path.join(dest_dir, f"{stem}.{name}")
            try:
                shutil.copy2(source, target)
                secure_file_permissions(target)
                copied.append(target)
            except OSError:
                continue
        return copied

    def restore_import_sidecars(self, import_source: str) -> List[str]:
        """Восстановить sidecar-файлы из каталога импорта в каталог данных.

        Ищет ``<имя_экспорта>.music.json`` и ``<имя_экспорта>.ai_config.json``
        рядом с ``import_source`` и копирует в каталог ``progress.json``.
        """
        data_dir = os.path.dirname(os.path.abspath(self.path))
        if data_dir:
            ensure_private_dir(data_dir)
        src_dir, stem = self._sidecar_prefix(import_source)
        restored: List[str] = []
        for name in self._EXPORT_SIDECARS:
            source = os.path.join(src_dir, f"{stem}.{name}")
            if not os.path.isfile(source):
                continue
            target = os.path.join(data_dir, name)
            try:
                shutil.copy2(source, target)
                secure_file_permissions(target)
                restored.append(target)
            except OSError:
                continue
        return restored

    def export_bundle(self, directory: str) -> Tuple[str, List[str]]:
        """Экспорт в каталог: ``progress.export.json`` и sidecar-файлы без префикса."""
        bundle_dir = os.path.abspath(directory)
        ensure_private_dir(bundle_dir)
        main_path = os.path.join(bundle_dir, self.BUNDLE_PROGRESS_FILENAME)
        self.export_progress(main_path)
        data_dir = os.path.dirname(os.path.abspath(self.path))
        copied: List[str] = []
        for name in self._EXPORT_SIDECARS:
            source = os.path.join(data_dir, name)
            if not os.path.isfile(source):
                continue
            target = os.path.join(bundle_dir, name)
            try:
                shutil.copy2(source, target)
                secure_file_permissions(target)
                copied.append(target)
            except OSError:
                continue
        readme_path = os.path.join(bundle_dir, self.BUNDLE_README_FILENAME)
        try:
            with open(readme_path, "w", encoding="utf-8") as fh:
                fh.write(t("bundle_readme"))
            secure_file_permissions(readme_path)
        except OSError:
            pass
        return main_path, copied

    def import_bundle(
        self, directory: str, merge: bool = False
    ) -> Tuple[Dict[str, int], List[str]]:
        """Импорт из каталога ``--export-bundle``."""
        bundle_dir = os.path.abspath(directory)
        main_path = os.path.join(bundle_dir, self.BUNDLE_PROGRESS_FILENAME)
        if not os.path.isfile(main_path):
            raise FileNotFoundError(main_path)
        result = self.import_progress(main_path, merge=merge)
        data_dir = os.path.dirname(os.path.abspath(self.path))
        if data_dir:
            ensure_private_dir(data_dir)
        restored: List[str] = []
        for name in self._EXPORT_SIDECARS:
            source = os.path.join(bundle_dir, name)
            if not os.path.isfile(source):
                continue
            target = os.path.join(data_dir, name)
            try:
                shutil.copy2(source, target)
                secure_file_permissions(target)
                restored.append(target)
            except OSError:
                continue
        return result, restored

    def export_progress(self, destination: str) -> str:
        """Экспортировать прогресс в JSON-файл (перенос между машинами).

        Возвращает путь к созданному файлу. Поднимает OSError при
        невозможности записи.
        """
        progress = self.load()
        directory = os.path.dirname(destination)
        if directory:
            ensure_private_dir(directory)
        payload = {
            "format": "maestro7it-trainer-progress",
            "version": 1,
            "exported": date.today().isoformat(),
            "data": {
                "xp": progress.xp,
                "solved": progress.solved,
                "attempts": progress.attempts,
                "achievements": progress.achievements,
                "streak_days": progress.streak_days,
                "best_streak_days": progress.best_streak_days,
                "last_solved_date": progress.last_solved_date,
                "first_run_date": progress.first_run_date,
                "theme": progress.theme,
                "theme_mode": progress.theme_mode,
                "theme_schedule": progress.theme_schedule,
                "student_name": progress.student_name,
                "student_label": progress.student_label,
                "language": progress.language,
                "daily_goal": progress.daily_goal,
                "time_spent_seconds": progress.time_spent_seconds,
                "drafts": progress.drafts,
                "last_task_id": progress.last_task_id,
                "reviews": progress.reviews,
                "ai_chats": progress.ai_chats,
                "bookmarks": list(progress.bookmarks),
                "success_bell": progress.success_bell,
                "repetition_path_index": progress.repetition_path_index,
                "lesson_quizzes": progress.lesson_quizzes,
            },
        }
        with open(destination, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=2)
        secure_file_permissions(destination)
        return destination

    def import_progress(self, source: str, merge: bool = False) -> Dict[str, int]:
        """Импортировать прогресс из JSON-файла экспорта.

        ``merge=True`` — объединить с текущим прогрессом (решённые задачи
        и попытки объединяются, XP и серия берутся максимальные).
        По умолчанию текущий прогресс заменяется импортированным.

        Возвращает {"solved": ..., "xp": ...} после импорта.
        Поднимает FileNotFoundError / ValueError при повреждённом файле.
        """
        with open(source, encoding="utf-8") as fh:
            raw = json.load(fh)
        data = raw.get("data") if isinstance(raw, dict) else None
        if not isinstance(data, dict):
            raise ValueError(t("import_not_export"))

        imported = Progress(
            xp=int(data.get("xp", 0)),
            solved=dict(data.get("solved", {})),
            attempts=dict(data.get("attempts", {})),
            achievements=dict(data.get("achievements", {})),
            streak_days=int(data.get("streak_days", 0)),
            best_streak_days=int(data.get("best_streak_days", 0)),
            last_solved_date=data.get("last_solved_date"),
            first_run_date=data.get("first_run_date"),
            theme=data.get("theme"),
            theme_mode=data.get("theme_mode") or MODE_MANUAL,
            theme_schedule=data.get("theme_schedule"),
            student_name=data.get("student_name"),
            student_label=data.get("student_label"),
            language=data.get("language") or DEFAULT_LANGUAGE,
            daily_goal=int(data.get("daily_goal", 0)),
            time_spent_seconds=int(data.get("time_spent_seconds", 0)),
            drafts=dict(data.get("drafts", {})),
            last_task_id=data.get("last_task_id"),
            reviews=dict(data.get("reviews", {})),
            ai_chats=self._load_ai_chats(data.get("ai_chats", {})),
            bookmarks=self._load_bookmarks(data.get("bookmarks")),
            success_bell=bool(data.get("success_bell", False)),
            repetition_path_index=int(data.get("repetition_path_index", 0)),
            lesson_quizzes=self._load_lesson_quizzes(data.get("lesson_quizzes", {})),
        )
        if merge:
            current = self.load()
            for task_id, solved_date in imported.solved.items():
                current.solved.setdefault(task_id, solved_date)
            for task_id, count in imported.attempts.items():
                current.attempts[task_id] = max(current.attempts.get(task_id, 0), count)
            for achievement_id, opened in imported.achievements.items():
                current.achievements.setdefault(achievement_id, opened)
            # Имя ученика: приоритет у явно указанного в текущем прогрессе
            if imported.student_name and not current.student_name:
                current.student_name = imported.student_name
            if imported.student_label and not current.student_label:
                current.student_label = imported.student_label
            # Язык интерфейса: переносим, если текущий не задан явно
            if imported.language in LANGUAGES and current.language == DEFAULT_LANGUAGE:
                current.language = imported.language
            # Дневная цель: переносим, если у текущего не задана
            if imported.daily_goal and not current.daily_goal:
                current.daily_goal = imported.daily_goal
            current.xp = max(current.xp, imported.xp)
            current.streak_days = max(current.streak_days, imported.streak_days)
            current.best_streak_days = max(current.best_streak_days, imported.best_streak_days)
            # Время на задачах суммируется (обе машины тратили время честно)
            current.time_spent_seconds = current.time_spent_seconds + imported.time_spent_seconds
            for task_id, draft in imported.drafts.items():
                current.drafts.setdefault(task_id, draft)
            if imported.last_task_id:
                current.last_task_id = imported.last_task_id
            for task_id, review in imported.reviews.items():
                current.reviews.setdefault(task_id, review)
            for task_id, messages in imported.ai_chats.items():
                current.ai_chats.setdefault(task_id, messages)
            for task_id in imported.bookmarks:
                if task_id not in current.bookmarks:
                    current.bookmarks.append(task_id)
            current.success_bell = current.success_bell or imported.success_bell
            current.repetition_path_index = max(
                current.repetition_path_index,
                imported.repetition_path_index,
            )
            for lesson_id, answers in imported.lesson_quizzes.items():
                if not isinstance(answers, dict):
                    continue
                bucket = current.lesson_quizzes.setdefault(lesson_id, {})
                for qid, choice in answers.items():
                    if isinstance(qid, str) and isinstance(choice, int):
                        bucket.setdefault(qid, choice)
            # Даты: берём самые ранние (начало занятий) и поздние (активность)
            if current.first_run_date and imported.first_run_date:
                current.first_run_date = min(current.first_run_date, imported.first_run_date)
            elif imported.first_run_date:
                current.first_run_date = imported.first_run_date
            if current.last_solved_date and imported.last_solved_date:
                current.last_solved_date = max(current.last_solved_date, imported.last_solved_date)
            elif imported.last_solved_date:
                current.last_solved_date = imported.last_solved_date
            self.save(current)
        else:
            self.save(imported)

        progress = self.load()
        return {"solved": len(progress.solved), "xp": progress.xp}

    # --------------------------------------------------------------- тема
    def load_theme(self) -> Optional[str]:
        """Идентификатор сохранённой темы оформления (или None)."""
        return self.load().theme

    def save_theme(self, theme_id: str) -> None:
        """Запомнить выбранную тему оформления."""
        progress = self.load()
        progress.theme = theme_id
        self.save(progress)

    def load_theme_mode(self) -> str:
        """Текущий режим темы: manual / system / schedule."""
        return self.load().theme_mode

    def save_language(self, language: str) -> None:
        """Запомнить язык интерфейса."""
        progress = self.load()
        progress.language = language
        self.save(progress)

    def save_daily_goal(self, goal: int) -> None:
        """Запомнить дневную цель (0 — выключить)."""
        progress = self.load()
        progress.daily_goal = max(0, int(goal))
        self.save(progress)

    def load_daily_goal(self) -> int:
        """Сохранённая дневная цель (0 — выключена)."""
        return self.load().daily_goal

    def task_draft(self, task_id: str) -> Optional[str]:
        """Сохранённый черновик кода задачи или ``None``."""
        return self.load().drafts.get(task_id)

    def record_last_task(self, task_id: str) -> None:
        """Запомнить последнюю открытую задачу."""
        progress = self.load()
        if progress.last_task_id == task_id:
            return
        progress.last_task_id = task_id
        self.save(progress)

    def load_ai_chat(self, task_id: str) -> List[Dict[str, str]]:
        """Вернуть сохранённый чат задачи или пустой список."""
        messages = self.load().ai_chats.get(task_id, [])
        return [dict(message) for message in messages]

    def save_ai_chat(self, task_id: str, messages: List[Dict[str, str]]) -> None:
        """Сохранить последние сообщения чата задачи."""
        cleaned: List[Dict[str, str]] = []
        for message in messages[-MAX_AI_CHAT_MESSAGES:]:
            role = message.get("role")
            content = message.get("content")
            if role in ("user", "assistant") and isinstance(content, str):
                cleaned.append({"role": role, "content": content})
        progress = self.load()
        if cleaned:
            progress.ai_chats[task_id] = cleaned
        else:
            progress.ai_chats.pop(task_id, None)
        self.save(progress)

    def save_lesson_quiz_answer(
        self,
        lesson_id: str,
        question_id: str,
        choice_index: int,
    ) -> None:
        """Запомнить ответ микро-квиза (можно менять повторным выбором)."""
        progress = self.load()
        progress.lesson_quizzes.setdefault(lesson_id, {})[question_id] = int(choice_index)
        self.save(progress)

    def lesson_quiz_choice(
        self,
        lesson_id: str,
        question_id: str,
    ) -> Optional[int]:
        """Индекс выбранного варианта или ``None``."""
        answers = self.load().lesson_quizzes.get(lesson_id, {})
        value = answers.get(question_id)
        return int(value) if isinstance(value, int) else None

    def clear_ai_chat(self, task_id: str) -> None:
        """Удалить сохранённый чат конкретной задачи."""
        progress = self.load()
        if task_id not in progress.ai_chats:
            return
        progress.ai_chats.pop(task_id, None)
        self.save(progress)

    def record_review(self, task_id: str) -> None:
        """Сдвинуть срок повторения после повторной успешной проверки."""
        progress = self.load()
        if not progress.is_solved(task_id):
            return
        schedule_review(progress, task_id, first=False)
        self.save(progress)

    def save_task_draft(self, task_id: str, code: str, starter: str) -> None:
        """Запомнить код редактора; совпадение со starter удаляет черновик."""
        # TextArea иногда отдаёт лишний перевод строки в начале документа.
        if code.startswith("\n") and code[1:] != starter:
            code = code[1:]
        progress = self.load()
        if code == starter:
            progress.drafts.pop(task_id, None)
        else:
            progress.drafts[task_id] = code
        self.save(progress)

    def load_language(self) -> str:
        """Сохранённый язык интерфейса (по умолчанию ru)."""
        language = self.load().language
        return language if language in LANGUAGES else DEFAULT_LANGUAGE

    def ensure_language(self) -> str:
        """Язык интерфейса: сохранённый, а при первом запуске — язык ОС.

        Первый запуск — это отсутствие файла прогресса. Пока ученик сам не
        выбрал язык (меню ``Ctrl+L`` или флаг ``--language``), интерфейс
        автоматически получает язык операционной системы. После первого же
        сохранения прогресса используется сохранённый выбор, а не локаль
        системы, — так язык не «плавает» при смене региона в ОС.
        """
        if os.path.exists(self.path):
            return self.load_language()
        return detect_system_language()

    def save_theme_mode(
        self,
        mode: str,
        schedule: Optional[str] = None,
    ) -> None:
        """Запомнить режим темы; непустое расписание обновляет интервал."""
        progress = self.load()
        progress.theme_mode = mode
        if schedule:
            progress.theme_schedule = schedule
        self.save(progress)

    # ------------------------------------------------------------- проверки
    def record_attempt(self, task_id: str) -> None:
        """Учесть попытку проверки задачи (независимо от результата)."""
        progress = self.load()
        progress.attempts[task_id] = progress.attempts.get(task_id, 0) + 1
        if progress.first_run_date is None:
            progress.first_run_date = date.today().isoformat()
        self.save(progress)

    def solve(self, task_id: str, base_xp: int) -> Dict[str, object]:
        """Зарегистрировать решение задачи.

        Возвращает словарь с информацией о награде:
        ``gained`` — получено XP, ``first_try`` — решено с первой попытки,
        ``level_up`` — название нового уровня (если повышен),
        ``streak`` — текущая серия занятий,
        ``best_streak`` — рекорд серии занятий,
        ``new_record`` — установлен новый рекорд серии,
        ``new_achievements`` — список открытых достижений.
        Повторное решение задачи XP не приносит.
        """
        progress = self.load()
        today = date.today().isoformat()
        if task_id in progress.solved:
            return {
                "gained": 0,
                "first_try": False,
                "level_up": None,
                "streak": progress.streak_days,
                "best_streak": progress.best_streak_days,
                "new_record": False,
                "new_achievements": [],
            }

        first_try = progress.attempts.get(task_id, 0) <= 1
        gained = base_xp + (FIRST_TRY_BONUS if first_try else 0)

        # Серия занятий: решение каждый день продлевает серию,
        # пропуск дня обнуляет её.
        if progress.last_solved_date == today:
            pass
        elif (
            progress.last_solved_date
            and progress.last_solved_date == (date.today() - timedelta(days=1)).isoformat()
        ):
            progress.streak_days += 1
        else:
            progress.streak_days = 1
        progress.last_solved_date = today

        old_level = progress.level_name
        old_best_streak = progress.best_streak_days
        if progress.streak_days > progress.best_streak_days:
            progress.best_streak_days = progress.streak_days
        progress.xp += gained
        progress.solved[task_id] = today
        schedule_review(progress, task_id, first=True)
        new_level = progress.level_name

        # Достижения: оцениваем по обновлённому прогрессу
        unlocked = new_achievements(progress)
        for achievement in unlocked:
            progress.achievements[achievement["id"]] = today
        self.save(progress)

        new_record = progress.best_streak_days > old_best_streak
        return {
            "gained": gained,
            "first_try": first_try,
            "level_up": new_level if new_level != old_level else None,
            "streak": progress.streak_days,
            "best_streak": progress.best_streak_days,
            "new_record": new_record and gained > 0,
            "new_achievements": unlocked,
        }

    def stats(self) -> Dict[str, object]:
        """Краткая сводка для боковой панели и команды ``--stats``."""
        progress = self.load()
        solved_count = len(progress.solved)
        level, level_name = level_for_xp(progress.xp)
        nxt = next_level_progress(progress.xp)
        return {
            "xp": progress.xp,
            "level": level,
            "level_name": level_name,
            "next_level": nxt,
            "solved": solved_count,
            "total_tasks": TOTAL_TASKS,
            "achievements": len(progress.achievements),
            "achievements_total": ACHIEVEMENTS_TOTAL,
            "streak": progress.streak_days,
            "best_streak": progress.best_streak_days,
            "last_solved_date": progress.last_solved_date,
            "first_run_date": progress.first_run_date,
            "solved_today": progress.solved_today(),
            "solved_last_week": progress.solved_last_days(7),
            "daily_goal": progress.daily_goal,
            "time_spent_seconds": progress.time_spent_seconds,
        }
