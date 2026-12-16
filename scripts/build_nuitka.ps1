# Экспериментальная сборка одного EXE (Nuitka) для Windows.
# Отдельно от PyInstaller; артефакт: dist\maestro7it-trainer-nuitka.exe
# Требования: Python 3.9+, из корня репо: pip install -e ".[nuitka,syntax]"
$ErrorActionPreference = "Stop"
$root = Resolve-Path (Join-Path $PSScriptRoot "..")
Set-Location $root

$venvPy = Join-Path $root ".venv" "Scripts" "python.exe"

function Invoke-M7tPython {
    param([Parameter(ValueFromRemainingArguments = $true)] [string[]] $Args)
    if ($env:PYTHON) {
        & $env:PYTHON @Args
        return
    }
    if (Test-Path $venvPy) {
        & $venvPy @Args
        return
    }
    if (Get-Command py -ErrorAction SilentlyContinue) {
        & py -3.12 @Args
        return
    }
    & python @Args
}

Write-Host "Сборка Nuitka в $root" -ForegroundColor Cyan
Invoke-M7tPython -m pip install -q -e ".[nuitka,syntax]"
Invoke-M7tPython -m nuitka --version

$entry = Join-Path $root "maestro7it_trainer" "__main__.py"

Invoke-M7tPython -m nuitka --onefile --assume-yes-for-downloads `
    --output-filename=maestro7it-trainer-nuitka.exe `
    --include-package=maestro7it_trainer `
    --include-package-data=maestro7it_trainer `
    --include-package=textual `
    --nofollow-import-to=pytest `
    --nofollow-import-to=tests `
    $entry

Write-Host ""
Write-Host "Готово: $root\dist\maestro7it-trainer-nuitka.exe" -ForegroundColor Green
Write-Host "Проверка: .\dist\maestro7it-trainer-nuitka.exe --version" -ForegroundColor DarkGray