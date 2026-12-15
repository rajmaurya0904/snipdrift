"""Core parsing logic for snipdrift."""

from __future__ import annotations

import re
from pathlib import Path

_FENCE_RE = re.compile(r"^(```+|~~~+)\s*([\w+-]*)\s*$")


def parse_code_blocks(readme_path: str | Path) -> list[dict[str, str]]:
    """Extract fenced code blocks from a markdown file.

    Returns a list of dicts, each with keys 'language' and 'code'.
    """
    text = Path(readme_path).read_text(encoding="utf-8")
    blocks: list[dict[str, str]] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        m = _FENCE_RE.match(lines[i])
        if m:
            fence = m.group(1)
            language = m.group(2)
            code_lines: list[str] = []
            i += 1
            while i < len(lines):
                close = lines[i].strip()
                if close == fence:
                    i += 1
                    break
                code_lines.append(lines[i])
                i += 1
            code = "\n".join(code_lines) + ("\n" if code_lines else "")
            blocks.append({"language": language, "code": code})
        else:
            i += 1
    return blocks