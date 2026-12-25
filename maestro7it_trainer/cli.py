"""Командная строка тренажёра Maestro7IT Code Coach.

Команды:

* ``maestro7it-trainer``            — запустить тренажёр;
* ``maestro7it-trainer --stats``    — показать прогресс в терминале;
* ``maestro7it-trainer --report``   — подробный отчёт по урокам (для преподавателя);
* ``maestro7it-trainer --class-report ./exports`` — сводка по нескольким
  файлам ``progress.json`` (класс, кружок);
* ``maestro7it-trainer --lessons``  — показать программу курса;
* ``maestro7it-trainer --next``     — следующая задача для решения;
* ``maestro7it-trainer --daily-goal 5`` — дневная цель (задач в день);
* ``maestro7it-trainer --reset``    — сбросить прогресс;
* ``maestro7it-trainer --themes``   — список тем оформления;
* ``maestro7it-trainer --packages`` — psutil/pynvml и команды pip для этого Python;
* ``maestro7it-trainer --theme ocean`` — запуск с выбранной темой;
* ``maestro7it-trainer --theme-mode system`` — тема следует за ОС;
* ``maestro7it-trainer --theme-mode schedule --theme-schedule 20:00-08:00``
  — тёмная тема ночью по своему расписанию;
* ``maestro7it-trainer --language en`` — язык интерфейса (ru/en/zh);
* ``maestro7it-trainer --export progress.json``  — сохранить прогресс в файл;
* ``maestro7it-trainer --import progress.json``  — загрузить прогресс из файла;
* ``maestro7it-trainer --import p.json --merge`` — объединить с текущим;
* ``maestro7it-trainer --certificate``            — сертификат о прохождении курса;
* ``maestro7it-trainer --certificate cert.html --name "Имя"`` — сохранить HTML-сертификат.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import List, Optional, Tuple, cast

from . import __author__, __email__, __school__, __site__, __title__, __version__
from .content import CORE_TOTAL_TASKS, LESSONS, TOTAL_TASKS, next_unsolved_task
from .content.localized import lesson_title, task_title
from .difficulty import difficulty_stars
from .i18n import LANGUAGES, set_language, t
from .progress import ProgressStore, format_time_spent
from .reporting import count_open_drafts, tasks_in_progress
from .student_packages import (
    iter_optional_package_status,
    pip_install_command,
    student_python_executable,
)
from .theme_mode import THEME_MODES, parse_schedule
from .themes import (
    DEFAULT_THEME,
    THEMES,
    resolve_theme,
    theme_description,
    theme_title,
)


def _print_lessons() -> None:
    print(f"{__title__} — {t('cli_course_program')}")
    print(f"{t('cli_author')}: {__author__} · {__school__}")
    print(f"{t('cli_site')}: {__site__} · {t('cli_email')}: {__email__}")
    print(f"{t('cli_lessons_count')}: {len(LESSONS)}, {t('cli_tasks_count')}: {TOTAL_TASKS}\n")
    for index, lesson in enumerate(LESSONS, start=1):
        tasks = len(lesson["tasks"])
        xp = sum(task["xp"] for task in lesson["tasks"])
        print(f"{index:2}. {lesson_title(lesson)} ({tasks} {t('cli_tasks_count')}, {xp} XP)")


def _print_stats(store: ProgressStore) -> None:
    from .achievements import (
        ACHIEVEMENTS_BY_ID,
        ACHIEVEMENTS_TOTAL,
        achievement_description,
        achievement_title,
    )

    stats = store.stats()
    print(f"{__title__} — {t('cli_progress')}")
    print(f"{t('cli_author')}: {__author__} · {__school__}")
    print(f"{t('cli_site')}: {__site__} · {t('cli_email')}: {__email__}\n")
    print(f"{t('cli_level')}:      {stats['level']} ({stats['level_name']})")
    print(f"{t('xp')}:           {stats['xp']}")
    nxt = stats["next_level"]
    if nxt is None:
        print(t("cli_max_level"))
    else:
        nxt_tuple = cast(Tuple[str, int, int], nxt)
        print(f"{t('cli_next')}:    {t('cli_next_through', name=nxt_tuple[0], xp=nxt_tuple[2])}")
    print(
        f"{t('cli_solved')}:       {stats['solved']} {t('of')} {stats['total_tasks']} {t('cli_tasks_count')}"
    )
    print(
        f"{t('cli_streak')}:        {stats['streak']} {t('cli_days_short')} ({t('best_streak')}: {stats['best_streak']})"
    )
    if stats["last_solved_date"]:
        print(f"{t('cli_last_solution')}: {stats['last_solved_date']}")
    print(f"{t('cli_time_spent')}: {format_time_spent(cast(int, stats['time_spent_seconds']))}")

    # Достижения: открытые — с значками, закрытые — условием
    progress = store.load()
    print(f"\n{t('cli_achievements')}:   {stats['achievements']} {t('of')} {ACHIEVEMENTS_TOTAL}")
    for achievement in ACHIEVEMENTS_BY_ID.values():
        if achievement["id"] in progress.achievements:
            print(f"  {achievement['icon']} {achievement_title(achievement)} — {t('cli_opened')}")
        else:
            print(f"  · {achievement_description(achievement)}")


def _print_support() -> None:
    """Контакты автора: сайт, почта и ссылки из профиля (как в README)."""
    from .extra_screens import AUTHOR_LINKS

    print(f"{__title__} — {t('cli_support_header')}")
    print(f"{t('cli_support_site')}: https://school-maestro7it.ru/")
    print(f"{t('cli_support_email')}: maksimqwe42@mail.ru")
    for name, url in AUTHOR_LINKS:
        print(f"{name}: {url}")
    print()
    print(t("support_title"))


def _print_themes(store: ProgressStore) -> None:
    current = resolve_theme(store.load_theme()) or DEFAULT_THEME
    print(f"{__title__} — {t('cli_themes_title')}\n")
    for theme in THEMES:
        mark = "*" if theme["id"] == current else " "
        print(
            f" {mark} {theme_title(theme['id']):<12} {theme['id']:<12} "
            f"{theme_description(theme['id'])}"
        )
    print(t("cli_select_theme"))
    print(t("cli_select_theme_tui"))


def _print_packages() -> None:
    python = student_python_executable()
    print(f"{__title__} — {t('cli_packages_title')}\n")
    print(t("cli_packages_python", python=python))
    for pkg, installed in iter_optional_package_status():
        status = t("cli_packages_installed") if installed else t("cli_packages_missing")
        print(f"  {pkg.module:<10} {status}")
        if not installed:
            print(f"             {pip_install_command(pkg.module)}")
    print()
    print(t("cli_packages_footer", python=python))


def _print_report(store: ProgressStore) -> None:
    """Отчёт для преподавателя: детализация по каждому уроку и задаче."""
    from .content import lesson_solved_count, lesson_unlocked

    progress = store.load()
    solved_ids = list(progress.solved.keys())

    print(f"{__title__} — {t('cli_report_title')}")
    print(f"{t('cli_author')}: {__author__} · {__school__}")
    print(f"{t('cli_site')}: {__site__} · {t('cli_email')}: {__email__}\n")

    stats = store.stats()
    print(f"{t('cli_level')}:    {stats['level']} ({stats['level_name']}), {stats['xp']} XP")
    print(
        f"{t('cli_solved')}:     {stats['solved']} {t('of')} {stats['total_tasks']} {t('cli_tasks_count')}"
    )
    print(
        f"{t('cli_streak')}:      {stats['streak']} {t('cli_days_short')} ({t('best_streak')}: {stats['best_streak']})"
    )
    print(f"{t('cli_week_activity')}: {stats['solved_last_week']}")
    print(f"{t('cli_time_spent')}: {format_time_spent(cast(int, stats['time_spent_seconds']))}")
    if progress.first_run_date:
        print(f"{t('cli_begin')}:     {progress.first_run_date}")
    if progress.last_solved_date:
        print(f"{t('cli_activity')}: {progress.last_solved_date}")
    print()

    for index, lesson in enumerate(LESSONS):
        total = len(lesson["tasks"])
        solved = lesson_solved_count(lesson, solved_ids)
        unlocked = lesson_unlocked(lesson, index, solved_ids)
        status = (
            "✔"
            if solved == total
            else (t("cli_report_status_open") if unlocked else t("cli_report_status_locked"))
        )
        print(
            t(
                "cli_report_lesson",
                n=f"{index + 1:2}",
                title=lesson_title(lesson),
                solved=solved,
                total=total,
                status=status,
            )
        )

        for task_index, task in enumerate(lesson["tasks"]):
            attempts = progress.attempts.get(task["id"], 0)
            if task["id"] in solved_ids:
                mark = "  ✓"
                first = progress.solved.get(task["id"], "")
                note = t("cli_report_solved_at", date=first)
                if attempts <= 1:
                    note += t("cli_report_first_try")
            else:
                mark = "  ·"
                note = (
                    t("cli_report_attempts", n=attempts)
                    if attempts
                    else t("cli_report_not_started")
                )
                if task["id"] in progress.drafts:
                    note += t("cli_report_draft")
            print(
                f"{mark} {t('cli_report_task', n=task_index + 1, title=task_title(task), note=note)}"
            )
        print()

    in_progress = tasks_in_progress(progress)
    print(t("cli_report_work_header"))
    if not in_progress:
        print(t("cli_report_work_empty"))
        return

    for row in in_progress:
        task = LESSONS[row.lesson_index]["tasks"][row.task_index]
        flags: List[str] = []
        if row.has_draft:
            flags.append(t("cli_report_flag_draft"))
        if row.attempts:
            flags.append(t("cli_report_attempts", n=row.attempts))
        detail = ", ".join(flags) if flags else t("cli_report_not_started")
        print(
            t(
                "cli_report_work_line",
                lesson=row.lesson_index + 1,
                task=row.task_index + 1,
                title=task_title(task),
                detail=detail,
            )
        )


def _print_class_report(directory: str) -> int:
    """Сводная таблица по каталогу с progress.json (по одному файлу на ученика)."""
    root = Path(directory)
    if not root.is_dir():
        print(t("cli_class_report_not_dir", path=directory), file=sys.stderr)
        return 2

    files = sorted(p for p in root.glob("*.json") if p.is_file())
    if not files:
        print(t("cli_class_report_no_files", path=directory), file=sys.stderr)
        return 2

    print(f"{__title__} — {t('cli_class_report_title')}")
    print(f"{t('cli_class_report_dir')}: {root.resolve()}\n")
    print(t("cli_class_report_columns"))

    for path in files:
        store = ProgressStore(path=str(path))
        progress = store.load()
        stats = store.stats()
        drafts = count_open_drafts(progress)
        pending = len(tasks_in_progress(progress))
        label = progress.student_label or progress.student_name or path.stem
        print(
            t(
                "cli_class_report_row",
                label=label,
                solved=stats["solved"],
                total=stats["total_tasks"],
                drafts=drafts,
                pending=pending,
                xp=stats["xp"],
            )
        )
    return 0


def _handle_certificate(store: ProgressStore, args: argparse.Namespace) -> int:
    """Сертификат о прохождении: показать или сохранить в файл."""
    return _issue_certificate(store, args)


def _issue_certificate(store: ProgressStore, args: argparse.Namespace) -> int:
    """Общая логика сертификата: проверка курса, вывод, сохранение."""
    from .certificate import course_completed, issue_certificate

    progress = store.load()
    if not course_completed(progress):
        from .content import BONUS_TASK_IDS

        core_solved = sum(1 for tid in progress.solved if tid not in BONUS_TASK_IDS)
        remaining = CORE_TOTAL_TASKS - core_solved
        print(t("cli_certificate_not_ready"), file=sys.stderr)
        print(
            t(
                "cli_certificate_remaining",
                solved=core_solved,
                total=CORE_TOTAL_TASKS,
                remaining=remaining,
            ),
            file=sys.stderr,
        )
        return 1
    # Имя запоминаем в прогрессе — сертификаты и отчёты будут с ним
    if args.name:
        progress.student_name = args.name.strip()
        try:
            store.save(progress)
        except OSError:
            pass
    try:
        result = issue_certificate(store, name=args.name, save_as=args.certificate)
    except OSError as exc:
        print(t("cli_write_failed", path=args.certificate, error=exc), file=sys.stderr)
        return 2
    if args.certificate == "-":
        print(result.text)
    elif result.saved_path and result.html:
        print(t("cli_certificate_html_saved", path=result.saved_path))
        print(t("cli_certificate_html_print"))
    elif result.saved_path:
        print(t("cli_certificate_txt_saved", path=result.saved_path))
    return 0


def build_parser() -> argparse.ArgumentParser:
    # Help-строки берутся из i18n в момент вызова: main() применяет язык
    # до создания парсера, поэтому --help уже локализован.
    parser = argparse.ArgumentParser(
        prog="maestro7it-trainer",
        description=(
            f"{__title__} — {t('cli_help_desc')}.\n{t('cli_author')}: {__author__} · {__school__}"
        ),
    )
    parser.add_argument("--version", action="version", version=f"{__title__} {__version__}")
    parser.add_argument(
        "--stats",
        action="store_true",
        help=t("cli_help_stats"),
    )
    parser.add_argument(
        "--report",
        action="store_true",
        help=t("cli_help_report"),
    )
    parser.add_argument(
        "--report-format",
        choices=("text", "html"),
        default="text",
        help=t("cli_help_report_format"),
    )
    parser.add_argument(
        "--report-output",
        metavar=t("cli_help_metavar_file"),
        help=t("cli_help_report_output"),
    )
    parser.add_argument(
        "--class-report",
        metavar="DIR",
        help=t("cli_help_class_report"),
    )
    parser.add_argument(
        "--export",
        metavar=t("cli_help_metavar_file"),
        help=t("cli_help_export"),
    )
    parser.add_argument(
        "--export-bundle",
        metavar=t("cli_help_metavar_dir"),
        help=t("cli_help_export_bundle"),
    )
    parser.add_argument(
        "--import",
        metavar=t("cli_help_metavar_file"),
        dest="import_file",
        help=t("cli_help_import"),
    )
    parser.add_argument(
        "--import-bundle",
        metavar=t("cli_help_metavar_dir"),
        dest="import_bundle",
        help=t("cli_help_import_bundle"),
    )
    parser.add_argument(
        "--merge",
        action="store_true",
        help=t("cli_help_merge"),
    )
    parser.add_argument(
        "--certificate",
        nargs="?",
        const="-",
        metavar=t("cli_help_metavar_file"),
        help=t("cli_help_certificate"),
    )
    parser.add_argument(
        "--name",
        metavar=t("cli_help_metavar_name"),
        help=t("cli_help_name"),
    )
    parser.add_argument(
        "--lessons",
        action="store_true",
        help=t("cli_help_lessons"),
    )
    parser.add_argument(
        "--next",
        action="store_true",
        dest="next_task",
        help=t("cli_help_next"),
    )
    parser.add_argument(
        "--support",
        action="store_true",
        help=t("cli_help_support"),
    )
    parser.add_argument(
        "--daily-goal",
        metavar="N",
        type=int,
        help=t("cli_help_daily_goal"),
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help=t("cli_help_reset"),
    )
    parser.add_argument(
        "--themes",
        action="store_true",
        help=t("cli_help_themes"),
    )
    parser.add_argument(
        "--packages",
        action="store_true",
        help=t("cli_help_packages"),
    )
    parser.add_argument(
        "--theme",
        metavar=t("cli_help_metavar_name"),
        help=t("cli_help_theme"),
    )
    parser.add_argument(
        "--theme-mode",
        metavar=t("cli_help_metavar_mode"),
        choices=THEME_MODES,
        help=t("cli_help_theme_mode"),
    )
    parser.add_argument(
        "--theme-schedule",
        metavar=t("cli_help_metavar_time"),
        help=t("cli_help_theme_schedule"),
    )
    parser.add_argument(
        "--language",
        metavar=t("cli_help_metavar_code"),
        choices=list(LANGUAGES.keys()),
        help=t("cli_help_language"),
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help=t("cli_help_no_color"),
    )
    parser.add_argument(
        "--no-update-check",
        action="store_true",
        help=t("cli_help_no_update_check"),
    )
    parser.add_argument(
        "--exam",
        action="store_true",
        help=t("cli_help_exam"),
    )
    parser.add_argument(
        "--success-bell",
        action="store_true",
        help=t("cli_help_success_bell"),
    )
    parser.add_argument(
        "--libraries",
        action="store_true",
        help=t("cli_help_libraries"),
    )
    parser.add_argument(
        "--radio",
        action="store_true",
        help=t("cli_help_radio"),
    )
    parser.add_argument(
        "--libraries-export",
        nargs="?",
        const="-",
        metavar=t("cli_help_metavar_file"),
        help=t("cli_help_libraries_export"),
    )
    parser.add_argument(
        "--student-label",
        metavar=t("cli_help_metavar_name"),
        help=t("cli_help_student_label"),
    )
    return parser


def _prescan_language(argv: Optional[List[str]]) -> Optional[str]:
    """Язык из argv до argparse: ``--language en`` может стоять после --help.

    argparse обрабатывает аргументы по порядку и печатает help сразу при
    ``--help``, не доходя до ``--language``. Поэтому язык определяется
    заранее — простым сканированием argv (без валидации: её делает argparse).
    """
    if not argv:
        return None
    for index, argument in enumerate(argv):
        if argument == "--language" and index + 1 < len(argv):
            return argv[index + 1]
        if argument.startswith("--language="):
            return argument.split("=", 1)[1]
    return None


def _safe_console_streams(streams: Optional[Tuple[object, ...]] = None) -> None:
    """Не дать CLI упасть с UnicodeEncodeError в консоли Windows (cp1251/cp866).

    В старых кодовых страницах консоли Windows нет символов ✓, ✔, ★, ♥ и
    иероглифов из локализованных строк — ``print()`` бросил бы
    ``UnicodeEncodeError``. Режим ``errors="replace"`` заменяет такие
    символы на ``?`` и не меняет поведение в UTF-8 терминалах (Linux, macOS,
    Windows Terminal, перенаправленный вывод). Строки без ``reconfigure``
    (захват pytest, StringIO) пропускаются.
    """
    targets = (sys.stdout, sys.stderr) if streams is None else streams
    for stream in targets:
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is None:
            continue
        try:
            reconfigure(errors="replace")
        except (OSError, ValueError):
            pass


def _maybe_save_student_label(store: ProgressStore, label: Optional[str]) -> None:
    if not label:
        return
    progress = store.load()
    progress.student_label = label.strip()
    try:
        store.save(progress)
    except OSError:
        pass


def main(argv: Optional[List[str]] = None) -> int:
    _safe_console_streams()
    if argv is None:
        argv = sys.argv[1:]
    store = ProgressStore()
    saved_language: Optional[str] = None
    try:
        saved_language = store.ensure_language()
    except OSError:
        saved_language = None
    # Язык применяем до создания парсера: help-строки argparse локализуются
    # в build_parser(). Приоритет: флаг --language, затем сохранённый выбор
    # (а при первом запуске — автоопределение по локали ОС).
    set_language(_prescan_language(argv) or saved_language)
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.language:
        set_language(args.language)

    try:
        if args.lessons:
            _print_lessons()
            return 0

        if args.daily_goal is not None:
            goal = max(0, int(args.daily_goal))
            try:
                store.save_daily_goal(goal)
            except OSError:
                pass
            if goal:
                print(t("cli_daily_goal_set", goal=goal))
            return 0

        if args.next_task:
            progress = store.load()
            choice = next_unsolved_task(list(progress.solved.keys()))
            if choice is None:
                print(t("cli_course_complete"))
            else:
                lesson_index, task_index = choice
                task = LESSONS[lesson_index]["tasks"][task_index]
                print(f"{__title__} — {t('cli_next_header')}")
                print(
                    t(
                        "cli_next_lesson_task",
                        lesson=lesson_index + 1,
                        task=task_index + 1,
                        title=task_title(task),
                    )
                )
                print(f"{t('xp')}: {difficulty_stars(task)} {task['xp']}")
            return 0

        if args.reset:
            answer = input(t("cli_reset_prompt"))
            if answer.strip().upper() == t("cli_reset_confirm_ru"):
                store.reset()
                print(t("cli_reset_done"))
            else:
                print(t("cli_reset_cancelled"))
            return 0

        if args.libraries:
            from .library_reference import reference_markdown

            print(reference_markdown())
            return 0

        if args.radio:
            from .music import radio_stations_text

            print(radio_stations_text(__title__))
            return 0

        if args.libraries_export is not None:
            from .library_reference import reference_html, reference_markdown

            target = args.libraries_export
            if target == "-":
                print(reference_markdown())
                return 0
            text = reference_html() if target.lower().endswith(".html") else reference_markdown()
            try:
                Path(target).write_text(text, encoding="utf-8")
            except OSError as exc:
                print(t("cli_libraries_export_failed", path=target, error=exc), file=sys.stderr)
                return 2
            print(t("cli_libraries_exported", path=target))
            return 0

        if args.export and args.export_bundle:
            print(t("cli_conflict_export"), file=sys.stderr)
            return 2
        if args.import_file and args.import_bundle:
            print(t("cli_conflict_import"), file=sys.stderr)
            return 2

        if args.export:
            _maybe_save_student_label(store, args.student_label)
            try:
                path = store.export_progress(args.export)
                sidecars = store.copy_export_sidecars(path)
            except OSError as exc:
                print(t("cli_write_failed", path=args.export, error=exc), file=sys.stderr)
                return 2
            stats = store.stats()
            print(t("cli_progress_saved", path=path))
            print(
                t(
                    "cli_progress_saved_stats",
                    level=stats["level"],
                    xp=stats["xp"],
                    solved=stats["solved"],
                )
            )
            if sidecars:
                names = ", ".join(os.path.basename(item) for item in sidecars)
                print(t("cli_export_sidecars", files=names))
            return 0

        if args.export_bundle:
            _maybe_save_student_label(store, args.student_label)
            try:
                _, sidecars = store.export_bundle(args.export_bundle)
            except OSError as exc:
                print(t("cli_write_failed", path=args.export_bundle, error=exc), file=sys.stderr)
                return 2
            bundle_path = os.path.abspath(args.export_bundle)
            stats = store.stats()
            print(t("cli_export_bundle_saved", path=bundle_path))
            print(
                t(
                    "cli_progress_saved_stats",
                    level=stats["level"],
                    xp=stats["xp"],
                    solved=stats["solved"],
                )
            )
            if sidecars:
                names = ", ".join(os.path.basename(item) for item in sidecars)
                print(t("cli_export_sidecars", files=names))
            return 0

        if args.import_file:
            try:
                result = store.import_progress(args.import_file, merge=args.merge)
            except FileNotFoundError:
                print(t("cli_file_not_found", path=args.import_file), file=sys.stderr)
                return 2
            except ValueError as exc:
                print(t("cli_corrupted_export", error=exc), file=sys.stderr)
                return 2
            restored = store.restore_import_sidecars(args.import_file)
            mode = t("cli_progress_merged") if args.merge else t("cli_progress_replaced")
            print(t("cli_progress_imported", mode=mode, solved=result["solved"], xp=result["xp"]))
            if restored:
                names = ", ".join(os.path.basename(item) for item in restored)
                print(t("cli_import_sidecars", files=names))
            return 0

        if args.import_bundle:
            try:
                result, restored = store.import_bundle(args.import_bundle, merge=args.merge)
            except FileNotFoundError:
                print(
                    t("cli_bundle_not_found", path=os.path.abspath(args.import_bundle)),
                    file=sys.stderr,
                )
                return 2
            except ValueError as exc:
                print(t("cli_corrupted_export", error=exc), file=sys.stderr)
                return 2
            mode = t("cli_progress_merged") if args.merge else t("cli_progress_replaced")
            print(t("cli_progress_imported", mode=mode, solved=result["solved"], xp=result["xp"]))
            if restored:
                names = ", ".join(os.path.basename(item) for item in restored)
                print(t("cli_import_sidecars", files=names))
            return 0

        if args.themes:
            _print_themes(store)
            return 0

        if args.packages:
            _print_packages()
            return 0

        if args.support:
            _print_support()
            return 0

        if args.certificate is not None:
            return _handle_certificate(store, args)

        if args.class_report:
            return _print_class_report(args.class_report)

        if args.report:
            if args.report_format == "html":
                from .teacher_report import build_teacher_report_html

                destination = args.report_output or "maestro7it-report.html"
                meta = [
                    f"{t('cli_level')}: {store.stats()['level']}",
                ]
                html_doc = build_teacher_report_html(
                    store,
                    title=t("cli_report_title"),
                    meta_lines=meta,
                )
                try:
                    Path(destination).write_text(html_doc, encoding="utf-8")
                except OSError as exc:
                    print(
                        t("cli_write_failed", path=destination, error=exc),
                        file=sys.stderr,
                    )
                    return 2
                print(t("cli_report_html_saved", path=destination))
            else:
                if args.report_output:
                    print(t("cli_help_report_format"), file=sys.stderr)
                    return 2
                _print_report(store)
            return 0

        if args.stats:
            _print_stats(store)
            return 0

        theme = None
        if args.theme:
            theme = resolve_theme(args.theme)
            if theme is None:
                print(
                    t(
                        "cli_unknown_theme",
                        name=args.theme,
                        themes=", ".join(theme["id"] for theme in THEMES),
                    ),
                    file=sys.stderr,
                )
                return 2
            try:
                store.save_theme(theme)
            except OSError:
                pass

        if args.theme_schedule:
            if parse_schedule(args.theme_schedule) is None:
                print(t("cli_bad_interval", value=args.theme_schedule), file=sys.stderr)
                return 2
            # Явное расписание сохраняется и включает режим schedule
            try:
                store.save_theme_mode("schedule", args.theme_schedule)
            except OSError:
                pass
        if args.theme_mode:
            # Расписание уже сохранено выше (если было); режим сохраняем без него
            try:
                store.save_theme_mode(args.theme_mode)
            except OSError:
                pass

        if args.success_bell:
            try:
                store.set_success_bell(True)
            except OSError:
                pass

        from .terminal_env import interactive_terminal_issue

        term_issue = interactive_terminal_issue()
        if term_issue == "no_tty":
            print(t("cli_terminal_no_tty"), file=sys.stderr)
            return 2
        if term_issue == "bad_term":
            print(
                t("cli_terminal_bad_term", term=os.environ.get("TERM", "")),
                file=sys.stderr,
            )
            return 2

        try:
            from .app import run_app

            run_app(
                store=store,
                theme=theme,
                theme_mode=args.theme_mode,
                theme_schedule=args.theme_schedule,
                no_color=args.no_color,
                language=args.language,
                no_update_check=args.no_update_check,
                exam_mode=args.exam,
            )
        except KeyboardInterrupt:
            print(f"\n{t('cli_goodbye')}")
            return 0
        except Exception as exc:  # последняя линия обороны — понятное сообщение
            print(t("cli_launch_failed", error=exc), file=sys.stderr)
            print(t("cli_launch_advice"), file=sys.stderr)
            return 1
    except BrokenPipeError:
        # Вывод обрезан получателем (например, | head) — выходим тихо
        try:
            devnull = os.open(os.devnull, os.O_WRONLY)
            try:
                os.dup2(devnull, sys.stdout.fileno())
            finally:
                os.close(devnull)
        except (OSError, ValueError, AttributeError):
            pass
        return 0
    except KeyboardInterrupt:
        print(f"\n{t('cli_interrupted')}")
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
