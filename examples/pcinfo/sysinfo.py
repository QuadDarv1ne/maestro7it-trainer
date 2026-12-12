#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sysinfo.py — подробный отчёт о «железе» и системе компьютера.

Возможности:
  * работает на Windows, Linux и macOS — ОС определяется автоматически;
  * выводит: ОС, материнскую плату и BIOS, CPU, GPU, ОЗУ, диски (с SMART),
    датчики и температуры, батарею, USB-устройства;
  * не требует внешних Python-библиотек — только стандартная библиотека;
  * ничего не меняет в системе — только читает данные;
  * анализирует собранные данные и в конце печатает сводку замечаний
    (почти заполненные диски, износ батареи, высокие температуры и т.п.);
  * умеет выдавать отчёт в формате JSON (флаг --json).

Для максимальной детализации запускайте от имени администратора (Windows)
или root (Linux/macOS): тогда доступны SMBIOS (dmidecode), SMART (smartctl),
температуры (powermetrics на macOS) и другие «глубокие» данные.

Запуск:
    Windows : py sysinfo.py        (или: python sysinfo.py)
    Linux   : python3 sysinfo.py   (полные данные: sudo python3 sysinfo.py)
    macOS   : python3 sysinfo.py   (полные данные: sudo python3 sysinfo.py)

Флаги:
    --json [ФАЙЛ]  выдать отчёт в JSON (в файл или, без значения, в stdout)
    --no-color     отключить ANSI-цвета (полезно при записи в лог)
    --version      показать версию скрипта
"""

import argparse
import datetime
import getpass
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time

# ────────────────────────── Определение ОС ──────────────────────────
OS_NAME = {"win32": "windows", "darwin": "macos"}.get(sys.platform, "linux")
IS_WINDOWS = OS_NAME == "windows"
IS_LINUX = OS_NAME == "linux"
IS_MACOS = OS_NAME == "macos"
W = 66  # ширина рамок вывода (в символах)
VERSION = "2.0"
# Режим --json включается по наличию флага ещё до разбора аргументов,
# чтобы с самого начала подавить цветную печать (ANSI-коды ломают JSON).
JSON_MODE = any(a == "--json" or a.startswith("--json=") for a in sys.argv[1:])

# ───────────── Гарантированный UTF-8 при выводе в файл/пайп ─────────────
# Без этого при перенаправлении вывода «>» на Windows пишется cp1251,
# и русский текст в отчёте «ломается» при открытии на других системах.
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

# ────────────────────────── Цвета и вывод ──────────────────────────
# В Windows 10+ ANSI-цвета включаются вызовом SetConsoleMode; на старых
# системах цвета автоматически отключаются (вывод остаётся читаемым).
_ANSI_OK = True
if IS_WINDOWS:
    try:
        import ctypes
        _k = ctypes.windll.kernel32
        _ANSI_OK = bool(_k.SetConsoleMode(_k.GetStdHandle(-11), 7))
    except Exception:
        _ANSI_OK = False

C = {"reset": "\033[0m", "bold": "\033[1m", "dim": "\033[2m", "cyan": "\033[96m",
     "green": "\033[92m", "yellow": "\033[93m", "red": "\033[91m", "gray": "\033[90m"}

def _use_color():
    """Цвета включаются только для интерактивного терминала (и если не запрещено)."""
    if JSON_MODE:
        return False
    if "--no-color" in sys.argv[1:]:
        return False
    if os.environ.get("NO_COLOR"):
        return False
    return _ANSI_OK and sys.stdout.isatty()

USE_COLOR = _use_color()

def paint(text, *styles):
    """Окрашивает текст, если цвета включены; иначе возвращает как есть."""
    if not USE_COLOR or not styles:
        return str(text)
    prefix = "".join(C[s] for s in styles if s in C)
    return prefix + str(text) + C["reset"] if prefix else str(text)

# ──────────────────── Данные для режима --json ────────────────────
# В режиме --json обычная печать подавляется: kv/bullet/note/warn/subheader
# вместо печати складывают те же данные в структуру DATA, которая в конце
# выдаётся как JSON. Логика сбора данных при этом не дублируется.
try:
    _USER = getpass.getuser()
except Exception:
    _USER = ""
DATA = {"script": "sysinfo.py", "version": VERSION, "os": OS_NAME,
        "host": platform.node() or "", "user": _USER,
        "generated": "", "duration_sec": 0.0, "warnings": [], "sections": []}
_cur_sec = None  # словарь секции, в которую сейчас записываются строки

def _jrow(kind, **kw):
    """Добавляет строку в текущую секцию DATA (действует только при --json)."""
    if JSON_MODE and _cur_sec is not None:
        _cur_sec["rows"].append({"type": kind, **kw})

def flag(text):
    """Регистрирует замечание для итоговой сводки (печатается в конце отчёта)."""
    if text not in DATA["warnings"]:
        DATA["warnings"].append(text)

def header(title):
    """Заголовок секции в рамке с автоматической нумерацией."""
    global _cur_sec
    header.n = getattr(header, "n", 0) + 1
    if JSON_MODE:
        _cur_sec = {"title": title, "rows": []}
        DATA["sections"].append(_cur_sec)
        return
    t = (f" {header.n}. {title}")[:W]
    print()
    print(paint("╔" + "═" * W + "╗", "cyan"))
    print(paint("║", "cyan") + paint(t.center(W), "bold") + paint("║", "cyan"))
    print(paint("╚" + "═" * W + "╝", "cyan"))

def kv(key, value="", color=None):
    """Строка вида «ключ ......... значение» — точки выравнивают колонку."""
    if value is None or str(value).strip() == "":
        value = "—"
    value = str(value)
    _jrow("kv", key=key, value=value)
    if JSON_MODE:
        return
    left = f"  {key} "
    dots = "." * max(34 - len(left), 0)
    print(paint(left) + paint(dots, "dim") + " " + (paint(value, color) if color else value))

def bullet(text, indent=4):
    """Пункт маркированного списка внутри секции."""
    _jrow("item", text=str(text))
    if JSON_MODE:
        return
    print(" " * indent + paint("• ", "cyan") + str(text))

def raw_line(text, style=None):
    """Строка «как есть» (вывод сторонней утилиты) с отступом."""
    _jrow("raw", text=str(text))
    if JSON_MODE:
        return
    print("      " + (paint(text, style) if style else text))

def note(text):
    """Серая справочная строка (подсказка: что установить / почему нет данных)."""
    _jrow("note", text=str(text))
    if JSON_MODE:
        return
    print("  " + paint(f"[i] {text}", "gray"))

def warn(text):
    """Жёлтое предупреждение."""
    _jrow("warning", text=str(text))
    if JSON_MODE:
        return
    print("  " + paint(f"[!] {text}", "yellow"))

def subheader(text):
    """Подзаголовок внутри секции."""
    _jrow("subtitle", text=str(text))
    if JSON_MODE:
        return
    print("\n  " + paint(text, "bold"))

# ────────────────────────── Запуск команд ──────────────────────────
def which(name):
    """Проверяет, доступна ли утилита в PATH (аналог команды which)."""
    return shutil.which(name)

def run(cmd, timeout=15):
    """
    Запускает внешнюю команду (список аргументов) и возвращает (код, stdout).
    Никогда не бросает исключений: при проблеме — (1, ""). LANG=C задаётся,
    чтобы вывод утилит не зависел от языка системы (важно для парсинга).
    """
    try:
        env = dict(os.environ)
        env["LANG"] = "C"
        env["LC_ALL"] = "C"
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                           timeout=timeout, env=env)
        return p.returncode, p.stdout.decode("utf-8", "replace").strip()
    except Exception:
        return 1, ""

def run_shell(cmd, timeout=15):
    """То же, что run(), но через оболочку — для конвейеров вида «a | b»."""
    try:
        env = dict(os.environ)
        env["LANG"] = "C"
        env["LC_ALL"] = "C"
        p = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE,
                           stderr=subprocess.DEVNULL, timeout=timeout, env=env)
        return p.returncode, p.stdout.decode("utf-8", "replace").strip()
    except Exception:
        return 1, ""

# ──────────────────────── PowerShell-помощники (Windows) ────────────────
_PS_PREFIX = "[Console]::OutputEncoding=[System.Text.Encoding]::UTF8; "

def powershell(ps_cmd, timeout=20):
    """
    Выполняет команду PowerShell и возвращает (код, текст). Префикс переключает
    вывод в UTF-8, чтобы русский текст не превращался в «кракозябры».
    """
    return run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
                "-Command", _PS_PREFIX + ps_cmd], timeout=timeout)

def ps_objects(ps_cmd, keys, timeout=20):
    """
    Выполняет Get-* запрос PowerShell с Format-List и разбирает вывод
    в список словарей — по одному на каждый найденный объект.
    Пример: ps_objects("Get-CimInstance Win32_BIOS", ["Manufacturer", "ReleaseDate"])
    """
    code, out = powershell(f"{ps_cmd} | Format-List {','.join(keys)}", timeout)
    objs, cur = [], {}
    for line in out.splitlines():
        line = line.rstrip()
        if not line.strip():
            if cur:
                objs.append(cur)
                cur = {}
            continue
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k = k.strip()
        if k in keys:
            cur[k] = v.strip()
    if cur:
        objs.append(cur)
    return objs

def ps_list(ps_cmd, prop, timeout=20):
    """Список значений свойства prop для каждого объекта запроса (по одному в строке)."""
    code, out = powershell(f"{ps_cmd} | ForEach-Object {{ $_.{prop} }}", timeout)
    return [l.strip() for l in out.splitlines() if l.strip()]

# ──────────────────────── Мелкие утилиты ────────────────────────
def read_file(path):
    """Читает текстовый файл и возвращает его содержимое (или "" при ошибке)."""
    try:
        with open(path, "r") as f:
            return f.read().strip()
    except Exception:
        return ""

def human_bytes(n):
    """Форматирует число байтов в человекочитаемый вид (КБ/МБ/ГБ/ТБ)."""
    try:
        n = float(n)
    except (TypeError, ValueError):
        return "—"
    if n < 0:
        return "—"
    for unit in ("Б", "КБ", "МБ", "ГБ", "ТБ", "ПБ"):
        if n < 1024 or unit == "ПБ":
            return f"{int(n)} {unit}" if unit == "Б" else f"{n:.1f} {unit}"
        n /= 1024

def human_time(sec):
    """Форматирует секунды в вид «3 дн 4 ч 12 мин»."""
    sec = int(sec)
    d, h, m = sec // 86400, (sec % 86400) // 3600, (sec % 3600) // 60
    parts = []
    if d:
        parts.append(f"{d} дн")
    if h:
        parts.append(f"{h} ч")
    parts.append(f"{m} мин")
    return " ".join(parts)

def pct(used, total):
    """Процент занятого в виде «47 %»."""
    if not total:
        return "0 %"
    return f"{round(100 * used / total)} %"

def wmidate(s):
    """WMI-дата вида 20240101120000.000000+180 → «2024-01-01»."""
    s = str(s or "")
    return f"{s[0:4]}-{s[4:6]}-{s[6:8]}" if len(s) >= 8 else ""

def getint(s, default=0):
    """Извлекает первое целое число из строки."""
    m = re.search(r"-?\d+", str(s or ""))
    return int(m.group()) if m else default

def is_admin():
    """True, если скрипт запущен от имени администратора (Windows) или root."""
    if IS_WINDOWS:
        try:
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except Exception:
            return False
    return getattr(os, "geteuid", lambda: -1)() == 0

# ──────────────────────── macOS-помощники ────────────────────────
def sp_prof(types, timeout=60):
    """system_profiler — штатная утилита macOS со сводками по оборудованию."""
    if not IS_MACOS:
        return ""
    return run(["system_profiler"] + types, timeout=timeout)[1]

def sp_key(text, key):
    """Первое значение «Key: value» из вывода system_profiler."""
    m = re.search(r"^\s*" + re.escape(key) + r":\s*(.+?)\s*$", text, re.M)
    return m.group(1) if m else ""

def sp_all(text, key):
    """Все значения «Key: value» из вывода system_profiler (могут повторяться)."""
    return [m for m in re.findall(r"^\s*" + re.escape(key) + r":\s*(.+?)\s*$", text, re.M)]

# ──────────────────────── Linux-помощники ────────────────────────
def dmi_objects(type_code):
    """Разбирает вывод `dmidecode -t N` на список словарей «ключ: значение»."""
    if not IS_LINUX:
        return []
    code, out = run(["dmidecode", "-t", str(type_code)])
    objs, cur = [], {}
    for line in out.splitlines():
        if line.startswith("Handle "):
            if cur:
                objs.append(cur)
                cur = {}
        elif line.startswith("\t") and not line.startswith("\t\t") and ":" in line:
            k, v = line.strip().split(":", 1)
            cur[k.strip()] = v.strip()
    if cur:
        objs.append(cur)
    return objs

def meminfo():
    """Читает /proc/meminfo в словарь {имя_поля: байты}."""
    d = {}
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if ":" not in line:
                    continue
                k, v = line.split(":", 1)
                m = re.search(r"\d+", v)
                if m:
                    d[k.strip()] = int(m.group()) * 1024
    except Exception:
        pass
    return d

def cpuinfo_list():
    """Список словарей — по одному на каждое логическое ядро из /proc/cpuinfo."""
    cpus, cur = [], {}
    try:
        with open("/proc/cpuinfo") as f:
            for line in f:
                line = line.strip()
                if not line:
                    if cur:
                        cpus.append(cur)
                        cur = {}
                    continue
                if ":" in line:
                    k, v = line.split(":", 1)
                    cur.setdefault(k.strip(), v.strip())
        if cur:
            cpus.append(cur)
    except Exception:
        pass
    return cpus

def lscpu_dict():
    """Парсер lscpu: строки «Ключ: значение» → словарь."""
    code, out = run(["lscpu"])
    d = {}
    for line in out.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            d.setdefault(k.strip(), v.strip())
    return d

def ifconfig_blocks(text):
    """Разбор вывода ifconfig: {интерфейс: {флаги, ether, inet, inet6, media, status}}."""
    blocks, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^(\S+?): flags=\d+<([^>]*)>", line)
        if m:
            cur = m.group(1)
            blocks[cur] = {"flags": m.group(2)}
            continue
        if cur is None or not line.startswith("\t"):
            continue
        body = line.strip()
        for key in ("ether", "inet6", "inet", "media", "status"):
            if body.startswith(key):
                blocks[cur].setdefault(key, []).append(body[len(key):].strip())
                break
    return blocks

# ═════════════════════════ СЕКЦИЯ 1: ОС И СИСТЕМА ═════════════════════════
def section_system():
    """Общие сведения: версия ОС, ядро, архитектура, аптайм, число процессов, права."""
    header("ОПЕРАЦИОННАЯ СИСТЕМА И ОБЩИЕ СВЕДЕНИЯ")
    try:
        user = getpass.getuser()
    except Exception:
        user = "—"
    kv("Имя компьютера", platform.node() or "—")
    kv("Пользователь", user)
    kv("Права запуска", paint("администратор/root", "green") if is_admin()
       else paint("обычный пользователь", "yellow"))

    if IS_LINUX:
        kv("Дистрибутив", _linux_pretty_name() or "Linux")
        kv("Ядро", platform.release())
    elif IS_WINDOWS:
        kv("Версия Windows", _win_version_str())
    else:
        kv("macOS", _mac_version_str())
        kv("Ядро (Darwin)", platform.release())
    kv("Архитектура", platform.machine())

    up = _uptime_seconds()
    if up is not None:
        kv("Время работы (аптайм)", human_time(up))
    kv("Текущее время", datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S"))
    procs = _process_count()
    if procs is not None:
        kv("Процессов запущено", procs)
    vm = _vm_detect()
    if vm:
        kv("Среда выполнения", paint(vm, "yellow"))

def _linux_pretty_name():
    """Читает PRETTY_NAME из /etc/os-release (красивое имя дистрибутива)."""
    v = read_file("/etc/os-release")
    for line in v.splitlines():
        if line.startswith("PRETTY_NAME="):
            return line.split("=", 1)[1].strip().strip('"')
    return ""

def _win_version_str():
    """Версия Windows из реестра: название, DisplayVersion (22H2), номер сборки."""
    try:
        import winreg
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                             r"SOFTWARE\Microsoft\Windows NT\CurrentVersion")
        prod = winreg.QueryValueEx(key, "ProductName")[0]
        try:
            disp = " " + winreg.QueryValueEx(key, "DisplayVersion")[0]  # 22H2, 23H2...
        except OSError:
            disp = ""
        return f"{prod}{disp} (build {sys.getwindowsversion().build})"
    except Exception:
        v = sys.getwindowsversion()
        return f"Windows {v.major}.{v.minor} build {v.build}"

def _mac_version_str():
    """Версия macOS через sw_vers (имя, номер версии, сборка)."""
    prod = run(["sw_vers", "-productName"])[1]
    ver = run(["sw_vers", "-productVersion"])[1]
    build = run(["sw_vers", "-buildVersion"])[1]
    s = " ".join(x for x in (prod, ver) if x) or "macOS"
    if build:
        s += f" (сборка {build})"
    return s

def _uptime_seconds():
    """Аптайм системы: /proc/uptime (Linux), GetTickCount64 (Win), kern.boottime (macOS)."""
    try:
        if IS_WINDOWS:
            import ctypes
            k = ctypes.windll.kernel32
            k.GetTickCount64.restype = ctypes.c_uint64
            return k.GetTickCount64() / 1000.0
        if IS_LINUX:
            return float(read_file("/proc/uptime").split()[0])
        if IS_MACOS:
            code, out = run(["sysctl", "-n", "kern.boottime"])
            m = re.search(r"sec\s*=\s*(\d+)", out)
            if m:
                return time.time() - int(m.group(1))
    except Exception:
        pass
    return None

def _process_count():
    """Число запущенных процессов: /proc (Linux), Get-Process (Win), ps (macOS)."""
    try:
        if IS_LINUX:
            return sum(1 for p in os.listdir("/proc") if p.isdigit())
        if IS_WINDOWS:
            out = powershell("(Get-Process).Count")[1].strip()
            return int(out) if out.isdigit() else None
        out = run_shell("ps ax -o pid= | wc -l")[1].strip()
        return int(out) if out.isdigit() else None
    except Exception:
        return None

def _vm_detect():
    """Определяет, не запущена ли система внутри виртуальной машины (VMware, KVM...)."""
    if IS_LINUX:
        if which("systemd-detect-virt"):
            v = run(["systemd-detect-virt"])[1].strip()
            if v and v != "none":
                return f"виртуальная машина ({v})"
        blob = (read_file("/sys/class/dmi/id/product_name") + " " +
                read_file("/sys/class/dmi/id/sys_vendor")).lower()
        for h in ("vmware", "virtualbox", "kvm", "qemu", "xen", "hyper", "parallels", "bhyve"):
            if h in blob:
                return f"виртуальная машина ({h})"
    elif IS_WINDOWS:
        objs = ps_objects("Get-CimInstance Win32_ComputerSystem", ["Manufacturer", "Model"])
        if objs:
            blob = (objs[0].get("Manufacturer", "") + " " + objs[0].get("Model", "")).lower()
            for h in ("vmware", "virtualbox", "hyper-v", "kvm", "qemu", "xen", "parallels"):
                if h in blob or "virtual machine" in blob:
                    return f"виртуальная машина ({h})"
    return ""

# ═════════════════ СЕКЦИЯ 2: МАТЕРИНСКАЯ ПЛАТА И BIOS ═════════════════
def section_board():
    """Материнская плата, BIOS/UEFI, модель ПК и тип корпуса (данные SMBIOS/DMI)."""
    header("МАТЕРИНСКАЯ ПЛАТА, BIOS И КОРПУС")
    if IS_LINUX:
        _board_linux()
    elif IS_WINDOWS:
        _board_windows()
    else:
        _board_macos()

def _board_linux():
    # sysfs-интерфейс DMI доступен даже без root (основные поля)
    kv("Производитель платы", read_file("/sys/class/dmi/id/board_vendor"))
    kv("Модель платы", read_file("/sys/class/dmi/id/board_name"))
    kv("Версия платы", read_file("/sys/class/dmi/id/board_version"))
    kv("Производитель BIOS", read_file("/sys/class/dmi/id/bios_vendor"))
    kv("Версия BIOS", read_file("/sys/class/dmi/id/bios_version"))
    kv("Дата BIOS", read_file("/sys/class/dmi/id/bios_date"))
    if which("dmidecode") and is_admin():
        # dmidecode -t 3 — информация о корпусе (Notebook/Desktop/Rack...)
        ch = dmi_objects(3)
        if ch and ch[0].get("Type"):
            kv("Тип корпуса", ch[0]["Type"])
    else:
        note("Полные данные DMI (тип корпуса, серийники): sudo dmidecode (пакет dmidecode).")

def _board_windows():
    # Get-CimInstance — современная замена устаревшего wmic (WMI-запросы к CIM)
    cs = ps_objects("Get-CimInstance Win32_ComputerSystem", ["Manufacturer", "Model"])
    if cs:
        kv("Производитель ПК", cs[0].get("Manufacturer"))
        kv("Модель ПК", cs[0].get("Model"))
    bb = ps_objects("Get-CimInstance Win32_BaseBoard", ["Manufacturer", "Product", "Version"])
    if bb:
        kv("Материнская плата", f"{bb[0].get('Manufacturer', '')} {bb[0].get('Product', '')}".strip())
        kv("Версия платы", bb[0].get("Version"))
    bios = ps_objects("Get-CimInstance Win32_BIOS",
                       ["Manufacturer", "SMBIOSBIOSVersion", "Version", "ReleaseDate"])
    if bios:
        kv("Производитель BIOS", bios[0].get("Manufacturer"))
        kv("Версия BIOS", bios[0].get("SMBIOSBIOSVersion") or bios[0].get("Version"))
        kv("Дата BIOS", wmidate(bios[0].get("ReleaseDate")))
    # Тип корпуса: 3=Desktop, 9/10=ноутбук, 13=моноблок, 23=стоечный...
    enc = ps_objects("Get-CimInstance Win32_SystemEnclosure", ["ChassisTypes"])
    chassis = {3: "Desktop", 4: "Low-Profile Desktop", 5: "Pizza Box", 6: "Mini Tower",
               7: "Tower", 8: "Portable", 9: "Ноутбук (Laptop)", 10: "Ноутбук (Notebook)",
               11: "Handheld", 12: "Docking Station", 13: "Моноблок (All-in-One)",
               14: "Sub-Notebook", 15: "Space-saving", 16: "Lunch Box",
               17: "Main Server Chassis", 18: "Expansion Chassis", 23: "Rack Mount",
               24: "Sealed-Case PC", 30: "Планшет", 31: "Трансформер", 32: "Съёмный дисплей",
               35: "Compact PCI"}
    if enc and enc[0].get("ChassisTypes"):
        names = [chassis.get(n, f"тип {n}") for n in
                 (int(x) for x in re.findall(r"\d+", enc[0]["ChassisTypes"]))]
        kv("Тип корпуса", ", ".join(names))

def _board_macos():
    out = sp_prof(["SPHardwareDataType"])
    if not out:
        note("system_profiler не вернул данных.")
        return
    kv("Модель", sp_key(out, "Model Name"))
    kv("Идентификатор модели", sp_key(out, "Model Identifier"))
    kv("Чип", sp_key(out, "Chip") or sp_key(out, "Processor Name") or "—")
    kv("Серийный номер", sp_key(out, "Serial Number (system)"))

# ═════════════════════════ СЕКЦИЯ 3: ПРОЦЕССОР ═════════════════════════
def section_cpu():
    """Процессор: модель, ядра и потоки, частоты, кэш, текущая загрузка, виртуализация."""
    header("ПРОЦЕССОР (CPU)")
    if IS_LINUX:
        _cpu_linux()
    elif IS_WINDOWS:
        _cpu_windows()
    else:
        _cpu_macos()

def _cpu_linux():
    cpus = cpuinfo_list()
    info = cpus[0] if cpus else {}
    model = info.get("model name", "")
    if which("lscpu"):
        # lscpu — подробная сводка по CPU от util-linux
        d = lscpu_dict()
        model = d.get("Model name") or model
        kv("Модель", model)
        sockets = getint(d.get("Socket(s)"), 1)
        cores_per = getint(d.get("Core(s) per socket"), 0)
        kv("Сокетов", sockets)
        if cores_per:
            kv("Физических ядер (всего)", sockets * cores_per)
        kv("Логических потоков (всего)", d.get("CPU(s)"))
        kv("Потоков на ядро", d.get("Thread(s) per core") or "—")
        if d.get("CPU max MHz"):
            kv("Максимальная частота", f"{getfloat(d['CPU max MHz'])/1000:.2f} ГГц")
        if d.get("L3 cache"):
            kv("Кэш L3", d["L3 cache"])
        if d.get("L2 cache"):
            kv("Кэш L2", d["L2 cache"])
        if d.get("Virtualization"):
            kv("Аппаратная виртуализация", d["Virtualization"])
    else:
        # запасной вариант без lscpu — всё из /proc/cpuinfo
        kv("Модель", model or "—")
        kv("Логических потоков", len(cpus))
        pids = set(c.get("physical id") for c in cpus if c.get("physical id"))
        pairs = set((c.get("physical id"), c.get("core id")) for c in cpus
                    if c.get("physical id") and c.get("core id") is not None)
        if pairs:
            kv("Физических ядер (всего)", len(pairs))
        kv("Текущая частота", f"{getfloat(info.get('cpu MHz')):.0f} МГц"
           if info.get("cpu MHz") else "—")
    # Аппаратная виртуализация (флаги CPU): vmx — Intel VT-x, svm — AMD-V
    flags = info.get("flags", "") or info.get("Features", "")
    if " vmx" in flags:
        kv("Аппаратная виртуализация", "Intel VT-x (поддерживается)")
    elif " svm" in flags:
        kv("Аппаратная виртуализация", "AMD-V (поддерживается)")
    # Замер загрузки: два чтения /proc/stat с интервалом 0.5 с
    usage = _cpu_percent_linux()
    if usage is not None:
        kv("Текущая загрузка (все ядра)",
           paint(f"{usage} %", "green" if usage < 80 else "red"))
        if usage >= 80:
            flag(f"Высокая загрузка процессора: {usage} %")
    la = read_file("/proc/loadavg").split()
    if len(la) >= 3:
        kv("Load average (1/5/15 мин)", " / ".join(la[:3]))

def getfloat(s):
    """Извлекает первое число с плавающей точкой из строки (запятая — тоже разделитель)."""
    m = re.search(r"-?\d+(?:[.,]\d+)?", str(s or ""))
    return float(m.group().replace(",", ".")) if m else 0.0

def _cpu_percent_linux():
    """Процент загрузки CPU по разнице двух чтений /proc/stat (0.5 с)."""
    def sample():
        vals = [int(x) for x in read_file("/proc/stat").splitlines()[0].split()[1:]]
        idle = vals[3] + (vals[4] if len(vals) > 4 else 0)  # idle + iowait
        return idle, sum(vals)
    try:
        i1, t1 = sample()
        time.sleep(0.5)
        i2, t2 = sample()
        if t2 - t1 <= 0:
            return None
        return round(100 * (1 - (i2 - i1) / (t2 - t1)))
    except Exception:
        return None

def _cpu_windows():
    # Win32_Processor — по одному объекту на каждый физический сокет
    objs = ps_objects("Get-CimInstance Win32_Processor",
                      ["Name", "Manufacturer", "NumberOfCores", "NumberOfLogicalProcessors",
                       "MaxClockSpeed", "CurrentClockSpeed", "L2CacheSize", "L3CacheSize",
                       "LoadPercentage", "SocketDesignation"])
    if not objs:
        warn("Не удалось получить данные WMI (Win32_Processor).")
        return
    for i, c in enumerate(objs):
        if len(objs) > 1:
            subheader(f"Процессор #{i + 1} ({c.get('SocketDesignation', '?')})")
        kv("Модель", c.get("Name"))
        kv("Производитель", c.get("Manufacturer"))
        kv("Физических ядер", c.get("NumberOfCores"))
        kv("Логических потоков", c.get("NumberOfLogicalProcessors"))
        kv("Базовая частота", f"{c.get('MaxClockSpeed', '?')} МГц")
        kv("Текущая частота", f"{c.get('CurrentClockSpeed', '?')} МГц")
        if c.get("L2CacheSize"):
            kv("Кэш L2", f"{getint(c['L2CacheSize']) // 1024} МБ")
        if c.get("L3CacheSize"):
            kv("Кэш L3", f"{getint(c['L3CacheSize']) // 1024} МБ")
        if c.get("LoadPercentage") != "" and c.get("LoadPercentage") is not None:
            p = getint(c["LoadPercentage"])
            kv("Текущая загрузка (WMI)", paint(f"{p} %", "green" if p < 80 else "red"))
            if p >= 80:
                flag(f"Высокая загрузка процессора: {p} %")

def _cpu_macos():
    # sysctl — интерфейс к параметрам ядра: модель, ядра, частота, load average
    brand = run(["sysctl", "-n", "machdep.cpu.brand_string"])[1] or "—"
    kv("Модель", brand)
    kv("Физических ядер", run(["sysctl", "-n", "hw.physicalcpu"])[1])
    kv("Логических потоков", run(["sysctl", "-n", "hw.logicalcpu"])[1])
    freq = run(["sysctl", "-n", "hw.cpufrequency"])[1].strip()  # есть только на Intel
    if freq.isdigit() and int(freq) > 0:
        kv("Частота", f"{int(freq)/1e9:.2f} ГГц")
    else:
        note("Apple Silicon не сообщает точную частоту через sysctl.")
    la = run(["sysctl", "-n", "vm.loadavg"])[1].strip().strip("{}").split()
    if len(la) >= 3:
        kv("Load average (1/5/15 мин)", " / ".join(la[:3]))

# ═════════════════════════ СЕКЦИЯ 4: ВИДЕОКАРТА ═════════════════════════
def section_gpu():
    """Видеокарта: модель, драйвер, объём памяти, разрешение; NVIDIA — через nvidia-smi."""
    header("ВИДЕОКАРТА (GPU)")
    if IS_LINUX:
        _gpu_linux()
    elif IS_WINDOWS:
        _gpu_windows()
    else:
        _gpu_macos()

def _gpu_linux():
    found = []
    if which("lspci"):
        # lspci — список PCI-устройств; ищем VGA / 3D / Display контроллеры
        code, out = run(["lspci"])
        for line in out.splitlines():
            m = re.match(r"^(\S+)\s+(.+?):\s+(.+)$", line)
            if m and re.search(r"VGA|3D|Display", m.group(2)):
                found.append((m.group(1), m.group(3)))
    if not found:
        note("Видеоконтроллеры не найдены (lspci отсутствует или нет GPU в PCI-шине).")
    for slot, name in found:
        drv = ""
        if which("lspci"):
            kout = run(["lspci", "-k", "-s", slot])[1]
            m = re.search(r"Kernel (?:driver|modules) in use: (.+)", kout)
            if m:
                drv = paint(f"  (драйвер: {m.group(1).strip()})", "dim")
        bullet(f"{name}{drv}")
    _nvidia_smi()

def _nvidia_smi():
    """nvidia-smi — фирменная утилита NVIDIA: имя, VRAM, драйвер, температура."""
    if not which("nvidia-smi"):
        return
    code, out = run(["nvidia-smi", "--query-gpu=name,memory.total,driver_version,temperature.gpu",
                     "--format=csv,noheader"])
    for row in out.splitlines():
        parts = [p.strip() for p in row.split(",")]
        if len(parts) == 4:
            kv(f"NVIDIA {parts[0]}", f"{parts[1]}, драйвер {parts[2]}, {parts[3]} °C")

def _gpu_windows():
    # Win32_VideoController — видеоконфигурация через WMI (работает без прав админа)
    objs = ps_objects("Get-CimInstance Win32_VideoController",
                      ["Name", "DriverVersion", "DriverDate", "AdapterRAM", "VideoProcessor",
                       "CurrentHorizontalResolution", "CurrentVerticalResolution", "Status"])
    if not objs:
        warn("Не удалось получить данные WMI (Win32_VideoController).")
        return
    for i, g in enumerate(objs):
        subheader(f"Видеоконтроллер #{i + 1}" + (f" — {g.get('Status', '')}" if g.get("Status") else ""))
        kv("Название", g.get("Name"))
        if g.get("VideoProcessor"):
            kv("Графический процессор", g.get("VideoProcessor"))
        kv("Версия драйвера", g.get("DriverVersion"))
        kv("Дата драйвера", wmidate(g.get("DriverDate")))
        ram = g.get("AdapterRAM") or ""
        if ram.isdigit():
            if int(ram) >= 3 * 1024 ** 3:
                kv("Память (AdapterRAM)",
                   f"{human_bytes(int(ram))} — WMI ограничивает поле 4 ГБ, точнее см. nvidia-smi")
            else:
                kv("Память (AdapterRAM)", human_bytes(int(ram)))
        w_, h_ = g.get("CurrentHorizontalResolution"), g.get("CurrentVerticalResolution")
        if w_ and h_:
            kv("Активное разрешение", f"{w_} x {h_}")
    _nvidia_smi()

def _gpu_macos():
    out = sp_prof(["SPDisplaysDataType"])
    if not out:
        note("system_profiler не вернул данных о дисплеях/GPU.")
        return
    chips = sp_all(out, "Chipset Model")
    if not chips:
        note("Видеоконтроллеры не найдены (возможно, встроенная графика не сообщается).")
    for ch in chips:
        bullet(ch)
    cores = sp_key(out, "Total Number of Cores")
    if cores:
        kv("Графических ядер (Apple Silicon)", cores)
    vram = sp_key(out, "VRAM")
    if vram:
        kv("Память (VRAM)", vram.split("(")[0].strip())
    kv("Поддержка Metal", sp_key(out, "Metal") or "—")
    for r in sp_all(out, "Resolution")[:4]:
        kv("Разрешение", r)

# ═════════════════════════ СЕКЦИЯ 5: ОЗУ ═════════════════════════
def section_ram():
    """Оперативная память: объём, занято/доступно, подкачка, модули по слотам, износ."""
    header("ОПЕРАТИВНАЯ ПАМЯТЬ (ОЗУ)")
    if IS_LINUX:
        _ram_linux()
    elif IS_WINDOWS:
        _ram_windows()
    else:
        _ram_macos()

def _ram_linux():
    mi = meminfo()
    if not mi:
        warn("Не удалось прочитать /proc/meminfo.")
        return
    total, avail = mi.get("MemTotal", 0), mi.get("MemAvailable", 0)
    used = total - avail
    kv("Всего установлено", human_bytes(total))
    kv("Доступно", human_bytes(avail))
    kv("Занято", f"{human_bytes(used)} ({pct(used, total)})")
    if total and getint(pct(used, total)) >= 90:
        flag(f"ОЗУ почти исчерпана: занято {pct(used, total)} из {human_bytes(total)}")
    kv("Подкачка (swap)", f"{human_bytes(mi.get('SwapTotal', 0))}, "
       f"свободно {human_bytes(mi.get('SwapFree', 0))}")
    if which("dmidecode") and is_admin():
        # dmidecode -t 17 — «Memory Device»: по одному блоку на каждый слот
        mods = [m for m in dmi_objects(17)
                if m.get("Size") and "No Module" not in m.get("Size", "")]
        if mods:
            subheader("Модули памяти (слоты)")
            for m in mods:
                bullet(f"{m.get('Locator', 'слот')}: {m.get('Size')}, {m.get('Type', '')}, "
                       f"{m.get('Speed', '')}, {m.get('Manufacturer', '')}, "
                       f"P/N: {m.get('Part Number', '—')}")
        arr = dmi_objects(16)  # Physical Memory Array — слоты и максимум памяти
        if arr:
            kv("Слотов памяти (всего)", arr[0].get("Number Of Devices", "—"))
            kv("Максимум памяти (по плате)", arr[0].get("Maximum Capacity", "—"))
    else:
        note("Модули по слотам: sudo dmidecode -t memory (нужен root и пакет dmidecode).")

def _ram_windows():
    # GlobalMemoryStatusEx — прямой WinAPI-вызов через ctypes (без внешних команд)
    try:
        import ctypes

        class _MemStatus(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                        ("ullTotalPhys", ctypes.c_uint64), ("ullAvailPhys", ctypes.c_uint64),
                        ("ullTotalPageFile", ctypes.c_uint64), ("ullAvailPageFile", ctypes.c_uint64),
                        ("ullTotalVirtual", ctypes.c_uint64), ("ullAvailVirtual", ctypes.c_uint64),
                        ("ullAvailExtendedVirtual", ctypes.c_uint64)]

        ms = _MemStatus()
        ms.dwLength = ctypes.sizeof(_MemStatus)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms)):
            total, avail = ms.ullTotalPhys, ms.ullAvailPhys
            kv("Всего установлено", human_bytes(total))
            kv("Доступно", human_bytes(avail))
            kv("Занято", f"{human_bytes(total - avail)} ({pct(total - avail, total)})")
            kv("Загрузка памяти (Windows)", f"{ms.dwMemoryLoad} %")
            if ms.dwMemoryLoad >= 90:
                flag(f"ОЗУ почти исчерпана: загрузка памяти {ms.dwMemoryLoad} %")
            kv("Лимит файла подкачки (commit)", human_bytes(ms.ullTotalPageFile))
    except Exception as e:
        warn(f"GlobalMemoryStatusEx: {e}")
    # Win32_PhysicalMemory — планки памяти: объём, частота, производитель, P/N
    mods = ps_objects("Get-CimInstance Win32_PhysicalMemory",
                      ["DeviceLocator", "Capacity", "Speed", "ConfiguredClockSpeed",
                       "Manufacturer", "PartNumber"])
    if mods:
        subheader("Модули памяти (слоты)")
        for m in mods:
            cap = human_bytes(int(m["Capacity"])) if (m.get("Capacity") or "").isdigit() \
                else m.get("Capacity", "?")
            spd = m.get("ConfiguredClockSpeed") or m.get("Speed") or "?"
            bullet(f"{m.get('DeviceLocator', 'слот')}: {cap}, {spd} МТ/с, "
                   f"{m.get('Manufacturer', '?')}, P/N: {m.get('PartNumber', '—')}")
        arr = ps_objects("Get-CimInstance Win32_PhysicalMemoryArray", ["MemoryDevices"])
        if arr and arr[0].get("MemoryDevices"):
            kv("Слотов памяти (всего)", arr[0]["MemoryDevices"])
    else:
        note("Модули памяти не сообщаются WMI (нет SMBIOS-данных об этом).")

def _ram_macos():
    total = getint(run(["sysctl", "-n", "hw.memsize"])[1])
    kv("Всего установлено", human_bytes(total))
    # vm_stat — статистика страниц ядра Mach; пересчёт в байты через размер страницы
    pg = run(["sysctl", "-n", "vm.pagesize"])[1].strip()
    page = int(pg) if pg.isdigit() else 16384
    pages = {}
    for line in run(["vm_stat"])[1].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            m = re.search(r"\d+", v)
            if m:
                pages[k.strip()] = int(m.group()) * page
    used = pages.get("Pages active", 0) + pages.get("Pages wired down", 0)
    free = pages.get("Pages free", 0) + pages.get("Pages inactive", 0)
    if total:
        kv("Занято (активные + wired)", f"{human_bytes(used)} ({pct(used, total)})")
        kv("Свободно (free + inactive)", human_bytes(free))
        if getint(pct(used, total)) >= 90:
            flag(f"ОЗУ почти исчерпана: занято {pct(used, total)}")
    kv("Подкачка (swap)", run(["sysctl", "-n", "vm.swapusage"])[1] or "—")
    out = sp_prof(["SPMemoryDataType"])
    if not out:
        return
    # Intel Mac показывает слоты (Size/Type/Speed); Apple Silicon — «Memory: 16 GB»
    mods, cur = [], {}
    for line in out.splitlines():
        m = re.match(r"^\s*(Size|Type|Speed|Manufacturer|Part Number):\s*(.+)$", line)
        if not m:
            continue
        if m.group(1) == "Size" and cur:
            mods.append(cur)
            cur = {}
        cur[m.group(1)] = m.group(2).strip()
    if cur and cur.get("Size"):
        mods.append(cur)
    if mods:
        subheader("Модули памяти (слоты)")
        for md in mods:
            bullet(f"{md.get('Size', '?')}, {md.get('Type', '')}, {md.get('Speed', '')}, "
                   f"{md.get('Manufacturer', '')}")
    elif sp_key(out, "Memory"):
        kv("Конфигурация (единая память Apple Silicon)", sp_key(out, "Memory"))

# ═════════════════════════ СЕКЦИЯ 6: ДИСКИ ═════════════════════════
def section_disks():
    """Диски: физические устройства, разделы и ФС, занятое место, состояние SMART."""
    header("ДИСКИ И НАКОПИТЕЛИ")
    if IS_LINUX:
        _disks_linux()
    elif IS_WINDOWS:
        _disks_windows()
    else:
        _disks_macos()

def _disks_linux():
    # lsblk -P — список блочных устройств в машиночитаемом виде (KEY="value")
    disks, cur_disk = [], None
    out = run(["lsblk", "-P", "-o", "NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT,MODEL,ROTA"])[1]
    for line in out.splitlines():
        props = dict(re.findall(r'(\w+)="([^"]*)"', line))
        if not props:
            continue
        t = props.get("TYPE", "")
        if t in ("disk", "rom"):
            cur_disk = {"name": props.get("NAME", "?"), "size": props.get("SIZE", "?"),
                        "model": (props.get("MODEL") or "").strip(), "rota": props.get("ROTA", ""),
                        "parts": []}
            disks.append(cur_disk)
        elif t == "part" and cur_disk is not None:
            cur_disk["parts"].append(props)
    if not disks:
        note("lsblk не вернул устройств (утилита отсутствует или нет доступа).")
    for d in disks:
        kind = "HDD" if d["rota"] == "1" else ("SSD/NVMe" if d["rota"] == "0" else "")
        title = f"/dev/{d['name']} — {d['size']}"
        if d["model"]:
            title += f", {d['model']}"
        if kind:
            title += f" [{kind}]"
        subheader(title)
        for p in d["parts"]:
            bullet(f"{p.get('NAME')} {p.get('SIZE')} "
                   f"{p.get('FSTYPE') or 'без ФС'} → {p.get('MOUNTPOINT') or 'не смонтирован'}")
    # Занятое место на смонтированных ФС
    out = run(["df", "-h", "-x", "tmpfs", "-x", "devtmpfs", "-x", "squashfs", "-x", "efivarfs"])[1]
    rows = []
    for line in out.splitlines()[1:]:
        f_ = line.split()
        if len(f_) >= 6 and f_[0].startswith("/dev/") and not f_[0].startswith("/dev/loop"):
            rows.append(f_)
    if rows:
        subheader("Занятое место (df -h)")
        for f_ in rows:
            bullet(f"{f_[5]} — {f_[2]} занято из {f_[1]} ({f_[4]}), {f_[0]}")
            if getint(f_[4]) >= 90:
                flag(f"Раздел {f_[5]} заполнен на {f_[4]} — свободного места почти нет")
    # SMART-статус: нужен root и пакет smartmontools
    if which("smartctl"):
        if is_admin():
            for d in disks[:6]:
                out = run(["smartctl", "-H", f"/dev/{d['name']}"], timeout=12)[1]
                m = re.search(r"SMART[^\n]*?:\s*(\S.+)", out)
                status = m.group(1).strip() if m else "нет данных"
                color = "green" if status.upper().startswith(("PASSED", "OK")) else "yellow"
                kv(f"SMART /dev/{d['name']}", paint(status, color))
                if not status.upper().startswith(("PASSED", "OK")):
                    flag(f"SMART диска /dev/{d['name']}: {status}")
        else:
            note("SMART-статус: запустите скрипт через sudo (и установите smartmontools).")
    else:
        note("smartctl не найден — SMART недоступен (sudo apt install smartmontools).")

def _disks_windows():
    # Физические диски: Win32_DiskDrive — модель, размер, интерфейс, число разделов
    objs = ps_objects("Get-CimInstance Win32_DiskDrive",
                      ["Model", "Size", "InterfaceType", "MediaType", "Partitions", "Index"])
    if objs:
        subheader("Физические диски")
        for d in objs:
            sz = human_bytes(int(d["Size"])) if (d.get("Size") or "").isdigit() else d.get("Size", "?")
            bullet(f"{d.get('Model', '?')} ({sz}), интерфейс {d.get('InterfaceType', '?')}, "
                   f"разделов: {d.get('Partitions', '?')}")
    else:
        note("Win32_DiskDrive не вернул данных.")
    # Логические тома C:, D:... — файловая система и занятое место
    vols = ps_objects("Get-CimInstance Win32_LogicalDisk",
                      ["DeviceID", "VolumeName", "FileSystem", "Size", "FreeSpace", "DriveType"])
    types = {2: "съёмный", 3: "локальный", 4: "сетевой", 5: "CD/DVD", 6: "RAM-диск"}
    if vols:
        subheader("Логические тома")
        for v in vols:
            dt = types.get(getint(v.get("DriveType")), "?")
            if (v.get("Size") or "").isdigit():
                sz, free = int(v["Size"]), int(v.get("FreeSpace") or 0)
                label = v.get("VolumeName") or v.get("DeviceID", "?")
                kv(f"{v.get('DeviceID', '?')} [{dt}] «{label}»",
                   f"{human_bytes(sz - free)} занято из {human_bytes(sz)} "
                   f"({pct(sz - free, sz)}), {v.get('FileSystem', '—')}")
                if getint(pct(sz - free, sz)) >= 90:
                    flag(f"Том {v.get('DeviceID', '?')} заполнен на {pct(sz - free, sz)}")
            else:
                kv(f"{v.get('DeviceID', '?')} [{dt}]", "носитель не вставлен / нет данных")
    # Состояние носителей (аналог SMART): Get-PhysicalDisk, нужен Storage-модуль
    health = ps_objects("Get-PhysicalDisk",
                        ["FriendlyName", "MediaType", "HealthStatus", "OperationalStatus"])
    if health:
        subheader("Состояние носителей (Get-PhysicalDisk)")
        for h in health:
            st = h.get("HealthStatus", "?")
            kv(h.get("FriendlyName", "?"),
               f"{h.get('MediaType', '?')}, состояние: "
               + paint(st, "green" if st == "Healthy" else "yellow"))
            if st and st != "Healthy":
                flag(f"Носитель «{h.get('FriendlyName', '?')}»: состояние {st}")
    else:
        note("Get-PhysicalDisk недоступен (нет прав или старая ОС); полный SMART — CrystalDiskInfo.")

def _disks_macos():
    # df -h — занятое место; фильтруем только /dev/disk* (реальные тома APFS/HFS+)
    out = run(["df", "-h"])[1]
    rows = []
    for line in out.splitlines()[1:]:
        f_ = line.split()
        if len(f_) >= 6 and f_[0].startswith("/dev/disk"):
            rows.append(f_)
    if rows:
        subheader("Тома (df -h)")
        for f_ in rows:
            bullet(f"{f_[5]} — {f_[2]} занято из {f_[1]} ({f_[4]}), {f_[0]}")
            if getint(f_[4]) >= 90:
                flag(f"Том {f_[5]} заполнен на {f_[4]} — свободного места почти нет")
    else:
        note("Тома не найдены.")
    # diskutil list — дерево физических устройств и разделов
    out = run(["diskutil", "list"])[1]
    if out:
        subheader("Устройства (diskutil list)")
        shown = 0
        for line in out.splitlines():
            s = line.rstrip()
            if s.strip() and shown < 24:
                raw_line(s.strip(), "dim")
                shown += 1
    # SMART-статус через diskutil (обычно доступен без root)
    for i in range(4):
        out = run(["diskutil", "info", f"disk{i}"], timeout=10)[1]
        m = re.search(r"SMART Status:\s*(.+)", out)
        if m and "Not Supported" not in m.group(1):
            color = "green" if "Verified" in m.group(1) else "yellow"
            kv(f"SMART disk{i}", paint(m.group(1).strip(), color))
            if "Verified" not in m.group(1):
                flag(f"SMART disk{i}: {m.group(1).strip()}")

# ═════════════════════ СЕКЦИЯ 7: ДАТЧИКИ И ТЕМПЕРАТУРА ═════════════════════
def section_sensors():
    """Температуры компонентов. Данные зависят от прошивки и драйверов — могут отсутствовать."""
    header("ДАТЧИКИ И ТЕМПЕРАТУРА")
    if IS_LINUX:
        _sensors_linux()
    elif IS_WINDOWS:
        _sensors_windows()
    else:
        _sensors_macos()

def _sensors_linux():
    lines = []
    if which("sensors"):
        # lm-sensors — стандартный источник температур на Linux
        out = run(["sensors"])[1]
        lines = [l.strip() for l in out.splitlines() if "°C" in l and ":" in l]
        if lines:
            for l in lines[:14]:
                bullet(l)
                m = re.search(r"[-+]?\d+(?:\.\d+)?\s*°C", l)
                if m and getfloat(m.group()) >= 85:
                    flag(f"Высокая температура: {l}")
        else:
            note("sensors работает, но температурных датчиков не нашёл.")
    else:
        note("lm-sensors не установлен: sudo apt install lm-sensors, затем sudo sensors-detect.")
    if not lines:
        # Резерв: датчики ядра /sys/class/hwmon (чипы платы и накопители NVMe
        # публикуют температуру temp1_input в тысячных долях градуса)
        try:
            hwmons = sorted(os.listdir("/sys/class/hwmon"))
        except Exception:
            hwmons = []
        shown = 0
        for h in hwmons:
            nm = read_file(f"/sys/class/hwmon/{h}/name")
            t = read_file(f"/sys/class/hwmon/{h}/temp1_input")
            if t.isdigit() and int(t) > 0 and shown < 8:
                temp = int(t) / 1000
                bullet(f"{nm or h}: {temp:.1f} °C")
                shown += 1
                if temp >= 85:
                    flag(f"Высокая температура у «{nm or h}»: {temp:.0f} °C")
        if shown:
            note("Источник: /sys/class/hwmon (работает и без lm-sensors).")
    # Термозоны ACPI — ещё один резервный источник из ядра (/sys/class/thermal)
    shown = 0
    try:
        zones = sorted(os.listdir("/sys/class/thermal"))
    except Exception:
        zones = []
    for z in zones:
        if not z.startswith("thermal_zone"):
            continue
        t = read_file(f"/sys/class/thermal/{z}/temp")
        typ = read_file(f"/sys/class/thermal/{z}/type")
        if t.isdigit() and shown < 8:
            temp = int(t) / 1000
            bullet(f"{z} ({typ or 'acpi'}): {temp:.1f} °C")
            shown += 1
            if temp >= 80:
                flag(f"Высокая температура термозоны {z}: {temp:.0f} °C")
    if shown == 0 and not lines:
        note("Термозоны ACPI тоже не обнаружены (контейнер/VM?).")

def _sensors_windows():
    # MSAcpi_ThermalZoneTemperature — термозоны ACPI через WMI (нужен админ,
    # и многие прошивки этот класс не реализуют)
    objs = ps_objects("Get-CimInstance -Namespace root/wMI -ClassName MSAcpi_ThermalZoneTemperature",
                      ["InstanceName", "CurrentTemperature"])
    if objs:
        for o in objs[:8]:
            t = o.get("CurrentTemperature") or ""
            if t.isdigit():
                c = int(t) / 10.0 - 273.15  # значение — десятые доли кельвина
                kv(o.get("InstanceName", "термозона"), f"{c:.1f} °C")
    else:
        note("Термозоны ACPI не сообщаются прошивкой (типично для многих ПК).")
    note("Более полные датчики (CPU/GPU/диски) — HWiNFO, HWMonitor, LibreHardwareMonitor.")

def _sensors_macos():
    # powermetrics — фирменная утилита Apple; датчики SMC требуют root
    if not is_admin():
        note("Температуры на macOS: запустите скрипт через sudo (утилита powermetrics).")
        return
    if not which("powermetrics"):
        note("Утилита powermetrics не найдена.")
        return
    out = run(["powermetrics", "--samplers", "smc", "-i", "1000", "-n", "1"], timeout=25)[1]
    hits, seen = [], set()
    for line in out.splitlines():
        s = line.strip()
        if ("temp" in s.lower() or re.search(r"\d+\.\d+ ?C\b", s)) and s not in seen:
            hits.append(s)
            seen.add(s)
    if hits:
        for h in hits[:10]:
            bullet(h)
    else:
        note("powermetrics не вернул температур (модель Mac может не сообщать их).")

# ═════════════════════════ СЕКЦИЯ 8: БАТАРЕЯ ═════════════════════════
def section_battery():
    """Аккумулятор (для ноутбуков): заряд, состояние, износ. На стационарных ПК — «не найдена»."""
    header("АККУМУЛЯТОР (БАТАРЕЯ)")
    if IS_LINUX:
        _battery_linux()
    elif IS_WINDOWS:
        _battery_windows()
    else:
        _battery_macos()

def _battery_linux():
    # /sys/class/power_supply — стандартный интерфейс питания ядра Linux
    found = False
    try:
        names = sorted(os.listdir("/sys/class/power_supply"))
    except Exception:
        names = []
    for b in names:
        if read_file(f"/sys/class/power_supply/{b}/type") != "Battery":
            continue
        found = True
        subheader(b)
        cap = read_file(f"/sys/class/power_supply/{b}/capacity")
        if cap.isdigit():
            kv("Заряд", paint(f"{cap} %", "green" if int(cap) > 20 else "red"))
            if int(cap) <= 20:
                flag(f"Низкий заряд батареи: {cap} % — подключите зарядное устройство")
        kv("Состояние", read_file(f"/sys/class/power_supply/{b}/status"))
        # Износ: реальная полная ёмкость против паспортной
        full = getint(read_file(f"/sys/class/power_supply/{b}/charge_full") or
                      read_file(f"/sys/class/power_supply/{b}/energy_full"))
        design = getint(read_file(f"/sys/class/power_supply/{b}/charge_full_design") or
                        read_file(f"/sys/class/power_supply/{b}/energy_full_design"))
        if full and design:
            health = round(100 * full / design)
            kv("Здоровье (от паспортной ёмкости)",
               paint(f"{health} %", "green" if health >= 70 else "yellow"))
            if health < 70:
                flag(f"Заметный износ батареи: ёмкость {health} % от паспортной")
    if not found:
        note("Батарея не найдена (стационарный ПК или нет данных в /sys/class/power_supply).")

def _battery_windows():
    # Win32_Battery — батарея через WMI
    objs = ps_objects("Get-CimInstance Win32_Battery",
                      ["Name", "EstimatedChargeRemaining", "BatteryStatus", "EstimatedRunTime"])
    if not objs:
        note("Батарея через WMI не найдена (стационарный ПК?).")
        return
    st_map = {1: "разряжается", 2: "питание от сети", 3: "заряжена",
             4: "низкий заряд", 5: "критический заряд"}
    for b in objs:
        name = b.get("Name") or "Батарея"
        cap = b.get("EstimatedChargeRemaining") or ""
        if cap.isdigit():
            kv(f"{name}: заряд", paint(f"{cap} %", "green" if int(cap) > 20 else "red"))
            if int(cap) <= 20:
                flag(f"Низкий заряд батареи: {cap} % — подключите зарядное устройство")
        kv(f"{name}: состояние", st_map.get(getint(b.get("BatteryStatus")), "неизвестно"))
        rt = getint(b.get("EstimatedRunTime"))
        if 0 < rt < 100000:  # WMI возвращает мусорное 71582788 при «неизвестно»
            kv(f"{name}: хватит примерно на", f"{rt} мин")

def _battery_macos():
    # pmset -g batt — состояние питания и батареи
    out = run(["pmset", "-g", "batt"])[1]
    if not out:
        note("pmset не вернул данных о батарее.")
        return
    for line in out.splitlines():
        s = line.strip()
        if s.startswith("Now drawing"):
            kv("Питание", s.split("'")[-1].rstrip("."))
        elif "InternalBattery" in s or "%" in s:
            kv("Батарея", s)

# ═════════════════════════ СЕКЦИЯ 9: USB ═════════════════════════
def section_usb():
    """USB-устройства: список подключённого оборудования (флешки, клавиатуры, хабы...)."""
    header("USB-УСТРОЙСТВА")
    if IS_LINUX:
        _usb_linux()
    elif IS_WINDOWS:
        _usb_windows()
    else:
        _usb_macos()

def _usb_linux():
    # lsusb — список USB-устройств (шина, устройство, ID, производитель)
    if which("lsusb"):
        out = run(["lsusb"])[1]
        for line in out.splitlines()[:16]:
            bullet(line.strip())
    else:
        note("lsusb не найден (пакет usbutils).")

def _usb_windows():
    # Get-PnpEntity — устройства Plug-and-Play по классу USB
    names = ps_list("Get-PnpEntity -Class USB -PresentOnly", "FriendlyName")
    if names:
        for n in names[:16]:
            bullet(n)
        note(f"Всего USB-устройств: {len(names)}.")
    else:
        note("Get-PnpEntity недоступен или USB-устройства не найдены.")

def _usb_macos():
    out = sp_prof(["SPUSBDataType"])
    products, seen = [], set()
    for p in sp_all(out, "Product Name"):
        if p not in seen:
            seen.add(p)
            products.append(p)
    if products:
        for p in products[:16]:
            bullet(p)
    else:
        note("USB-устройства не найдены.")

# ═════════════════════════ ШАПКА, ПОДВАЛ, MAIN ═════════════════════════
def print_banner(title):
    """«Шапка» отчёта: название, ОС, пользователь, дата."""
    if JSON_MODE:
        return
    user = "—"
    try:
        user = getpass.getuser()
    except Exception:
        pass
    oslabel = {"windows": "Windows", "linux": "Linux", "macos": "macOS"}[OS_NAME]
    now = datetime.datetime.now().strftime("%d.%m.%Y %H:%M")
    meta = f"v{VERSION}  ·  {oslabel}  ·  {user}  ·  {now}"
    print()
    print(paint("╔" + "═" * W + "╗", "cyan"))
    print(paint("║", "cyan") + paint(title.center(W), "bold") + paint("║", "cyan"))
    print(paint("║", "cyan") + paint(" " * W, "cyan") + paint("║", "cyan"))
    print(paint("║", "cyan") + paint(meta.center(W), "dim") + paint("║", "cyan"))
    print(paint("╚" + "═" * W + "╝", "cyan"))

def print_footer(t0):
    """Подвал отчёта: время сборки и напоминание, что скрипт ничего не меняет."""
    if JSON_MODE:
        return
    print()
    print(paint("─" * (W + 2), "dim"))
    print(paint(f"Отчёт собран за {time.time() - t0:.1f} с. "
                "Скрипт только читает данные и ничего не меняет.", "gray"))

SECTIONS = [section_system, section_board, section_cpu, section_gpu,
            section_ram, section_disks, section_sensors, section_battery, section_usb]

def parse_args():
    """Разбор аргументов командной строки (полный список: --help)."""
    p = argparse.ArgumentParser(
        description="sysinfo.py — подробный отчёт о железе и системе ПК "
                    "(Windows / Linux / macOS, только стандартная библиотека).",
        epilog="Примеры:  python3 sysinfo.py    |    python3 sysinfo.py --json report.json")
    p.add_argument("--json", nargs="?", const="-", metavar="ФАЙЛ",
                   help="выдать отчёт в JSON: в ФАЙЛ или, без значения, в stdout")
    p.add_argument("--no-color", action="store_true",
                   help="отключить ANSI-цвета (для записи в лог)")
    p.add_argument("--version", action="version", version=f"sysinfo.py {VERSION}",
                   help="показать версию и выйти")
    # Неизвестные флаги не ломают запуск (вдруг скрипт вызывается обёрткой)
    return p.parse_known_args()[0]

def section_summary():
    """Итог отчёта: замечания, найденные при анализе собранных данных."""
    if JSON_MODE:
        return  # в JSON замечания попадают отдельным полем «warnings»
    header("СВОДКА: НА ЧТО ОБРАТИТЬ ВНИМАНИЕ")
    if not DATA["warnings"]:
        bullet(paint("Замечаний нет — критичных проблем не обнаружено.", "green"))
        return
    for w in DATA["warnings"]:
        bullet(paint("[!] " + w, "yellow"))

def dump_json(path, t0):
    """Пишет собранные данные в JSON: в файл path или в stdout (path == '-')."""
    DATA["generated"] = datetime.datetime.now().isoformat(sep=" ", timespec="seconds")
    DATA["duration_sec"] = round(time.time() - t0, 2)
    text = json.dumps(DATA, ensure_ascii=False, indent=2)
    if path == "-":
        print(text)
        return
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"JSON-отчёт записан: {path}", file=sys.stderr)
    except OSError as e:
        print(f"Не удалось записать файл {path}: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    args = parse_args()
    t0 = time.time()
    try:
        print_banner("ИНФОРМАЦИЯ О СИСТЕМЕ И ЖЕЛЕЗЕ ПК")
        if not JSON_MODE and not is_admin():
            warn("Запуск без прав администратора/root — часть данных "
                 "(SMBIOS, SMART, температуры) может отсутствовать.")
        for fn in SECTIONS:
            try:
                fn()
            except Exception as e:
                msg = f"Ошибка при сборе секции «{getattr(fn, '__name__', '?')}»: {e}"
                warn(msg)
                flag(msg)
        section_summary()
        print_footer(t0)
        if JSON_MODE:
            dump_json(args.json or "-", t0)
    except KeyboardInterrupt:
        print("\nПрервано пользователем (Ctrl+C).", file=sys.stderr)
        sys.exit(130)

if __name__ == "__main__":
    main()
