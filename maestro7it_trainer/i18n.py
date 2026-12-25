"""Мультиязычность интерфейса: русский, английский, китайский.

Язык выбирается флагом ``--language``, в меню ``Ctrl+L`` и хранится
в прогрессе. Переводится интерфейс: меню, статистика, сообщения,
уровни, достижения, сертификат. Теория и задачи курса — в ``content/``
на ru/en/zh (см. ``test_content_i18n``).

``t(key)`` берёт строку из словаря активного языка; при отсутствии
ключа используется русский, при отсутствии и там — сам ключ.

Автор: Дуплей Максим Игоревич, Школа программирования Maestro7IT.
"""

from __future__ import annotations

import locale
import os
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
        "best_streak": "Рекорд",
        "new_streak_record": "Новый рекорд серии: {days} дн.!",
        "days": "дн.",
        "solved_tasks_of": "Решено задач",
        "of": "из",
        "achievements_word": "Достижения",
        "theme": "Тема",
        "change_theme_hint": "Ctrl+T — сменить оформление",
        "language": "Язык",
        "change_language_hint": "Ctrl+L — сменить язык",
        "daily_goal_label": "Цель дня",
        "daily_goal_progress": "Сегодня: {done}/{goal}",
        "daily_goal_reached": "Дневная цель выполнена: {goal} задач!",
        "daily_goal_title": "Цель дня",
        "activity_heatmap": "4 недели:",
        "binding_random": "Случайная задача",
        "review_due_title": "Повторение",
        "review_due_notify": "Срок повторения этой задачи наступил",
        "binding_continue": "Продолжить",
        "binding_reset_code": "Сбросить код",
        "binding_ai_chat": "Чат с ИИ",
        "code_reset": "Код сброшен к стартовому",
        # Чат с ИИ
        "ai_chat_title": "Чат с ИИ-наставником",
        "ai_input_placeholder": "Спросите наставника о Python… (Enter — отправить)",
        "ai_welcome": (
            "ИИ-наставник готов помочь с уроками и задачами курса."
            "\nМодель: {model}. Клавиша Esc — вернуться в меню. "
            "Настройка — команды /help, /status, /key."
        ),
        "ai_thinking": "…думаю",
        "ai_you": "Вы:",
        "ai_system_prompt": (
            "Ты — дружелюбный наставник по Python в учебном тренажёре "
            "Maestro7IT Code Coach. Отвечай кратко и по делу, на языке "
            "ученика. Подсказывай направление мысли, а не готовые решения "
            "задач курса: сначала задай наводящий вопрос или объясни идею, "
            "и только если ученик просит явно — покажи небольшой пример кода. "
            "Никогда не показывай свои внутренние размышления, чек-листы, "
            "шаги «что я должен сделать» или правила наставника — выдавай "
            "ученику только готовый связный ответ."
        ),
        "ai_error_no_key": (
            "Для выбранного провайдера нужен ключ API. Установите переменную "
            "окружения MAESTRO7IT_AI_API_KEY или введите команду /key КЛЮЧ "
            "прямо здесь (настройки сохраняются в ai_config.json). "
            "Бесплатный провайдер по умолчанию работает без ключа — верните "
            "его командой /url https://text.pollinations.ai/openai"
        ),
        "ai_error_auth": "Ошибка авторизации {status}: проверьте MAESTRO7IT_AI_API_KEY.",
        "ai_cmd_help": (
            "Команды настройки: /key КЛЮЧ — ключ API (для Groq и других "
            "провайдеров), /url АДРЕС — адрес API, /model МОДЕЛЬ — модель, "
            "/clear — очистить переписку, /status — текущие настройки. "
            "По умолчанию работает бесплатный провайдер без ключа. "
            "Настройки сохраняются в ai_config.json."
        ),
        "ai_cmd_cleared": "Переписка очищена. Начните новый вопрос.",
        "ai_cmd_key_saved": "Ключ API сохранён в ai_config.json — можно задавать вопросы.",
        "ai_cmd_url_saved": "Адрес API сохранён: {base_url}",
        "ai_cmd_model_saved": "Модель сохранена: {model}",
        "ai_cmd_status": "Чат: модель {model}, адрес {base_url}, ключ: {key_state}, режим: {mode}",
        "ai_cmd_mode_free": "бесплатный (без ключа)",
        "ai_cmd_mode_key": "с ключом API",
        "ai_cmd_key_set": "задан",
        "ai_cmd_key_missing": "не задан",
        "ai_cmd_save_error": "Не удалось сохранить ai_config.json: {error}",
        "ai_error_http": "Ошибка HTTP {status}: {detail}",
        "ai_error_network": "Сеть недоступна: {error}",
        "ai_error_format": "Неожиданный формат ответа: {body}",
        "ai_error_rate_limit": (
            "Лимит бесплатного провайдера: один ответ в {seconds} с. "
            "Жду и повторяю запрос автоматически…"
        ),
        "ai_copied": "Последний ответ скопирован в буфер обмена (Ctrl+C).",
        "ai_copied_code": "Код скопирован в буфер обмена.",
        "ai_copy_code_tip": "Скопировать код",
        "ai_copy_nothing": "Пока нечего копировать — сначала задайте вопрос.",
        "binding_ask_mentor": "Спросить наставника",
        "binding_copy": "Копировать ответ",
        "explain_error": "Объяснить ошибку",
        "ai_context_attached": "📎 Прикрепил условие задачи и свой код:",
        "editor_menu_select_all": "Выделить всё",
        "editor_menu_cut": "Вырезать",
        "editor_menu_copy": "Копировать",
        "editor_menu_paste": "Вставить",
        "text_menu_copy_selection": "Копировать выделенное",
        "text_menu_copy_all": "Копировать всё",
        "text_copied": "Скопировано в буфер обмена",
        "ai_rate_wait": "Бесплатный режим: подождите {seconds} с до следующего запроса…",
        "ai_context_message": (
            "Помоги мне с задачей курса.\n\nЗадача: {title}\n\n"
            "Условие:\n{statement}\n\nМой текущий код:\n```\n{code}\n```\n\n"
            "Не давай готовое решение — подскажи направление мысли."
        ),
        "ai_failure_message": (
            "Я решил задачу, но проверка не прошла. Объясни, что не так, "
            "и подскажи, как исправить (не давай готовый код).\n\n"
            "Задача: {title}\n\nУсловие:\n{statement}\n\n"
            "Мой код:\n```\n{code}\n```\n\nРезультаты проверки:\n{failure}"
        ),
        "cli_help_daily_goal": "дневная цель: сколько задач решать в день (0 — выключить)",
        "cli_help_next": "показать следующую задачу для решения и выйти",
        "cli_next_header": "Следующая задача",
        "cli_next_lesson_task": "Урок {lesson}, задача {task}: {title}",
        "cli_course_complete": "Курс полностью пройден — отличная работа!",
        "cli_daily_goal_set": "Дневная цель: {goal} задач в день",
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
        "previous": "Назад",
        "binding_previous": "Предыдущая задача",
        "binding_next": "Следующая задача",
        "binding_run": "Запустить",
        "binding_check": "Проверить",
        "binding_hint": "Подсказка",
        "binding_themes": "Тема",
        "binding_back_lessons": "К списку уроков",
        "binding_back_tasks": "К задачам урока",
        "binding_quit": "Выход",
        "binding_achievements": "Достижения",
        "binding_select_all_under_mouse": "Выделить блок (под курсором)",
        "binding_help": "Справка",
        "binding_language": "Язык",
        "binding_cancel": "Отмена",
        "binding_esc": "Назад",
        "running_code": "Запускаю код...",
        "syntax_error_title": "Синтаксическая ошибка, строка {line}:",
        "update_available_title": "Доступно обновление",
        "update_available_body": (
            "Установлена {current}, на PyPI — {latest}. "
            "Обновление: pip install -U maestro7it-trainer"
        ),
        "checking_task": "Проверяю задачу... (лимит времени: {limit} с)",
        "program_output": "Вывод программы:",
        "program_no_output": "Программа ничего не вывела.",
        "program_error": "Программа завершилась с ошибкой:",
        "timeout_error": (
            "Превышен лимит времени ({limit} с). Возможно, программа ждёт ввод или зациклилась."
        ),
        "check_failed": "Не удалось проверить задачу",
        "error_at_line": "Ошибка на строке {n} — курсор перенесён туда",
        "internal_error": "Внутренняя ошибка тренажёра:",
        "got_expected": "получено: {got}, ожидалось: {expected}",
        "task_solved": "Задача решена! +{xp} XP",
        "task_solved_notify": "+{xp} XP · уровень: {level}",
        "task_solved_title": "Задача решена",
        "progress_save_failed": "Не удалось сохранить прогресс: {error}. Проверь доступ к каталогу данных.",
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
        "draft_restored": "черновик восстановлен",
        "draft_unsaved": "черновик ещё не записан",
        "draft_in_progress": "черновик сохранён",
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
        "checker_pip_install_hint": (
            'Модуль "{module}" не найден в этом Python ({command}). '
            "Пакеты ставьте в тот же интерпретатор, которым запущен тренажёр."
        ),
        "help_pip_libs": (
            "Сторонние библиотеки (psutil и др.): {python} -m pip install … "
            'или pip install "maestro7it-trainer[monitoring]".'
        ),
        # Экран языка
        "language_title": "Язык интерфейса",
        "language_saved": "Язык интерфейса: {name}",
        "language_hint": "Стрелки — выбрать · Enter — применить · Esc — отмена",
        "language_current": "Текущий",
        "language_content_note": "Курс и интерфейс: RU / EN / 中文.",
        # Экран достижений
        "achievements_title": "Достижения",
        "achievements_progress": "Открыто {unlocked} из {total}",
        "achievement_locked": "не выполнено",
        "achievements_hint": "Esc — вернуться в меню",
        # Экран поддержки автора
        "support_title": "Поддержать автора",
        "support_intro": (
            "Тренажёр развивается бесплатно. Если проект был полезен — можно поддержать разработку:"
        ),
        "support_sbp_phone": "СБП: +7 915 048-02-49 (наведите камеру банка на QR-код)",
        "support_details_header": "Реквизиты",
        "support_recipient": "Получатель",
        "support_bank": "Банк",
        "support_account": "Счёт",
        "support_bik": "БИК",
        "support_invoice_note": "Назначение платежа: Перевод средств по договору №5225664399 Дуплей Максим Игоревич НДС не облагается",
        "support_links_header": "Автор в сети",
        "support_hint_line": "Esc — вернуться в меню",
        "cli_help_support": "показать контакты автора и выйти",
        "cli_support_header": "Контакты автора",
        "cli_support_site": "Сайт школы",
        "cli_support_email": "Почта",
        "menu_support_item": "♥ Поддержать автора",
        "menu_continue_item": "Продолжить",
        "menu_repetition_path": "Путь повторения",
        "repetition_path_notify": "Задача из пути повторения (разные модули)",
        "lesson_quiz_header": "Проверь себя",
        "lesson_quiz_no_xp": "без XP",
        "lesson_quiz_correct": "Верно!",
        "lesson_quiz_wrong": "Правильный ответ: {answer}",
        "menu_bookmarks_item": "Закладки",
        "binding_search": "Поиск по курсу",
        "binding_bookmarks": "Закладки",
        "binding_toggle_bookmark": "Закладка задачи",
        "search_title": "Поиск по курсу",
        "search_placeholder": "Название, id задачи (l12t3) или фрагмент теории",
        "search_hint": "Enter — открыть задачу или урок; Esc — назад",
        "search_type_query": "Введите запрос — список обновится автоматически",
        "search_no_hits": "Ничего не найдено",
        "bookmarks_title": "Закладки",
        "bookmarks_hint": "Enter — открыть задачу; на экране задачи Ctrl+B — снять закладку",
        "bookmarks_empty": "Пока пусто. На задаче нажмите Ctrl+B, чтобы добавить.",
        "bookmark_added": "Задача добавлена в закладки",
        "bookmark_removed": "Закладка снята",
        "binding_cheatsheet": "Шпаргалка Python",
        "binding_export_code": "Сохранить код в файл",
        "binding_music": "Музыка и радио",
        "binding_music_toggle": "Играть / стоп",
        "binding_music_next": "Следующий трек",
        "binding_music_prev": "Предыдущий трек",
        "binding_music_volume_up": "Громче",
        "binding_music_volume_down": "Тише",
        "music_title": "Музыка и радио",
        "music_status_playing": "Играет: {source} · громкость {volume}%",
        "music_status_stopped": "Ничего не играет · громкость {volume}%",
        "music_no_player": "Аудиоплеер не найден. Установи ffmpeg (ffplay) или mpv: {hint}",
        "music_hint": "Enter — включить станцию · Пробел — играть/стоп · N/P — трек · +/− — громкость · S — таймер сна · F — избранное · Esc — назад (музыка играет в фоне)",
        "music_url_placeholder": "URL радиостанции — Enter, чтобы включить",
        "music_folder_placeholder": "Путь к папке с музыкой — Enter, чтобы собрать плейлист",
        "music_folder_empty": "В папке не найдено аудиофайлов: {folder}",
        "music_playlist_started": "Плейлист: {count} файлов — музыка играет в фоне",
        "music_playlist_info": "Плейлист: трек {index} из {count}",
        "music_local_item": "Локальная музыка (папка)...",
        "music_nothing_to_play": "Нечего играть: выбери станцию или папку с музыкой",
        "radio_genre_mix": "микс",
        "radio_genre_mellow": "спокойная",
        "radio_genre_rock": "рок",
        "radio_genre_global": "мир",
        "radio_genre_hq": "высокое качество",
        "radio_genre_ru": "русская эстрада",
        "radio_genre_romance": "романтика",
        "radio_genre_christian": "христианское",
        "radio_genre_chanson": "шансон",
        "radio_genre_chill": "чилл / эмбиент",
        "radio_genre_indie": "инди",
        "radio_genre_jazz": "джаз",
        "radio_genre_retro": "ретро",
        "radio_genre_dance": "танцевальная",
        "radio_genre_classical": "классика",
        "scroll_hint": "Прокрутка: колёсико мыши или ↑↓ / PgUp·PgDn при фокусе на тексте",
        "binding_music_sleep": "Таймер сна",
        "music_sleep_set": "Таймер сна: {minutes} мин",
        "music_sleep_done": "Таймер сна: музыка остановлена",
        "music_sleep_active": "таймер сна: {minutes} мин",
        "binding_music_favorite": "В избранное",
        "music_favorite_added": "В избранное: {name}",
        "music_favorite_removed": "Не в избранном: {name}",
        "music_sleep_off": "Таймер сна выключен",
        "cheatsheet_title": "Шпаргалка Python",
        "export_code_title": "Экспорт кода",
        "export_code_saved": "Сохранено: {path}",
        "export_code_failed": "Не удалось записать файл: {error}",
        "exam_mode_title": "Режим экзамена",
        "exam_mode_active": "Режим экзамена",
        "exam_mode_enabled": "Подсказки, ИИ и «Объяснить ошибку» отключены до конца сессии",
        "exam_mode_disabled": "Режим экзамена выключен",
        "exam_mode_blocked": "В режиме экзамена подсказки и ИИ недоступны",
        "menu_exam_on": "Включить режим экзамена",
        "menu_exam_off": "Выключить режим экзамена",
        "cli_help_exam": "режим экзамена: без подсказок и ИИ-наставника",
        "cli_help_success_bell": "включить bell после успешной проверки (сохраняется в прогрессе)",
        "libref_title": "Справочник библиотек",
        "menu_libraries_item": "📚 Справочник библиотек",
        "menu_music_item": "🎵 Музыка и радио",
        "cli_help_libraries": "показать справочник библиотек в терминале и выйти",
        "cli_help_radio": "показать список радиостанций и выйти",
        "cli_radio_header": "Радиостанции",
        "cli_radio_count": "{n} станций в каталоге",
        "cli_radio_tui_hint": "В тренажёре: Ctrl+N или пункт «Музыка и радио» — воспроизведение в фоне.",
        "cli_help_libraries_export": "сохранить справочник в .md или .html",
        "cli_libraries_exported": "Справочник сохранён: {path}",
        "cli_libraries_export_failed": "Не удалось записать {path}: {error}",
        "cli_write_failed": "Не удалось записать {path}: {error}",
        "cli_help_student_label": "псевдоним ученика для --class-report (с --export)",
        "binding_support": "Поддержать автора",
        # Экран справки
        "help_title": "Справка",
        "help_keys_header": "Клавиши",
        "help_help": "Справка (этот экран)",
        "help_about_header": "О программе",
        "help_esc": "Esc — вернуться назад",
        "help_author": "Автор",
        "help_time_limit": "Лимит выполнения задачи: {limit} с",
        "help_cli_offline": (
            "Без интерфейса: --next, --export, --export-bundle, --libraries, --radio (см. README)"
        ),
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
        "cli_week_activity": "Решено за 7 дней",
        "cli_time_spent": "Время на задачах",
        "cli_time_sec": "с",
        "cli_time_min": "мин",
        "cli_time_hour": "ч",
        "cli_last_solution": "Последнее решение",
        "cli_achievements": "Достижения",
        "cli_opened": "открыто",
        "cli_reset_prompt": "Сбросить весь прогресс? Введите ДА для подтверждения: ",
        "cli_reset_confirm_ru": "ДА",
        "cli_reset_done": "Прогресс сброшен. Новая охота за XP начинается!",
        "cli_reset_cancelled": "Сброс отменён.",
        "cli_progress_saved": "Прогресс сохранён: {path}",
        "cli_progress_saved_stats": ("В файле: уровень {level}, {xp} XP, решено {solved} задач."),
        "cli_export_sidecars": "Дополнительно: {files}",
        "cli_import_sidecars": "Восстановлены настройки: {files}",
        "cli_progress_merged": "объединён с текущим",
        "cli_progress_replaced": "заменён",
        "cli_progress_imported": "Прогресс {mode}: решено {solved} задач, {xp} XP.",
        "cli_file_not_found": "Файл не найден: {path}",
        "cli_conflict_export": "Нельзя указывать --export и --export-bundle одновременно",
        "cli_conflict_import": "Нельзя указывать --import и --import-bundle одновременно",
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
        "cli_terminal_no_tty": (
            "Нужен интерактивный терминал (не перенаправленный ввод/вывод). "
            "По SSH: ssh -t пользователь@хост maestro7it-trainer"
        ),
        "cli_terminal_bad_term": (
            "Переменная TERM={term!r} не подходит для TUI. "
            "Пример: export TERM=xterm-256color (Linux/macOS перед запуском)."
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
        "cli_report_draft": ", черновик",
        "cli_report_work_header": "Задачи в работе (не сданы, есть попытки или черновик):",
        "cli_report_work_empty": "  (нет активных черновиков и незавершённых попыток)",
        "cli_report_work_line": "  урок {lesson}, задача {task}. {title} — {detail}",
        "cli_report_flag_draft": "черновик",
        "cli_class_report_title": "сводка по классу",
        "cli_class_report_dir": "Каталог",
        "cli_class_report_columns": "Ученик / файл · решено · черновики · в работе · XP",
        "cli_class_report_row": "{label}: {solved}/{total}, черновиков {drafts}, в работе {pending}, {xp} XP",
        "cli_class_report_not_dir": "Не каталог: {path}",
        "cli_class_report_no_files": "В каталоге нет файлов *.json: {path}",
        "cli_themes_title": "темы оформления",
        "cli_packages_title": "сторонние библиотеки (редактор)",
        "cli_packages_python": "Python: {python}",
        "cli_packages_installed": "установлен",
        "cli_packages_missing": "не установлен",
        "cli_packages_footer": (
            'Другие пакеты: "{python}" -m pip install имя_пакета '
            "или extras syntax / monitoring / full из README."
        ),
        "cli_begin": "Начало",
        "cli_activity": "Активность",
        "cli_days_short": "дн.",
        # CLI help (argparse) и метаданные
        "cli_help_desc": "интерактивный тренажёр Python в терминале",
        "cli_help_stats": "показать прогресс и выйти (без запуска интерфейса)",
        "cli_help_report": "подробный отчёт о прохождении по каждому уроку (для преподавателя)",
        "cli_help_report_format": "формат отчёта: text (по умолчанию) или html",
        "cli_help_report_output": "файл для html-отчёта (печать в PDF из браузера)",
        "cli_report_html_saved": "HTML-отчёт записан: {path}",
        "cli_help_class_report": (
            "сводный отчёт по каталогу с progress.json (по файлу на ученика) и выход"
        ),
        "cli_help_export": (
            "сохранить прогресс в JSON (перенос между машинами); при наличии — "
            "копии music.json и ai_config.json с тем же префиксом имени"
        ),
        "cli_help_import": (
            "загрузить прогресс из экспорта; при наличии рядом — "
            "<имя>.music.json и <имя>.ai_config.json в каталог данных"
        ),
        "cli_help_export_bundle": (
            "сохранить прогресс в каталог: progress.export.json, music.json, ai_config.json"
        ),
        "cli_help_import_bundle": "загрузить прогресс из каталога --export-bundle",
        "cli_export_bundle_saved": "Бэкап сохранён в каталог: {path}",
        "cli_bundle_not_found": "В каталоге нет progress.export.json: {path}",
        "bundle_readme": (
            "Каталог бэкапа Maestro7IT Code Coach.\n"
            "Файлы: progress.export.json, music.json, ai_config.json (если были в профиле).\n\n"
            "Восстановление:\n"
            "  maestro7it-trainer --import-bundle <путь_к_этому_каталогу>\n\n"
            "Объединить с текущим прогрессом: добавьте --merge.\n"
        ),
        "cli_help_merge": "с --import / --import-bundle: объединить импортируемый прогресс с текущим",
        "cli_help_certificate": (
            "сертификат о прохождении курса: без значения — показать в терминале, "
            "с ФАЙЛ — сохранить (.html — для печати, иначе текст)"
        ),
        "cli_help_name": "имя ученика для сертификата (по умолчанию берётся из прогресса)",
        "cli_help_lessons": "показать программу курса и выйти",
        "cli_help_reset": "сбросить прогресс (с подтверждением)",
        "cli_help_themes": "показать доступные темы оформления и выйти",
        "cli_help_packages": ("проверить psutil, pynvml и подсказать pip install для этого Python"),
        "cli_help_theme": (
            "тема оформления для запуска: dark, light, ocean, lime, "
            "blue, orange, violet (или русское название)"
        ),
        "cli_help_theme_mode": (
            "режим темы оформления: manual (выбирается вручную), "
            "system (следует за ОС), schedule (тёмная ночью, светлая днём)"
        ),
        "cli_help_theme_schedule": (
            "интервал тёмной темы для режима schedule (по умолчанию 19:00-07:00)"
        ),
        "cli_help_language": "язык интерфейса: ru (русский), en (English), zh (中文)",
        "cli_help_no_color": (
            "запустить интерфейс без цветов (монохром); иначе NO_COLOR игнорируется"
        ),
        "cli_help_no_update_check": (
            "не проверять обновления на PyPI при запуске (или M7T_NO_UPDATE_CHECK=1)"
        ),
        "cli_help_metavar_file": "ФАЙЛ",
        "cli_help_metavar_dir": "КАТАЛОГ",
        "cli_help_metavar_name": "ИМЯ",
        "cli_help_metavar_mode": "РЕЖИМ",
        "cli_help_metavar_time": "ЧЧ:ММ-ЧЧ:ММ",
        "cli_help_metavar_code": "КОД",
        # Сертификат: название курса и строка авторства
        "course_name": "Python с нуля",
        "certificate_author": "автор {author}",
        # Ошибка импорта прогресса
        "import_not_export": "Файл не является экспортом прогресса тренажёра",
        # Редактор кода: автодополнение
        "editor_keyword": "ключевое слово",
        "editor_hint_task_context": "имя из условия этой задачи",
        "editor_hint_append": "list.append(x) — добавить в конец",
        "editor_hint_extend": "list.extend(iterable) — добавить элементы",
        "editor_hint_insert": "list.insert(i, x) — вставить по индексу",
        "editor_hint_remove": "list.remove(x) — удалить первое вхождение",
        "editor_hint_pop": "list.pop() — извлечь элемент",
        "editor_hint_index": "seq.index(x) — индекс элемента",
        "editor_hint_count": "seq.count(x) — число вхождений",
        "editor_hint_sort": "list.sort() — отсортировать на месте",
        "editor_hint_reverse": "list.reverse() — развернуть на месте",
        "editor_hint_copy": "seq.copy() — поверхностная копия",
        "editor_hint_clear": "dict/list.clear() — очистить",
        "editor_hint_keys": "dict.keys() — ключи словаря",
        "editor_hint_values": "dict.values() — значения словаря",
        "editor_hint_items": "dict.items() — пары (ключ, значение)",
        "editor_hint_get": "dict.get(key, default) — значение по ключу",
        "editor_hint_split": "str.split(sep) — разделить строку",
        "editor_hint_rsplit": "str.rsplit(sep) — разделить справа",
        "editor_hint_join": "sep.join(iterable) — склеить строку",
        "editor_hint_strip": "str.strip() — убрать пробелы по краям",
        "editor_hint_lstrip": "str.lstrip() — убрать слева",
        "editor_hint_rstrip": "str.rstrip() — убрать справа",
        "editor_hint_lower": "str.lower() — нижний регистр",
        "editor_hint_upper": "str.upper() — верхний регистр",
        "editor_hint_title": "str.title() — каждое слово с заглавной",
        "editor_hint_capitalize": "str.capitalize() — первая заглавная",
        "editor_hint_replace": "str.replace(old, new) — заменить подстроку",
        "editor_hint_startswith": "str.startswith(prefix) — начинается ли с",
        "editor_hint_endswith": "str.endswith(suffix) — кончается ли на",
        "editor_hint_find": "str.find(sub) — индекс подстроки или -1",
        "editor_hint_format": "str.format(...) — подстановка значений",
        "editor_hint_isdigit": "str.isdigit() — все цифры?",
        "editor_hint_isalpha": "str.isalpha() — все буквы?",
        "editor_hint_isalnum": "str.isalnum() — буквы и цифры?",
        "editor_hint_add": "set.add(x) — добавить в множество",
        "editor_hint_union": "set.union(other) — объединение",
        "editor_hint_intersection": "set.intersection(other) — пересечение",
        "editor_hint_difference": "set.difference(other) — разность",
        "editor_hint_discard": "set.discard(x) — удалить без ошибки",
        "editor_hint_partition": "str.partition(sep) — разделить на 3 части",
        "editor_hint_zfill": "str.zfill(width) — нули слева",
        "editor_hint_ljust": "str.ljust(width) — выравнивание влево",
        "editor_hint_rjust": "str.rjust(width) — выравнивание вправо",
        "editor_hint_sqrt": "math.sqrt(x) — квадратный корень",
        "editor_hint_floor": "math.floor(x) — округление вниз",
        "editor_hint_ceil": "math.ceil(x) — округление вверх",
        "editor_hint_fabs": "math.fabs(x) — модуль числа",
        "editor_hint_pow": "math.pow(x, y) — возведение в степень",
        "editor_hint_pi": "math.pi — число пи",
        "editor_hint_e": "math.e — число e",
        "editor_hint_randint": "random.randint(a, b) — случайное целое [a, b]",
        "editor_hint_randrange": "random.randrange(stop) — случайное из диапазона",
        "editor_hint_choice": "random.choice(seq) — случайный элемент",
        "editor_hint_shuffle": "random.shuffle(seq) — перемешать на месте",
        "editor_hint_sample": "random.sample(seq, k) — k случайных без повторов",
        "editor_hint_random": "random.random() — дробь [0.0, 1.0)",
        "editor_hint_seed": "random.seed(a) — инициализация генератора",
        "editor_hint_connect": "sqlite3.connect(path) — подключиться к базе",
        "editor_hint_error_class": "sqlite3.Error — базовый класс ошибок",
        "editor_hint_execute": "cur.execute(sql, params) — выполнить SQL-команду",
        "editor_hint_executemany": "cur.executemany(sql, rows) — выполнить SQL для списка строк",
        "editor_hint_fetchone": "cur.fetchone() — вернуть одну строку результата",
        "editor_hint_fetchall": "cur.fetchall() — вернуть все строки результата",
        "editor_hint_commit": "conn.commit() — зафиксировать изменения",
        "editor_hint_close": "conn.close() — закрыть соединение",
        "editor_hint_now": "datetime.now() — текущие дата и время",
        "editor_hint_today": "datetime.today() — сегодняшние дата и время",
        "editor_hint_date": "datetime.date(...) — объект даты",
        "editor_hint_timedelta": "datetime.timedelta(...) — разница дат",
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
        "ach_network_master": "Сетевик",
        "ach_network_master_desc": 'Решить все задачи модуля "Сети и ОС"',
        "ach_files_master": "Хранитель данных",
        "ach_files_master_desc": 'Решить все задачи модуля "Файлы и данные"',
        "ach_advanced_master": "Магистр Python",
        "ach_advanced_master_desc": 'Решить все задачи модуля "Продвинутый Python"',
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
        "best_streak": "Best",
        "new_streak_record": "New streak record: {days} days!",
        "days": "days",
        "solved_tasks_of": "Tasks solved",
        "of": "of",
        "achievements_word": "Achievements",
        "theme": "Theme",
        "change_theme_hint": "Ctrl+T — change theme",
        "language": "Language",
        "change_language_hint": "Ctrl+L — change language",
        "daily_goal_label": "Daily goal",
        "daily_goal_progress": "Today: {done}/{goal}",
        "activity_heatmap": "4 weeks:",
        "daily_goal_reached": "Daily goal reached: {goal} tasks!",
        "daily_goal_title": "Daily goal",
        "binding_random": "Random task",
        "review_due_title": "Review",
        "review_due_notify": "This task is due for review",
        "binding_continue": "Continue",
        "binding_reset_code": "Reset code",
        "binding_ai_chat": "AI chat",
        "code_reset": "Code reset to the starter",
        # AI chat
        "ai_chat_title": "AI mentor chat",
        "ai_input_placeholder": "Ask the mentor about Python… (Enter to send)",
        "ai_welcome": (
            "The AI mentor is ready to help with course lessons and tasks."
            "\nModel: {model}. Press Esc to return to the menu. "
            "Setup: /help, /status, /key commands."
        ),
        "ai_thinking": "…thinking",
        "ai_you": "You:",
        "ai_system_prompt": (
            "You are a friendly Python mentor inside the Maestro7IT Code Coach "
            "training app. Answer briefly and to the point, in the student's "
            "language. Guide the student's thinking instead of giving ready "
            "solutions to course tasks: ask a leading question or explain the "
            "idea first, and show a small code example only if the student "
            "explicitly asks. Never reveal your internal reasoning, checklists, "
            'step-by-step "what should I do" notes or mentor rules — give the '
            "student only a finished, coherent answer."
        ),
        "ai_error_no_key": (
            "The selected provider requires an API key. Set the "
            "MAESTRO7IT_AI_API_KEY environment variable or type the /key KEY "
            "command right here (settings are saved to ai_config.json). "
            "The free default provider works without a key — restore it with "
            "/url https://text.pollinations.ai/openai"
        ),
        "ai_error_auth": "Authorization error {status}: check MAESTRO7IT_AI_API_KEY.",
        "ai_cmd_help": (
            "Setup commands: /key KEY — API key (for Groq and other providers), "
            "/url URL — API address, /model MODEL — model, "
            "/clear — clear the conversation, /status — current settings. "
            "The free default provider works without a key. "
            "Settings are saved to ai_config.json."
        ),
        "ai_cmd_cleared": "Conversation cleared. Start a new question.",
        "ai_cmd_key_saved": "API key saved to ai_config.json — you can ask questions now.",
        "ai_cmd_url_saved": "API address saved: {base_url}",
        "ai_cmd_model_saved": "Model saved: {model}",
        "ai_cmd_status": "Chat: model {model}, address {base_url}, key: {key_state}, mode: {mode}",
        "ai_cmd_mode_free": "free (no key)",
        "ai_cmd_mode_key": "API key mode",
        "ai_cmd_key_set": "set",
        "ai_cmd_key_missing": "not set",
        "ai_cmd_save_error": "Failed to save ai_config.json: {error}",
        "ai_error_http": "HTTP error {status}: {detail}",
        "ai_error_network": "Network unavailable: {error}",
        "ai_error_format": "Unexpected response format: {body}",
        "ai_error_rate_limit": "Free provider limit: one reply per {seconds}s. Waiting and retrying automatically…",
        "ai_copied": "Last reply copied to clipboard (Ctrl+C).",
        "ai_copied_code": "Code copied to the clipboard.",
        "ai_copy_code_tip": "Copy code",
        "ai_copy_nothing": "Nothing to copy yet — ask a question first.",
        "binding_ask_mentor": "Ask the mentor",
        "binding_copy": "Copy reply",
        "explain_error": "Explain error",
        "ai_context_attached": "📎 Attached the task statement and my code:",
        "editor_menu_select_all": "Select all",
        "editor_menu_cut": "Cut",
        "editor_menu_copy": "Copy",
        "editor_menu_paste": "Paste",
        "text_menu_copy_selection": "Copy selection",
        "text_menu_copy_all": "Copy all",
        "text_copied": "Copied to clipboard",
        "ai_rate_wait": "Free mode: please wait {seconds}s before the next request…",
        "ai_context_message": (
            "Help me with a course task.\n\nTask: {title}\n\n"
            "Statement:\n{statement}\n\nMy current code:\n```\n{code}\n```\n\n"
            "Don't give the full solution — point me in the right direction."
        ),
        "ai_failure_message": (
            "I tried the task but the check failed. Explain what's wrong and "
            "how to fix it (don't give the finished code).\n\n"
            "Task: {title}\n\nStatement:\n{statement}\n\n"
            "My code:\n```\n{code}\n```\n\nCheck results:\n{failure}"
        ),
        "cli_help_daily_goal": "daily goal: tasks to solve per day (0 to disable)",
        "cli_help_next": "show the next task to solve and exit",
        "cli_next_header": "Next task",
        "cli_next_lesson_task": "Lesson {lesson}, task {task}: {title}",
        "cli_course_complete": "The course is fully completed — great job!",
        "cli_daily_goal_set": "Daily goal: {goal} tasks per day",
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
        "previous": "Previous",
        "binding_previous": "Previous task",
        "binding_next": "Next task",
        "binding_run": "Run",
        "binding_check": "Check",
        "binding_hint": "Hint",
        "binding_themes": "Theme",
        "binding_back_lessons": "Back to lessons",
        "binding_back_tasks": "Back to tasks",
        "binding_quit": "Quit",
        "binding_achievements": "Achievements",
        "binding_select_all_under_mouse": "Select block (under mouse)",
        "binding_help": "Help",
        "binding_language": "Language",
        "binding_cancel": "Cancel",
        "binding_esc": "Back",
        "running_code": "Running code...",
        "syntax_error_title": "Syntax error, line {line}:",
        "update_available_title": "Update available",
        "update_available_body": (
            "Installed {current}, latest on PyPI is {latest}. "
            "Upgrade: pip install -U maestro7it-trainer"
        ),
        "checking_task": "Checking task... (time limit: {limit} s)",
        "program_output": "Program output:",
        "program_no_output": "The program printed nothing.",
        "program_error": "The program exited with an error:",
        "timeout_error": (
            "Time limit exceeded ({limit} s). "
            "The program may be waiting for input or stuck in a loop."
        ),
        "check_failed": "Failed to check the task",
        "error_at_line": "Error on line {n} — cursor moved there",
        "internal_error": "Internal trainer error:",
        "got_expected": "got: {got}, expected: {expected}",
        "task_solved": "Task solved! +{xp} XP",
        "task_solved_notify": "+{xp} XP · level: {level}",
        "task_solved_title": "Task solved",
        "progress_save_failed": "Could not save progress: {error}. Check access to the data folder.",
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
        "draft_restored": "draft restored",
        "draft_unsaved": "draft not saved yet",
        "draft_in_progress": "draft saved",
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
        "checker_pip_install_hint": (
            "Module '{module}' is not installed in this Python ({command}). "
            "Install packages into the same interpreter that runs the trainer."
        ),
        "help_pip_libs": (
            "Third-party libraries (psutil, etc.): {python} -m pip install … "
            'or pip install "maestro7it-trainer[monitoring]".'
        ),
        "language_title": "Interface language",
        "language_saved": "Interface language: {name}",
        "language_hint": "Arrows — select · Enter — apply · Esc — cancel",
        "language_current": "Current",
        "language_content_note": "Course and UI: RU / EN / 中文.",
        "achievements_title": "Achievements",
        "achievements_progress": "Unlocked {unlocked} of {total}",
        "achievement_locked": "not earned yet",
        "achievements_hint": "Esc — back to menu",
        # Support screen
        "support_title": "Support the author",
        "support_intro": (
            "The trainer is developed free of charge. If you find it useful, "
            "you can support the development:"
        ),
        "support_sbp_phone": "SBP: +7 915 048-02-49 (point your bank's camera at the QR code)",
        "support_details_header": "Bank details",
        "support_recipient": "Recipient",
        "support_bank": "Bank",
        "support_account": "Account",
        "support_bik": "BIK",
        "support_invoice_note": "Payment purpose: Transfer under contract No. 5225664399 Dupley Maxim, VAT not applicable",
        "support_links_header": "Author online",
        "support_hint_line": "Esc — back to menu",
        "cli_help_support": "show author contacts and exit",
        "cli_support_header": "Author contacts",
        "cli_support_site": "School website",
        "cli_support_email": "Email",
        "menu_support_item": "♥ Support the author",
        "menu_continue_item": "Continue",
        "menu_repetition_path": "Review path",
        "repetition_path_notify": "Curated task from different modules",
        "lesson_quiz_header": "Quick check",
        "lesson_quiz_no_xp": "no XP",
        "lesson_quiz_correct": "Correct!",
        "lesson_quiz_wrong": "Correct answer: {answer}",
        "menu_bookmarks_item": "Bookmarks",
        "binding_search": "Search course",
        "binding_bookmarks": "Bookmarks",
        "binding_toggle_bookmark": "Toggle bookmark",
        "search_title": "Course search",
        "search_placeholder": "Title, task id (l12t3), or theory snippet",
        "search_hint": "Enter — open task or lesson; Esc — back",
        "search_type_query": "Type a query — results update as you type",
        "search_no_hits": "No matches",
        "bookmarks_title": "Bookmarks",
        "bookmarks_hint": "Enter — open task; on a task screen Ctrl+B toggles the bookmark",
        "bookmarks_empty": "Empty. Press Ctrl+B on a task to bookmark it.",
        "bookmark_added": "Task bookmarked",
        "bookmark_removed": "Bookmark removed",
        "binding_cheatsheet": "Python cheat sheet",
        "binding_export_code": "Save code to file",
        "binding_music": "Music and radio",
        "binding_music_toggle": "Play / stop",
        "binding_music_next": "Next track",
        "binding_music_prev": "Previous track",
        "binding_music_volume_up": "Louder",
        "binding_music_volume_down": "Quieter",
        "music_title": "Music and radio",
        "music_status_playing": "Playing: {source} · volume {volume}%",
        "music_status_stopped": "Nothing playing · volume {volume}%",
        "music_no_player": "No audio player found. Install ffmpeg (ffplay) or mpv: {hint}",
        "music_hint": "Enter — play a station · Space — play/stop · N/P — track · +/− — volume · S — sleep timer · F — favorite · Esc — back (music keeps playing in background)",
        "music_url_placeholder": "Radio station URL — press Enter to play",
        "music_folder_placeholder": "Path to a music folder — press Enter to build a playlist",
        "music_folder_empty": "No audio files found in the folder: {folder}",
        "music_playlist_started": "Playlist: {count} files — playing in the background",
        "music_playlist_info": "Playlist: track {index} of {count}",
        "music_local_item": "Local music (folder)...",
        "music_nothing_to_play": "Nothing to play: pick a station or a music folder",
        "radio_genre_mix": "mix",
        "radio_genre_mellow": "mellow",
        "radio_genre_rock": "rock",
        "radio_genre_global": "global",
        "radio_genre_hq": "high quality",
        "radio_genre_ru": "Russian pop",
        "radio_genre_romance": "romance",
        "radio_genre_christian": "Christian",
        "radio_genre_chanson": "chanson",
        "radio_genre_chill": "chill / ambient",
        "radio_genre_indie": "indie",
        "radio_genre_jazz": "jazz",
        "radio_genre_retro": "retro",
        "radio_genre_dance": "dance",
        "radio_genre_classical": "classical",
        "scroll_hint": "Scroll: mouse wheel or ↑↓ / PgUp·PgDn when the text area is focused",
        "binding_music_sleep": "Sleep timer",
        "music_sleep_set": "Sleep timer: {minutes} min",
        "music_sleep_done": "Sleep timer: music stopped",
        "music_sleep_active": "sleep timer: {minutes} min",
        "binding_music_favorite": "Favorite",
        "music_favorite_added": "Added to favorites: {name}",
        "music_favorite_removed": "Removed from favorites: {name}",
        "music_sleep_off": "Sleep timer off",
        "cheatsheet_title": "Python cheat sheet",
        "export_code_title": "Export code",
        "export_code_saved": "Saved: {path}",
        "export_code_failed": "Could not write file: {error}",
        "exam_mode_title": "Exam mode",
        "exam_mode_active": "Exam mode",
        "exam_mode_enabled": "Hints, AI, and Explain error disabled for this session",
        "exam_mode_disabled": "Exam mode turned off",
        "exam_mode_blocked": "Hints and AI are disabled in exam mode",
        "menu_exam_on": "Turn on exam mode",
        "menu_exam_off": "Turn off exam mode",
        "cli_help_exam": "exam mode: no hints or AI mentor",
        "cli_help_success_bell": "enable bell on successful check (saved in progress)",
        "libref_title": "Library reference",
        "menu_libraries_item": "📚 Library reference",
        "menu_music_item": "🎵 Music and radio",
        "cli_help_libraries": "print the library reference and exit",
        "cli_help_radio": "print the radio stations and exit",
        "cli_radio_header": "Radio stations",
        "cli_radio_count": "{n} stations in catalog",
        "cli_radio_tui_hint": "In the trainer: Ctrl+N or Music and radio — background playback.",
        "cli_help_libraries_export": "save the reference as .md or .html",
        "cli_libraries_exported": "Reference saved: {path}",
        "cli_libraries_export_failed": "Could not write {path}: {error}",
        "cli_write_failed": "Could not write {path}: {error}",
        "cli_help_student_label": "student label for --class-report (with --export)",
        "binding_support": "Support the author",
        "help_title": "Help",
        "help_keys_header": "Keys",
        "help_help": "Help (this screen)",
        "help_about_header": "About",
        "help_esc": "Esc — go back",
        "help_author": "Author",
        "help_time_limit": "Task time limit: {limit} s",
        "help_cli_offline": (
            "Headless CLI: --next, --export, --export-bundle, --libraries, --radio (see README)"
        ),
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
        "cli_week_activity": "Solved in 7 days",
        "cli_time_spent": "Time on tasks",
        "cli_time_sec": "s",
        "cli_time_min": "min",
        "cli_time_hour": "h",
        "cli_last_solution": "Last solution",
        "cli_achievements": "Achievements",
        "cli_opened": "unlocked",
        "cli_reset_prompt": "Reset all progress? Type YES to confirm: ",
        "cli_reset_confirm_ru": "YES",
        "cli_reset_done": "Progress reset. A new XP hunt begins!",
        "cli_reset_cancelled": "Reset cancelled.",
        "cli_progress_saved": "Progress saved: {path}",
        "cli_progress_saved_stats": "In the file: level {level}, {xp} XP, {solved} tasks solved.",
        "cli_export_sidecars": "Also saved: {files}",
        "cli_import_sidecars": "Settings restored: {files}",
        "cli_progress_merged": "merged with the current one",
        "cli_progress_replaced": "replaced",
        "cli_progress_imported": "Progress {mode}: {solved} tasks solved, {xp} XP.",
        "cli_file_not_found": "File not found: {path}",
        "cli_conflict_export": "Cannot use --export and --export-bundle together",
        "cli_conflict_import": "Cannot use --import and --import-bundle together",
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
        "cli_terminal_no_tty": (
            "An interactive terminal is required (not piped I/O). "
            "Over SSH: ssh -t user@host maestro7it-trainer"
        ),
        "cli_terminal_bad_term": (
            "TERM={term!r} is not suitable for a TUI. "
            "Try: export TERM=xterm-256color before launching (Linux/macOS)."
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
        "cli_report_draft": ", draft",
        "cli_report_work_header": "In progress (not passed; attempts or draft):",
        "cli_report_work_empty": "  (no active drafts or unfinished attempts)",
        "cli_report_work_line": "  lesson {lesson}, task {task}. {title} — {detail}",
        "cli_report_flag_draft": "draft",
        "cli_class_report_title": "class summary",
        "cli_class_report_dir": "Directory",
        "cli_class_report_columns": "Student / file · solved · drafts · in progress · XP",
        "cli_class_report_row": "{label}: {solved}/{total}, drafts {drafts}, in progress {pending}, {xp} XP",
        "cli_class_report_not_dir": "Not a directory: {path}",
        "cli_class_report_no_files": "No *.json files in: {path}",
        "cli_themes_title": "themes",
        "cli_packages_title": "third-party libraries (editor)",
        "cli_packages_python": "Python: {python}",
        "cli_packages_installed": "installed",
        "cli_packages_missing": "not installed",
        "cli_packages_footer": (
            'Other packages: "{python}" -m pip install package_name '
            "or see README extras syntax / monitoring / full."
        ),
        "cli_begin": "Started",
        "cli_activity": "Activity",
        "cli_days_short": "d.",
        # CLI help (argparse) and metadata
        "cli_help_desc": "interactive Python trainer in the terminal",
        "cli_help_stats": "show progress and exit (without starting the interface)",
        "cli_help_report": "detailed per-lesson completion report (for the teacher)",
        "cli_help_report_format": "report format: text (default) or html",
        "cli_help_report_output": "output file for HTML report (print to PDF from browser)",
        "cli_report_html_saved": "HTML report written: {path}",
        "cli_help_class_report": (
            "summary report for a folder of progress.json files (one per student) and exit"
        ),
        "cli_help_export": (
            "save progress to JSON (transfer between machines); also copies "
            "music.json and ai_config.json with the same name prefix when present"
        ),
        "cli_help_import": (
            "load progress from export; if present nearby, restores "
            "<name>.music.json and <name>.ai_config.json into the data directory"
        ),
        "cli_help_export_bundle": (
            "save progress into a folder: progress.export.json, music.json, ai_config.json"
        ),
        "cli_help_import_bundle": "load progress from an --export-bundle folder",
        "cli_export_bundle_saved": "Backup written to folder: {path}",
        "cli_bundle_not_found": "No progress.export.json in folder: {path}",
        "bundle_readme": (
            "Maestro7IT Code Coach backup folder.\n"
            "Files: progress.export.json, music.json, ai_config.json (if present).\n\n"
            "Restore:\n"
            "  maestro7it-trainer --import-bundle <path_to_this_folder>\n\n"
            "Merge with current progress: add --merge.\n"
        ),
        "cli_help_merge": "with --import / --import-bundle: merge imported progress with current",
        "cli_help_certificate": (
            "course completion certificate: no value — show in the terminal, "
            "with FILE — save (.html for printing, otherwise text)"
        ),
        "cli_help_name": "student name for the certificate (taken from progress by default)",
        "cli_help_lessons": "show the course program and exit",
        "cli_help_reset": "reset progress (with confirmation)",
        "cli_help_themes": "show available themes and exit",
        "cli_help_packages": ("check psutil, pynvml and suggest pip install for this Python"),
        "cli_help_theme": (
            "theme to start with: dark, light, ocean, lime, "
            "blue, orange, violet (or the Russian name)"
        ),
        "cli_help_theme_mode": (
            "theme mode: manual (chosen by the user), "
            "system (follows the OS), schedule (dark at night, light by day)"
        ),
        "cli_help_theme_schedule": (
            "dark-theme interval for the schedule mode (default 19:00-07:00)"
        ),
        "cli_help_language": "interface language: ru (Russian), en (English), zh (Chinese)",
        "cli_help_no_color": (
            "run the interface without colors (monochrome); otherwise NO_COLOR is ignored"
        ),
        "cli_help_no_update_check": (
            "skip PyPI update check on startup (or set M7T_NO_UPDATE_CHECK=1)"
        ),
        "cli_help_metavar_file": "FILE",
        "cli_help_metavar_dir": "DIR",
        "cli_help_metavar_name": "NAME",
        "cli_help_metavar_mode": "MODE",
        "cli_help_metavar_time": "HH:MM-HH:MM",
        "cli_help_metavar_code": "CODE",
        # Certificate: course name and author line
        "course_name": "Python from scratch",
        "certificate_author": "author {author}",
        # Import error
        "import_not_export": "The file is not a trainer progress export",
        # Code editor: autocompletion
        "editor_keyword": "keyword",
        "editor_hint_task_context": "name from this task statement",
        "editor_hint_append": "list.append(x) — append to the end",
        "editor_hint_extend": "list.extend(iterable) — extend with elements",
        "editor_hint_insert": "list.insert(i, x) — insert at index",
        "editor_hint_remove": "list.remove(x) — remove first occurrence",
        "editor_hint_pop": "list.pop() — remove and return item",
        "editor_hint_index": "seq.index(x) — index of the element",
        "editor_hint_count": "seq.count(x) — number of occurrences",
        "editor_hint_sort": "list.sort() — sort in place",
        "editor_hint_reverse": "list.reverse() — reverse in place",
        "editor_hint_copy": "seq.copy() — shallow copy",
        "editor_hint_clear": "dict/list.clear() — clear",
        "editor_hint_keys": "dict.keys() — dictionary keys",
        "editor_hint_values": "dict.values() — dictionary values",
        "editor_hint_items": "dict.items() — (key, value) pairs",
        "editor_hint_get": "dict.get(key, default) — value by key",
        "editor_hint_split": "str.split(sep) — split the string",
        "editor_hint_rsplit": "str.rsplit(sep) — split from the right",
        "editor_hint_join": "sep.join(iterable) — join the string",
        "editor_hint_strip": "str.strip() — trim whitespace at both ends",
        "editor_hint_lstrip": "str.lstrip() — trim on the left",
        "editor_hint_rstrip": "str.rstrip() — trim on the right",
        "editor_hint_lower": "str.lower() — lowercase",
        "editor_hint_upper": "str.upper() — uppercase",
        "editor_hint_title": "str.title() — capitalize each word",
        "editor_hint_capitalize": "str.capitalize() — first letter capital",
        "editor_hint_replace": "str.replace(old, new) — replace substring",
        "editor_hint_startswith": "str.startswith(prefix) — starts with?",
        "editor_hint_endswith": "str.endswith(suffix) — ends with?",
        "editor_hint_find": "str.find(sub) — substring index or -1",
        "editor_hint_format": "str.format(...) — substitute values",
        "editor_hint_isdigit": "str.isdigit() — all digits?",
        "editor_hint_isalpha": "str.isalpha() — all letters?",
        "editor_hint_isalnum": "str.isalnum() — letters and digits?",
        "editor_hint_add": "set.add(x) — add to the set",
        "editor_hint_union": "set.union(other) — union",
        "editor_hint_intersection": "set.intersection(other) — intersection",
        "editor_hint_difference": "set.difference(other) — difference",
        "editor_hint_discard": "set.discard(x) — remove without error",
        "editor_hint_partition": "str.partition(sep) — split into 3 parts",
        "editor_hint_zfill": "str.zfill(width) — zeros on the left",
        "editor_hint_ljust": "str.ljust(width) — align left",
        "editor_hint_rjust": "str.rjust(width) — align right",
        "editor_hint_sqrt": "math.sqrt(x) — square root",
        "editor_hint_floor": "math.floor(x) — round down",
        "editor_hint_ceil": "math.ceil(x) — round up",
        "editor_hint_fabs": "math.fabs(x) — absolute value",
        "editor_hint_pow": "math.pow(x, y) — raise to a power",
        "editor_hint_pi": "math.pi — the pi constant",
        "editor_hint_e": "math.e — the e constant",
        "editor_hint_randint": "random.randint(a, b) — random integer [a, b]",
        "editor_hint_randrange": "random.randrange(stop) — random from the range",
        "editor_hint_choice": "random.choice(seq) — random element",
        "editor_hint_shuffle": "random.shuffle(seq) — shuffle in place",
        "editor_hint_sample": "random.sample(seq, k) — k random without repeats",
        "editor_hint_random": "random.random() — fraction [0.0, 1.0)",
        "editor_hint_seed": "random.seed(a) — initialize the generator",
        "editor_hint_connect": "sqlite3.connect(path) — connect to the database",
        "editor_hint_error_class": "sqlite3.Error — base error class",
        "editor_hint_execute": "cur.execute(sql, params) — run an SQL command",
        "editor_hint_executemany": "cur.executemany(sql, rows) — run SQL for a list of rows",
        "editor_hint_fetchone": "cur.fetchone() — fetch one row of the result",
        "editor_hint_fetchall": "cur.fetchall() — fetch all rows of the result",
        "editor_hint_commit": "conn.commit() — commit the changes",
        "editor_hint_close": "conn.close() — close the connection",
        "editor_hint_now": "datetime.now() — current date and time",
        "editor_hint_today": "datetime.today() — today's date and time",
        "editor_hint_date": "datetime.date(...) — date object",
        "editor_hint_timedelta": "datetime.timedelta(...) — date difference",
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
        "ach_network_master": "Networker",
        "ach_network_master_desc": 'Solve all tasks of the "Networking & OS" module',
        "ach_files_master": "Data keeper",
        "ach_files_master_desc": 'Solve all tasks of the "Files & Data" module',
        "ach_advanced_master": "Python master",
        "ach_advanced_master_desc": 'Solve all tasks of the "Advanced Python" module',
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
        "best_streak": "最高纪录",
        "new_streak_record": "新的连续学习纪录：{days} 天！",
        "days": "天",
        "solved_tasks_of": "已解决任务",
        "of": "/",
        "achievements_word": "成就",
        "theme": "主题",
        "change_theme_hint": "Ctrl+T — 更换主题",
        "language": "语言",
        "change_language_hint": "Ctrl+L — 更换语言",
        "daily_goal_label": "每日目标",
        "daily_goal_progress": "今天：{done}/{goal}",
        "activity_heatmap": "4 周：",
        "daily_goal_reached": "已完成每日目标：{goal} 个任务！",
        "daily_goal_title": "每日目标",
        "binding_random": "随机任务",
        "review_due_title": "复习",
        "review_due_notify": "这道题到了复习时间",
        "binding_continue": "继续",
        "binding_reset_code": "重置代码",
        "binding_ai_chat": "AI 对话",
        "code_reset": "代码已重置为初始模板",
        # AI 对话
        "ai_chat_title": "AI 导师对话",
        "ai_input_placeholder": "向导师提问 Python……（回车发送）",
        "ai_welcome": "AI 导师随时帮助您学习课程内容。\n模型：{model}。按 Esc 返回菜单。设置：命令 /help、/status、/key。",
        "ai_thinking": "……思考中",
        "ai_you": "你：",
        "ai_system_prompt": (
            "你是 Maestro7IT Code Coach 编程训练器中的友好 Python 导师。"
            "用学员的语言简明扼要地回答。引导学员思考，而不是直接给出课程"
            "任务的完整答案：先提出启发性问题或讲解思路，只有学员明确要求时"
            "才展示简短的示例代码。绝不要展示你内部的思考、清单、"
            "「我应该怎么做」的步骤或导师规则——只给学员一个完整连贯的回答。"
        ),
        "ai_error_no_key": (
            "所选提供商需要 API 密钥。请设置环境变量 MAESTRO7IT_AI_API_KEY，"
            "或在此输入 /key 密钥 命令（设置将保存到 ai_config.json）。"
            "默认的免费提供商无需密钥 — 使用 "
            "/url https://text.pollinations.ai/openai 可恢复默认提供商。"
        ),
        "ai_error_auth": "授权错误 {status}：请检查 MAESTRO7IT_AI_API_KEY。",
        "ai_cmd_help": (
            "设置命令：/key 密钥 — API 密钥（用于 Groq 等提供商），/url 地址 — API 地址，"
            "/model 模型 — 模型，/clear — 清空对话记录，/status — 当前设置。默认免费提供商无需密钥。"
            "设置保存到 ai_config.json。"
        ),
        "ai_cmd_cleared": "对话已清空。请开始新的提问。",
        "ai_cmd_key_saved": "API 密钥已保存到 ai_config.json — 现在可以提问了。",
        "ai_cmd_url_saved": "API 地址已保存：{base_url}",
        "ai_cmd_model_saved": "模型已保存：{model}",
        "ai_cmd_status": "对话：模型 {model}，地址 {base_url}，密钥：{key_state}，模式：{mode}",
        "ai_cmd_mode_free": "免费（无需密钥）",
        "ai_cmd_mode_key": "API 密钥模式",
        "ai_cmd_key_set": "已设置",
        "ai_cmd_key_missing": "未设置",
        "ai_cmd_save_error": "无法保存 ai_config.json：{error}",
        "ai_error_http": "HTTP 错误 {status}：{detail}",
        "ai_error_network": "网络不可用：{error}",
        "ai_error_format": "意外的响应格式：{body}",
        "ai_error_rate_limit": "免费提供商限制：每 {seconds} 秒一个回复。正在等待并自动重试……",
        "ai_copied": "最新回复已复制到剪贴板（Ctrl+C）。",
        "ai_copied_code": "代码已复制到剪贴板。",
        "ai_copy_code_tip": "复制代码",
        "ai_copy_nothing": "还没有可复制的内容——请先提问。",
        "binding_ask_mentor": "问导师",
        "binding_copy": "复制回复",
        "explain_error": "解释错误",
        "ai_context_attached": "📎 已附上题目和我的代码：",
        "editor_menu_select_all": "全选",
        "editor_menu_cut": "剪切",
        "editor_menu_copy": "复制",
        "editor_menu_paste": "粘贴",
        "text_menu_copy_selection": "复制所选内容",
        "text_menu_copy_all": "复制全部",
        "text_copied": "已复制到剪贴板",
        "ai_rate_wait": "免费模式：请等待 {seconds} 秒后再发送下一个请求……",
        "ai_context_message": (
            "请帮我解决课程任务。\n\n任务：{title}\n\n"
            "题目：\n{statement}\n\n我当前的代码：\n```\n{code}\n```\n\n"
            "不要给出完整答案——请提示思路。"
        ),
        "ai_failure_message": (
            "我做了这道题但检查没通过。请解释问题所在并提示如何修改"
            "（不要给现成代码）。\n\n"
            "任务：{title}\n\n题目：\n{statement}\n\n"
            "我的代码：\n```\n{code}\n```\n\n检查结果：\n{failure}"
        ),
        "cli_help_daily_goal": "每日目标：每天解决多少任务（0 为关闭）",
        "cli_help_next": "显示下一个要解决的任务并退出",
        "cli_next_header": "下一个任务",
        "cli_next_lesson_task": "第 {lesson} 课，任务 {task}：{title}",
        "cli_course_complete": "课程已全部完成——做得好！",
        "cli_daily_goal_set": "每日目标：每天 {goal} 个任务",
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
        "previous": "上一个",
        "binding_previous": "上一道题",
        "binding_next": "下一道题",
        "binding_run": "运行",
        "binding_check": "检查",
        "binding_hint": "提示",
        "binding_themes": "主题",
        "binding_back_lessons": "返回课程列表",
        "binding_back_tasks": "返回任务列表",
        "binding_quit": "退出",
        "binding_achievements": "成就",
        "binding_select_all_under_mouse": "选择块（光标下）",
        "binding_help": "帮助",
        "binding_language": "语言",
        "binding_cancel": "取消",
        "binding_esc": "返回",
        "running_code": "正在运行代码...",
        "syntax_error_title": "语法错误，第 {line} 行：",
        "update_available_title": "有可用更新",
        "update_available_body": (
            "当前 {current}，PyPI 最新 {latest}。更新：pip install -U maestro7it-trainer"
        ),
        "checking_task": "正在检查任务...（时间限制：{limit} 秒）",
        "program_output": "程序输出：",
        "program_no_output": "程序没有输出。",
        "program_error": "程序因错误而终止：",
        "timeout_error": "超过时间限制（{limit} 秒）。程序可能在等待输入或陷入死循环。",
        "check_failed": "无法检查任务",
        "error_at_line": "错误在第 {n} 行——光标已移到那里",
        "internal_error": "训练营内部错误：",
        "got_expected": "得到：{got}，期望：{expected}",
        "task_solved": "任务解决！+{xp} XP",
        "task_solved_notify": "+{xp} XP · 等级：{level}",
        "task_solved_title": "任务解决",
        "progress_save_failed": "无法保存进度：{error}。请检查数据目录的访问权限。",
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
        "draft_restored": "已恢复草稿",
        "draft_unsaved": "草稿尚未写入磁盘",
        "draft_in_progress": "草稿已保存",
        "code_from_file": "代码已从文件加载",
        # Checker
        "test_default_name": "测试 {n}",
        "checker_timeout_loop": "超过时间限制（{limit} 秒）。程序中似乎存在无限循环。",
        "checker_timeout_stuck": "超过时间限制（{limit} 秒）。程序似乎陷入了死循环。",
        "checker_name_not_found": "未找到名称 {name}。请检查函数或类的名称。",
        "checker_run_error": "运行代码时出错：\n{error}",
        "checker_check_failed": "无法完成检查。",
        "checker_tests_failed": "自动测试错误。",
        "checker_pip_install_hint": (
            '此 Python 中未找到模块 "{module}"（{command}）。请在运行训练器的同一解释器中安装包。'
        ),
        "help_pip_libs": (
            "第三方库（如 psutil）：{python} -m pip install … "
            '或 pip install "maestro7it-trainer[monitoring]"。'
        ),
        "language_title": "界面语言",
        "language_saved": "界面语言：{name}",
        "language_hint": "箭头键选择 · Enter 应用 · Esc 取消",
        "language_current": "当前",
        "language_content_note": "课程与界面：RU / EN / 中文。",
        "achievements_title": "成就",
        "achievements_progress": "已解锁 {unlocked}/{total}",
        "achievement_locked": "尚未完成",
        "achievements_hint": "Esc 返回菜单",
        # 支持作者屏幕
        "support_title": "支持作者",
        "support_intro": "训练营免费开发。如果项目对您有帮助，欢迎支持开发：",
        "support_sbp_phone": "SBP：+7 915 048-02-49（用银行应用扫描二维码）",
        "support_details_header": "银行信息",
        "support_recipient": "收款人",
        "support_bank": "银行",
        "support_account": "账户",
        "support_bik": "BIC（银行识别码）",
        "support_invoice_note": "付款用途：合同 №5225664399 Dupley Maxim，免增值税",
        "support_links_header": "作者在网络上",
        "support_hint_line": "Esc 返回菜单",
        "cli_help_support": "显示作者联系方式并退出",
        "cli_support_header": "作者联系方式",
        "cli_support_site": "学校网站",
        "cli_support_email": "邮箱",
        "menu_support_item": "♥ 支持作者",
        "menu_continue_item": "继续",
        "menu_repetition_path": "复习路径",
        "repetition_path_notify": "来自各模块的精选复习题",
        "lesson_quiz_header": "小测验",
        "lesson_quiz_no_xp": "不计 XP",
        "lesson_quiz_correct": "回答正确！",
        "lesson_quiz_wrong": "正确答案：{answer}",
        "menu_bookmarks_item": "书签",
        "binding_search": "搜索课程",
        "binding_bookmarks": "书签",
        "binding_toggle_bookmark": "切换书签",
        "search_title": "课程搜索",
        "search_placeholder": "标题、任务 id（l12t3）或理论片段",
        "search_hint": "Enter 打开；Esc 返回",
        "search_type_query": "输入查询，列表会自动更新",
        "search_no_hits": "未找到",
        "bookmarks_title": "书签",
        "bookmarks_hint": "Enter 打开任务；任务界面 Ctrl+B 切换书签",
        "bookmarks_empty": "暂无书签。在任务界面按 Ctrl+B 添加。",
        "bookmark_added": "已加入书签",
        "bookmark_removed": "已取消书签",
        "binding_cheatsheet": "Python 速查",
        "binding_export_code": "保存代码到文件",
        "binding_music": "音乐与电台",
        "binding_music_toggle": "播放 / 停止",
        "binding_music_next": "下一首",
        "binding_music_prev": "上一首",
        "binding_music_volume_up": "增大音量",
        "binding_music_volume_down": "减小音量",
        "music_title": "音乐与电台",
        "music_status_playing": "正在播放：{source} · 音量 {volume}%",
        "music_status_stopped": "未播放 · 音量 {volume}%",
        "music_no_player": "未找到音频播放器。请安装 ffmpeg (ffplay) 或 mpv：{hint}",
        "music_hint": "Enter — 播放电台 · 空格 — 播放/停止 · N/P — 切换曲目 · +/− — 音量 · S — 睡眠定时 · F — 收藏 · Esc — 返回（音乐在后台继续播放）",
        "music_url_placeholder": "电台 URL — 回车开始播放",
        "music_folder_placeholder": "音乐文件夹路径 — 回车生成播放列表",
        "music_folder_empty": "文件夹中没有音频文件：{folder}",
        "music_playlist_started": "播放列表：{count} 个文件 — 在后台播放",
        "music_playlist_info": "播放列表：第 {index} / {count} 首",
        "music_local_item": "本地音乐（文件夹）...",
        "music_nothing_to_play": "没有可播放的内容：请选择电台或音乐文件夹",
        "radio_genre_mix": "混音",
        "radio_genre_mellow": "舒缓",
        "radio_genre_rock": "摇滚",
        "radio_genre_global": "世界音乐",
        "radio_genre_hq": "高音质",
        "radio_genre_ru": "俄语流行",
        "radio_genre_romance": "浪漫",
        "radio_genre_christian": "基督教",
        "radio_genre_chanson": "香颂",
        "radio_genre_chill": "chill / 氛围",
        "radio_genre_indie": "独立",
        "radio_genre_jazz": "爵士",
        "radio_genre_retro": "复古",
        "radio_genre_dance": "舞曲",
        "radio_genre_classical": "古典",
        "scroll_hint": "滚动：鼠标滚轮或 ↑↓ / PgUp·PgDn（焦点在文本区域时）",
        "binding_music_sleep": "睡眠定时",
        "music_sleep_set": "睡眠定时：{minutes} 分钟",
        "music_sleep_done": "睡眠定时：音乐已停止",
        "music_sleep_active": "睡眠定时：{minutes} 分钟",
        "binding_music_favorite": "收藏",
        "music_favorite_added": "已收藏：{name}",
        "music_favorite_removed": "已取消收藏：{name}",
        "music_sleep_off": "睡眠定时已关闭",
        "cheatsheet_title": "Python 速查",
        "export_code_title": "导出代码",
        "export_code_saved": "已保存：{path}",
        "export_code_failed": "无法写入文件：{error}",
        "exam_mode_title": "考试模式",
        "exam_mode_active": "考试模式",
        "exam_mode_enabled": "本会话已禁用提示与 AI",
        "exam_mode_disabled": "已关闭考试模式",
        "exam_mode_blocked": "考试模式下不可用提示与 AI",
        "menu_exam_on": "开启考试模式",
        "menu_exam_off": "关闭考试模式",
        "cli_help_exam": "考试模式：无提示与 AI",
        "cli_help_success_bell": "成功后响铃（写入进度）",
        "libref_title": "库参考",
        "menu_libraries_item": "📚 库参考",
        "menu_music_item": "🎵 音乐与电台",
        "cli_help_libraries": "在终端显示库参考并退出",
        "cli_help_radio": "显示电台列表并退出",
        "cli_radio_header": "电台列表",
        "cli_radio_count": "目录中共 {n} 个电台",
        "cli_radio_tui_hint": "在训练器中：Ctrl+N 或菜单「音乐与电台」— 后台播放。",
        "cli_help_libraries_export": "保存为 .md 或 .html",
        "cli_libraries_exported": "已保存：{path}",
        "cli_libraries_export_failed": "无法写入 {path}：{error}",
        "cli_write_failed": "无法写入 {path}：{error}",
        "cli_help_student_label": "班级报告的学员化名（与 --export 一起）",
        "binding_support": "支持作者",
        "help_title": "帮助",
        "help_keys_header": "快捷键",
        "help_help": "帮助（本页面）",
        "help_about_header": "关于",
        "help_esc": "Esc 返回",
        "help_author": "作者",
        "help_time_limit": "任务时间限制：{limit} 秒",
        "help_cli_offline": (
            "无界面命令：--next、--export、--export-bundle、--libraries、--radio（见 README）"
        ),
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
        "cli_week_activity": "7 天内已解决",
        "cli_time_spent": "任务用时",
        "cli_time_sec": "秒",
        "cli_time_min": "分",
        "cli_time_hour": "小时",
        "cli_last_solution": "最近解题",
        "cli_achievements": "成就",
        "cli_opened": "已解锁",
        "cli_reset_prompt": "重置所有进度？输入 YES 确认：",
        "cli_reset_confirm_ru": "YES",
        "cli_reset_done": "进度已重置。开始新的 XP 之旅！",
        "cli_reset_cancelled": "已取消重置。",
        "cli_progress_saved": "进度已保存：{path}",
        "cli_progress_saved_stats": "文件内容：等级 {level}，{xp} XP，已解决 {solved} 个任务。",
        "cli_export_sidecars": "另存：{files}",
        "cli_import_sidecars": "已恢复设置：{files}",
        "cli_progress_merged": "已与当前进度合并",
        "cli_progress_replaced": "已替换",
        "cli_progress_imported": "进度{mode}：已解决 {solved} 个任务，{xp} XP。",
        "cli_file_not_found": "文件未找到：{path}",
        "cli_conflict_export": "不能同时使用 --export 与 --export-bundle",
        "cli_conflict_import": "不能同时使用 --import 与 --import-bundle",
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
        "cli_terminal_no_tty": (
            "需要交互式终端（不能是管道重定向）。经 SSH 请用：ssh -t 用户@主机 maestro7it-trainer"
        ),
        "cli_terminal_bad_term": (
            "环境变量 TERM={term!r} 不适合 TUI。"
            "可先执行 export TERM=xterm-256color（Linux/macOS）。"
        ),
        "cli_report_title": "课程完成报告",
        "cli_report_status_open": "已解锁",
        "cli_report_status_locked": "已锁定",
        "cli_report_solved_at": "已解决 {date}",
        "cli_report_first_try": "，首次尝试",
        "cli_report_attempts": "尝试次数：{n}",
        "cli_report_not_started": "未开始",
        "cli_report_lesson": "第 {n} 课. {title} — {solved}/{total}（{status}）",
        "cli_report_task": "任务 {n}. {title} — {note}",
        "cli_report_draft": "，草稿",
        "cli_report_work_header": "进行中的任务（未通过；有尝试或草稿）：",
        "cli_report_work_empty": "  （没有活跃草稿或未完成的尝试）",
        "cli_report_work_line": "  第 {lesson} 课，任务 {task}. {title} — {detail}",
        "cli_report_flag_draft": "草稿",
        "cli_class_report_title": "班级汇总",
        "cli_class_report_dir": "目录",
        "cli_class_report_columns": "学生 / 文件 · 已解决 · 草稿 · 进行中 · XP",
        "cli_class_report_row": "{label}: {solved}/{total}，草稿 {drafts}，进行中 {pending}，{xp} XP",
        "cli_class_report_not_dir": "不是目录：{path}",
        "cli_class_report_no_files": "目录中没有 *.json 文件：{path}",
        "cli_themes_title": "主题列表",
        "cli_packages_title": "第三方库（编辑器）",
        "cli_packages_python": "Python：{python}",
        "cli_packages_installed": "已安装",
        "cli_packages_missing": "未安装",
        "cli_packages_footer": (
            "其他包：{python} -m pip install 包名，或参阅 README 中的 syntax / monitoring / full。"
        ),
        "cli_begin": "开始时间",
        "cli_activity": "最近活动",
        "cli_days_short": "天",
        # CLI help（argparse）与元数据
        "cli_help_desc": "终端中的交互式 Python 训练营",
        "cli_help_stats": "显示进度并退出（不启动界面）",
        "cli_help_report": "按课程详细报告完成情况（供教师使用）",
        "cli_help_report_format": "报告格式：text（默认）或 html",
        "cli_help_report_output": "HTML 报告输出文件（可在浏览器中打印为 PDF）",
        "cli_report_html_saved": "HTML 报告已保存：{path}",
        "cli_help_class_report": "对一个目录中的 progress.json 文件（每生一个）生成汇总报告并退出",
        "cli_help_export": (
            "将进度保存为 JSON（跨设备迁移）；如有则复制同名前缀的 music.json 与 ai_config.json"
        ),
        "cli_help_import": (
            "从导出文件加载进度；若同目录有 <名>.music.json / <名>.ai_config.json — 写入数据目录"
        ),
        "cli_help_export_bundle": (
            "将进度保存到目录：progress.export.json、music.json、ai_config.json"
        ),
        "cli_help_import_bundle": "从 --export-bundle 目录加载进度",
        "cli_export_bundle_saved": "备份已写入目录：{path}",
        "cli_bundle_not_found": "目录中无 progress.export.json：{path}",
        "bundle_readme": (
            "Maestro7IT Code Coach 备份目录。\n"
            "文件：progress.export.json、music.json、ai_config.json（如有）。\n\n"
            "恢复：\n"
            "  maestro7it-trainer --import-bundle <本目录路径>\n\n"
            "与当前进度合并：加上 --merge。\n"
        ),
        "cli_help_merge": "与 --import / --import-bundle 一起使用：合并进度",
        "cli_help_certificate": (
            "课程结业证书：不带值——在终端显示；带文件——保存（.html 用于打印，否则为文本）"
        ),
        "cli_help_name": "证书上的学员姓名（默认取自进度）",
        "cli_help_lessons": "显示课程大纲并退出",
        "cli_help_reset": "重置进度（需确认）",
        "cli_help_themes": "显示可用主题并退出",
        "cli_help_packages": "检查 psutil、pynvml 并提示针对此 Python 的 pip install",
        "cli_help_theme": (
            "启动时的主题：dark、light、ocean、lime、blue、orange、violet（或俄语名称）"
        ),
        "cli_help_theme_mode": (
            "主题模式：manual（手动选择）、system（跟随操作系统）、schedule（夜间深色，日间浅色）"
        ),
        "cli_help_theme_schedule": "schedule 模式的深色主题时间区间（默认 19:00-07:00）",
        "cli_help_language": "界面语言：ru（俄语）、en（英语）、zh（中文）",
        "cli_help_no_color": "以无颜色（单色）模式运行界面；否则忽略 NO_COLOR",
        "cli_help_no_update_check": "启动时不检查 PyPI 更新（或设 M7T_NO_UPDATE_CHECK=1）",
        "cli_help_metavar_file": "文件",
        "cli_help_metavar_dir": "目录",
        "cli_help_metavar_name": "姓名",
        "cli_help_metavar_mode": "模式",
        "cli_help_metavar_time": "时:分-时:分",
        "cli_help_metavar_code": "代码",
        # 证书：课程名称与作者行
        "course_name": "Python 从零开始",
        "certificate_author": "作者 {author}",
        # 导入错误
        "import_not_export": "该文件不是训练营进度导出文件",
        # 代码编辑器：自动补全
        "editor_keyword": "关键字",
        "editor_hint_task_context": "本题条件中的名称",
        "editor_hint_append": "list.append(x) — 追加到末尾",
        "editor_hint_extend": "list.extend(iterable) — 扩展元素",
        "editor_hint_insert": "list.insert(i, x) — 按索引插入",
        "editor_hint_remove": "list.remove(x) — 删除第一个匹配项",
        "editor_hint_pop": "list.pop() — 弹出元素",
        "editor_hint_index": "seq.index(x) — 元素的索引",
        "editor_hint_count": "seq.count(x) — 出现次数",
        "editor_hint_sort": "list.sort() — 原地排序",
        "editor_hint_reverse": "list.reverse() — 原地反转",
        "editor_hint_copy": "seq.copy() — 浅拷贝",
        "editor_hint_clear": "dict/list.clear() — 清空",
        "editor_hint_keys": "dict.keys() — 字典的键",
        "editor_hint_values": "dict.values() — 字典的值",
        "editor_hint_items": "dict.items() —（键，值）对",
        "editor_hint_get": "dict.get(key, default) — 按键取值",
        "editor_hint_split": "str.split(sep) — 分割字符串",
        "editor_hint_rsplit": "str.rsplit(sep) — 从右侧分割",
        "editor_hint_join": "sep.join(iterable) — 连接字符串",
        "editor_hint_strip": "str.strip() — 去除两端空白",
        "editor_hint_lstrip": "str.lstrip() — 去除左侧空白",
        "editor_hint_rstrip": "str.rstrip() — 去除右侧空白",
        "editor_hint_lower": "str.lower() — 转为小写",
        "editor_hint_upper": "str.upper() — 转为大写",
        "editor_hint_title": "str.title() — 每个单词首字母大写",
        "editor_hint_capitalize": "str.capitalize() — 首字母大写",
        "editor_hint_replace": "str.replace(old, new) — 替换子字符串",
        "editor_hint_startswith": "str.startswith(prefix) — 是否以之开头",
        "editor_hint_endswith": "str.endswith(suffix) — 是否以之结尾",
        "editor_hint_find": "str.find(sub) — 子字符串索引或 -1",
        "editor_hint_format": "str.format(...) — 填充值",
        "editor_hint_isdigit": "str.isdigit() — 是否全为数字",
        "editor_hint_isalpha": "str.isalpha() — 是否全为字母",
        "editor_hint_isalnum": "str.isalnum() — 是否为字母和数字",
        "editor_hint_add": "set.add(x) — 添加到集合",
        "editor_hint_union": "set.union(other) — 并集",
        "editor_hint_intersection": "set.intersection(other) — 交集",
        "editor_hint_difference": "set.difference(other) — 差集",
        "editor_hint_discard": "set.discard(x) — 删除且不报错",
        "editor_hint_partition": "str.partition(sep) — 分割为 3 部分",
        "editor_hint_zfill": "str.zfill(width) — 左侧补零",
        "editor_hint_ljust": "str.ljust(width) — 左对齐",
        "editor_hint_rjust": "str.rjust(width) — 右对齐",
        "editor_hint_sqrt": "math.sqrt(x) — 平方根",
        "editor_hint_floor": "math.floor(x) — 向下取整",
        "editor_hint_ceil": "math.ceil(x) — 向上取整",
        "editor_hint_fabs": "math.fabs(x) — 绝对值",
        "editor_hint_pow": "math.pow(x, y) — 求幂",
        "editor_hint_pi": "math.pi — 圆周率",
        "editor_hint_e": "math.e — 自然常数 e",
        "editor_hint_randint": "random.randint(a, b) — 随机整数 [a, b]",
        "editor_hint_randrange": "random.randrange(stop) — 范围内的随机数",
        "editor_hint_choice": "random.choice(seq) — 随机元素",
        "editor_hint_shuffle": "random.shuffle(seq) — 原地打乱",
        "editor_hint_sample": "random.sample(seq, k) — k 个不重复随机样本",
        "editor_hint_random": "random.random() — 小数 [0.0, 1.0)",
        "editor_hint_seed": "random.seed(a) — 初始化生成器",
        "editor_hint_connect": "sqlite3.connect(path) — 连接数据库",
        "editor_hint_error_class": "sqlite3.Error — 错误基类",
        "editor_hint_execute": "cur.execute(sql, params) — 执行 SQL 命令",
        "editor_hint_executemany": "cur.executemany(sql, rows) — 对多行执行 SQL",
        "editor_hint_fetchone": "cur.fetchone() — 取一行结果",
        "editor_hint_fetchall": "cur.fetchall() — 取全部结果行",
        "editor_hint_commit": "conn.commit() — 提交更改",
        "editor_hint_close": "conn.close() — 关闭连接",
        "editor_hint_now": "datetime.now() — 当前日期和时间",
        "editor_hint_today": "datetime.today() — 今天的日期和时间",
        "editor_hint_date": "datetime.date(...) — 日期对象",
        "editor_hint_timedelta": "datetime.timedelta(...) — 日期差",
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
        "ach_network_master": "网络达人",
        "ach_network_master_desc": "解决“网络与操作系统”模块的所有任务",
        "ach_files_master": "数据守护者",
        "ach_files_master_desc": "解决“文件与数据”模块的所有任务",
        "ach_advanced_master": "Python 大师",
        "ach_advanced_master_desc": "解决“Python 进阶”模块的所有任务",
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
    "binding_select_all_under_mouse",
    "binding_help",
    "binding_language",
    "binding_cancel",
    "binding_support",
    "binding_random",
    "binding_continue",
    "binding_reset_code",
    "binding_ai_chat",
    "binding_ask_mentor",
    "binding_copy",
    "binding_search",
    "binding_bookmarks",
    "binding_toggle_bookmark",
    "binding_cheatsheet",
    "binding_export_code",
    "binding_music",
    "binding_music_toggle",
    "binding_music_next",
    "binding_music_prev",
    "binding_music_volume_up",
    "binding_music_volume_down",
    "binding_music_sleep",
    "binding_music_favorite",
)


def apply_binding_translations(screen: object) -> int:
    """Локализовать описания биндингов экрана и приложения перед показом.

    В BINDINGS экранов и приложения подписи — литеральные ключи i18n
    ("binding_quit"). Textual копирует их в экземплярную карту биндингов
    при создании экрана, поэтому после смены языка описания нужно заменить
    вручную. Биндинг ищется по полю ``id`` (оно задано в BINDINGS и не
    меняется при замене описания), поэтому повторные вызовы после смены
    языка работают. Возвращает число заменённых описаний.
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


def apply_app_binding_translations(app: object) -> int:
    """Локализовать описания app-level биндингов (видны в футере всех экранов).

    На экранах вызывается apply_binding_translations(), но карта биндингов
    самого приложения отдельно не переводилась — пункты Ctrl+Q/Ctrl+T
    отображались сырыми ключами ("binding_quit"). Вызывается вместе с ней
    при показе и смене языка.
    """
    from dataclasses import replace as _dc_replace

    bindings_map = getattr(app, "_bindings", None)
    if bindings_map is None:
        return 0
    replaced = 0
    for key, key_bindings in list(bindings_map.key_to_bindings.items()):
        new_list = list(key_bindings)
        changed = False
        for index, binding in enumerate(new_list):
            if binding.id in BINDING_KEYS:
                new_list[index] = _dc_replace(binding, description=t(binding.id))
                changed = True
        if changed:
            bindings_map.key_to_bindings[key] = new_list
            replaced += len(new_list)
    if replaced:
        refresh = getattr(app, "refresh_bindings", None)
        if callable(refresh):
            refresh()
    return replaced


#: Полные названия языков, которые возвращает локаль Windows (``getlocale``):
#: "Russian_Russia", "English_United States", "Chinese_China".
_FULL_LANGUAGE_NAMES: Dict[str, str] = {
    "russian": "ru",
    "english": "en",
    "chinese": "zh",
    "mandarin": "zh",
    "zh-hans": "zh",
    "zh-hant": "zh",
}


def _locale_to_language(raw: Optional[str]) -> Optional[str]:
    """Свести строку локали к коду ru/en/zh или вернуть None.

    Понимает POSIX-формат ("ru_RU.UTF-8", "zh-Hans", "LANGUAGE=ru:en")
    и Windows-названия ("Russian_Russia").
    """
    if not raw:
        return None
    value = raw.split(":", 1)[0]  # "ru:en" -> "ru"
    value = value.split(".", 1)[0]  # "ru_RU.UTF-8" -> "ru_RU"
    value = value.replace("-", "_")
    prefix = value.split("_", 1)[0].lower()
    if prefix in LANGUAGES:
        return prefix
    return _FULL_LANGUAGE_NAMES.get(prefix) or _FULL_LANGUAGE_NAMES.get(
        value.lower().replace("_", "-")
    )


def detect_system_language() -> str:
    """Определить язык интерфейса по локали операционной системы.

    Используется при первом запуске, пока язык не выбран пользователем.
    Приоритет: переменные окружения POSIX (LC_ALL, LC_MESSAGES, LANGUAGE,
    LANG), затем локаль Python (на Windows отражает язык системы).
    Распознаются ru/en/zh; при неизвестной локали — язык по умолчанию (ru).
    """
    for variable in ("LC_ALL", "LC_MESSAGES", "LANGUAGE", "LANG"):
        code = _locale_to_language(os.environ.get(variable))
        if code:
            return code
    try:
        code = _locale_to_language(locale.getlocale()[0])
    except (ValueError, TypeError):
        code = None
    return code or DEFAULT_LANGUAGE


__all__ = [
    "BINDING_KEYS",
    "DEFAULT_LANGUAGE",
    "LANGUAGES",
    "apply_app_binding_translations",
    "apply_binding_translations",
    "detect_system_language",
    "get_language",
    "language_name",
    "set_language",
    "t",
    "t_raw",
]
