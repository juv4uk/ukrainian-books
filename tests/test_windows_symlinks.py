"""Проба-свідок: відмова системи на символьне посилання дає пропуск, а не червоне.

На Windows звичайний користувач не має права створити символьне
посилання: `os.symlink` кидає `OSError [WinError 1314]`. Проби, які
перевіряють, що сховище відкидає символьні посилання, падали б тоді
через саму себе.

Тут відмову зроблено навмисно, тож видно й на Linux: проба вимагає
пропуску з причини. Друга половина — зворотний бік: справжня помилка
(посилання вже є) мусить і далі валити пробу, а не тихо ставати
пропуском.
"""

from __future__ import annotations

import errno
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))

import _symlinks  # noqa: E402


def refuse(self, target, target_is_directory=False):
    """Так відмовляє Windows без права адміністратора."""
    raise PermissionError(errno.EPERM, "потрібне право адміністратора")


class WindowsSymlinkProbe(unittest.TestCase):
    def test_refusal_skips_the_probe_instead_of_failing_it(self):
        import test_check_provenance

        suite = unittest.TestLoader().loadTestsFromName(
            "Tests.test_symlinked_book_directory_blocks", test_check_provenance)
        result = unittest.TestResult()
        with mock.patch.object(_symlinks, "_справжній_symlink_to", refuse):
            suite.run(result)
        self.assertEqual([], result.errors, "проба впала помилкою замість пропуску")
        self.assertEqual([], result.failures, "проба впала замість пропуску")
        self.assertEqual(1, len(result.skipped), "проба мусила пропуститися з причини")

    def test_same_probe_passes_when_symlinks_are_allowed(self):
        import test_check_provenance

        suite = unittest.TestLoader().loadTestsFromName(
            "Tests.test_symlinked_book_directory_blocks", test_check_provenance)
        result = unittest.TestResult()
        suite.run(result)
        self.assertEqual(1, result.testsRun)
        self.assertEqual([], result.errors)
        self.assertEqual([], result.failures)
        self.assertEqual([], result.skipped, "тут символьні посилання мають бути доступні")

    def test_winerror_1314_is_read_as_refusal(self):
        exc = OSError("A required privilege is not held by the client")
        exc.winerror = 1314
        self.assertTrue(_symlinks.без_права(exc))

    def test_real_error_still_fails_the_probe(self):
        with tempfile.TemporaryDirectory() as temp:
            link = Path(temp) / "link.json"
            target = Path(temp) / "target.json"
            link.write_text("{}", encoding="utf-8")
            target.write_text("{}", encoding="utf-8")
            try:
                link.symlink_to(target)
            except unittest.SkipTest as exc:
                self.fail(f"справжня помилка стала пропуском: {exc}")
            except FileExistsError:
                pass
            else:
                self.fail("посилання на наявний файл мусило впасти, а не створюватися")

    def test_every_probe_that_makes_a_symlink_imports_the_helper(self):
        offenders = []
        for path in sorted((ROOT / "tests").glob("test_*.py")):
            text = path.read_text(encoding="utf-8")
            if ".symlink_to(" in text and "import _symlinks" not in text:
                offenders.append(path.name)
        self.assertEqual([], offenders, "файл проб кличе symlink_to без tests/_symlinks.py")


if __name__ == "__main__":
    unittest.main()
