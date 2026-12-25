# Maestro7IT Code Coach — быстрый старт в Windows PowerShell
$ErrorActionPreference = "Stop"
if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    Write-Host "Нужен Python: установите с python.org и команду py." -ForegroundColor Yellow
    exit 1
}
$root = Resolve-Path (Join-Path $PSScriptRoot "..")
$venv = Join-Path $root ".venv"
if (-not (Test-Path $venv)) {
    py -m venv $venv
}
$pip = Join-Path $venv "Scripts" "pip.exe"
& $pip install -U "maestro7it-trainer[full]"
$exe = Join-Path $venv "Scripts" "maestro7it-trainer.exe"
Write-Host ""
& $exe --next
Write-Host ""
Write-Host "Запуск тренажёра: $exe" -ForegroundColor Green
Write-Host "Без интерфейса: --next, --export-bundle .\backup\, --libraries, --radio" -ForegroundColor DarkGray