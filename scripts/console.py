"""Вивід у консоль: UTF-8 замість кодової сторінки Windows.

На Windows стандартний вивід кодується cp1251 (або cp866), і будь-який
`print` із санскритським IAST («ā», «ṣ»), знаком «✓» чи стрілкою «→»
валить сценарій: `UnicodeEncodeError: 'charmap' codec can't encode...`.
Сценарій падає не через дані, а через те, що консоль їх не вміє.

Тут обидва потоки переводяться на UTF-8. `errors="replace"` лишає
роботу навіть там, де консоль UTF-8 не покаже: краще знак питання, ніж
обірваний на півслові звіт.

Хто читає вивід сценарію як дані (проби через `subprocess`), той мусить
читати його так само: `encoding="utf-8"`, а не `text=True`.
"""

from __future__ import annotations

import sys


def utf8_console() -> None:
    """Перевести stdout і stderr на UTF-8, якщо потік це дозволяє."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass
