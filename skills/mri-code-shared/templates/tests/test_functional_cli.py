"""Functional test of card tests/scenarios/__NAME__.md: __the behavior, as the user sees it__.

The CLI as installed, run like the user runs it, on its own state under the kit's run folder;
checks the output and the real record on disk. Model: mri-code templates/tests/.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from mri_testkit import clean_env, new_run_dir

pytestmark = pytest.mark.timeout(60, method="signal")


def test___behavior__() -> None:
    state = new_run_dir()
    env = clean_env(HOME=str(state), __TOOL___HOME=str(state / "s"))

    done = subprocess.run(["__tool__", "__command__"], env=env, capture_output=True,
                          text=True, timeout=30)

    assert done.returncode == 0, done.stderr
    assert "__what the user reads__" in done.stdout
    assert Path(state / "s/__record__").is_file(), "no record written"
