"""Chinese translations of the course content (lessons, tasks, hints).

The entry format is described in ``content.localized``. Filled in parts:
missing lessons/tasks are shown with the Russian original.

An earlier draft of lessons 1-7 was lost to an encoding corruption
(mojibake) before it could be committed, so the table starts empty;
entries can be added incrementally thanks to the fallback mechanism.

Author: Dupley Maxim Igorevich, Maestro7IT Programming School.
"""

from __future__ import annotations

from typing import Any, Dict

TRANSLATIONS: Dict[str, Any] = {}
