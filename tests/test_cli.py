"""Tests for the snipdrift CLI entry point."""

import tomllib
from pathlib import Path

from snipdrift.cli import main


def test_project_scripts_entry_point() -> None:
    pyproject = Path(__file__).parent.parent / "pyproject.toml"
    data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
    assert data["project"]["scripts"]["snipdrift"] == "snipdrift.cli:main"


def test_main_is_callable() -> None:
    assert callable(main)
