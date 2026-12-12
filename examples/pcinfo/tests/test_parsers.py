"""
Проверка парсеров и режимов вывода sysinfo.py / netinfo.py.

Запуск:  python3 tests/test_parsers.py   (или из каталога download)

Часть 1 — парсеры на фиктивных данных Windows/macOS/Linux (без обращения к ОС).
Часть 2 — интеграционные проверки: полный запуск скриптов целиком:
          --json, --no-color, --version, --help, сводка замечаний.
"""
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# Скрипты лежат либо рядом с тестом (архив: tests/../sysinfo.py),
# либо в соседнем каталоге download (структура проекта).
_CANDIDATES = [os.path.dirname(HERE), HERE,
               os.path.join(os.path.dirname(HERE), "download")]
MOD_DIR = next(d for d in _CANDIDATES
               if os.path.isfile(os.path.join(d, "sysinfo.py")))


def load(name):
    """Загружает скрипт как модуль (main() не вызовется: __name__ != '__main__')."""
    spec = importlib.util.spec_from_file_location(
        name, os.path.join(MOD_DIR, f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


si = load("sysinfo")
ni = load("netinfo")
fails = []


def check(desc, cond):
    print(("PASS  " if cond else "FAIL  ") + desc)
    if not cond:
        fails.append(desc)


# ═════════ Часть 1. Парсеры на фиктивных данных ═════════

# 1) ifconfig_blocks (формат macOS)
ic = ("en0: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500\n"
      "\toptions=400<MULTICAST>\n"
      "\tether a4:83:e7:11:22:33\n"
      "\tinet6 fe80::1234%en0 prefixlen 64 scopeid 0x4\n"
      "\tinet 192.168.1.50 netmask 0xffffff00 broadcast 192.168.1.255\n"
      "\tmedia: autoselect (1000baseT)\n"
      "\tstatus: active\n"
      "utun3: flags=8051<UP,POINTOPOINT,RUNNING,MULTICAST> mtu 1380\n"
      "\tinet 10.8.0.2 --> 10.8.0.2")
b = ni.ifconfig_blocks(ic)
check("ifconfig: интерфейсы en0+utun3", set(b) == {"en0", "utun3"})
check("ifconfig: MAC en0", b["en0"]["ether"][0] == "a4:83:e7:11:22:33")
check("ifconfig: inet en0", b["en0"]["inet"][0].startswith("192.168.1.50"))
check("ifconfig: inet6 не попал в inet", b["en0"]["inet"][0].startswith("192.168"))
check("ifconfig: RUNNING у en0", "RUNNING" in b["en0"]["flags"])
check("ifconfig: utun inet", b["utun3"]["inet"][0].startswith("10.8.0.2"))

# 2) system_profiler-парсеры (macOS)
sp = """Hardware:

    Hardware Overview:

      Model Name: MacBook Pro
      Model Identifier: Mac15,6
      Chip: Apple M3 Pro
      Total Number of Cores: 11
      Serial Number (system): C02XY1234AB
"""
check("sp_key: Chip", si.sp_key(sp, "Chip") == "Apple M3 Pro")
check("sp_key: Serial", si.sp_key(sp, "Serial Number (system)") == "C02XY1234AB")
sp2 = """Displays:

      Chipset Model: Apple M3 Pro
      Metal: Supported
      Resolution: 3024 x 1964 Retina
      Chipset Model: Intel Iris Pro
"""
check("sp_all: два GPU", si.sp_all(sp2, "Chipset Model") == ["Apple M3 Pro", "Intel Iris Pro"])
check("sp_all: Resolution", si.sp_all(sp2, "Resolution") == ["3024 x 1964 Retina"])

# 3) WMI-дата (Windows)
check("wmidate: нормальная", si.wmidate("20240101120000.000000+180") == "2024-01-01")
check("wmidate: пустая", si.wmidate("") == "")

# 4) dmidecode-парсер (Linux, root) — подменяем run(), чтобы не запускать утилиту
dmi = ("# dmidecode 3.5\n"
       "Handle 0x0040, DMI type 17, 40 bytes\n"
       "Memory Device\n"
       "\tArray Associated Memory: 0x00000000\n"
       "\tLocator: DIMM_A1\n"
       "\tType: DDR4\n"
       "\tSpeed: 3200 MT/s\n"
       "\tManufacturer: Kingston\n"
       "\tPart Number: KHX3200C16\n"
       "\tSize: 8 GB\n"
       "\n"
       "Handle 0x0041, DMI type 17, 40 bytes\n"
       "Memory Device\n"
       "\tLocator: DIMM_A2\n"
       "\tType: DDR4\n"
       "\tSize: No Module Installed")
_original_run = si.run
_original_is_linux = si.IS_LINUX
si.run = lambda cmd, timeout=15, _d=dmi: (0, _d)
si.IS_LINUX = True  # dmi_objects гвардится платформой, а данные фиктивные — эмулируем Linux
mods = si.dmi_objects(17)
si.run = _original_run
si.IS_LINUX = _original_is_linux
check("dmi: два модуля (слота)", len(mods) == 2)
check("dmi: Locator DIMM_A1", mods[0].get("Locator") == "DIMM_A1")
check("dmi: Size 8 GB", mods[0].get("Size") == "8 GB")
check("dmi: пустой слот помечен", "No Module" in mods[1].get("Size", ""))

# 5) lsblk -P (формат KEY="value")
lsblk = ('NAME="sda" SIZE="931.5G" TYPE="disk" FSTYPE="" MOUNTPOINT="" MODEL="Samsung SSD" ROTA="0"\n'
         'NAME="sda1" SIZE="512M" TYPE="part" FSTYPE="vfat" MOUNTPOINT="/boot/efi" MODEL="" ROTA="0"')
lines = [dict(re.findall(r'(\w+)="([^"]*)"', l)) for l in lsblk.splitlines()]
check("lsblk: диск sda", lines[0]["NAME"] == "sda" and lines[0]["TYPE"] == "disk")
check("lsblk: раздел vfat", lines[1]["FSTYPE"] == "vfat")

# 6) форматирование чисел
check("human_bytes 4 ГБ", si.human_bytes(4 * 1024 ** 3) == "4.0 ГБ")
check("human_bytes 512 Б", si.human_bytes(512) == "512 Б")
check("human_bytes мусор", si.human_bytes("abc") == "—")
check("human_time", si.human_time(93720) == "1 дн 2 ч 2 мин")
check("pct", si.pct(47, 100) == "47 %")
check("getint из «93%»", si.getint("93%") == 93)
check("getfloat", abs(si.getfloat("1234,5 МГц") - 1234.5) < 1e-9)

# 7) ss (Linux): слушающие порты и процессы — та же логика, что в _conn_linux
use_ss = True
ss = """Netid State  Recv-Q Send-Q Local Address:Port Peer Address:Port Process
udp   UNCONN 0      0      127.0.0.1:51820        0.0.0.0:*
tcp   LISTEN 0      128    127.0.0.1:631          0.0.0.0:*            users:(("cupsd",pid=666,fd=7))
tcp   ESTAB  0      0      10.0.0.5:443            93.184.216.34:443
"""
listen, est = [], 0
for line in ss.splitlines():
    if line.startswith("Netid"):
        continue
    if "LISTEN" in line:
        parts = line.split()
        addr = parts[4] if use_ss else parts[3]
        m = re.search(r'\("([^"]+)"', line)
        listen.append((parts[0], addr, m.group(1) if m else ""))
    if "ESTAB" in line:
        est += 1
check("ss: порт 127.0.0.1:631", listen and listen[0][1] == "127.0.0.1:631")
check("ss: процесс cupsd", listen[0][2] == "cupsd")
check("ss: 1 соединение ESTAB", est == 1)

# 7b) netstat (Linux, запасной путь) — адрес в parts[3], процесс вида 666/cupsd
use_ss = False
ns = """Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
tcp        0      0 127.0.0.1:631           0.0.0.0:*               LISTEN      666/cupsd
udp        0      0 0.0.0.0:68              0.0.0.0:*               -
"""
listen, est = [], 0
for line in ns.splitlines():
    if re.match(r"^(Netid|Proto)", line):
        continue
    if "LISTEN" in line:
        parts = line.split()
        if len(parts) < 5:
            continue
        addr = parts[4] if use_ss else parts[3]
        m = re.search(r"\s\d+/(\S+)\s*$", line)
        listen.append((parts[0], addr, m.group(1) if m else ""))
    if "ESTAB" in line:
        est += 1
check("netstat-nix: адрес 127.0.0.1:631 (не foreign!)",
      listen and listen[0][1] == "127.0.0.1:631")
check("netstat-nix: процесс cupsd", listen[0][2] == "cupsd")

# 8) netstat -ano (Windows)
wn = """  TCP    0.0.0.0:135            0.0.0.0:0              LISTENING       1234
  TCP    192.168.1.10:52341     93.184.216.34:443      ESTABLISHED     5678
  UDP    0.0.0.0:5355           *:*                                    1234
"""
l2, e2 = [], 0
for line in wn.splitlines():
    f_ = line.split()
    if len(f_) >= 5 and f_[0].upper().startswith("TCP"):
        if f_[3] == "LISTENING":
            l2.append((f_[1], f_[4]))
        elif f_[3] == "ESTABLISHED":
            e2 += 1
check("netstat-win: LISTENING 0.0.0.0:135", l2 == [("0.0.0.0:135", "1234")])
check("netstat-win: 1 ESTABLISHED", e2 == 1)

# 9) tasklist CSV (Windows)
tl = '"svchost.exe","1234","Services","0","12,5 МБ"'
parts = tl.split('","')
check("tasklist: имя и PID", parts[0].strip('"') == "svchost.exe" and parts[1] == "1234")

# 10) scutil --dns (macOS)
sc = """resolver #1
  nameserver[0] : 1.1.1.1
  nameserver[1] : 8.8.8.8
  search domain[0] : example.com
"""
ns = []
for line in sc.splitlines():
    m = re.match(r"^\s*nameserver\[\d+\]\s*:\s*(\S+)", line)
    if m and m.group(1) not in ns:
        ns.append(m.group(1))
check("scutil: два DNS-сервера", ns == ["1.1.1.1", "8.8.8.8"])

# 11) vm_stat (macOS): пересчёт страниц
vs = """Mach Virtual Memory Statistics: (page size of 16384 bytes)
Pages free:        123456.
Pages active:      987654.
Pages wired down:  111111.
Pages inactive:    222222.
"""
pages = {}
for line in vs.splitlines():
    if ":" in line:
        k, v = line.split(":", 1)
        m = re.search(r"\d+", v)
        if m:
            pages[k.strip()] = int(m.group()) * 16384
check("vm_stat: free в байтах", pages["Pages free"] == 123456 * 16384)
check("vm_stat: активные", pages["Pages active"] == 987654 * 16384)

# 12) реестр замечаний (сводка) и JSON-слой
si.DATA["warnings"].clear()
si.flag("тест-замечание")
si.flag("тест-замечание")           # дубликат не должен попасть дважды
check("flag: дубликаты отбрасываются", si.DATA["warnings"] == ["тест-замечание"])
si._cur_sec = {"title": "t", "rows": []}
si.DATA["sections"].append(si._cur_sec)
si.JSON_MODE = True  # включаем запись в DATA вместо печати — только для этой проверки
si.kv("Ключ", None)                  # пустое значение → «—»
si.bullet("пункт")
si.note("заметка")
si.JSON_MODE = False
check("_jrow: типы строк kv/item/note",
      [r["type"] for r in si._cur_sec["rows"]] == ["kv", "item", "note"])
check("kv: пустое значение → «—»", si._cur_sec["rows"][0]["value"] == "—")

# 13) валидатор публичного IP (используется в _fetch_public_ip)
pat = re.compile(r"^\d{1,3}(?:\.\d{1,3}){3}$")
check("IP: корректный адрес", bool(pat.match("203.0.113.7")))
check("IP: мусор отбрасывается", not pat.match("<html>"))

# ═════════ Часть 2. Интеграционные проверки (полный запуск) ═════════


def run_script(name, *args, timeout=180):
    """Запускает скрипт в отдельном процессе и возвращает CompletedProcess."""
    return subprocess.run([sys.executable, os.path.join(MOD_DIR, name), *args],
                          capture_output=True, encoding="utf-8",
                          errors="replace", timeout=timeout)


r = run_script("sysinfo.py", "--json")
check("sysinfo --json: код выхода 0", r.returncode == 0)
try:
    data = json.loads(r.stdout)
    check("sysinfo --json: корректный JSON", True)
    check("sysinfo --json: секций не меньше 9", len(data.get("sections", [])) >= 9)
    check("sysinfo --json: поле warnings — список",
          isinstance(data.get("warnings"), list))
    check("sysinfo --json: метаданные отчёта",
          data.get("script") == "sysinfo.py"
          and data.get("os") in ("windows", "linux", "macos")
          and data.get("version") == "2.0")
except json.JSONDecodeError:
    check("sysinfo --json: корректный JSON", False)
check("sysinfo --json: нет ANSI-кодов в выводе", "\x1b[" not in r.stdout)

r = run_script("netinfo.py", "--json", "--offline")
check("netinfo --json --offline: код выхода 0", r.returncode == 0)
try:
    ndata = json.loads(r.stdout)
    check("netinfo --json: секций не меньше 7",
          isinstance(ndata.get("sections"), list)
          and len(ndata["sections"]) >= 7)
    check("netinfo --json: offline-секция помечена",
          any("Пропущено" in row.get("text", "")
              for s in ndata["sections"] if s["title"].startswith("ПУБЛИЧНЫЙ")
              for row in s["rows"]))
except json.JSONDecodeError:
    check("netinfo --json: секций не меньше 7", False)

r = run_script("sysinfo.py", "--no-color")
check("sysinfo --no-color: нет ANSI-кодов", "\x1b[" not in r.stdout)
check("sysinfo: в тексте есть сводка замечаний", "СВОДКА" in r.stdout)

r = run_script("netinfo.py", "--offline", "--no-color")
check("netinfo --offline: в тексте есть сводка", "СВОДКА" in r.stdout)

r = run_script("sysinfo.py", "--version")
check("sysinfo --version: версия 2.0", "2.0" in r.stdout)

r = run_script("netinfo.py", "--version")
check("netinfo --version: версия 2.0", "2.0" in r.stdout)

r = run_script("sysinfo.py", "--help")
check("sysinfo --help: описан --json", "--json" in r.stdout)
check("sysinfo --help: описан --no-color", "--no-color" in r.stdout)

r = run_script("netinfo.py", "--help")
check("netinfo --help: описан --offline", "--offline" in r.stdout)

r = run_script("sysinfo.py", "--no-such-flag-exists")   # неизвестный флаг не ломает запуск
check("sysinfo: неизвестный флаг не ломает запуск", r.returncode == 0)

print()
print("ИТОГ: " + ("все проверки пройдены" if not fails else f"ПРОВАЛЕНО: {len(fails)}: {fails}"))
sys.exit(1 if fails else 0)
