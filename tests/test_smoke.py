"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import snipdrift


def test_version_is_set() -> None:
    assert snipdrift.__version__
