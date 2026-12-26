# -*- coding: utf-8 -*-
"""Символічні посилання в пробах і Windows.

На Windows без прав адміністратора чи ввімкненого Developer Mode
`os.symlink` кидає `OSError`, тож проба падає через саму себе, а не через
код. Помічник перетворює таку відмову ОС на `skipTest`: проба чесно
позначається пропущеною, а не червоною.

Підключається одним рядком у файлі проби:

    import _symlinks  # noqa: F401
"""
from __future__ import annotations

import unittest
from pathlib import Path

_справжній_symlink_to = Path.symlink_to


def _symlink_to(self, target, target_is_directory=False):
    try:
        return _справжній_symlink_to(self, target, target_is_directory)
    except (OSError, NotImplementedError) as exc:
        raise unittest.SkipTest(
            f"Символічні посилання тут не підтримуються: {exc}"
        ) from exc


Path.symlink_to = _symlink_to
