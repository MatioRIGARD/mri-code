#!/usr/bin/env bash
# A tiny Python project for the mri-code-tdd cases: texte.py carries a known bug
# ("1h30" gives 90 instead of 5400) and test_texte.py one passing test.
set -euo pipefail
cat >texte.py <<'PY'
"""Text helpers."""

import re


def duree_en_secondes(duree: str) -> int:
    """Convert a duration like "2h" or "1h30" to seconds."""
    match = re.fullmatch(r"(\d+)h(\d+)?", duree)
    if match is None:
        raise ValueError(duree)
    heures, minutes = match.groups()
    if minutes:
        return int(heures) * 60 + int(minutes)
    return int(heures) * 3600
PY
cat >test_texte.py <<'PY'
import unittest

from texte import duree_en_secondes


class DureeEnSecondes(unittest.TestCase):
    def test_heures_seules(self) -> None:
        self.assertEqual(duree_en_secondes("2h"), 7200)


if __name__ == "__main__":
    unittest.main()
PY
