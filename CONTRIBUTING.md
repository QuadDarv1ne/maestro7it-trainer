# Участие в разработке Maestro7IT Code Coach

Спасибо, что хотите помочь тренажёру! Проект ведётся в ветке **`main`**:
отдельные feature-ветки не обязательны, если вы согласовали изменения
с автором школы.

Документация для пользователей: [README.md](README.md) (RU),
[README.en.md](README.en.md) (EN).

## Требования

- Python **3.9+** (в CI проверяются 3.9–3.14 на Windows, macOS, Linux).
- Git.

## Быстрый старт

```bash
git clone https://github.com/QuadDarv1ne/maestro7it-trainer.git
cd maestro7it-trainer
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -e ".[dev,syntax]"
# опционально для экспериментов в уроке мониторинга (psutil):
# pip install -e ".[dev,syntax,monitoring]"
pytest
```

Код ученика в проверке выполняется в отдельном процессе Python **без**
``python -I``, поэтому в редакторе доступны пакеты из того же
интерпретатора (`import psutil` после ``pip install psutil``). При
`ModuleNotFoundError` в "Запустить" / "Проверить" выводится подсказка
``pip install`` с путём к ``sys.executable``; extras: ``[monitoring]``,
``[gpu]`` (``pynvml``), ``[full]``. Диагностика: ``maestro7it-trainer --packages``.

Код ученика ограничен по времени (6 с) и памяти (**256 МиБ**): на
Linux/macOS — ``RLIMIT_AS`` / ``RLIMIT_DATA`` в дочернем процессе; на
Windows — Job Object в ``win_process_limit.py`` (наследуется дочерним
``python -c``). Если процесс тренажёра уже в чужом job (часть IDE/CI),
лимит может не примениться — это нормально, проверка всё равно идёт
в отдельном процессе.

На Windows пути с пробелами и длинные каталоги иногда мешают venv —
удобнее клонировать в короткий путь, например `D:\GitHub\maestro7it-trainer`.

TUI требует **Textual 8.x** (см. `pyproject.toml`). Если при запуске
ошибка ``No module named 'textual.selection'``, установлена устаревшая
версия Textual (часто после жёсткого пина ``<2``). Переустановите из исходников:

```powershell
pip install -U -e ".[full,syntax]"
python -m maestro7it_trainer --version
```

Запускайте тренажёр в **Windows Terminal** (или другом полноценном
терминале), не в оболочке без TUI.

На Linux/macOS системная тема (`theme_mode.detect_system_theme`) опирается
на `gsettings` / `kreadconfig*` / `defaults`; без них тренажёр всё равно
стартует, но по умолчанию считает тему тёмной. Проверка: `pytest tests/test_theme_mode.py`.

## Проверки перед отправкой

```bash
ruff check .
ruff format --check .
mypy maestro7it_trainer
pytest
```

Рекомендуется **pre-commit** (те же правила, что в CI):

```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

GitHub Actions ([`.github/workflows/ci.yml`](.github/workflows/ci.yml))
запускает ruff, mypy, pytest на матрице ОС/Python, job **Content** (эталонные
решения и lint переводов), проверку покрытия (не ниже 85%, `pytest --cov`,
см. `[tool.coverage.report]` в `pyproject.toml`).

## Контент курса (задачи и переводы)

- Уроки и задачи: `maestro7it_trainer/content/*.py`, сборка списка в
  `content/__init__.py`.
- Подсказки: `maestro7it_trainer/content/hints.py` (ключ = id задачи,
  например `l14t2`).
- Переводы: `content/en.py`, `content/zh*.py`; структура как в
  `content/localized.py`. Любое изменение **тестов или ожидаемого вывода**
  в переводе должно проходить `pytest tests/test_content.py tests/test_content_i18n.py`.
- Имена учеников в русских примерах: пул в
  [`content/names.py`](maestro7it_trainer/content/names.py). Скрипт
  [`scripts/redistribute_names.py`](scripts/redistribute_names.py) гоняют
  **один раз** от чистого контента; часть задач после него правят вручную
  (см. комментарий в скрипте).

Новая задача: эталонное `solution` обязано проходить все `tests` —
проверка в `tests/test_content.py::test_reference_solutions_pass`.

Чеклист новой задачи:

1. Добавить словарь задачи в модуль урока (`content/*.py`): `id`, `title`,
   `statement`, `kind`, `xp`, `starter`, `tests`, `solution` (+ `target` для
   `kind: func`).
2. Подсказка в `content/hints.py` с тем же `id`.
3. Переводы в `content/en.py` и `content/zh_*.py` (ключи `task.<id>`,
   `hint.<id>`), без кириллицы в en/zh — ловит `test_content_i18n`.
4. `pytest tests/test_content.py tests/test_content_i18n.py`.
5. Для задач с «хрупкой» логикой после смены имён — запись в
   `scripts/name_task_repairs.py`.

## Стиль кода

- Форматирование и линт: **ruff** (длина строки 100, см. `pyproject.toml`).
- Типы: **mypy** для пакета `maestro7it_trainer`.
- Минимальный diff: не смешивайте несвязанные правки в одном коммите.
- Комментарии — только там, где логика неочевидна.

## Сообщения коммитов

Кратко, на русском или английском, в духе истории репозитория:

- `fix(ui): …` — исправление интерфейса или CLI;
- `content: …` — задачи, подсказки, переводы;
- `docs: …` / `docs(todo): …` — документация;
- `ci: …` — GitHub Actions.

## Перенос прогресса (экспорт/импорт)

`ProgressStore.export_progress` пишет JSON с полем `format`:
`maestro7it-trainer-progress`. CLI `--export FILE` дополнительно копирует
`music.json` и `ai_config.json` из каталога данных в
`<имя FILE без .json>.music.json` и `.ai_config.json` рядом с `FILE`.

`--import FILE` загружает прогресс; если sidecar-файлы есть в том же
каталоге, они восстанавливаются в каталог данных (и при `--merge`).

`--export-bundle DIR` / `--import-bundle DIR` — тот же набор в одной
папке: `progress.export.json`, `music.json`, `ai_config.json` (без префиксов
в имени) и `README-transfer.txt` с командой восстановления. Тесты:
`tests/test_export_import.py`, `tests/test_scroll_screens.py`.

## Релизы и PyPI (для сопровождающих)

Версия в `pyproject.toml`, `maestro7it_trainer/__init__.py` и `.bumpversion.cfg`
синхронизируется через **bump2version**:

```bash
pip install bump2version
bump2version patch   # или minor / major
git push origin main --tags
```

Тег `v*` запускает [`.github/workflows/release.yml`](.github/workflows/release.yml):

1. Сборка sdist и wheel.
2. **SLSA provenance** — attestations артефактов сборки (GitHub).
3. Smoke-тест колеса на нескольких ОС/Python.
4. Публикация на PyPI с **Trusted Publishing** (OIDC) и attestations PyPI.
5. Прикрепление `dist/*` к **GitHub Release**.

Чеклист **перед** тегом: `pytest`, `tests/test_metadata.py` (версия в README/
`pyproject.toml`/`.bumpversion.cfg`). При смене URL радио — опционально
`python scripts/check_radio_streams.py` (не в CI).

Чеклист после релиза:

1. `CHANGELOG.md` — запись для версии (дата, заметные изменения).
2. `README.md` / `README.en.md` — версия в шапке, при необходимости цифры курса.
3. `pyproject.toml` description — согласован с числом уроков/задач.
4. Тег на GitHub и статус workflow **release** / PyPI (пакет доступен).
5. При изменении интерфейса — ключи `i18n` ru/en/zh и справка **Ctrl+?** / **F1**
   (включая новые флаги CLI, например `--radio`).

Проверка provenance (после релиза):

```bash
pip install maestro7it-trainer
# attestations PyPI см. документацию PyPI / gh attestation verify (GitHub CLI)
```

Локальные каталоги `dist/` и `build/` в git не коммитятся (см. `.gitignore`).

## Веб-витрина (read-only)

Каталог `web_demo/` — статические HTML с теорией l01–l12 (ru и `en/`) для сайта школы.
Пересборка из актуального контента:

```bash
python scripts/build_web_demo.py --locale all
```

Публикация: workflow **Pages** (GitHub Pages). В настройках репозитория
**Settings → Pages → Build and deployment: GitHub Actions**.

## Сборка в один файл (эксперимент)

Для классных ПК **без** установленного Python можно собрать бинарник
**PyInstaller** (не заменяет `pip install maestro7it-trainer`):

```powershell
# Windows, из корня репозитория
pip install -e ".[bundle,syntax]"
.\scripts\build_onefile.ps1
# dist\maestro7it-trainer.exe
```

```bash
# Linux / macOS
pip install -e ".[bundle,syntax]"
./scripts/build_onefile.sh
```

Ограничения: размер файла больше, чем у чистого PyPI; подсветка
синтаксиса требует `tree_sitter` внутри бандла; обновления — только
новой сборкой. В GitHub: Actions → **Bundle (experimental)** →
Run workflow (артефакт для Windows).

**Nuitka** (отдельно от PyInstaller, тот же сценарий «классный ПК без
Python»):

```powershell
pip install -e ".[nuitka,syntax]"
.\scripts\build_nuitka.ps1
# dist\maestro7it-trainer-nuitka.exe
```

```bash
pip install -e ".[nuitka,syntax]"
./scripts/build_nuitka.sh
# dist/maestro7it-trainer-nuitka
```

В GitHub: Actions → **Nuitka (experimental)**. После сборки в логе job
печатается размер артефакта — ориентир для таблицы ниже.

### PyInstaller и Nuitka — сравнение (Windows one-file, эксперимент)

Оба варианта — для ПК **без** установленного Python; основной способ
установки остаётся `pip install maestro7it-trainer` с PyPI.

| | PyInstaller | Nuitka |
| --- | --- | --- |
| Extra в `pyproject.toml` | `[bundle,syntax]` | `[nuitka,syntax]` |
| Скрипт (Windows) | `scripts/build_onefile.ps1` | `scripts/build_nuitka.ps1` |
| CI workflow | **Bundle (experimental)** | **Nuitka (experimental)** |
| Артефакт | `dist/maestro7it-trainer.exe` | `dist/maestro7it-trainer-nuitka.exe` |
| Время сборки в CI | Обычно **короче** (упаковка + `collect-all`) | Обычно **дольше** (компиляция в C) |
| Размер one-file | Смотрите шаг *Report artifact size* в логе CI; порядок **~50–90 МиБ** с Textual и `tree_sitter` | Аналогично; разница по сборке, не гарантирована |
| Textual 8.x | `--collect-all textual` в PyInstaller | `--include-package=textual` |
| Локали курса en/zh | Явные `--hidden-import` для `content.en`, `zh_*` | Весь пакет `maestro7it_trainer` |
| Linux / macOS | `build_onefile.sh` | `build_nuitka.sh` |
| Отладка «не стартует» | Проще пересобрать, чаще ложные срабатывания AV | Дольше цикл сборки |
| Совместимость TUI | Smoke: `--version`, главное меню; при сбоях — `pip install` | То же |

Если бинарник не запускается или антивирус его блокирует — используйте
venv + PyPI; для класса удобнее `scripts/quickstart.ps1` / `.sh`.

## Безопасность

Не открывайте issue с API-ключами. Настройки ИИ-чата хранятся локально в
`ai_config.json` в каталоге данных приложения, не в репозитории.

## Вопросы

Школа Maestro7IT: [school-maestro7it.ru](https://school-maestro7it.ru/),
репозиторий: [github.com/QuadDarv1ne/maestro7it-trainer](https://github.com/QuadDarv1ne/maestro7it-trainer).