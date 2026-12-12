#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
netinfo.py — подробный отчёт о сети компьютера: интерфейсы, IP-адреса,
маршруты, публичный IP, DNS, VPN и активные соединения.

Возможности:
  * работает на Windows, Linux и macOS — ОС определяется автоматически;
  * не требует внешних Python-библиотек — только стандартная библиотека;
  * ничего не меняет в системе — только читает данные (и делает пару
    внешних HTTPS/DNS-запросов для проверки интернета — отключите флагом);
  * анализирует данные и в конце печатает сводку замечаний
    (нет шлюза, DNS не отвечает и т.п.);
  * умеет выдавать отчёт в формате JSON (флаг --json).

Запуск:
    Windows : py netinfo.py             (полные данные: от администратора)
    Linux   : python3 netinfo.py        (sudo python3 netinfo.py — максимум)
    macOS   : python3 netinfo.py

Флаги:
    --offline      пропустить внешние запросы (публичный IP и проверку DNS)
    --no-color     отключить ANSI-цвета (для записи в лог)
    --json [ФАЙЛ]  выдать отчёт в JSON (в файл или, без значения, в stdout)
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
import socket
import subprocess
import sys
import threading
import time

# ────────────────────────── Определение ОС ──────────────────────────
OS_NAME = {"win32": "windows", "darwin": "macos"}.get(sys.platform, "linux")
IS_WINDOWS = OS_NAME == "windows"
IS_LINUX = OS_NAME == "linux"
IS_MACOS = OS_NAME == "macos"
W = 66                       # ширина рамок вывода (в символах)
VERSION = "2.0"
OFFLINE = "--offline" in sys.argv[1:]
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
DATA = {"script": "netinfo.py", "version": VERSION, "os": OS_NAME,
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

# ──────────────────────── Мелкие утилиты ────────────────────────
def read_file(path):
    """Читает текстовый файл и возвращает его содержимое (или "" при ошибке)."""
    try:
        with open(path, "r") as f:
            return f.read().strip()
    except Exception:
        return ""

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

def timed_call(fn, args=(), timeout=5.0):
    """
    Вызывает fn в фоновом потоке с ограничением по времени (важно для DNS:
    системный резолвер может «зависать» на нерабочих серверах).
    Возвращает (успех, длительность_сек, результат).
    """
    box = {}

    def runner():
        box["t0"] = time.time()
        try:
            box["value"] = fn(*args)
            box["ok"] = True
        except Exception:
            box["ok"] = False
        box["t1"] = time.time()

    t = threading.Thread(target=runner, daemon=True)
    t.start()
    t.join(timeout)
    if "ok" in box:
        return box["ok"], box["t1"] - box["t0"], box.get("value")
    return False, timeout, None

# ═════════════════════ СЕКЦИЯ 1: СЕТЕВЫЕ ИНТЕРФЕЙСЫ ═════════════════════
def section_interfaces():
    """Сетевые интерфейсы: название, состояние, MAC-адрес, скорость соединения."""
    header("СЕТЕВЫЕ ИНТЕРФЕЙСЫ")
    if IS_LINUX:
        _ifaces_linux()
    elif IS_WINDOWS:
        _ifaces_windows()
    else:
        _ifaces_macos()

def _ifaces_linux():
    shown = hidden = 0
    if which("ip"):
        # ip -o link show — краткий список всех интерфейсов, по одному в строке
        out = run(["ip", "-o", "link", "show"])[1]
        for line in out.splitlines():
            m = re.match(r"^\d+:\s*([^:@\s]+)(?:@\S+)?:\s*<([^>]*)>.*?\bstate\s+(\S+)", line)
            if not m:
                continue
            name, flags, state = m.groups()
            if name == "lo":
                continue
            # Виртуальный «шум» контейнеров (veth, docker, bridge) прячем, но считаем
            if name.startswith(("veth", "docker", "br-", "virbr")):
                hidden += 1
                continue
            if shown >= 14:
                hidden += 1
                continue
            mac = read_file(f"/sys/class/net/{name}/address")
            speed = read_file(f"/sys/class/net/{name}/speed")
            wifi = os.path.isdir(f"/sys/class/net/{name}/wireless") or name.startswith("wl")
            kind = "Wi-Fi" if wifi else "Ethernet"
            st_ru = {"up": "включён", "down": "выключен", "unknown": "—"}.get(state.lower(), state)
            extra = f", {speed} Мбит/с" if speed.isdigit() and int(speed) > 0 else ""
            bullet(f"{paint(name, 'bold')} [{kind}] — {st_ru}{extra}"
                   + (f", MAC {mac}" if mac else ""))
            shown += 1
        if hidden:
            note(f"Скрыто виртуальных/дополнительных интерфейсов: {hidden}.")
        if shown == 0 and hidden == 0:
            note("Интерфейсы не найдены (ip -o link show пуст).")
    else:
        # запасной вариант — старый ifconfig
        blocks = ifconfig_blocks(run(["ifconfig", "-a"])[1])
        if not blocks:
            note("Ни iproute2, ни ifconfig не найдены.")
            return
        for name, b in list(blocks.items())[:14]:
            if name == "lo":
                continue
            st = "активен (RUNNING)" if "RUNNING" in b.get("flags", "") else "не активен"
            mac = (b.get("ether") or ["—"])[0]
            bullet(f"{paint(name, 'bold')} — {st}, MAC {mac}")

def _ifaces_windows():
    # Get-NetAdapter — основные сетевые адаптеры (нужен Windows 8+)
    objs = ps_objects("Get-NetAdapter",
                      ["Name", "InterfaceDescription", "Status", "LinkSpeed", "MacAddress"])
    if not objs:
        note("Get-NetAdapter недоступен (Windows 7?). Альтернатива: ipconfig /all")
        return
    for a in objs:
        st = a.get("Status", "?")
        mark = paint(st, "green") if st == "Up" else paint(st, "yellow")
        parts = [f"{paint(a.get('Name', '?'), 'bold')} [{a.get('InterfaceDescription', '?')}]",
                 mark]
        if a.get("LinkSpeed"):
            parts.append(a["LinkSpeed"])
        if a.get("MacAddress"):
            parts.append(f"MAC {a['MacAddress']}")
        bullet(", ".join(parts))

def _ifaces_macos():
    # networksetup — «человеческие» имена портов (Wi-Fi, Ethernet...);
    # состояние берём из ifconfig (флаг RUNNING)
    out = run(["networksetup", "-listallhardwareports"])[1]
    blocks = ifconfig_blocks(run(["ifconfig", "-a"])[1])
    found = re.findall(r"Hardware Port: (.+)\s*\nDevice: (\S+)\s*\n(?:Ethernet Address: (\S+))?",
                       out)
    if not found:
        note("networksetup не вернул список портов.")
        return
    for port, dev, mac in found:
        b = blocks.get(dev, {})
        st = "активен (RUNNING)" if "RUNNING" in b.get("flags", "") else "не активен"
        media = (b.get("media") or [""])[0]
        bullet(f"{paint(port, 'bold')} ({dev}) — {st}"
               + (f", {media}" if media else "")
               + (f", MAC {mac}" if mac else ""))

# ═════════════════════════ СЕКЦИЯ 2: IP-АДРЕСА ═════════════════════════
def section_ip():
    """Локальные IP-адреса (IPv4/IPv6) каждого интерфейса с маской/префиксом."""
    header("IP-АДРЕСА")
    if IS_LINUX:
        _ip_linux()
    elif IS_WINDOWS:
        _ip_windows()
    else:
        _ip_macos()

def _ip_linux():
    found = False
    if which("ip"):
        # только «глобальные» адреса: без loopback и link-local
        out = run(["ip", "-o", "-4", "addr", "show", "scope", "global"])[1]
        for line in out.splitlines():
            m = re.match(r"^\d+:\s*(\S+?)\s+inet\s+(\S+)", line)
            if m:
                bullet(f"IPv4 {paint(m.group(2), 'green')}  ({m.group(1).split('@')[0]})")
                found = True
        out = run(["ip", "-o", "-6", "addr", "show", "scope", "global"])[1]
        shown = 0
        for line in out.splitlines():
            m = re.match(r"^\d+:\s*(\S+?)\s+inet6\s+(\S+)", line)
            if m and shown < 8:
                bullet(f"IPv6 {m.group(2)}  ({m.group(1).split('@')[0]})")
                shown += 1
                found = True
    else:
        blocks = ifconfig_blocks(run(["ifconfig", "-a"])[1])
        for name, b in blocks.items():
            for v in b.get("inet", []):
                addr = v.split()[0]
                if not addr.startswith("127."):
                    bullet(f"IPv4 {paint(addr, 'green')}  ({name})")
                    found = True
            for v in b.get("inet6", [])[:2]:
                addr = v.split()[0]
                if not (addr.startswith("fe80") or addr == "::1"):
                    bullet(f"IPv6 {addr}  ({name})")
                    found = True
    if not found:
        note("Глобальных адресов нет — сеть не подключена или DHCP не выдал адрес.")
        flag("Нет глобальных IP-адресов — компьютер не подключён к сети (или DHCP не выдал адрес).")

def _ip_windows():
    # Get-NetIPAddress — все адреса; отфильтровываем loopback
    v4 = ps_objects(
        "Get-NetIPAddress -AddressFamily IPv4 | "
        "Where-Object { $_.InterfaceAlias -notlike '*Loopback*' -and $_.IPAddress -ne '127.0.0.1' }",
        ["InterfaceAlias", "IPAddress", "PrefixLength", "PrefixOrigin"])
    for a in v4:
        bullet(f"IPv4 {paint(a.get('IPAddress', '?'), 'green')}/{a.get('PrefixLength', '?')}  "
               f"({a.get('InterfaceAlias', '?')}, {a.get('PrefixOrigin', '?')})")
    v6 = ps_objects(
        "Get-NetIPAddress -AddressFamily IPv6 | "
        "Where-Object { $_.InterfaceAlias -notlike '*Loopback*' -and "
        "$_.IPAddress -notlike 'fe80*' -and $_.IPAddress -ne '::1' }",
        ["InterfaceAlias", "IPAddress", "PrefixLength"])
    for a in v6[:8]:
        bullet(f"IPv6 {a.get('IPAddress', '?')}/{a.get('PrefixLength', '?')}  "
               f"({a.get('InterfaceAlias', '?')})")
    if not v4 and not v6:
        warn("Адреса не получены (Get-NetIPAddress пуст). Альтернатива: ipconfig /all")
        flag("Нет глобальных IP-адресов (Get-NetIPAddress пуст).")

def _ip_macos():
    blocks = ifconfig_blocks(run(["ifconfig", "-a"])[1])
    found = False
    for name, b in blocks.items():
        for v in b.get("inet", []):
            addr = v.split()[0]
            if not addr.startswith("127."):
                bullet(f"IPv4 {paint(addr, 'green')}  ({name})")
                found = True
        for v in b.get("inet6", [])[:2]:
            addr = v.split()[0]
            if not (addr.startswith("fe80") or addr == "::1"):
                bullet(f"IPv6 {addr}  ({name})")
                found = True
    if not found:
        note("Глобальных адресов нет — сеть не подключена.")
        flag("Нет глобальных IP-адресов — компьютер не подключён к сети.")

# ═════════════════════ СЕКЦИЯ 3: ШЛЮЗ И МАРШРУТЫ ═════════════════════
def section_routes():
    """Шлюз по умолчанию (через него идёт трафик в интернет) и размер таблицы маршрутов."""
    header("ШЛЮЗ И МАРШРУТЫ")
    if IS_LINUX:
        _routes_linux()
    elif IS_WINDOWS:
        _routes_windows()
    else:
        _routes_macos()

def _routes_linux():
    out = run(["ip", "route", "show", "default"])[1]
    if out:
        for line in out.splitlines():
            m = re.search(r"via\s+(\S+)\s+dev\s+(\S+)", line)
            if m:
                kv("Шлюз по умолчанию", paint(m.group(1), "green") + f" (через {m.group(2)})")
            else:
                kv("Маршрут по умолчанию", line)
    else:
        note("Маршрут по умолчанию не найден — прямое подключение или нет сети.")
        flag("Нет маршрута по умолчанию (default gateway) — интернет может быть недоступен.")
    cnt = run_shell("ip route show | wc -l")[1].strip()
    if cnt.isdigit():
        kv("Записей в таблице маршрутов", cnt)

def _routes_windows():
    objs = ps_objects("Get-NetRoute -DestinationPrefix '0.0.0.0/0'",
                      ["InterfaceAlias", "NextHop", "RouteMetric", "InterfaceMetric"])
    found = False
    for r in objs:
        nh = r.get("NextHop", "")
        if nh in ("", "0.0.0.0", None):
            continue
        kv("Шлюз по умолчанию", paint(nh, "green")
           + f" ({r.get('InterfaceAlias', '?')}, метрика {r.get('RouteMetric', '?')}+{r.get('InterfaceMetric', '?')})")
        found = True
    if not found:
        note("Маршрут по умолчанию не найден (Get-NetRoute). Альтернатива: route print -4.")
        flag("Нет маршрута по умолчанию (default gateway) — интернет может быть недоступен.")

def _routes_macos():
    out = run(["route", "-n", "get", "default"])[1]
    m = re.search(r"gateway:\s*(\S+)", out)
    if m:
        kv("Шлюз по умолчанию", paint(m.group(1), "green"))
    else:
        note("Маршрут по умолчанию не найден — прямое подключение или нет сети.")
        flag("Нет маршрута по умолчанию (default gateway) — интернет может быть недоступен.")
    out = run(["netstat", "-rn"])[1]
    lines = [l.strip() for l in out.splitlines() if l.startswith("default")]
    for l in lines[:3]:
        bullet(l)

# ═══════════════════ СЕКЦИЯ 4: ПУБЛИЧНЫЙ IP ═══════════════════
def _fetch_public_ip():
    """Запрашивает публичный IPv4 у внешних сервисов (кто первый ответит)."""
    import urllib.request
    for url in ("https://api.ipify.org", "https://ifconfig.me"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "netinfo-script/2.0"})
            with urllib.request.urlopen(req, timeout=5) as r:
                ip = r.read().decode().strip()
            if re.match(r"^\d{1,3}(?:\.\d{1,3}){3}$", ip):
                return ip, url
        except Exception:
            continue
    return "", ""

def section_public_ip():
    """Публичный IP-адрес во внешнем интернете (запрос к сервисам; --offline — пропустить)."""
    header("ПУБЛИЧНЫЙ IP-АДРЕС (ВНЕШНИЙ ЗАПРОС)")
    if OFFLINE:
        note("Пропущено: указан флаг --offline.")
        return
    ip, src = _fetch_public_ip()
    if not ip:
        warn("Не удалось получить публичный IP (нет интернета или запрос заблокирован провайдером/прокси).")
        flag("Публичный IP не получен — исходящие HTTPS-запросы во внешний мир не работают.")
        return
    kv("Публичный IPv4", paint(ip, "green"))
    kv("Источник", src)
    # Обратная зона DNS (PTR) — с таймаутом, чтобы не зависнуть
    ok, _, ptr = timed_call(socket.gethostbyaddr, args=(ip,), timeout=4)
    if ok and ptr:
        kv("Обратная зона (PTR)", ptr[0])

# ═════════════════════════ СЕКЦИЯ 5: DNS ═════════════════════════
def section_dns():
    """DNS-серверы системы, проверка разрешения имён, подсказка по очистке кэша."""
    header("DNS")
    if IS_LINUX:
        _dns_linux()
    elif IS_WINDOWS:
        _dns_windows()
    else:
        _dns_macos()
    _dns_test()

def _dns_linux():
    ns = []
    for line in read_file("/etc/resolv.conf").splitlines():
        if line.startswith("nameserver"):
            parts = line.split()
            if len(parts) > 1:
                ns.append(parts[1])
    for i, n in enumerate(ns[:6]):
        label = f"Сервер #{i + 1}"
        if n == "127.0.0.53":
            label += " (заглушка systemd-resolved)"
        kv(label, n)
    # systemd-resolved / resolvectl — реальные серверы по каждому линку
    if which("resolvectl"):
        out = run(["resolvectl", "status"])[1]
        cur, shown = None, 0
        for line in out.splitlines():
            m = re.match(r"^Link #?\d+\s*\((\S+)\)", line)
            if m:
                cur = m.group(1)
                continue
            if line.strip() == "Global":
                cur = "Global"
                continue
            m = re.match(r"^\s*DNS Servers:\s*(.+)$", line)
            if m and cur and shown < 6:
                kv(f"DNS ({cur})", m.group(1).strip())
                shown += 1
    note("Очистить кэш DNS: sudo resolvectl flush-caches "
         "(или systemd-resolve --flush-caches).")

def _dns_windows():
    # Get-DnsClientServerAddress — серверы на каждый интерфейс
    objs = ps_objects(
        "Get-DnsClientServerAddress -AddressFamily IPv4 | Where-Object { $_.ServerAddresses }",
        ["InterfaceAlias", "ServerAddresses"])
    if objs:
        for o in objs[:8]:
            servers = o.get("ServerAddresses", "").strip("{}").replace(",", " ").strip()
            kv(o.get("InterfaceAlias", "?"), servers or "—")
    else:
        note("Get-DnsClientServerAddress не вернул данных. Альтернатива: ipconfig /all")
    note("Очистить кэш DNS: ipconfig /flushdns  (или Clear-DnsClientCache).")

def _dns_macos():
    # scutil --dns — фактическая конфигурация резолвера macOS
    out = run(["scutil", "--dns"])[1]
    ns, search = [], []
    for line in out.splitlines():
        m = re.match(r"^\s*nameserver\[\d+\]\s*:\s*(\S+)", line)
        if m and m.group(1) not in ns:
            ns.append(m.group(1))
        m = re.match(r"^\s*search domain\[\d+\]\s*:\s*(\S+)", line)
        if m and m.group(1) not in search:
            search.append(m.group(1))
    for i, n in enumerate(ns[:6]):
        kv(f"Сервер #{i + 1}", n)
    if search:
        kv("Поисковые домены", ", ".join(search[:4]))
    if not ns:
        note("DNS-серверы не найдены (scutil --dns пуст).")
    note("Очистить кэш DNS: sudo dscacheutil -flushcache && "
         "sudo killall -HUP mDNSResponder.")

def _dns_test():
    """Практическая проверка: разрешаются ли имена и за какое время."""
    if OFFLINE:
        note("Проверка разрешения имён пропущена (--offline).")
        return
    subheader("Проверка разрешения имён")
    for host in ("ya.ru", "google.com"):
        ok, dt, _ = timed_call(socket.getaddrinfo, args=(host, 443), timeout=5)
        if ok:
            kv(host, paint("разрешается", "green") + f" ({dt * 1000:.0f} мс)")
        else:
            kv(host, paint("НЕ разрешается (таймаут или нет сети)", "red"))
            flag(f"DNS не разрешает имя {host} — проверьте сеть и DNS-серверы")

# ═════════════════════ СЕКЦИЯ 6: VPN И ТУННЕЛИ ═════════════════════
def section_vpn():
    """VPN: профили системы, интерфейсы TUN/TAP/WireGuard, запущенные VPN-процессы."""
    header("VPN И ТУННЕЛИ")
    if IS_LINUX:
        _vpn_linux()
    elif IS_WINDOWS:
        _vpn_windows()
    else:
        _vpn_macos()

def _vpn_linux():
    # 1) Виртуальные интерфейсы: tun*, tap*, wg*, ppp* — признаки активных туннелей
    virt = []
    try:
        names = sorted(os.listdir("/sys/class/net"))
    except Exception:
        names = []
    for n in names:
        if n.lower().startswith(("tun", "tap", "wg", "ppp", "vpn")):
            addr = ""
            if which("ip"):
                m = re.search(r"inet\s+(\S+)", run(["ip", "-o", "addr", "show", "dev", n])[1])
                if m:
                    addr = m.group(1)
            virt.append((n, addr))
    if virt:
        subheader("Виртуальные интерфейсы (туннели)")
        for n, a in virt:
            bullet(paint(n, "green") + (f" — {a}" if a else " (без адреса)"))
    else:
        note("Интерфейсов tun/tap/wg/ppp не обнаружено — активных туннелей нет.")
    # 2) WireGuard: состояние туннелей (wg show, обычно требует root)
    if which("wg"):
        out = run(["wg", "show"], timeout=10)[1]
        if out:
            subheader("WireGuard (wg show)")
            for line in out.splitlines()[:20]:
                style = "green" if line.startswith("interface:") else None
                raw_line(line, style)
        else:
            note("wg установлен, но активных туннелей нет (или нет прав root).")
    # 3) Настроенные профили WireGuard
    if os.path.isdir("/etc/wireguard"):
        confs = [f[:-5] for f in sorted(os.listdir("/etc/wireguard")) if f.endswith(".conf")]
        if confs:
            kv("Настроенные туннели WireGuard", ", ".join(confs))
    # 4) Запущенные VPN-процессы
    out = run_shell("ps -e -o comm= | sort -u")[1]
    pat = ("openvpn", "openconnect", "charon", "strongswan", "vpnc",
           "wg-quick", "softether", "v2ray", "xray", "sing-box", "wstunnel")
    procs = [p.strip() for p in out.lower().splitlines()
             if any(k in p.strip() for k in pat)]
    if procs:
        subheader("Запущенные VPN-процессы")
        for p in procs:
            bullet(p)
    else:
        note("Запущенных VPN-процессов не найдено.")

def _vpn_windows():
    # 1) Профили VPN (для профилей «для всех пользователей» нужны права админа)
    objs = ps_objects("Get-VpnConnection",
                      ["Name", "ServerAddress", "TunnelType", "ConnectionStatus"])
    if objs:
        for v in objs:
            st = v.get("ConnectionStatus", "?")
            kv(f"{v.get('Name', '?')} ({v.get('TunnelType', '?')} → {v.get('ServerAddress', '—')})",
               paint(st, "green") if st == "Connected" else paint(st, "yellow"))
    else:
        note("Профили VPN не найдены (Get-VpnConnection; для общих профилей нужен запуск "
             "от администратора).")
    # 2) Виртуальные адаптеры TAP/TUN/WireGuard
    ad = ps_objects("Get-NetAdapter", ["Name", "InterfaceDescription", "Status"])
    virt = [a for a in ad if re.search(r"TAP|TUN|WireGuard|VPN|AnyConnect|Cisco",
                                       a.get("InterfaceDescription", "") + " " + a.get("Name", ""), re.I)]
    if virt:
        subheader("Виртуальные адаптеры")
        for a in virt:
            bullet(f"{a.get('Name')} [{a.get('InterfaceDescription')}] — {a.get('Status', '?')}")
    # 3) Запущенные VPN-процессы (tasklist)
    out = run(["tasklist", "/FO", "CSV", "/NH"])[1]
    names = set()
    for line in out.splitlines():
        n = line.split('","')[0].strip('"').lower()
        if n:
            names.add(n)
    pat = ("openvpn", "openconnect", "wireguard", "vpnagent", "vpnclient",
           "charon", "softether", "vpnc")
    procs = sorted(n for n in names
                   if any(k in n for k in pat) or n in ("wg.exe", "wg64.exe", "wgservice.exe"))
    if procs:
        subheader("Запущенные VPN-процессы")
        for p in procs:
            bullet(p)

def _vpn_macos():
    # 1) Список настроенных VPN-служб (scutil --nc list)
    out = run(["scutil", "--nc", "list"])[1]
    lines = [l for l in out.splitlines()
             if l.strip() and not l.strip().lower().startswith("available")]
    if lines:
        subheader("Конфигурации VPN (scutil --nc list)")
        for l in lines[:10]:
            bullet(paint(l, "green") if "(Connected)" in l else l)
    else:
        note("Настроенные VPN-службы не найдены.")
    # 2) utun-интерфейсы (их использует и iCloud, но VPN — тоже)
    blocks = ifconfig_blocks(run(["ifconfig", "-a"])[1])
    ut = [(k, v) for k, v in blocks.items() if k.startswith("utun")]
    if ut:
        subheader("Интерфейсы utun (VPN / системные туннели)")
        for k, v in ut:
            addrs = ", ".join((v.get("inet") or []) + (v.get("inet6") or [])[:1])
            bullet(k + (f" — {addrs.split()[0]}" if addrs else " (без адреса)"))
    # 3) Запущенные VPN-процессы
    out = run_shell("ps ax -o comm=")[1]
    pat = ("openvpn", "openconnect", "charon", "strongswan", "vpnc",
           "softether", "v2ray", "xray", "sing-box", "wstunnel")
    procs = [p.strip() for p in out.lower().splitlines()
             if any(k in p.strip() for k in pat)]
    if procs:
        subheader("Запущенные VPN-процессы")
        for p in sorted(set(procs)):
            bullet(p)

# ═════════════════ СЕКЦИЯ 7: АКТИВНЫЕ СОЕДИНЕНИЯ ═════════════════
def section_connections():
    """Слушающие порты и активные TCP-соединения; имена процессов, где доступно."""
    header("АКТИВНЫЕ СОЕДИНЕНИЯ И ПОРТЫ")
    if IS_LINUX:
        _conn_linux()
    elif IS_WINDOWS:
        _conn_windows()
    else:
        _conn_macos()

def _conn_linux():
    # ss (iproute2) — современная замена netstat; -p показывает процесс (нужен root)
    use_ss = which("ss")
    tool = "ss -tulnp" if use_ss else ("netstat -tulpn" if which("netstat") else None)
    if not tool:
        note("Ни ss, ни netstat не найдены (пакет iproute2 / net-tools).")
        return
    out = run_shell(tool, timeout=15)[1]
    listen, est = [], 0
    for line in out.splitlines():
        if re.match(r"^(Netid|Proto)", line):  # строка заголовка
            continue
        if "LISTEN" in line:
            parts = line.split()
            if len(parts) < 5:
                continue
            # ss:      Netid State Recv-Q Send-Q Local Peer       → адрес в parts[4]
            # netstat: Proto Recv-Q Send-Q Local Foreign State…  → адрес в parts[3]
            addr = parts[4] if use_ss else parts[3]
            if use_ss:
                m = re.search(r'\("([^"]+)"', line)        # ss: users:(("cupsd",pid=666))
                proc = m.group(1) if m else ""
            else:
                m = re.search(r"\s\d+/(\S+)\s*$", line)    # netstat: 666/cupsd
                proc = m.group(1) if m else ""
            listen.append((parts[0], addr, proc))
        if "ESTAB" in line:
            est += 1
    for proto, addr, proc in listen[:14]:
        bullet(f"{proto} {paint(addr, 'bold')}" + (f"  ← {proc}" if proc else ""))
    kv("Всего слушающих портов", len(listen))
    kv("Активных TCP-соединений (ESTAB)", est)
    if listen and not is_admin():
        note("Имена процессов у чужих портов видны только под root (sudo).")

def _conn_windows():
    # netstat -ano — порты и PID; имена процессов берём из tasklist
    out = run(["netstat", "-ano"], timeout=20)[1]
    listen, est, pids = [], 0, set()
    for line in out.splitlines():
        f_ = line.split()
        if len(f_) >= 5 and f_[0].upper().startswith("TCP"):
            if f_[3] == "LISTENING":
                listen.append((f_[1], f_[4]))
                pids.add(f_[4])
            elif f_[3] == "ESTABLISHED":
                est += 1
    pid2name = {}
    tl = run(["tasklist", "/FO", "CSV", "/NH"], timeout=20)[1]
    for line in tl.splitlines():
        parts = line.split('","')
        if len(parts) >= 2:
            pid2name[parts[1].strip('"')] = parts[0].strip('"')
    for addr, pid in listen[:14]:
        bullet(f"TCP {paint(addr, 'bold')}  ← {pid2name.get(pid, 'PID ' + pid)}")
    kv("Всего слушающих TCP-портов", len(listen))
    kv("Активных TCP-соединений (ESTAB)", est)

def _conn_macos():
    out = run(["netstat", "-an"])[1]
    listen, est = [], 0
    for line in out.splitlines():
        f_ = line.split()
        if len(f_) >= 6 and f_[0] in ("tcp4", "tcp6", "tcp"):
            if f_[5] == "LISTEN":
                listen.append(f_[3])
            elif f_[5] == "ESTABLISHED":
                est += 1
    for a in listen[:14]:
        bullet(f"TCP {paint(a, 'bold')}")
    kv("Всего слушающих TCP-портов", len(listen))
    kv("Активных TCP-соединений (ESTAB)", est)
    # lsof — имена процессов (без root видны только свои)
    if which("lsof"):
        out = run(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN"], timeout=15)[1]
        lines = [l for l in out.splitlines() if ":" in l][1:12]
        if lines:
            subheader("Слушающие порты с процессами (lsof; без root — только свои)")
            for l in lines:
                bullet(l)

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

SECTIONS = [section_interfaces, section_ip, section_routes,
            section_public_ip, section_dns, section_vpn, section_connections]

def parse_args():
    """Разбор аргументов командной строки (полный список: --help)."""
    p = argparse.ArgumentParser(
        description="netinfo.py — подробный отчёт о сети ПК: интерфейсы, IP-адреса, "
                    "маршруты, публичный IP, DNS, VPN и соединения (Windows / Linux / macOS).",
        epilog="Примеры:  python3 netinfo.py    |    python3 netinfo.py --json net.json --offline")
    p.add_argument("--json", nargs="?", const="-", metavar="ФАЙЛ",
                   help="выдать отчёт в JSON: в ФАЙЛ или, без значения, в stdout")
    p.add_argument("--offline", action="store_true",
                   help="пропустить внешние запросы (публичный IP и проверку DNS)")
    p.add_argument("--no-color", action="store_true",
                   help="отключить ANSI-цвета (для записи в лог)")
    p.add_argument("--version", action="version", version=f"netinfo.py {VERSION}",
                   help="показать версию и выйти")
    # Неизвестные флаги не ломают запуск (вдруг скрипт вызывается обёрткой)
    return p.parse_known_args()[0]

def section_summary():
    """Итог отчёта: замечания, найденные при анализе собранных данных."""
    if JSON_MODE:
        return  # в JSON замечания попадают отдельным полем «warnings»
    header("СВОДКА: НА ЧТО ОБРАТИТЬ ВНИМАНИЕ")
    if not DATA["warnings"]:
        bullet(paint("Замечаний нет — сеть настроена без очевидных проблем.", "green"))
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
        print_banner("СЕТЕВАЯ ИНФОРМАЦИЯ КОМПЬЮТЕРА")
        if not JSON_MODE:
            if OFFLINE:
                note("Режим --offline: внешние запросы (публичный IP, проверка DNS) пропускаются.")
            if not is_admin():
                warn("Запуск без прав администратора/root — часть данных "
                     "(чужие процессы, VPN-профили) может отсутствовать.")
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
