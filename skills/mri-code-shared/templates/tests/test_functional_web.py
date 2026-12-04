"""Functional test of card tests/scenarios/__NAME__.md: __the behavior, as the user sees it__.

Real servers on their own state, a fresh web build, Chromium (fixtures `mri_stack`,
`web_page`: the mri-testkit README). Model: mri-code templates/tests/.
`MRI_E2E_UPDATE_REFERENCE=1` writes the reference screenshot; the user accepts it first.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from mri_testkit import Stack
from mri_testkit.shots import compare_screenshot

REFERENCE = Path(__file__).parent / "reference/__NAME__.png"
pytestmark = pytest.mark.timeout(180, method="signal")


def test___behavior__(mri_stack: Stack, web_page: Any) -> None:
    web_page.goto(__ORIGIN__)  # Flutter: mri_testkit.web.flutter_open(page, origin, route)

    web_page.get_by_role("button", name="__Label__").click()

    assert web_page.get_by_text("__expected text__").count() == 1
    shot = mri_stack.root / "__NAME__.png"
    web_page.screenshot(path=str(shot))
    compare_screenshot(shot, REFERENCE)
