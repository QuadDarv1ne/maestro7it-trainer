## Maestro7IT Code Coach **1.7.12**

Тренажёр Python: 42 урока, фоновое радио, перенос прогресса, прокрутка длинных экранов.

### Установка

```bash
pip install -U maestro7it-trainer
maestro7it-trainer --version
```

### Главное в версии

- **Радио:** каталог из **26** станций; CLI `maestro7it-trainer --radio`; экран музыки — избранное (**F**), таймер сна (**S**). Краткий список: [docs/radio-stations.md](radio-stations.md).
- **Перенос данных:** `--export-bundle` / `--import-bundle` (каталог с `progress.export.json`, `music.json`, `ai_config.json`, `README-transfer.txt`); sidecar-файлы у `--export` / `--import`.
- **UI:** прокрутка справочника библиотек, F1, шпаргалки; подсказка `scroll_hint` (ru/en/zh).
- **Прочее:** расширенный справочник библиотек; smoke-тест wheel с `--radio`; скрипт проверки потоков `scripts/check_radio_streams.py`.

Полный список изменений: [CHANGELOG.md](../CHANGELOG.md#1712--2026-12-25).