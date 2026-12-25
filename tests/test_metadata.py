"""Согласованность метаданных пакета."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import tomllib

from maestro7it_trainer import __version__


def test_version_matches_pyproject():
    root = Path(__file__).resolve().parents[1]
    data = tomllib.loads(root.joinpath("pyproject.toml").read_text(encoding="utf-8"))
    assert data["project"]["version"] == __version__


def test_readme_versions_match_package():
    root = Path(__file__).resolve().parents[1]
    assert f"**Версия:** {__version__}" in root.joinpath("README.md").read_text(encoding="utf-8")
    assert f"**Version:** {__version__}" in root.joinpath("README.en.md").read_text(
        encoding="utf-8"
    )


def test_bumpversion_cfg_matches_package():
    root = Path(__file__).resolve().parents[1]
    for line in root.joinpath(".bumpversion.cfg").read_text(encoding="utf-8").splitlines():
        if line.startswith("current_version"):
            assert line.split("=", 1)[1].strip() == __version__
            return
    raise AssertionError("current_version not found in .bumpversion.cfg")
