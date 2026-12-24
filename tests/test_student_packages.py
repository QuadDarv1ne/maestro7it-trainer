"""Тесты списка сторонних пакетов и CLI --packages."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer import cli
from maestro7it_trainer.student_packages import (
    OPTIONAL_PACKAGES,
    pip_install_command,
    pip_spec_for_module,
)


def test_optional_packages_include_psutil_and_pynvml():
    names = {p.module for p in OPTIONAL_PACKAGES}
    assert names == {"psutil", "pynvml", "tree_sitter"}


def test_pip_spec_for_unknown_module_uses_name():
    assert pip_spec_for_module("requests") == "requests"


def test_cli_packages_prints_modules(capsys):
    cli.main(["--packages", "--language", "ru"])
    out = capsys.readouterr().out
    assert "psutil" in out
    assert "pynvml" in out
    assert sys.executable in out
    assert "pip install" in out


def test_cli_packages_english(capsys):
    cli.main(["--packages", "--language", "en"])
    out = capsys.readouterr().out
    assert "not installed" in out or "installed" in out
    assert pip_install_command("pynvml") in out
