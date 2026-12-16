#!/usr/bin/env bash
# Экспериментальная one-file сборка (Nuitka) на Linux/macOS.
# Артефакт: dist/maestro7it-trainer-nuitka — не замена PyPI; отдельно от PyInstaller.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
python="${PYTHON:-python3}"
"$python" -m pip install -q -e ".[nuitka,syntax]"
"$python" -m nuitka --version
"$python" -m nuitka --onefile --assume-yes-for-downloads \
  --output-filename=maestro7it-trainer-nuitka \
  --include-package=maestro7it_trainer \
  --include-package-data=maestro7it_trainer \
  --include-package=textual \
  --nofollow-import-to=pytest \
  --nofollow-import-to=tests \
  maestro7it_trainer/__main__.py
echo ""
echo "Готово: $root/dist/maestro7it-trainer-nuitka"