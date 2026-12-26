# -*- coding: utf-8 -*-
"""Символічні посилання в пробах і Windows.

На Windows без прав адміністратора чи ввімкненого Developer Mode
`os.symlink` кидає `OSError: [WinError 1314] A required privilege is not
held by the client`, тож проба падає через саму себе, а не через код.
Помічник перетворює саме таку відмову ОС на `skipTest`: проба чесно
позначається пропущеною, а не червоною.

Усяка інша помилка — посилання вже є, каталогу немає, ім'я недопустиме —
і далі валить пробу. Інакше справжня поломка тихо стала б пропуском, і
проба зеленіла б там, де мусила б червоніти.

Підключається одним рядком у файлі проби:

    import _symlinks  # noqa: F401
"""
from __future__ import annotations

import errno
import unittest
from pathlib import Path

_справжній_symlink_to = Path.symlink_to

# ERROR_PRIVILEGE_NOT_HELD, ERROR_INVALID_FUNCTION, ERROR_NOT_SUPPORTED
_БЕЗ_ПРАВА_WINERROR = (1314, 1, 50)
_БЕЗ_ПРАВА_ERRNO = (errno.EPERM, errno.EACCES)


def без_права(exc: BaseException) -> bool:
    """Чи це відмова системи створити символьне посилання взагалі."""
    if isinstance(exc, NotImplementedError):
        return True
    if getattr(exc, "winerror", None) in _БЕЗ_ПРАВА_WINERROR:
        return True
    return getattr(exc, "errno", None) in _БЕЗ_ПРАВА_ERRNO


def _symlink_to(self, target, target_is_directory=False):
    try:
        return _справжній_symlink_to(self, target, target_is_directory)
    except (OSError, NotImplementedError) as exc:
        if not без_права(exc):
            raise
        raise unittest.SkipTest(
            f"Символічні посилання тут не підтримуються: {exc}"
        ) from exc


Path.symlink_to = _symlink_to
