# Maestro7IT Code Coach

[![CI](https://github.com/QuadDarv1ne/maestro7it-trainer/actions/workflows/ci.yml/badge.svg)](https://github.com/QuadDarv1ne/maestro7it-trainer/actions/workflows/ci.yml)
[![Pages](https://github.com/QuadDarv1ne/maestro7it-trainer/actions/workflows/pages.yml/badge.svg)](https://github.com/QuadDarv1ne/maestro7it-trainer/actions/workflows/pages.yml)
[![PyPI](https://img.shields.io/pypi/v/maestro7it-trainer)](https://pypi.org/project/maestro7it-trainer/)
[![Python](https://img.shields.io/pypi/pyversions/maestro7it-trainer)](https://pypi.org/project/maestro7it-trainer/)
[![License](https://img.shields.io/badge/license-commercial-blue)](https://github.com/QuadDarv1ne/maestro7it-trainer/blob/main/LICENSE)
[![Документация RU](https://img.shields.io/badge/docs-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-blue)](https://github.com/QuadDarv1ne/maestro7it-trainer/blob/main/README.md)

**An interactive Python trainer in your terminal.**

Solve tasks, run your code, get instant feedback, earn XP and keep a daily learning streak.

![Main menu](https://raw.githubusercontent.com/QuadDarv1ne/maestro7it-trainer/main/docs/01_main_menu.png)

**Author:** Maksim Igorevich Dupley

**Maestro7IT Programming School**

**Website:** [school-maestro7it.ru](https://school-maestro7it.ru/)

**Email:** maksimqwe42@mail.ru

**Version:** 1.7.12

> 🇷🇺 Русская документация: [README.md](https://github.com/QuadDarv1ne/maestro7it-trainer/blob/main/README.md)

---

## Features

- **164 tasks in 42 lessons** — "Python from scratch": lessons 1–40
  (**142 core tasks** for the certificate and "Code Maestro" achievement),
  plus five extra modules (**SQL**, **Algorithms**, **Networking & OS**,
  **Files & Data**, **Advanced Python**). Optional bonuses: **mini-projects**
  (l41) and **system monitoring** (l42, optional `psutil`).
- **Automatic checking in a separate process.** Student code runs in an
  isolated interpreter with a time limit: an infinite loop never freezes
  the trainer, and errors show a readable traceback.
- **Two task types:** stdin/stdout tasks and function/class writing
  tasks (hidden unit tests call your code and compare results).
- **XP, levels and daily streak.** +10 XP bonus for solving on the
  first attempt. 9 levels — from "Novice" to "Maestro".
- **13 achievements** — from "First step" to "Code Maestro": daily
  streaks (and the all-time record), half of the course, fully completed
  SQL, Algorithms, Networking & OS, Files & Data and Advanced Python
  modules.
- **AI mentor chat** (`Ctrl+G`) — ask about Python and course tasks
  right in the trainer. Works out of the box: free Pollinations by
  default (no key), any OpenAI-compatible provider via the
  `MAESTRO7IT_AI_API_KEY`, `MAESTRO7IT_AI_BASE_URL` and `MAESTRO7IT_AI_MODEL`
  environment variables or the `/key`, `/url`, `/model` chat commands. The mentor
  guides your thinking instead of handing out ready solutions.
  On the task screen `Ctrl+G` attaches the statement and your code to
  the question; after a failed check an "Explain error" button sends
  the test results to the chat.
- **Background music and radio** (`Ctrl+N` or the "Music and radio" menu
  item) — listen to internet radio
  (**26** internet stations: Radio Paradise, SomaFM; Evropa Plus, Hit FM,
  MAXIMUM, DFM, Avtoradio, Romantika, Jazz, Retro FM, Monte Carlo, Vera,
  Maria, Dorozhnoe, Chanson, Nashe Radio, Record, Energy, Love Radio, Orfey)
  or local music folders while you code. On the "Music and radio" screen:
  Enter to play a station, `Space` — play/stop, `N`/`P` — track,
  `+`/`−` — volume, `S` — sleep timer (15/30/60 min), `F` — favorites
  (★, stored in `music.json`). Music keeps
  playing while you switch screens and stops when the app exits — including
  when you close the terminal window. No extra
  dependencies — uses the player already installed on your system
  (`ffplay`/`mpv`/`mplayer`; plus `afplay` on macOS). Volume and the last
  source are stored in `music.json`.
  Station list in the terminal: `maestro7it-trainer --radio`.
  Short catalog: [docs/radio-stations.md](docs/radio-stations.md).

  ![Music and radio screen: Radio Paradise stations and playlist](https://raw.githubusercontent.com/QuadDarv1ne/maestro7it-trainer/main/docs/08_music.png)
- **Activity heatmap** on the main menu — 4 weeks of practice shown
  as GitHub-style squares. `--stats` and `--report` also show the total
  time spent on tasks.
- **A hint for every task** (`Ctrl+H`) — points you in the right
  direction without giving the answer; no effect on XP or attempts.
- **Difficulty stars** — every task is marked ★ (20 XP), ★★ (30 XP)
  or ★★★ (40 XP): visible in the task list and on the task screen.
- **Progress is saved between sessions** on disk: XP, solved tasks,
  daily streak, attempt statistics.
- **Run without checking** — the "Run" button executes your code with
  any input; experiment as much as you like.
- **8 color themes** — lavender (default), dark, light, ocean, lime, blue,
  orange, violet.
  Switch on the fly (`Ctrl+T`) with live preview; your choice is
  remembered between launches.
- **Auto theme by system and time** — "System" mode follows the OS
  dark/light preference, "Schedule" mode uses a dark theme at night
  and a light theme during the day (customizable interval).
- **Drag a code file into the editor** — the terminal pastes the file
  path, and the trainer loads the file contents into the editor.
- **Python syntax highlighting in the code editor** (optional, see below).
- **Lessons open in order**: the next one unlocks when you solve at
  least half of the previous lesson's tasks.
- **Resume where you left off** — menu item and **Ctrl+U** (last or next
  unsolved task).
- **Spaced review** — 1→3→7→14 day intervals; **Ctrl+P** prefers due reviews.
- **Code drafts** saved in progress with an on-screen indicator.
- **Works offline** — internet for install; AI chat and the optional daily
  PyPI update check can be disabled (`--no-update-check`, `M7T_NO_UPDATE_CHECK=1`).
- **Compatible with Python 3.9-3.14** on Windows, macOS and Linux.

## Browser showcase

Read-only theory for the **first twelve lessons** (l01–l12: from `print()` to
slicing) — static HTML in [`web_demo/`](web_demo/). Enable **GitHub Pages** (Settings → Pages → GitHub Actions);
workflow **Pages** deploys to
[quaddarv1ne.github.io/maestro7it-trainer](https://quaddarv1ne.github.io/maestro7it-trainer/).
Tasks and auto-check stay in the terminal trainer (`pip install maestro7it-trainer`).

## Installation

```bash
pip install maestro7it-trainer
```

Optional: Python syntax highlighting in the code editor:

```bash
pip install "maestro7it-trainer[syntax]"
```

For the monitoring lesson and `psutil` in the editor:

```bash
pip install "maestro7it-trainer[monitoring]"
# or: pip install "maestro7it-trainer[full]"
# NVIDIA GPU: pip install "maestro7it-trainer[gpu]"  → import pynvml
```

Check what is installed in **this** Python: `maestro7it-trainer --packages`.

Student code runs under the same Python as the trainer. On `ModuleNotFoundError`,
the UI suggests a `pip install` command for that interpreter.

## Running

```bash
maestro7it-trainer        # interactive trainer
```

**Linux and macOS:** a UTF-8 terminal is enough (usually the default). For
`--theme-mode system`, GNOME needs `gsettings` (e.g. `libglib2.0-bin` on
Debian/Ubuntu); KDE Plasma needs `kreadconfig6` or `kreadconfig5`. On macOS
the OS theme is read via `defaults` when it is on `PATH`. Over SSH: `ssh -t user@host maestro7it-trainer`. If the TUI fails to start,
run `export TERM=xterm-256color` first. For scripted setups you can set
`M7T_ALLOW_NON_TTY=1` (the TUI may behave oddly without a real terminal). Drag-and-drop accepts a plain path or a `file:///…` URI
(common in GNOME Terminal and iTerm2).

Other commands:

```bash
maestro7it-trainer --stats     # student progress in the terminal
maestro7it-trainer --report    # detailed per-lesson report (for instructors)
maestro7it-trainer --report --report-format html --report-output report.html
                               # HTML for print-to-PDF in a browser
maestro7it-trainer --lessons   # course syllabus
maestro7it-trainer --next      # the next task to solve
maestro7it-trainer --daily-goal 5   # daily goal: 5 tasks per day
maestro7it-trainer --reset     # reset progress
maestro7it-trainer --themes    # list color themes
maestro7it-trainer --theme ocean   # start in the "Ocean" theme
maestro7it-trainer --theme-mode system   # follow the OS theme
maestro7it-trainer --theme-mode schedule --theme-schedule 20:00-08:00
                               # dark theme at night on a custom schedule
maestro7it-trainer --export backup.json       # progress; also backup.music.json, backup.ai_config.json if present
maestro7it-trainer --import backup.json       # progress; restores backup.music.json, backup.ai_config.json if present
maestro7it-trainer --import backup.json --merge   # merge progress; sidecars still restored when present
maestro7it-trainer --export-bundle ./my-backup/   # folder: progress.export.json, music.json, ai_config.json, README-transfer.txt
maestro7it-trainer --import-bundle ./my-backup/   # restore from folder (handy on a USB stick)
maestro7it-trainer --certificate   # course completion certificate
maestro7it-trainer --certificate cert.html --name "Name"   # printable HTML certificate
maestro7it-trainer --class-report ./exports   # class summary from progress.json files
maestro7it-trainer --no-color   # monochrome mode (NO_COLOR is ignored by default)
maestro7it-trainer --no-update-check   # skip PyPI update check on TUI startup
maestro7it-trainer --exam        # exam mode (no hints or AI)
maestro7it-trainer --success-bell   # bell on successful check
maestro7it-trainer --libraries      # library reference in the terminal
maestro7it-trainer --libraries-export libref.md
maestro7it-trainer --radio          # catalog of 26 internet stations (id, genre, URL)
maestro7it-trainer --export p.json --student-label Ann
maestro7it-trainer --version   # version
```

Running as a module also works: `python -m maestro7it_trainer`.

## Keyboard controls

| Key | Action |
| --- | --- |
| `↑` / `↓` | select lesson or task |
| `Enter` | open lesson / task |
| `Ctrl+R` | run code ("Run" button) |
| `Ctrl+S` | check task ("Check" button) |
| `Ctrl+H` | task hint ("Hint" button) |
| `Ctrl+O` | reset the task code to the starter |
| `Alt+←` / `Alt+→` | previous / next task |
| `Ctrl+P` | random task / due spaced review |
| `Ctrl+U` | resume (last or first unsolved task) |
| `Ctrl+G` | AI mentor chat |
| `F1` / `Ctrl+?` | keyboard help |
| `Ctrl+F` | search the course (title, task id, theory) |
| `Ctrl+B` | bookmarks menu / toggle bookmark on a task |
| `Ctrl+K` | Python cheat sheet |
| `Ctrl+N` | music and radio (background listening) |
| `Shift+Ctrl+S` | save task code to `exports/<id>.py` |
| `Ctrl+T` | pick color theme |
| `Ctrl+A` | achievements; in a text field — select all text |
| `Shift+Ctrl+A` | select the text block under the mouse cursor |
| `Esc` | go back |
| `Ctrl+Q` | quit the trainer |

Each line in the "Input for input()" field is an answer to the next
`input()` call of your program.

![Lesson screen: theory and task list](https://raw.githubusercontent.com/QuadDarv1ne/maestro7it-trainer/main/docs/02_lesson.png)

![Task screen: statement, code editor and check results](https://raw.githubusercontent.com/QuadDarv1ne/maestro7it-trainer/main/docs/03_task_check.png)

## Color themes

Seven palettes to choose from — switch on the fly with `Ctrl+T` and a
live preview. Your choice is saved and restored on the next launch.

Three theme modes (buttons on the `Ctrl+T` screen or the `--theme-mode` flag):

| Mode | Flag | Behavior |
| --- | --- | --- |
| Manual | `--theme-mode manual` | theme is picked from the list and remembered |
| System | `--theme-mode system` | dark/light theme follows the OS appearance (Windows, macOS, Linux/GNOME/KDE), switching on the fly |
| Schedule | `--theme-mode schedule` | dark theme at night, light during the day; interval set by `--theme-schedule HH:MM-HH:MM` (default 19:00-07:00) |

The `--theme` flag sets a one-shot theme and takes priority over auto switching.

| Theme | Flag | Mood |
| --- | --- | --- |
| Lavender | `--theme lavender` | light lavender-violet (default) |
| Dark | `--theme dark` | graphite with teal accents |
| Light | `--theme light` | daylight mode for bright terminals |
| Ocean | `--theme ocean` | deep blue-teal |
| Lime | `--theme lime` | juicy lime and green |
| Blue | `--theme blue` | calm night blue |
| Orange | `--theme orange` | warm sunset amber |
| Violet | `--theme violet` | lavender and deep indigo |

![Theme picker](https://raw.githubusercontent.com/QuadDarv1ne/maestro7it-trainer/main/docs/04_themes.png)

| Light | Ocean |
| --- | --- |
| ![Light theme](https://raw.githubusercontent.com/QuadDarv1ne/maestro7it-trainer/main/docs/05_theme_light.png) | ![Ocean theme](https://raw.githubusercontent.com/QuadDarv1ne/maestro7it-trainer/main/docs/06_theme_ocean.png) |

List themes in the terminal: `maestro7it-trainer --themes`.

## Course syllabus

| # | Lesson | Topics |
| --- | --- | --- |
| 1 | First steps: print() | text output |
| 2 | Variables | assignment, printing variables |
| 3 | Numbers and arithmetic | `//`, `%`, `**` |
| 4 | Strings | `len()`, `upper()`, string repetition |
| 5 | Reading input: input() | `int()`, multiple values |
| 6 | Conditions: if / else | comparisons, even/odd |
| 7 | elif and logical operators | `and`, `or`, leap year |
| 8 | while loop | countdown, running sum |
| 9 | for loop and range() | multiplication table, stairs |
| 10 | Lists | indexes, `len()`, `sum()`, `in` |
| 11 | List methods | `append`, `remove`, sorting |
| 12 | Slices | slice step, string reversal |
| 13 | Tuples and unpacking | swapping values, min/max |
| 14 | Dictionaries | keys and values, `values()` |
| 15 | Sets | `&`, `-`, unique elements |
| 16 | Functions | `def`, `return` |
| 17 | Arguments and return | default values |
| 18 | Lambda and list comprehensions | `key=len`, comprehensions |
| 19 | Modules and import | `math`, `random` |
| 20 | Error handling | `try / except`, exception types |
| 21 | Files | `open`, modes, `with` |
| 22 | Classes and objects | `__init__`, `self`, methods |
| 23 | Inheritance and __str__ | overriding methods |
| 24 | Combining knowledge | frequency dictionary, FizzBuzz |
| 25 | Final project | class gradebook: averages and a report |

**Extra module "SQL"** — SQLite databases from the standard library:

| # | Lesson | Topics |
| --- | --- | --- |
| 26 | Database: first tables | `sqlite3`, CREATE TABLE, INSERT, WHERE, LIKE |
| 27 | Queries: sorting and aggregates | ORDER BY, LIMIT, COUNT, AVG |
| 28 | Modifying data | UPDATE, DELETE, PRIMARY KEY |

**Extra module "Algorithms"**:

| # | Lesson | Topics |
| --- | --- | --- |
| 29 | Search: linear and binary | O(n) and O(log n), insertion point |
| 30 | Sorting | bubble sort, selection sort, merging lists |
| 31 | Recursion | factorial, Fibonacci, fast exponentiation |

**Extra module "Networking & OS"** — standard-library networking and
system tools:

| # | Lesson | Topics |
| --- | --- | --- |
| 32 | Networking: addresses, ports, sockets | IPv4, ports, `socket`, localhost |
| 33 | HTTP requests without libraries | URL params, `quote/unquote`, status codes |
| 34 | OS: paths, environment and time | `pathlib`, environment, `datetime`, timing |

**Extra module "Files & Data"** — text data exchange formats:

| # | Lesson | Topics |
| --- | --- | --- |
| 35 | JSON: a dict to a string and back | `json.dumps/loads`, `indent`, `ensure_ascii` |
| 36 | JSON: config files and API data | `json.dump/load`, `FileNotFoundError`, record fields |
| 37 | CSV: tables and exports | separators, `DictReader` approach, columns |

**Extra module "Advanced Python"** — higher-order functions and lazy
evaluation:

| # | Lesson | Topics |
| --- | --- | --- |
| 38 | Decorators | functions as objects, wrappers, call counters, `memoize` cache |
| 39 | Generators | `yield`, endless sequences, pipelines, `chunks` |
| 40 | Context managers | `__enter__/__exit__`, `@contextmanager`, silencing errors |

**Bonus lessons** (not required for the certificate; unlocked from the start):

| # | Lesson | Topics |
| --- | --- | --- |
| 41 | Mini-projects | grade journal, CSV export |
| 42 | System monitoring | RAM, CPU, disk, network; optional `psutil` |

## XP and levels

Each solved task earns 20-40 XP depending on difficulty, plus a
**+10 XP bonus for the first attempt**. Core course (142 tasks): **4270**
base XP, up to **5690** with first-try bonuses. All **164** tasks: **4970**
base XP, up to **6610** with bonuses — enough for the top "Maestro" level.

| Level | Name | XP threshold |
| --- | --- | --- |
| 1 | Novice | 0 |
| 2 | Student | 100 |
| 3 | Practitioner | 250 |
| 4 | Coder | 450 |
| 5 | Engineer | 700 |
| 6 | Master | 1000 |
| 7 | Expert | 1400 |
| 8 | Guru | 1900 |
| 9 | Maestro | 2500 |

The daily streak grows when you solve at least one task every day and
resets after a missed day. Progress is stored as JSON in the user data directory (`M7T_HOME`
overrides the path). Defaults: Linux —
`~/.local/share/maestro7it-trainer/`, macOS —
`~/Library/Application Support/maestro7it-trainer/` (Unix dirs are
created with owner-only permissions). The same folder holds `ai_config.json`,
`music.json` (radio and volume). Moving to another PC: `--export-bundle folder/` and `--import-bundle folder/`
(preferred), or `--export` / `--import` with `backup.music.json` and
`backup.ai_config.json` next to the JSON file.

## Hints and achievements

Every task comes with a hint: it names the function, method or technique
you need, but never writes the code for you. Open it with the "Hint"
button or `Ctrl+H`; it does not consume attempts and does not affect XP.

Achievements unlock automatically after solving tasks:

| Icon | Achievement | Condition |
| --- | --- | --- |
| ★ | First step | first task solved |
| ✦ | Warm-up | first lesson fully completed |
| ● | Ten | 10 tasks solved |
| ⚑ | Three days in a row | 3-day streak |
| ☀ | Week of discipline | 7-day streak |
| ⚙ | Engineer | 700 XP ("Engineer" level) |
| ▤ | SQL keeper | all "SQL" module tasks |
| λ | Algorithmist | all "Algorithms" module tasks |
| ⌘ | Networker | all "Networking & OS" module tasks |
| ≡ | Data keeper | all "Files & Data" module tasks |
| ∞ | Python master | all "Advanced Python" module tasks |
| ◆ | Equator | half of the course tasks |
| ♛ | Code Maestro | all 142 core tasks (bonus l41/l42 optional) |

Unlocked achievements are visible in the main menu panel and in
`maestro7it-trainer --stats`; each unlock shows an on-screen notification.

## AI mentor chat

The `Ctrl+G` key opens a dialog with an AI assistant: ask about a lesson
topic, walk through an error or request an explanation of a technique.
The mentor is instructed to guide the student's thinking, not to hand out
ready solutions to course tasks.

![AI mentor chat: syntax highlighting and a copy button](https://raw.githubusercontent.com/QuadDarv1ne/maestro7it-trainer/main/docs/07_ai_chat.png)

On the task screen `Ctrl+G` automatically attaches the current task
statement and your code to the question — no manual copying needed. After
a failed check an "Explain error" button appears in the results: the chat
opens right away with the test results. `Ctrl+C` copies the mentor's last
reply to the clipboard, and the "⧉" icon in the corner of each code block
copies the code itself in one click. In free mode the chat politely asks to wait
between requests (provider limit ~1 request per 45 seconds) and sends the
question itself after the pause — including automatically when the
provider answers with its rate-limit error. Code blocks in mentor answers
are rendered with syntax highlighting.

The chat works out of the box: the default provider is free Pollinations
(anonymous access without a key or registration, rate limit is roughly
one request per 45 seconds). Any OpenAI-compatible API is supported with
no new dependencies (stdlib `urllib`). Configure with environment variables:

| Variable | Purpose | Default |
| --- | --- | --- |
| `MAESTRO7IT_AI_API_KEY` | API key (required by Groq and other providers; the default works without it) | — |
| `MAESTRO7IT_AI_BASE_URL` | provider base URL | `https://text.pollinations.ai/openai` |
| `MAESTRO7IT_AI_MODEL` | model name | `openai` |

Examples: Groq (free tier, key required) —
`MAESTRO7IT_AI_API_KEY=...` + `MAESTRO7IT_AI_BASE_URL=https://api.groq.com/openai/v1`
and `MAESTRO7IT_AI_MODEL=llama-3.3-70b-versatile`; **Ollama** (on your machine) —
run `ollama serve`, pull a model (`ollama pull llama3.2`), then
`MAESTRO7IT_AI_BASE_URL=http://127.0.0.1:11434/v1`,
`MAESTRO7IT_AI_API_KEY=ollama` (any non-empty string if the server allows it),
`MAESTRO7IT_AI_MODEL=llama3.2`; **LM Studio** — same idea with its local
OpenAI-compatible URL (often `http://127.0.0.1:1234/v1`) and loaded model name;
Selectel — your own URL and key.

Without environment variables the settings can be made right in the chat via
slash commands: `/key KEY`, `/url URL`, `/model MODEL`, `/status` — settings
are saved to the `ai_config.json` file in the trainer data directory
(environment variables take priority over the file). Optional
`"fallback_urls": ["https://…"]` tries another endpoint after 429/5xx.

## PC Info script examples

The [`examples/pcinfo/`](examples/pcinfo/) directory contains two educational scripts written
in pure Python (standard library only, nothing to install): **sysinfo.py** — a system and
hardware report, **netinfo.py** — a network report. They accompany the "Networks and OS" and
"Files and data" course modules as a sample of working with `subprocess`, `pathlib`, `json`
and parsing OS utility output on Windows, Linux and macOS. Full documentation — see
[`examples/pcinfo/README.md`](examples/pcinfo/README.md) (in Russian).

### Quick start

```bash
# Windows (py) / Linux, macOS (python3)
py examples/pcinfo/sysinfo.py
py examples/pcinfo/netinfo.py --offline
```

Flags: `--json [FILE]` — machine-readable report, `--offline` — skip external requests,
`--no-color` — no ANSI colors, `--help` — help. Full data (SMBIOS, SMART, temperatures)
requires administrator/root. Its own 48 checks: `python3 tests/test_parsers.py` inside
`examples/pcinfo/`.

<details>
<summary><b>Example: sysinfo.py — system and hardware (open)</b></summary>

```text

╔══════════════════════════════════════════════════════════════════╗
║                 ИНФОРМАЦИЯ О СИСТЕМЕ И ЖЕЛЕЗЕ ПК                 ║
║                                                                  ║
║         v2.0  ·  Windows  ·  maksi  ·  12.12.2026 21:15          ║
╚══════════════════════════════════════════════════════════════════╝
  [!] Запуск без прав администратора/root — часть данных (SMBIOS, SMART, температуры) может отсутствовать.

╔══════════════════════════════════════════════════════════════════╗
║             1. ОПЕРАЦИОННАЯ СИСТЕМА И ОБЩИЕ СВЕДЕНИЯ             ║
╚══════════════════════════════════════════════════════════════════╝
  Имя компьютера ................. HMB15
  Пользователь ................... maksi
  Права запуска .................. обычный пользователь
  Версия Windows ................. Windows 10 Pro 24H2 (build 26100)
  Архитектура .................... AMD64
  Время работы (аптайм) .......... 1 ч 51 мин
  Текущее время .................. 12.12.2026 21:15:56
  Процессов запущено ............. 501

╔══════════════════════════════════════════════════════════════════╗
║                2. МАТЕРИНСКАЯ ПЛАТА, BIOS И КОРПУС               ║
╚══════════════════════════════════════════════════════════════════╝
  Производитель ПК ............... HONOR
  Модель ПК ...................... BMH-WDX9
  Материнская плата .............. HONOR BMH-WDX9-PCB
  Версия платы ................... M1090
  Производитель BIOS ............. HONOR
  Версия BIOS .................... 1.15
  Дата BIOS ...................... 11.0-1.-20
  Тип корпуса .................... Ноутбук (Notebook)

╔══════════════════════════════════════════════════════════════════╗
║                        3. ПРОЦЕССОР (CPU)                        ║
╚══════════════════════════════════════════════════════════════════╝
  Модель ......................... AMD Ryzen 7 5700U with Radeon Graphics
  Производитель .................. AuthenticAMD
  Физических ядер ................ 8
```

</details>

<details>
<summary><b>Example: netinfo.py — network (open)</b></summary>

```text

╔══════════════════════════════════════════════════════════════════╗
║                  СЕТЕВАЯ ИНФОРМАЦИЯ КОМПЬЮТЕРА                   ║
║                                                                  ║
║         v2.0  ·  Windows  ·  maksi  ·  12.12.2026 21:15          ║
╚══════════════════════════════════════════════════════════════════╝

╔══════════════════════════════════════════════════════════════════╗
║                       1. СЕТЕВЫЕ ИНТЕРФЕЙСЫ                      ║
╚══════════════════════════════════════════════════════════════════╝
    • Подключение по локальной сети [TAP-Windows Adapter V9], Disconnected, 1 Gbps, MAC 00-FF-C9-26-88-E1
    • vEthernet (Default Switch) [Hyper-V Virtual Ethernet Adapter], Up, 10 Gbps, MAC 00-15-5D-1F-E4-00
    • Беспроводная сеть 2 [Qualcomm FastConnect 6900 Wi-Fi 6E Dual Band Simultaneous (DBS) WiFiCx Network Adapter #4], Disconnected, 0 bps, MAC 3A-D5-7A-E9-7B-1B
    • Ethernet [VirtualBox Host-Only Ethernet Adapter], Up, 1 Gbps, MAC 0A-00-27-00-00-08
    • Беспроводная сеть [Qualcomm FastConnect 6900 Wi-Fi 6E Dual Band Simultaneous (DBS) WiFiCx Network Adapter #4], Up, 2.9 Gbps, MAC 38-D5-7A-E9-7B-1B



╔══════════════════════════════════════════════════════════════════╗
║                        3. ШЛЮЗ И МАРШРУТЫ                        ║
╚══════════════════════════════════════════════════════════════════╝
  Шлюз по умолчанию .............. 192.168.31.1 (Беспроводная сеть, метрика 0+30)
```

</details>

<details>
<summary><b>Inside the scripts (open)</b></summary>

1. **Helpers** — colors and frames, safe command execution (`run`/`run_shell` never raise),
   parsers for `/proc`, `ifconfig`, `system_profiler`, `dmidecode`, the PowerShell
   `ps_objects` parser.
2. **JSON layer** — with `--json` the `kv`/`bullet`/`note`/`warn` functions write to the
   `DATA` dict instead of printing: section logic is shared between text and JSON.
3. **Sections** — `section_*` functions (a failing section never breaks the report), each
   OS has its own branch: `_linux` / `_windows` / `_macos`.
4. **`main()`** — argparse, header, `SECTIONS` walk, warnings summary
   (almost full disks, battery wear, missing gateway, etc.).

To add your own section: write a `def section_mymodule()` following the existing pattern
and add it to the `SECTIONS` list at the bottom of the file.

</details>

## Project structure

```
maestro7it-trainer/
├── pyproject.toml              # package metadata
├── examples/pcinfo/            # sample sysinfo.py and netinfo.py (stdlib)
├── scripts/                    # content tools, quickstart.ps1 / .sh
├── .pre-commit-config.yaml     # code quality hooks (ruff, mypy)
├── .bumpversion.cfg            # automatic version bump (bump2version)
├── .github/workflows/          # CI and automatic PyPI release on v* tags
├── LICENSE                     # terms of use
├── maestro7it_trainer/
│   ├── cli.py                  # entry point, command line arguments
│   ├── app.py                  # application and main menu
│   ├── screens.py              # lesson screen and task screen
│   ├── editor.py               # code editor and completions
│   ├── checker.py              # student code runner and checker
│   ├── ai_chat.py              # AI mentor chat
│   ├── progress.py             # XP, levels, daily streak
│   ├── achievements.py         # student achievements
│   ├── i18n.py                 # UI localization (ru/en/zh)
│   ├── themes.py               # 8 color themes and their aliases
│   ├── theme_mode.py           # theme modes: system, schedule
│   ├── theme_screen.py         # theme picker with live preview
│   └── content/                # course: 42 lessons, 164 tasks (142 core)
│       ├── basics.py           # lessons 1-7
│       ├── loops_collections.py# lessons 8-15
│       ├── functions.py        # lessons 16-21
│       ├── oop.py              # lessons 22-25
│       ├── sql.py              # lessons 26-28 (SQL module)
│       ├── algorithms.py       # lessons 29-31 (Algorithms module)
│       ├── network_os.py       # lessons 32-34 (Networking & OS module)
│       ├── files_data.py      # lessons 35-37 (Files & Data module)
│       ├── advanced.py         # lessons 38-40 (Advanced Python module)
│       ├── projects.py         # lesson 41 (bonus mini-projects)
│       ├── monitoring.py       # lesson 42 (bonus monitoring)
│       └── hints.py            # hints for every task
└── tests/                      # pytest: content, checker, progress, UI
```

## Development

```bash
git clone <school repository>
cd maestro7it-trainer
pip install -e ".[dev,syntax]"
pytest                # all tests, including headless UI runs
```

Contributor guide: [CONTRIBUTING.md](CONTRIBUTING.md) (Russian).

Code quality (pre-commit: ruff, ruff-format, mypy):

```bash
pip install pre-commit
pre-commit install    # hooks run on every git commit
pre-commit run --all-files   # one-shot check of the whole repository
```

CI (GitHub Actions) runs ruff, mypy and the test suite on a
Windows/macOS/Linux × Python 3.9-3.14 matrix on every push and PR.

Reference solutions live next to the tasks in `content/` — they power
the hidden tests and are available to school instructors.

Building the package:

```bash
python -m build
pip install dist/maestro7it_trainer-1.3.1-py3-none-any.whl
```

## Publishing to PyPI

A release is published automatically when a version tag is pushed:

```bash
bump2version patch    # 1.3.1 -> 1.3.2: updates code, README and commits with a tag
git push --tags       # GitHub Actions builds the package and publishes it to PyPI
```

For a one-off manual publication the standard `twine` tool is used
(the package author creates the PyPI account and API token on pypi.org):

```bash
pip install twine
twine check dist/*
twine upload dist/*
```

One-time setup for automatic publishing: add a "Pending Publisher" on
pypi.org with the repository details (Trusted Publishing, OIDC) — after
that, releases tagged `v*` are signed with attestations and published
without API tokens.

After uploading, the package is available at
[pypi.org/project/maestro7it-trainer](https://pypi.org/project/maestro7it-trainer/).

## Supporting the author

The trainer is developed free of charge, without ads or subscriptions.
If you find it useful, you can support the author — this helps the
Maestro7IT programming school ship new lessons and updates:

- via SBP (Russia's instant payment system) to the phone number:
  **+7 915 048-02-49** (Dupley Maxim, T-Bank);
- or a card transfer to T-Bank by phone number in your banking app.

<a href="https://www.tbank-online.com/rm/r_eBNneAwfEZ.rJhyHHFxiN/X5Om54889" title="Support via T-Bank">
  <img src="https://raw.githubusercontent.com/QuadDarv1ne/lavender-shades/main/preview/QR-codes/stream_banner_transparent.png" alt="Support the author" width="100%">
</a>

<details>
<summary>🏦 Bank transfer details</summary>

| Detail | Value |
| --- | --- |
| **Recipient** | Dupley Maxim Igorevich |
| **Bank** | AO "TBank" |
| **Account** | `40817810500019082167` |
| **BIC** | `044525974` |

**Payment reference:** Transfer of funds under contract No. 5225664399,
Dupley Maxim Igorevich. VAT not applicable.

</details>

<br>

<p align="center">
  <a href="https://rutube.ru/channel/83050882/">
    <img src="https://img.shields.io/badge/%E2%9D%A4_SUPPORT_THE_PROJECT-7C3AED?style=for-the-badge&labelColor=241F44" alt="Support the project" height="46">
  </a>
</p>

<p align="center"><sub>Subscribing to the channels and starring the repo is also support 💜</sub></p>

<p align="center"><strong>Thank you to everyone supporting the Maestro7IT programming school</strong></p>

## Contacts

- School website: [school-maestro7it.ru](https://school-maestro7it.ru/)
- Author email: maksimqwe42@mail.ru
- Rutube: [rutube.ru/channel/83050882](https://rutube.ru/channel/83050882/)
- GitHub: [github.com/QuadDarv1ne](https://github.com/QuadDarv1ne)
- VK: [vk.com/maestro7it](https://vk.com/maestro7it)
- VK Video: [live.vkvideo.ru/quadd4rv1n7](https://live.vkvideo.ru/quadd4rv1n7)
- ORCID: [orcid.org/0009-0007-7605-539X](https://orcid.org/0009-0007-7605-539X)
- Stepik: [stepik.org/users/150943726/teach](https://stepik.org/users/150943726/teach)
- Chess: [worldchess.com/profile/1094367](https://worldchess.com/profile/1094367)

## How it differs from other trainers

- closed source with a transparent content structure: new lessons are
  added as plain Python dictionaries in `content/`;
- runs on Python 3.9+ — older school computers are welcome;
- offline mode and local progress with no accounts or servers;
- checking in a separate process with a time limit — student code
  cannot crash the trainer;
- gamification: XP, levels, daily streak and a first-attempt bonus.

## Terms of use

This program is a commercial product. Copyright (c) 2026-present
Maksim Igorevich Dupley, Maestro7IT Programming School. All exclusive
rights belong to the rights holder. No part of the program, including
the source code, may be used, copied, modified or distributed without
the rights holder's permission. Full terms — in the [LICENSE](https://github.com/QuadDarv1ne/maestro7it-trainer/blob/main/LICENSE)
file (Russian).
