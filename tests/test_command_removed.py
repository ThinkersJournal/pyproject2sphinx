"""ROADMAP row 3: the do-nothing command is removed."""

import importlib
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def test_there_is_no_command_module() -> None:
    with pytest.raises(ModuleNotFoundError):
        importlib.import_module("pyproject2sphinx.__main__")


def test_the_package_declares_no_console_script_and_no_click_dependency() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]

    assert "scripts" not in project
    assert not [dep for dep in project["dependencies"] if dep.lower().startswith("click")]


def test_the_readme_no_longer_mentions_a_command() -> None:
    readme = (ROOT / "README.rst").read_text(encoding="utf-8")

    assert "command" not in readme
