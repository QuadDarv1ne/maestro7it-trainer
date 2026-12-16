# Экспериментальная сборка одного EXE (PyInstaller) для Windows.
# Не заменяет установку с PyPI. Артефакт: dist\maestro7it-trainer.exe
# Требования: Python 3.9+, из корня репо: pip install -e ".[bundle,syntax]"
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

Write-Host "Сборка PyInstaller в $root" -ForegroundColor Cyan
Invoke-M7tPython -m pip install -q -e ".[bundle,syntax]"
Invoke-M7tPython -m PyInstaller --version

$hidden = @(
    "maestro7it_trainer.content.en",
    "maestro7it_trainer.content.zh_a",
    "maestro7it_trainer.content.zh_b",
    "maestro7it_trainer.content.zh_c",
    "maestro7it_trainer.content.zh_d"
)
$hiddenArgs = foreach ($h in $hidden) { "--hidden-import"; $h }

Invoke-M7tPython -m PyInstaller --noconfirm --clean --onefile `
    --name maestro7it-trainer `
    --collect-all textual `
    @hiddenArgs `
    --console `
    (Join-Path $root "maestro7it_trainer" "__main__.py")

Write-Host ""
Write-Host "Готово: $root\dist\maestro7it-trainer.exe" -ForegroundColor Green
Write-Host "Проверка: .\dist\maestro7it-trainer.exe --version" -ForegroundColor DarkGray