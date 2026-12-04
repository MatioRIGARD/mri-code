"""__What crosses the boundary, said in one sentence: both sides real, nothing replaced.__

Model: mri-code templates/tests/. Fixtures: the mri-testkit README.
"""

from __future__ import annotations

import pytest
from mri_testkit import Stack

pytestmark = pytest.mark.timeout(120, method="signal")


def test___behavior__(mri_stack: Stack) -> None:
    mri_stack.new_session("2026-01-01___name__")

    status, body = mri_stack.get("/api/sessions/2026-01-01___name__/thread")

    assert status == 200, body
