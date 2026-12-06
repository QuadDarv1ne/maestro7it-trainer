"""Мультиязычность интерфейса: русский, английский, китайский.

Язык выбирается флагом ``--language``, в меню ``Ctrl+L`` и хранится
в прогрессе. Переводится интерфейс: меню, статистика, сообщения,
уровни, достижения, сертификат. Содержание уроков (теория и задачи)
пока на русском — перевод контента отдельная задача.

``t(key)`` берёт строку из словаря активного языка; при отсутствии
ключа используется русский, при отсутствии и там — сам ключ.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

from typing import Dict, Optional

#: Поддерживаемые языки: код -> название (в самом языке).
LANGUAGES: Dict[str, str] = {
    "ru": "Русский",
    "en": "English",
    "zh": "中文",
}

#: Язык по умолчанию.
DEFAULT_LANGUAGE = "ru"

# ---------------------------------------------------------------------
# Словари строк интерфейса. Ключи — короткие идентификаторы; значения
# с {placeholders} форматируются в месте вызова.
# ---------------------------------------------------------------------

_STRINGS: Dict[str, Dict[str, str]] = {
    # ------------------------------------------------------------- русский
    "ru": {
        # Заголовки и общие
        "app_subtitle": "Тренажёр Python в вашем терминале",
        "main_menu": "Главное меню",
        "lesson": "Урок",
        "task": "Задача",
        "tasks_word": "задач",
        "locked": "заблокирован",
        "solved_word": "решено",
        # Статистика
        "level": "Уровень",
        "xp": "XP",
        "max_level_reached": "Максимальный уровень достигнут",
        "until_level": 'До "{name}": {xp} XP',
        "streak": "Серия занятий",
        "days": "дн.",
        "solved_tasks_of": "Решено задач",
        "of": "из",
        "achievements_word": "Достижения",
        "theme": "Тема",
        "change_theme_hint": "Ctrl+T — сменить оформление",
        "language": "Язык",
        "change_language_hint": "Ctrl+L — сменить язык",
        "progress_label": "{solved}/{total} задач · {percent}%",
        # Уроки
        "lesson_locked_notify": (
            "Урок заблокирован. Решите хотя бы половину задач предыдущего урока."
        ),
        "lesson_locked_title": "Урок закрыт",
        "lesson_number": "Урок {n}: {title}",
        "lesson_done_in": "решено {solved}/{total}",
        "task_n": "Задача {n}",
        "task_n_of_m": "Задача {n} из {m}",
        "lesson_completed": 'Урок "{title}" полностью пройден!',
        # Задача
        "run": "Запустить",
        "check": "Проверить",
        "hint": "Подсказка",
        "next": "Далее",
        "binding_run": "Запустить",
        "binding_check": "Проверить",
        "binding_hint": "Подсказка",
        "binding_themes": "Тема",
        "binding_back_lessons": "К списку уроков",
        "binding_back_tasks": "К задачам урока",
        "binding_quit": "Выход",
        "binding_achievements": "Достижения",
        "binding_help": "Справка",
        "binding_language": "Язык",
        "binding_cancel": "Отмена",
        "binding_esc": "Назад",
        "running_code": "Запускаю код...",
        "checking_task": "Проверяю задачу... (лимит времени: {limit} с)",
        "program_output": "Вывод программы:",
        "program_no_output": "Программа ничего не вывела.",
        "program_error": "Программа завершилась с ошибкой:",
        "timeout_error": (
            "Превышен лимит времени ({limit} с). Возможно, программа ждёт ввод или зациклилась."
        ),
        "check_failed": "Не удалось проверить задачу",
        "internal_error": "Внутренняя ошибка тренажёра:",
        "got_expected": "получено: {got}, ожидалось: {expected}",
        "task_solved": "Задача решена! +{xp} XP",
        "task_solved_notify": "+{xp} XP · уровень: {level}",
        "task_solved_title": "Задача решена",
        "already_solved": "Верно! Задача уже была решена ранее, XP не начисляются.",
        "task_not_solved": "Задача пока не решена — попробуй ещё раз!",
        "already_solved_note": (
            "Эта задача уже решена.[/] Можно потренироваться ещё раз — "
            "новые XP за повторное решение не начисляются."
        ),
        "first_try_bonus": "Бонус +10 XP за решение с первой попытки.",
        "new_level": "Новый уровень: {level}",
        "achievement_word": "Достижение",
        "hint_prefix": "Подсказка:",
        "no_hint": "К этой задаче подсказки пока нет — перечитайте условие и примеры.",
        "attempts_solved": "✓ решена {date}",
        "attempts_first_try": "· с первой попытки",
        "attempts_count": "· попыток: {n}",
        "attempts_checks": "◐ попыток проверок: {n}",
        "attempts_none": "попыток ещё не было — вперёд!",
        "code_from_file": "Код загружен из файла",
        # Проверка кода (checker)
        "test_default_name": "тест {n}",
        "checker_timeout_loop": (
            "Превышен лимит времени ({limit} с). Похоже, в программе есть бесконечный цикл."
        ),
        "checker_timeout_stuck": (
            "Превышен лимит времени ({limit} с). Похоже, программа зациклилась."
        ),
        "checker_name_not_found": "Не найдено имя {name}. Проверьте название функции или класса.",
        "checker_run_error": "Ошибка при запуске кода:\n{error}",
        "checker_check_failed": "Не удалось выполнить проверку.",
        "checker_tests_failed": "Ошибка автотестов.",
        # Экран языка
        "language_title": "Язык интерфейса",
        "language_saved": "Язык интерфейса: {name}",
        "language_hint": "Стрелки — выбрать · Enter — применить · Esc — отмена",
        "language_current": "Текущий",
        "language_content_note": (
            "Теория и условия задач пока на русском — перевод контента в разработке."
        ),
        # Экран достижений
        "achievements_title": "Достижения",
        "achievements_progress": "Открыто {unlocked} из {total}",
        "achievement_locked": "не выполнено",
        "achievements_hint": "Esc — вернуться в меню",
        # Экран справки
        "help_title": "Справка",
        "help_keys_header": "Клавиши",
        "help_help": "Справка (этот экран)",
        "help_about_header": "О программе",
        "help_esc": "Esc — вернуться назад",
        "help_author": "Автор",
        "help_time_limit": "Лимит выполнения задачи: {limit} с",
        # Темы
        "theme_screen_title": "Тема оформления",
        "theme_mode_manual": "Ручная",
        "theme_mode_system": "Системная",
        "theme_mode_schedule": "По времени",
        "theme_mode_manual_hint": "тема выбирается из списка ниже",
        "theme_mode_system_hint": "следует за оформлением ОС",
        "theme_mode_schedule_hint": "тёмная ночью, светлая днём",
        "theme_mode_label": "режим:",
        "theme_schedule_line": (
            "Тёмная тема: {from}-{to} (меняется: --theme-schedule ЧЧ:ММ-ЧЧ:ММ)"
        ),
        "theme_header_note": (
            "Выберите палитру — она применится сразу ко всем экранам "
            "и запомнится для следующих запусков."
        ),
        "theme_preview_hint": (
            "Стрелки — предпросмотр · Enter — применить и сохранить · Esc — отмена"
        ),
        "theme_saved": 'Тема "{name}" сохранена',
        "theme_saved_title": "Оформление",
        "theme_mode_set": "Режим темы: {mode}",
        "theme_dark_line": "Тёмная тема",
        "theme_name_m7t-lavender": "Лаванда",
        "theme_desc_m7t-lavender": "светлая лавандово-фиолетовая (по умолчанию)",
        "theme_name_m7t-dark": "Тёмная",
        "theme_desc_m7t-dark": "графит и бирюзовые акценты",
        "theme_name_m7t-light": "Светлая",
        "theme_desc_m7t-light": "дневной режим для светлых терминалов",
        "theme_name_m7t-ocean": "Океан",
        "theme_desc_m7t-ocean": "глубокий сине-бирюзовый",
        "theme_name_m7t-lime": "Лайм",
        "theme_desc_m7t-lime": "сочный лайм и зелёный",
        "theme_name_m7t-blue": "Синяя",
        "theme_desc_m7t-blue": "спокойный ночной синий",
        "theme_name_m7t-orange": "Оранжевая",
        "theme_desc_m7t-orange": "тёплый закатный янтарь",
        "theme_name_m7t-violet": "Фиолетовая",
        "theme_desc_m7t-violet": "лаванда и глубокий индиго",
        # Сертификат
        "certificate": "СЕРТИФИКАТ о прохождении курса",
        "certificate_awarded_to": "вручается ученику",
        "certificate_for_course": (
            "за успешное прохождение курса: {tasks} задач в {lessons} уроках"
        ),
        "certificate_solved": "решено: {solved} из {total} · XP: {xp}",
        "certificate_level_streak": (
            "уровень: {level} · серия занятий: {streak} дн. · попыток проверки: {attempts}"
        ),
        "certificate_dates": "занятия начаты: {started} · сертификат выдан: {today}",
        "certificate_student_default": "Ученик Maestro7IT",
        # CLI
        "cli_progress": "прогресс ученика",
        "cli_course_program": 'программа курса "Python с нуля"',
        "cli_author": "Автор",
        "cli_site": "Сайт",
        "cli_email": "Почта",
        "cli_lessons_count": "Уроков",
        "cli_tasks_count": "задач",
        "cli_level": "Уровень",
        "cli_next": "Следующий",
        "cli_max_level": "максимальный уровень достигнут",
        "cli_next_through": '"{name}" через {xp} XP',
        "cli_solved": "Решено",
        "cli_streak": "Серия",
        "cli_last_solution": "Последнее решение",
        "cli_achievements": "Достижения",
        "cli_opened": "открыто",
        "cli_reset_prompt": "Сбросить весь прогресс? Введите ДА для подтверждения: ",
        "cli_reset_confirm_ru": "ДА",
        "cli_reset_done": "Прогресс сброшен. Новая охота за XP начинается!",
        "cli_reset_cancelled": "Сброс отменён.",
        "cli_progress_saved": "Прогресс сохранён: {path}",
        "cli_progress_saved_stats": ("В файле: уровень {level}, {xp} XP, решено {solved} задач."),
        "cli_progress_merged": "объединён с текущим",
        "cli_progress_replaced": "заменён",
        "cli_progress_imported": "Прогресс {mode}: решено {solved} задач, {xp} XP.",
        "cli_file_not_found": "Файл не найден: {path}",
        "cli_corrupted_export": "Повреждённый файл экспорта: {error}",
        "cli_unknown_theme": "Неизвестная тема: {name}. Доступны: {themes}",
        "cli_bad_interval": (
            "Неверный интервал: {value}. Ожидается ЧЧ:ММ-ЧЧ:ММ, например 19:00-07:00."
        ),
        "cli_select_theme": "Выбрать: maestro7it-trainer --theme ИМЯ",
        "cli_select_theme_tui": "Или в тренажёре: Ctrl+T",
        "cli_certificate_not_ready": "Сертификат выдаётся за полное прохождение курса.",
        "cli_certificate_remaining": (
            "Решено {solved} из {total} задач — осталось {remaining}. Удачи!"
        ),
        "cli_certificate_html_saved": "HTML-сертификат сохранён: {path}",
        "cli_certificate_html_print": "Откройте файл в браузере и распечатайте (Ctrl+P).",
        "cli_certificate_txt_saved": "Текстовый сертификат сохранён: {path}",
        "cli_goodbye": "Занятие завершено. Успехов в решении задач!",
        "cli_interrupted": "Прервано пользователем.",
        "cli_launch_failed": "Не удалось запустить тренажёр: {error}",
        "cli_launch_advice": (
            "Проверьте, что терминал поддерживает TUI-интерфейсы "
            "(Windows Terminal, GNOME Terminal, iTerm2 и т. п.)."
        ),
        "cli_report_title": "отчёт о прохождении курса",
        "cli_report_status_open": "открыт",
        "cli_report_status_locked": "заблокирован",
        "cli_report_solved_at": "решена {date}",
        "cli_report_first_try": ", с первой попытки",
        "cli_report_attempts": "попыток: {n}",
        "cli_report_not_started": "не приступлена",
        "cli_report_lesson": "Урок {n}. {title} — {solved}/{total} ({status})",
        "cli_report_task": "Задача {n}. {title} — {note}",
        "cli_themes_title": "темы оформления",
        "cli_begin": "Начало",
        "cli_activity": "Активность",
        "cli_days_short": "дн.",
        # Уровни
        "level_novice": "Новичок",
        "level_student": "Ученик",
        "level_practitioner": "Практик",
        "level_coder": "Кодер",
        "level_engineer": "Инженер",
        "level_master": "Мастер",
        "level_expert": "Эксперт",
        "level_guru": "Гуру",
        "level_maestro": "Маэстро",
        # Достижения
        "ach_first_task": "Первый шаг",
        "ach_first_task_desc": "Решить первую задачу курса",
        "ach_first_lesson": "Разогрев",
        "ach_first_lesson_desc": "Полностью пройти первый урок",
        "ach_ten_tasks": "Десятка",
        "ach_ten_tasks_desc": "Решить 10 задач",
        "ach_streak_3": "Три дня подряд",
        "ach_streak_3_desc": "Заниматься 3 дня подряд",
        "ach_streak_7": "Неделя дисциплины",
        "ach_streak_7_desc": "Заниматься 7 дней подряд",
        "ach_engineer": "Инженер",
        "ach_engineer_desc": 'Набрать 700 XP и достичь уровня "Инженер"',
        "ach_sql_master": "Хранитель данных",
        "ach_sql_master_desc": 'Решить все задачи модуля "SQL"',
        "ach_algo_master": "Алгоритмист",
        "ach_algo_master_desc": 'Решить все задачи модуля "Алгоритмы"',
        "ach_half_course": "Экватор",
        "ach_half_course_desc": "Решить половину задач курса",
        "ach_course_done": "Маэстро кода",
        "ach_course_done_desc": "Решить все {total} задачи курса",
    },
    # ------------------------------------------------------------ английский
    "en": {
        "app_subtitle": "Python trainer in your terminal",
        "main_menu": "Main menu",
        "lesson": "Lesson",
        "task": "Task",
        "tasks_word": "tasks",
        "locked": "locked",
        "solved_word": "solved",
        "level": "Level",
        "xp": "XP",
        "max_level_reached": "Maximum level reached",
        "until_level": 'Until "{name}": {xp} XP',
        "streak": "Learning streak",
        "days": "days",
        "solved_tasks_of": "Tasks solved",
        "of": "of",
        "achievements_word": "Achievements",
        "theme": "Theme",
        "change_theme_hint": "Ctrl+T — change theme",
        "language": "Language",
        "change_language_hint": "Ctrl+L — change language",
        "progress_label": "{solved}/{total} tasks · {percent}%",
        "lesson_locked_notify": (
            "Lesson locked. Solve at least half of the previous lesson tasks."
        ),
        "lesson_locked_title": "Lesson locked",
        "lesson_number": "Lesson {n}: {title}",
        "lesson_done_in": "solved {solved}/{total}",
        "task_n": "Task {n}",
        "task_n_of_m": "Task {n} of {m}",
        "lesson_completed": 'Lesson "{title}" fully completed!',
        "run": "Run",
        "check": "Check",
        "hint": "Hint",
        "next": "Next",
        "binding_run": "Run",
        "binding_check": "Check",
        "binding_hint": "Hint",
        "binding_themes": "Theme",
        "binding_back_lessons": "Back to lessons",
        "binding_back_tasks": "Back to tasks",
        "binding_quit": "Quit",
        "binding_achievements": "Achievements",
        "binding_help": "Help",
        "binding_language": "Language",
        "binding_cancel": "Cancel",
        "binding_esc": "Back",
        "running_code": "Running code...",
        "checking_task": "Checking task... (time limit: {limit} s)",
        "program_output": "Program output:",
        "program_no_output": "The program printed nothing.",
        "program_error": "The program exited with an error:",
        "timeout_error": (
            "Time limit exceeded ({limit} s). "
            "The program may be waiting for input or stuck in a loop."
        ),
        "check_failed": "Failed to check the task",
        "internal_error": "Internal trainer error:",
        "got_expected": "got: {got}, expected: {expected}",
        "task_solved": "Task solved! +{xp} XP",
        "task_solved_notify": "+{xp} XP · level: {level}",
        "task_solved_title": "Task solved",
        "already_solved": "Correct! This task was solved earlier, no XP awarded.",
        "task_not_solved": "The task is not solved yet — try again!",
        "already_solved_note": (
            "This task is already solved.[/] You can practice again — no XP for repeated solves."
        ),
        "first_try_bonus": "Bonus +10 XP for solving on the first attempt.",
        "new_level": "New level: {level}",
        "achievement_word": "Achievement",
        "hint_prefix": "Hint:",
        "no_hint": "No hint for this task yet — reread the statement and examples.",
        "attempts_solved": "✓ solved {date}",
        "attempts_first_try": "· on the first attempt",
        "attempts_count": "· attempts: {n}",
        "attempts_checks": "◐ checks: {n}",
        "attempts_none": "no attempts yet — go ahead!",
        "code_from_file": "Code loaded from file",
        # Checker
        "test_default_name": "test {n}",
        "checker_timeout_loop": (
            "Time limit exceeded ({limit} s). The program seems to have an infinite loop."
        ),
        "checker_timeout_stuck": (
            "Time limit exceeded ({limit} s). The program seems to be stuck in a loop."
        ),
        "checker_name_not_found": "Name {name} not found. Check the function or class name.",
        "checker_run_error": "Error while running the code:\n{error}",
        "checker_check_failed": "Failed to run the check.",
        "checker_tests_failed": "Autotest error.",
        "language_title": "Interface language",
        "language_saved": "Interface language: {name}",
        "language_hint": "Arrows — select · Enter — apply · Esc — cancel",
        "language_current": "Current",
        "language_content_note": (
            "Lessons and task statements are still in Russian — content translation is in progress."
        ),
        "achievements_title": "Achievements",
        "achievements_progress": "Unlocked {unlocked} of {total}",
        "achievement_locked": "not earned yet",
        "achievements_hint": "Esc — back to menu",
        "help_title": "Help",
        "help_keys_header": "Keys",
        "help_help": "Help (this screen)",
        "help_about_header": "About",
        "help_esc": "Esc — go back",
        "help_author": "Author",
        "help_time_limit": "Task time limit: {limit} s",
        "theme_screen_title": "Theme",
        "theme_mode_manual": "Manual",
        "theme_mode_system": "System",
        "theme_mode_schedule": "By schedule",
        "theme_mode_manual_hint": "pick a theme from the list below",
        "theme_mode_system_hint": "follows the OS appearance",
        "theme_mode_schedule_hint": "dark at night, light at day",
        "theme_mode_label": "mode:",
        "theme_schedule_line": ("Dark theme: {from}-{to} (change: --theme-schedule HH:MM-HH:MM)"),
        "theme_header_note": (
            "Pick a palette — it applies to all screens at once and is remembered for future runs."
        ),
        "theme_preview_hint": "Arrows — preview · Enter — apply and save · Esc — cancel",
        "theme_saved": 'Theme "{name}" saved',
        "theme_saved_title": "Appearance",
        "theme_mode_set": "Theme mode: {mode}",
        "theme_dark_line": "Dark theme",
        "theme_name_m7t-lavender": "Lavender",
        "theme_desc_m7t-lavender": "light lavender-violet (default)",
        "theme_name_m7t-dark": "Dark",
        "theme_desc_m7t-dark": "graphite with turquoise accents",
        "theme_name_m7t-light": "Light",
        "theme_desc_m7t-light": "daylight mode for light terminals",
        "theme_name_m7t-ocean": "Ocean",
        "theme_desc_m7t-ocean": "deep blue-turquoise",
        "theme_name_m7t-lime": "Lime",
        "theme_desc_m7t-lime": "juicy lime and green",
        "theme_name_m7t-blue": "Blue",
        "theme_desc_m7t-blue": "calm night blue",
        "theme_name_m7t-orange": "Orange",
        "theme_desc_m7t-orange": "warm sunset amber",
        "theme_name_m7t-violet": "Violet",
        "theme_desc_m7t-violet": "lavender and deep indigo",
        "certificate": "CERTIFICATE of course completion",
        "certificate_awarded_to": "awarded to the student",
        "certificate_for_course": (
            "for successfully completing the course: {tasks} tasks in {lessons} lessons"
        ),
        "certificate_solved": "solved: {solved} of {total} · XP: {xp}",
        "certificate_level_streak": (
            "level: {level} · learning streak: {streak} days · checks: {attempts}"
        ),
        "certificate_dates": "started: {started} · issued: {today}",
        "certificate_student_default": "Maestro7IT Student",
        "cli_progress": "student progress",
        "cli_course_program": 'course program "Python from scratch"',
        "cli_author": "Author",
        "cli_site": "Website",
        "cli_email": "Email",
        "cli_lessons_count": "Lessons",
        "cli_tasks_count": "tasks",
        "cli_level": "Level",
        "cli_next": "Next",
        "cli_max_level": "maximum level reached",
        "cli_next_through": '"{name}" in {xp} XP',
        "cli_solved": "Solved",
        "cli_streak": "Streak",
        "cli_last_solution": "Last solution",
        "cli_achievements": "Achievements",
        "cli_opened": "unlocked",
        "cli_reset_prompt": "Reset all progress? Type YES to confirm: ",
        "cli_reset_confirm_ru": "YES",
        "cli_reset_done": "Progress reset. A new XP hunt begins!",
        "cli_reset_cancelled": "Reset cancelled.",
        "cli_progress_saved": "Progress saved: {path}",
        "cli_progress_saved_stats": "In the file: level {level}, {xp} XP, {solved} tasks solved.",
        "cli_progress_merged": "merged with the current one",
        "cli_progress_replaced": "replaced",
        "cli_progress_imported": "Progress {mode}: {solved} tasks solved, {xp} XP.",
        "cli_file_not_found": "File not found: {path}",
        "cli_corrupted_export": "Corrupted export file: {error}",
        "cli_unknown_theme": "Unknown theme: {name}. Available: {themes}",
        "cli_bad_interval": "Invalid interval: {value}. Expected HH:MM-HH:MM, e.g. 19:00-07:00.",
        "cli_select_theme": "Select: maestro7it-trainer --theme NAME",
        "cli_select_theme_tui": "Or in the trainer: Ctrl+T",
        "cli_certificate_not_ready": "The certificate is awarded for completing the whole course.",
        "cli_certificate_remaining": (
            "Solved {solved} of {total} tasks — {remaining} left. Good luck!"
        ),
        "cli_certificate_html_saved": "HTML certificate saved: {path}",
        "cli_certificate_html_print": "Open the file in a browser and print it (Ctrl+P).",
        "cli_certificate_txt_saved": "Text certificate saved: {path}",
        "cli_goodbye": "Session finished. Good luck with the tasks!",
        "cli_interrupted": "Interrupted by user.",
        "cli_launch_failed": "Failed to start the trainer: {error}",
        "cli_launch_advice": (
            "Make sure your terminal supports TUI interfaces "
            "(Windows Terminal, GNOME Terminal, iTerm2, etc.)."
        ),
        "cli_report_title": "course completion report",
        "cli_report_status_open": "open",
        "cli_report_status_locked": "locked",
        "cli_report_solved_at": "solved {date}",
        "cli_report_first_try": ", on the first attempt",
        "cli_report_attempts": "attempts: {n}",
        "cli_report_not_started": "not started",
        "cli_report_lesson": "Lesson {n}. {title} — {solved}/{total} ({status})",
        "cli_report_task": "Task {n}. {title} — {note}",
        "cli_themes_title": "themes",
        "cli_begin": "Started",
        "cli_activity": "Activity",
        "cli_days_short": "d.",
        "level_novice": "Novice",
        "level_student": "Student",
        "level_practitioner": "Practitioner",
        "level_coder": "Coder",
        "level_engineer": "Engineer",
        "level_master": "Master",
        "level_expert": "Expert",
        "level_guru": "Guru",
        "level_maestro": "Maestro",
        "ach_first_task": "First step",
        "ach_first_task_desc": "Solve the first task of the course",
        "ach_first_lesson": "Warm-up",
        "ach_first_lesson_desc": "Complete the first lesson fully",
        "ach_ten_tasks": "Ten",
        "ach_ten_tasks_desc": "Solve 10 tasks",
        "ach_streak_3": "Three days in a row",
        "ach_streak_3_desc": "Practice 3 days in a row",
        "ach_streak_7": "Week of discipline",
        "ach_streak_7_desc": "Practice 7 days in a row",
        "ach_engineer": "Engineer",
        "ach_engineer_desc": 'Earn 700 XP and reach the "Engineer" level',
        "ach_sql_master": "Data keeper",
        "ach_sql_master_desc": 'Solve all tasks of the "SQL" module',
        "ach_algo_master": "Algorithmist",
        "ach_algo_master_desc": 'Solve all tasks of the "Algorithms" module',
        "ach_half_course": "Equator",
        "ach_half_course_desc": "Solve half of the course tasks",
        "ach_course_done": "Code maestro",
        "ach_course_done_desc": "Solve all {total} tasks of the course",
    },
    # ------------------------------------------------------------ китайский
    "zh": {
        "app_subtitle": "终端中的 Python 训练营",
        "main_menu": "主菜单",
        "lesson": "课程",
        "task": "任务",
        "tasks_word": "个任务",
        "locked": "已锁定",
        "solved_word": "已解决",
        "level": "等级",
        "xp": "XP",
        "max_level_reached": "已达最高等级",
        "until_level": "距离“{name}”还需 {xp} XP",
        "streak": "连续学习天数",
        "days": "天",
        "solved_tasks_of": "已解决任务",
        "of": "/",
        "achievements_word": "成就",
        "theme": "主题",
        "change_theme_hint": "Ctrl+T — 更换主题",
        "language": "语言",
        "change_language_hint": "Ctrl+L — 更换语言",
        "progress_label": "{solved}/{total} 个任务 · {percent}%",
        "lesson_locked_notify": "课程已锁定。请先完成上一课程至少一半的任务。",
        "lesson_locked_title": "课程已锁定",
        "lesson_number": "第 {n} 课：{title}",
        "lesson_done_in": "已解决 {solved}/{total}",
        "task_n": "任务 {n}",
        "task_n_of_m": "任务 {n}/{m}",
        "lesson_completed": "课程“{title}”已全部完成！",
        "run": "运行",
        "check": "检查",
        "hint": "提示",
        "next": "下一个",
        "binding_run": "运行",
        "binding_check": "检查",
        "binding_hint": "提示",
        "binding_themes": "主题",
        "binding_back_lessons": "返回课程列表",
        "binding_back_tasks": "返回任务列表",
        "binding_quit": "退出",
        "binding_achievements": "成就",
        "binding_help": "帮助",
        "binding_language": "语言",
        "binding_cancel": "取消",
        "binding_esc": "返回",
        "running_code": "正在运行代码...",
        "checking_task": "正在检查任务...（时间限制：{limit} 秒）",
        "program_output": "程序输出：",
        "program_no_output": "程序没有输出。",
        "program_error": "程序因错误而终止：",
        "timeout_error": "超过时间限制（{limit} 秒）。程序可能在等待输入或陷入死循环。",
        "check_failed": "无法检查任务",
        "internal_error": "训练营内部错误：",
        "got_expected": "得到：{got}，期望：{expected}",
        "task_solved": "任务解决！+{xp} XP",
        "task_solved_notify": "+{xp} XP · 等级：{level}",
        "task_solved_title": "任务解决",
        "already_solved": "正确！此任务之前已解决，不再奖励 XP。",
        "task_not_solved": "任务尚未解决——再试一次！",
        "already_solved_note": ("此任务已解决。[/] 可以再次练习——重复解决不再奖励 XP。"),
        "first_try_bonus": "首次尝试解决奖励 +10 XP。",
        "new_level": "新等级：{level}",
        "achievement_word": "成就",
        "hint_prefix": "提示：",
        "no_hint": "此任务暂无提示——请重新阅读题面和示例。",
        "attempts_solved": "✓ 已解决 {date}",
        "attempts_first_try": "· 首次尝试",
        "attempts_count": "· 尝试次数：{n}",
        "attempts_checks": "◐ 检查次数：{n}",
        "attempts_none": "还没有尝试——加油！",
        "code_from_file": "代码已从文件加载",
        # Checker
        "test_default_name": "测试 {n}",
        "checker_timeout_loop": "超过时间限制（{limit} 秒）。程序中似乎存在无限循环。",
        "checker_timeout_stuck": "超过时间限制（{limit} 秒）。程序似乎陷入了死循环。",
        "checker_name_not_found": "未找到名称 {name}。请检查函数或类的名称。",
        "checker_run_error": "运行代码时出错：\n{error}",
        "checker_check_failed": "无法完成检查。",
        "checker_tests_failed": "自动测试错误。",
        "language_title": "界面语言",
        "language_saved": "界面语言：{name}",
        "language_hint": "箭头键选择 · Enter 应用 · Esc 取消",
        "language_current": "当前",
        "language_content_note": "课程内容暂为俄语——内容翻译正在开发中。",
        "achievements_title": "成就",
        "achievements_progress": "已解锁 {unlocked}/{total}",
        "achievement_locked": "尚未完成",
        "achievements_hint": "Esc 返回菜单",
        "help_title": "帮助",
        "help_keys_header": "快捷键",
        "help_help": "帮助（本页面）",
        "help_about_header": "关于",
        "help_esc": "Esc 返回",
        "help_author": "作者",
        "help_time_limit": "任务时间限制：{limit} 秒",
        "theme_screen_title": "界面主题",
        "theme_mode_manual": "手动",
        "theme_mode_system": "跟随系统",
        "theme_mode_schedule": "定时切换",
        "theme_mode_manual_hint": "从下方列表选择主题",
        "theme_mode_system_hint": "跟随操作系统外观",
        "theme_mode_schedule_hint": "夜间深色，白天浅色",
        "theme_mode_label": "模式：",
        "theme_schedule_line": "深色主题：{from}-{to}（修改：--theme-schedule HH:MM-HH:MM）",
        "theme_header_note": "选择调色板——立即应用于所有界面，并为以后运行保存。",
        "theme_preview_hint": "箭头键预览 · Enter 应用并保存 · Esc 取消",
        "theme_saved": "主题“{name}”已保存",
        "theme_saved_title": "外观",
        "theme_mode_set": "主题模式：{mode}",
        "theme_dark_line": "深色主题",
        "theme_name_m7t-lavender": "薰衣草",
        "theme_desc_m7t-lavender": "浅色薰衣草紫（默认）",
        "theme_name_m7t-dark": "深色",
        "theme_desc_m7t-dark": "石墨色与青绿色点缀",
        "theme_name_m7t-light": "浅色",
        "theme_desc_m7t-light": "适合明亮终端的日间模式",
        "theme_name_m7t-ocean": "海洋",
        "theme_desc_m7t-ocean": "深邃的蓝青色",
        "theme_name_m7t-lime": "青柠",
        "theme_desc_m7t-lime": "多汁的青柠与绿色",
        "theme_name_m7t-blue": "蓝色",
        "theme_desc_m7t-blue": "宁静的夜间蓝",
        "theme_name_m7t-orange": "橙色",
        "theme_desc_m7t-orange": "温暖的落日琥珀",
        "theme_name_m7t-violet": "紫色",
        "theme_desc_m7t-violet": "薰衣草与深邃靛蓝",
        "certificate": "课程结业证书",
        "certificate_awarded_to": "授予学员",
        "certificate_for_course": "成功完成课程：共 {lessons} 门课程 {tasks} 个任务",
        "certificate_solved": "已解决：{solved}/{total} · XP：{xp}",
        "certificate_level_streak": "等级：{level} · 连续学习：{streak} 天 · 检查次数：{attempts}",
        "certificate_dates": "开始时间：{started} · 颁发日期：{today}",
        "certificate_student_default": "Maestro7IT 学员",
        "cli_progress": "学员进度",
        "cli_course_program": "课程大纲“Python 从零开始”",
        "cli_author": "作者",
        "cli_site": "网站",
        "cli_email": "邮箱",
        "cli_lessons_count": "课程数",
        "cli_tasks_count": "个任务",
        "cli_level": "等级",
        "cli_next": "下一等级",
        "cli_max_level": "已达最高等级",
        "cli_next_through": "“{name}”还需 {xp} XP",
        "cli_solved": "已解决",
        "cli_streak": "连续天数",
        "cli_last_solution": "最近解题",
        "cli_achievements": "成就",
        "cli_opened": "已解锁",
        "cli_reset_prompt": "重置所有进度？输入 YES 确认：",
        "cli_reset_confirm_ru": "YES",
        "cli_reset_done": "进度已重置。开始新的 XP 之旅！",
        "cli_reset_cancelled": "已取消重置。",
        "cli_progress_saved": "进度已保存：{path}",
        "cli_progress_saved_stats": "文件内容：等级 {level}，{xp} XP，已解决 {solved} 个任务。",
        "cli_progress_merged": "已与当前进度合并",
        "cli_progress_replaced": "已替换",
        "cli_progress_imported": "进度{mode}：已解决 {solved} 个任务，{xp} XP。",
        "cli_file_not_found": "文件未找到：{path}",
        "cli_corrupted_export": "导出文件损坏：{error}",
        "cli_unknown_theme": "未知主题：{name}。可用主题：{themes}",
        "cli_bad_interval": "无效时间间隔：{value}。应为 HH:MM-HH:MM，例如 19:00-07:00。",
        "cli_select_theme": "选择：maestro7it-trainer --theme 名称",
        "cli_select_theme_tui": "或在训练器中：Ctrl+T",
        "cli_certificate_not_ready": "证书需完成全部课程后颁发。",
        "cli_certificate_remaining": "已解决 {solved}/{total} 个任务——还剩 {remaining} 个。加油！",
        "cli_certificate_html_saved": "HTML 证书已保存：{path}",
        "cli_certificate_html_print": "在浏览器中打开文件并打印（Ctrl+P）。",
        "cli_certificate_txt_saved": "文本证书已保存：{path}",
        "cli_goodbye": "学习结束。祝你解题顺利！",
        "cli_interrupted": "已被用户中断。",
        "cli_launch_failed": "无法启动训练营：{error}",
        "cli_launch_advice": "请确认终端支持 TUI 界面（Windows Terminal、GNOME Terminal、iTerm2 等）。",
        "cli_report_title": "课程完成报告",
        "cli_report_status_open": "已解锁",
        "cli_report_status_locked": "已锁定",
        "cli_report_solved_at": "已解决 {date}",
        "cli_report_first_try": "，首次尝试",
        "cli_report_attempts": "尝试次数：{n}",
        "cli_report_not_started": "未开始",
        "cli_report_lesson": "第 {n} 课. {title} — {solved}/{total}（{status}）",
        "cli_report_task": "任务 {n}. {title} — {note}",
        "cli_themes_title": "主题列表",
        "cli_begin": "开始时间",
        "cli_activity": "最近活动",
        "cli_days_short": "天",
        "level_novice": "新手",
        "level_student": "学徒",
        "level_practitioner": "练习者",
        "level_coder": "程序员",
        "level_engineer": "工程师",
        "level_master": "大师",
        "level_expert": "专家",
        "level_guru": "高手",
        "level_maestro": "大师级",
        "ach_first_task": "第一步",
        "ach_first_task_desc": "解决课程的第一个任务",
        "ach_first_lesson": "热身",
        "ach_first_lesson_desc": "完整完成第一课",
        "ach_ten_tasks": "十全十美",
        "ach_ten_tasks_desc": "解决 10 个任务",
        "ach_streak_3": "连续三天",
        "ach_streak_3_desc": "连续学习 3 天",
        "ach_streak_7": "自律一周",
        "ach_streak_7_desc": "连续学习 7 天",
        "ach_engineer": "工程师",
        "ach_engineer_desc": "获得 700 XP 并达到“工程师”等级",
        "ach_sql_master": "数据守护者",
        "ach_sql_master_desc": "解决“SQL”模块的所有任务",
        "ach_algo_master": "算法家",
        "ach_algo_master_desc": "解决“算法”模块的所有任务",
        "ach_half_course": "中点",
        "ach_half_course_desc": "解决课程一半的任务",
        "ach_course_done": "代码大师",
        "ach_course_done_desc": "解决课程全部 {total} 个任务",
    },
}

# Текущий язык интерфейса (задаётся set_language()).
_current_language: str = DEFAULT_LANGUAGE


def set_language(language: Optional[str]) -> str:
    """Установить активный язык интерфейса.

    Неизвестный код (или None) — остаётся/становится язык по умолчанию.
    Возвращает фактический язык.
    """
    global _current_language
    if language in LANGUAGES:
        _current_language = language
    else:
        _current_language = DEFAULT_LANGUAGE
    return _current_language


def get_language() -> str:
    """Активный язык интерфейса."""
    return _current_language


def t(key: str, **kwargs: object) -> str:
    """Перевод строки интерфейса по ключу.

    Форматирует {placeholders} переданными аргументами. При отсутствии
    ключа в активном языке берётся русский, иначе — сам ключ.
    """
    language = _current_language
    table = _STRINGS.get(language) or _STRINGS[DEFAULT_LANGUAGE]
    template = table.get(key)
    if template is None:
        template = _STRINGS[DEFAULT_LANGUAGE].get(key, key)
    if kwargs:
        try:
            return template.format(**kwargs)
        except (KeyError, IndexError):
            return template
    return template


def language_name(code: Optional[str]) -> str:
    """Название языка в самом языке ("Русский", "English", "中文")."""
    return LANGUAGES.get(code or "", LANGUAGES[DEFAULT_LANGUAGE])


def t_raw(template: str, **kwargs: object) -> str:
    """Форматировать готовый шаблон с {placeholders} (без поиска по ключу).

    Нужен для строк, приходящих извне (например, из checker): шаблон уже
    является переводом, осталось подставить значения. При ошибке
    форматирования возвращается исходный шаблон.
    """
    if kwargs:
        try:
            return template.format(**kwargs)
        except (KeyError, IndexError):
            return template
    return template


#: Ключи i18n, которыми названы биндинги экранов: ("ctrl+q", ..., "binding_quit").
BINDING_KEYS = (
    "binding_run",
    "binding_check",
    "binding_hint",
    "binding_themes",
    "binding_back_lessons",
    "binding_back_tasks",
    "binding_back",
    "binding_esc",
    "binding_quit",
    "binding_achievements",
    "binding_help",
    "binding_language",
    "binding_cancel",
)


def apply_binding_translations(screen: object) -> int:
    """Локализовать описания биндингов экрана перед показом.

    В BINDINGS экранов подписи — литеральные ключи i18n ("binding_quit").
    Textual копирует их в экземплярную карту биндингов при создании экрана,
    поэтому после смены языка описания нужно заменить вручную. Биндинг ищется
    по полю ``id`` (оно задано в BINDINGS и не меняется при замене описания),
    поэтому повторные вызовы после смены языка работают. Возвращает число
    заменённых описаний.
    """
    from dataclasses import replace as _dc_replace

    bindings_map = getattr(screen, "_bindings", None)
    if bindings_map is None:
        return 0
    replaced = 0
    for key, key_bindings in list(bindings_map.key_to_bindings.items()):
        new_list = list(key_bindings)
        changed = False
        for index, binding in enumerate(new_list):
            i18n_key = binding.id if binding.id in BINDING_KEYS else None
            if i18n_key is None and binding.description in BINDING_KEYS:
                i18n_key = binding.description
            if i18n_key is not None:
                new_list[index] = _dc_replace(binding, description=t(i18n_key))
                changed = True
        if changed:
            bindings_map.key_to_bindings[key] = new_list
            replaced += len(new_list)
    if replaced:
        refresh = getattr(screen, "refresh_bindings", None)
        if callable(refresh):
            refresh()
    return replaced


__all__ = [
    "BINDING_KEYS",
    "DEFAULT_LANGUAGE",
    "LANGUAGES",
    "apply_binding_translations",
    "get_language",
    "language_name",
    "set_language",
    "t",
    "t_raw",
]
