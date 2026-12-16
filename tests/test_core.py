"""Tests for snipdrift core parsing logic."""

import pathlib

from snipdrift.core import parse_code_blocks


def test_parse_code_blocks_basic() -> None:
    # Create a temporary README with fenced code blocks
    readme_content = (
        "Some intro text\n\n"
        "```python\n"
        "def hello():\n"
        "    return 'world'\n"
        "```\n\n"
        "Here is a bash block:\n\n"
        "```bash\n"
        "echo hello\n"
        "```\n"
    )
    test_path = pathlib.Path("tests/tmp_readme.md")
    test_path.write_text(readme_content, encoding="utf-8")

    try:
        blocks = parse_code_blocks(test_path)
        assert len(blocks) == 2
        assert blocks[0]["language"] == "python"
        assert blocks[0]["code"] == "def hello():\n    return 'world'\n"
        assert blocks[1]["language"] == "bash"
        assert blocks[1]["code"] == "echo hello\n"
    finally:
        test_path.unlink()


def test_parse_code_blocks_no_fences() -> None:
    readme_content = "Just plain text with no fences."
    test_path = pathlib.Path("tests/tmp_readme2.md")
    test_path.write_text(readme_content, encoding="utf-8")

    try:
        blocks = parse_code_blocks(test_path)
        assert blocks == []
    finally:
        test_path.unlink()


def test_parse_code_blocks_multiple_fences_same_language() -> None:
    readme_content = (
        "First block:\n\n"
        "```python\n"
        "x = 1\n"
        "```\n\n"
        "Second block:\n\n"
        "```python\n"
        "y = 2\n"
        "```\n"
    )
    test_path = pathlib.Path("tests/tmp_readme3.md")
    test_path.write_text(readme_content, encoding="utf-8")

    try:
        blocks = parse_code_blocks(test_path)
        assert len(blocks) == 2
        assert blocks[0]["language"] == "python"
        assert blocks[0]["code"] == "x = 1\n"
        assert blocks[1]["language"] == "python"
        assert blocks[1]["code"] == "y = 2\n"
    finally:
        test_path.unlink()


def test_parse_code_blocks_triple_tilde() -> None:
    readme_content = (
        "Tilde block:\n\n"
        "~~~\n"
        "echo tilde\n"
        "~~~\n\n"
        "Tilde with language:\n\n"
        "~~~python\n"
        "print('tilde')\n"
        "~~~\n"
    )
    test_path = pathlib.Path("tests/tmp_readme_tilde.md")
    test_path.write_text(readme_content, encoding="utf-8")

    try:
        blocks = parse_code_blocks(test_path)
        assert len(blocks) == 2
        assert blocks[0]["language"] == ""
        assert blocks[0]["code"] == "echo tilde\n"
        assert blocks[1]["language"] == "python"
        assert blocks[1]["code"] == "print('tilde')\n"
    finally:
        test_path.unlink()


def test_parse_code_blocks_nested_fences() -> None:
    """Test parsing of nested code fences (e.g. 4-backtick fence containing 3-backtick fence)."""
    readme_content = (
        "Outer block with 4 backticks containing inner 3-backtick code block:\n\n"
        "````markdown\n"
        "Here is an example markdown snippet:\n"
        "```python\n"
        "print('hello inner')\n"
        "```\n"
        "````\n"
    )
    test_path = pathlib.Path("tests/tmp_readme_nested.md")
    test_path.write_text(readme_content, encoding="utf-8")

    try:
        blocks = parse_code_blocks(test_path)
        assert len(blocks) == 1
        assert blocks[0]["language"] == "markdown"
        assert blocks[0]["code"] == (
            "Here is an example markdown snippet:\n"
            "```python\n"
            "print('hello inner')\n"
            "```\n"
        )
    finally:
        test_path.unlink()

