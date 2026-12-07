"""Chinese translations of the course content (aggregator).

The entry format is described in ``content.localized``. Parts live in
``content.zh_a`` (lessons l01-l15), ``content.zh_b`` (lessons l16-l31)
and ``content.zh_c`` (lessons l32-l34).

Author: Dupley Maxim Igorevich, Maestro7IT Programming School.
"""

from __future__ import annotations

from typing import Any, Dict

from .zh_a import TRANSLATIONS as _PART_A
from .zh_b import TRANSLATIONS as _PART_B
from .zh_c import TRANSLATIONS as _PART_C

TRANSLATIONS: Dict[str, Any] = {**_PART_A, **_PART_B, **_PART_C}
