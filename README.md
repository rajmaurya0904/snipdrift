# Snipdrift

**Extracts code blocks from READMEs and docs, checks that referenced commands, APIs and files still exist and that snippets parse, and reports drift. For open-source maintainers whose examples silently rot; no maintained cross-language equivalent found.**

Maintainers often include code examples in README files, but over time those snippets can become outdated or broken. Snipdrift automatically extracts the code blocks, verifies that the referenced commands, APIs, and files still exist, and checks that the snippets parse correctly. It reports any drift so you can keep your documentation accurate.

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

<!-- Honest and short: what it does NOT do, known gaps. -->

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
