"""Навигация в UI-тестах: пункт «Продолжить» в начале списка уроков."""


async def open_lesson_from_menu(pilot, *, lesson_offset: int = 0) -> None:
    """Главное меню → урок (0 = первый урок, после «Продолжить»)."""
    # index 0 — «Продолжить»
    for _ in range(lesson_offset + 1):
        await pilot.press("down")
    await pilot.press("enter")


async def open_first_task_from_menu(pilot) -> None:
    """Главное меню → первая задача первого урока."""
    await open_lesson_from_menu(pilot, lesson_offset=0)
    await pilot.press("enter")
