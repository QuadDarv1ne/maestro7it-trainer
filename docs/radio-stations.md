# Интернет-радио в Maestro7IT Code Coach

В тренажёре **26** открытых потоков без регистрации. Воспроизведение в фоне:
**Ctrl+N** → экран «Музыка и радио», или список в терминале: `maestro7it-trainer --radio`.
Нужен системный плеер (`ffplay` / `mpv` / `mplayer`; на macOS ещё `afplay`).
Избранное (**F**, ★) и громкость сохраняются в `music.json`.

## Состав каталога

| Группа | Станции (`id`) |
| --- | --- |
| **Radio Paradise** (5) | `rp_main`, `rp_mellow`, `rp_rock`, `rp_global`, `rp_aac` |
| **Россия / СНГ** (18) | `evropa_plus`, `avtoradio`, `romantika`, `vera`, `maria`, `dorognoe`, `chanson`, `hit_fm`, `maximum`, `dfm`, `jazz_fm`, `retro_fm`, `montecarlo`, `nashe`, `record`, `energy`, `loveradio`, `orfey` |
| **SomaFM** (3) | `soma_groovesalad`, `soma_indiepop`, `soma_dronezone` |

## English summary

**26** background internet radio stations (Radio Paradise, Russian hits and rock,
jazz/retro/dance, classical Orfey, Love Radio, SomaFM chill/indie). CLI catalog:
`maestro7it-trainer --radio`. Favorites and volume persist in `music.json`.

Подробные URL и жанры (ru/en/zh) печатает команда `--radio`. Перед сменой потоков
сопровождающие могут проверить доступность: `python scripts/check_radio_streams.py`.