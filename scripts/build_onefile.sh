#!/usr/bin/env bash
# Экспериментальная one-file сборка (PyInstaller) на Linux/macOS.
# Артефакт: dist/maestro7it-trainer — не замена PyPI.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
python="${PYTHON:-python3}"
"$python" -m pip install -q -e ".[bundle,syntax]"
"$python" -m PyInstaller --version
"$python" -m PyInstaller --noconfirm --clean --onefile \
  --name maestro7it-trainer \
  --collect-all textual \
  --hidden-import maestro7it_trainer.content.en \
  --hidden-import maestro7it_trainer.content.zh_a \
  --hidden-import maestro7it_trainer.content.zh_b \
  --hidden-import maestro7it_trainer.content.zh_c \
  --hidden-import maestro7it_trainer.content.zh_d \
  --console \
  maestro7it_trainer/__main__.py
echo ""
echo "Готово: $root/dist/maestro7it-trainer"