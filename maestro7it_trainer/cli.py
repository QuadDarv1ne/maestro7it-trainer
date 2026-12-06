"""Командная строка тренажёра Maestro7IT Code Coach.

Команды:

* ``maestro7it-trainer``            — запустить тренажёр;
* ``maestro7it-trainer --stats``    — показать прогресс в терминале;
* ``maestro7it-trainer --report``   — подробный отчёт по урокам (для преподавателя);
* ``maestro7it-trainer --lessons``  — показать программу курса;
* ``maestro7it-trainer --reset``    — сбросить прогресс;
* ``maestro7it-trainer --themes``   — список тем оформления;
* ``maestro7it-trainer --theme ocean`` — запуск с выбранной темой;
* ``maestro7it-trainer --theme-mode system`` — тема следует за ОС;
* ``maestro7it-trainer --theme-mode schedule --theme-schedule 20:00-08:00``
  — тёмная тема ночью по своему расписанию;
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
from typing import List, Optional, Tuple, cast

from . import __author__, __email__, __school__, __site__, __title__, __version__
from .content import LESSONS, TOTAL_TASKS
from .progress import ProgressStore
from .theme_mode import THEME_MODES, parse_schedule
from .themes import DEFAULT_THEME, THEMES, resolve_theme


def _print_lessons() -> None:
    print(f'{__title__} — программа курса "Python с нуля"')
    print(f"Автор: {__author__} · {__school__}")
    print(f"Сайт: {__site__} · Почта: {__email__}")
    print(f"Уроков: {len(LESSONS)}, задач: {TOTAL_TASKS}\n")
    for index, lesson in enumerate(LESSONS, start=1):
        tasks = len(lesson["tasks"])
        xp = sum(task["xp"] for task in lesson["tasks"])
        print(f"{index:2}. {lesson['title']} ({tasks} задачи, {xp} XP)")


def _print_stats(store: ProgressStore) -> None:
    from .achievements import ACHIEVEMENTS_BY_ID, ACHIEVEMENTS_TOTAL

    stats = store.stats()
    print(f"{__title__} — прогресс ученика")
    print(f"Автор: {__author__} · {__school__}")
    print(f"Сайт: {__site__} · Почта: {__email__}\n")
    print(f"Уровень:      {stats['level']} ({stats['level_name']})")
    print(f"XP:           {stats['xp']}")
    nxt = stats["next_level"]
    if nxt is None:
        print("Следующий:    максимальный уровень достигнут")
    else:
        nxt_tuple = cast(Tuple[str, int, int], nxt)
        print(f'Следующий:    "{nxt_tuple[0]}" через {nxt_tuple[2]} XP')
    print(f"Решено:       {stats['solved']} из {stats['total_tasks']} задач")
    print(f"Серия:        {stats['streak']} дн.")
    if stats["last_solved_date"]:
        print(f"Последнее решение: {stats['last_solved_date']}")

    # Достижения: открытые — с значками, закрытые — условием
    progress = store.load()
    print(f"\nДостижения:   {stats['achievements']} из {ACHIEVEMENTS_TOTAL}")
    for achievement in ACHIEVEMENTS_BY_ID.values():
        if achievement["id"] in progress.achievements:
            print(f"  {achievement['icon']} {achievement['title']} — открыто")
        else:
            print(f"  · {achievement['description']}")


def _print_themes(store: ProgressStore) -> None:
    current = resolve_theme(store.load_theme()) or DEFAULT_THEME
    print(f"{__title__} — темы оформления\n")
    for theme in THEMES:
        mark = "*" if theme["id"] == current else " "
        print(f" {mark} {theme['title']:<12} {theme['id']:<12} {theme['description']}")
    print("\nВыбрать: maestro7it-trainer --theme ИМЯ")
    print("Или в тренажёре: Ctrl+T")


def _print_report(store: ProgressStore) -> None:
    """Отчёт для преподавателя: детализация по каждому уроку и задаче."""
    from .content import lesson_solved_count, lesson_unlocked

    progress = store.load()
    solved_ids = list(progress.solved.keys())

    print(f"{__title__} — отчёт о прохождении курса")
    print(f"Автор: {__author__} · {__school__}")
    print(f"Сайт: {__site__} · Почта: {__email__}\n")

    stats = store.stats()
    print(f"Уровень:    {stats['level']} ({stats['level_name']}), {stats['xp']} XP")
    print(f"Решено:     {stats['solved']} из {stats['total_tasks']} задач")
    print(f"Серия:      {stats['streak']} дн.")
    if progress.first_run_date:
        print(f"Начало:     {progress.first_run_date}")
    if progress.last_solved_date:
        print(f"Активность: {progress.last_solved_date}")
    print()

    for index, lesson in enumerate(LESSONS):
        total = len(lesson["tasks"])
        solved = lesson_solved_count(lesson, solved_ids)
        unlocked = lesson_unlocked(lesson, index, solved_ids)
        status = "✔" if solved == total else ("открыт" if unlocked else "заблокирован")
        print(f"Урок {index + 1:2}. {lesson['title']} — {solved}/{total} ({status})")

        for task_index, task in enumerate(lesson["tasks"]):
            attempts = progress.attempts.get(task["id"], 0)
            if task["id"] in solved_ids:
                mark = "  ✓"
                first = progress.solved.get(task["id"], "")
                note = f"решена {first}"
                if attempts <= 1:
                    note += ", с первой попытки"
            else:
                mark = "  ·"
                note = f"попыток: {attempts}" if attempts else "не приступлена"
            print(f"{mark} Задача {task_index + 1}. {task['title']} — {note}")
        print()


def _handle_certificate(store: ProgressStore, args: argparse.Namespace) -> int:
    """Сертификат о прохождении: показать или сохранить в файл."""
    return _issue_certificate(store, args)


def _issue_certificate(store: ProgressStore, args: argparse.Namespace) -> int:
    """Общая логика сертификата: проверка курса, вывод, сохранение."""
    from .certificate import course_completed, issue_certificate

    progress = store.load()
    if not course_completed(progress):
        solved = len(progress.solved)
        remaining = TOTAL_TASKS - solved
        print("Сертификат выдаётся за полное прохождение курса.", file=sys.stderr)
        print(
            f"Решено {solved} из {TOTAL_TASKS} задач — осталось {remaining}. Удачи!",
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
    result = issue_certificate(store, name=args.name, save_as=args.certificate)
    if args.certificate == "-":
        print(result.text)
    elif result.saved_path and result.html:
        print(f"HTML-сертификат сохранён: {result.saved_path}")
        print("Откройте файл в браузере и распечатайте (Ctrl+P).")
    elif result.saved_path:
        print(f"Текстовый сертификат сохранён: {result.saved_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="maestro7it-trainer",
        description=(
            f"{__title__} — интерактивный тренажёр Python в терминале.\n"
            f"Автор: {__author__} · {__school__}"
        ),
    )
    parser.add_argument("--version", action="version", version=f"{__title__} {__version__}")
    parser.add_argument(
        "--stats",
        action="store_true",
        help="показать прогресс и выйти (без запуска интерфейса)",
    )
    parser.add_argument(
        "--report",
        action="store_true",
        help="подробный отчёт о прохождении по каждому уроку (для преподавателя)",
    )
    parser.add_argument(
        "--export",
        metavar="ФАЙЛ",
        help="сохранить прогресс в JSON-файл (перенос между машинами) и выйти",
    )
    parser.add_argument(
        "--import",
        metavar="ФАЙЛ",
        dest="import_file",
        help="загрузить прогресс из файла экспорта (заменяет текущий) и выйти",
    )
    parser.add_argument(
        "--merge",
        action="store_true",
        help="с --import: объединить импортируемый прогресс с текущим",
    )
    parser.add_argument(
        "--certificate",
        nargs="?",
        const="-",
        metavar="ФАЙЛ",
        help=(
            "сертификат о прохождении курса: без значения — показать в терминале, "
            "с ФАЙЛ — сохранить (.html — для печати, иначе текст)"
        ),
    )
    parser.add_argument(
        "--name",
        metavar="ИМЯ",
        help="имя ученика для сертификата (по умолчанию берётся из прогресса)",
    )
    parser.add_argument(
        "--lessons",
        action="store_true",
        help="показать программу курса и выйти",
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="сбросить прогресс (с подтверждением)",
    )
    parser.add_argument(
        "--themes",
        action="store_true",
        help="показать доступные темы оформления и выйти",
    )
    parser.add_argument(
        "--theme",
        metavar="ИМЯ",
        help=(
            "тема оформления для запуска: dark, light, ocean, lime, "
            "blue, orange, violet (или русское название)"
        ),
    )
    parser.add_argument(
        "--theme-mode",
        metavar="РЕЖИМ",
        choices=THEME_MODES,
        help=(
            "режим темы оформления: manual (выбирается вручную), "
            "system (следует за ОС), schedule (тёмная ночью, светлая днём)"
        ),
    )
    parser.add_argument(
        "--theme-schedule",
        metavar="ЧЧ:ММ-ЧЧ:ММ",
        help="интервал тёмной темы для режима schedule (по умолчанию 19:00-07:00)",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="запустить интерфейс без цветов (монохром); иначе NO_COLOR игнорируется",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    store = ProgressStore()

    try:
        if args.lessons:
            _print_lessons()
            return 0

        if args.reset:
            answer = input("Сбросить весь прогресс? Введите ДА для подтверждения: ")
            if answer.strip().upper() == "ДА":
                store.reset()
                print("Прогресс сброшен. Новая охота за XP начинается!")
            else:
                print("Сброс отменён.")
            return 0

        if args.export:
            path = store.export_progress(args.export)
            stats = store.stats()
            print(f"Прогресс сохранён: {path}")
            print(
                f"В файле: уровень {stats['level']}, {stats['xp']} XP, "
                f"решено {stats['solved']} задач."
            )
            return 0

        if args.import_file:
            try:
                result = store.import_progress(args.import_file, merge=args.merge)
            except FileNotFoundError:
                print(f"Файл не найден: {args.import_file}", file=sys.stderr)
                return 2
            except ValueError as exc:
                print(f"Повреждённый файл экспорта: {exc}", file=sys.stderr)
                return 2
            mode = "объединён с текущим" if args.merge else "заменён"
            print(f"Прогресс {mode}: решено {result['solved']} задач, {result['xp']} XP.")
            return 0

        if args.themes:
            _print_themes(store)
            return 0

        if args.certificate is not None:
            return _handle_certificate(store, args)

        if args.report:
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
                    f"Неизвестная тема: {args.theme}. "
                    f"Доступны: {', '.join(t['id'] for t in THEMES)}",
                    file=sys.stderr,
                )
                return 2
            try:
                store.save_theme(theme)
            except OSError:
                pass

        if args.theme_schedule:
            if parse_schedule(args.theme_schedule) is None:
                print(
                    f"Неверный интервал: {args.theme_schedule}. "
                    "Ожидается ЧЧ:ММ-ЧЧ:ММ, например 19:00-07:00.",
                    file=sys.stderr,
                )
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

        try:
            from .app import run_app

            run_app(
                store=store,
                theme=theme,
                theme_mode=args.theme_mode,
                theme_schedule=args.theme_schedule,
                no_color=args.no_color,
            )
        except KeyboardInterrupt:
            print("\nЗанятие завершено. Успехов в решении задач!")
            return 0
        except Exception as exc:  # последняя линия обороны — понятное сообщение
            print(f"Не удалось запустить тренажёр: {exc}", file=sys.stderr)
            print(
                "Проверьте, что терминал поддерживает TUI-интерфейсы "
                "(Windows Terminal, GNOME Terminal, iTerm2 и т. п.).",
                file=sys.stderr,
            )
            return 1
    except BrokenPipeError:
        # Вывод обрезан получателем (например, | head) — выходим тихо
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        return 0
    except KeyboardInterrupt:
        print("\nПрервано пользователем.")
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
