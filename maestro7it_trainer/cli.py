"""Командная строка тренажёра Maestro7IT Code Coach.

Команды:

* ``maestro7it-trainer``            — запустить тренажёр;
* ``maestro7it-trainer --stats``    — показать прогресс в терминале;
* ``maestro7it-trainer --lessons``  — показать программу курса;
* ``maestro7it-trainer --reset``    — сбросить прогресс.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import argparse
import os
import sys
from typing import List, Optional

from . import __author__, __email__, __school__, __site__, __title__, __version__
from .content import LESSONS, TOTAL_TASKS
from .progress import ProgressStore


def _print_lessons() -> None:
    print(f"{__title__} — программа курса «Python с нуля»")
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
        print(f"Следующий:    «{nxt[0]}» через {nxt[2]} XP")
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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="maestro7it-trainer",
        description=(
            f"{__title__} — интерактивный тренажёр Python в терминале.\n"
            f"Автор: {__author__} · {__school__}"
        ),
    )
    parser.add_argument(
        "--version", action="version", version=f"{__title__} {__version__}"
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="показать прогресс и выйти (без запуска интерфейса)",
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

        if args.stats:
            _print_stats(store)
            return 0

        try:
            from .app import run_app

            run_app(store=store)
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
