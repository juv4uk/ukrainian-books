"""Проба-свідок: консоль Windows не валить сценарій через кодову сторінку.

На Windows стандартний вивід кодується cp1251, і `print` із санскритським
IAST («ā», «ṣ») падає `UnicodeEncodeError`. Тут консоль Windows
уподібнена змінною `PYTHONIOENCODING=cp1251`, тож видно й на Linux.

На старому коді обидві проби падають, на новому проходять.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IAST = ROOT / "scripts" / "iast_to_ukrainian_draft.py"
PREVIEW = ROOT / "scripts" / "render_poetic_preview.py"

WINDOWS_CONSOLE = {**os.environ, "PYTHONIOENCODING": "cp1251"}


def run(command):
    return subprocess.run(
        command, cwd=ROOT, capture_output=True, encoding="utf-8",
        errors="replace", env=WINDOWS_CONSOLE, check=False,
    )


class WindowsConsoleProbe(unittest.TestCase):
    def test_iast_script_survives_a_cp1251_console(self):
        proc = run([sys.executable, str(IAST), "ākāśa | jñānaṃ"])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(len(payload["lines"]), 2)

    def test_poetic_preview_survives_a_cp1251_console(self):
        proc = run([sys.executable, str(PREVIEW)])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("НЕ ДЛЯ ПУБЛІКАЦІЇ", proc.stdout)

    def test_probes_read_the_child_as_utf8(self):
        for name in ("test_iast_to_ukrainian_draft.py", "test_poetic_preview.py"):
            text = (ROOT / "tests" / name).read_text(encoding="utf-8")
            self.assertNotIn("text=True", text, f"{name}: читай дитину як encoding=\"utf-8\"")


if __name__ == "__main__":
    unittest.main()
