#!/usr/bin/env bash
# Maestro7IT Code Coach — быстрый старт (Linux/macOS)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
if ! command -v python3 >/dev/null 2>&1; then
  echo "Нужен python3 в PATH." >&2
  exit 1
fi
if [[ ! -d .venv ]]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -U "maestro7it-trainer[full]"
echo ""
maestro7it-trainer --next
echo ""
echo "Запуск: maestro7it-trainer"
echo "Без интерфейса: --next | --export-bundle ./backup/ | --libraries | --radio"