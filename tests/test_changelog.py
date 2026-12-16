"""Tests for the project CHANGELOG.md."""

from pathlib import Path

CHANGELOG = Path(__file__).parent.parent / "CHANGELOG.md"


def test_changelog_exists_with_unreleased_section() -> None:
    assert CHANGELOG.is_file()
    content = CHANGELOG.read_text(encoding="utf-8")
    assert "# Changelog" in content
    assert "## [Unreleased]" in content


def test_changelog_has_placeholder_entries() -> None:
    content = CHANGELOG.read_text(encoding="utf-8")
    unreleased = content.split("## [Unreleased]", 1)[1]
    assert "### Added" in unreleased
    assert "Placeholder" in unreleased
