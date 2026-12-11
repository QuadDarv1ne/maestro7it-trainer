#!/usr/bin/env python3
"""Переразложить имена учеников по задачам (детерминированно по id задачи).

Запускайте один раз от чистого русского контента (git checkout content/*.py).
Повторный прогон снова перемешает имена. После скрипта вручную поправлены
задачи, где перестановка ломает логику (контакты, множества, LIKE по букве).
"""

from __future__ import annotations

import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from maestro7it_trainer.content.names import (  # noqa: E402
    FIXED_NAMES,
    LEGACY_ALIASES,
    NAME_POOL,
)

CONTENT = ROOT / "maestro7it_trainer" / "content"
FILES = [
    "basics.py",
    "loops_collections.py",
    "functions.py",
    "sql.py",
    "oop.py",
    "files_data.py",
    "advanced.py",
    "hints.py",
]

REPLACEABLE = frozenset(NAME_POOL) | frozenset(LEGACY_ALIASES)

TASK_ID = re.compile(r'"id":\s*"(l\d+t\d+)"')
LESSON_ID = re.compile(r'"id":\s*"(l\d+)"')
ARRAY_START = re.compile(r"^\w+ = \[", re.MULTILINE)
HINTS_DICT = re.compile(r"^HINTS: Dict", re.MULTILINE)


def build_mapping(seed: str) -> dict[str, str]:
    """Перестановка канонических имён для seed (задача и подсказка совпадают)."""
    rng = random.Random(seed)
    pool_perm = list(NAME_POOL)
    rng.shuffle(pool_perm)
    return {NAME_POOL[i]: pool_perm[i] for i in range(len(NAME_POOL))}


def normalize_legacy(text: str) -> str:
    for legacy in sorted(LEGACY_ALIASES, key=len, reverse=True):
        text = text.replace(legacy, LEGACY_ALIASES[legacy])
    return text


def apply_mapping(text: str, mapping: dict[str, str]) -> str:
    if not mapping:
        return text
    keys = [k for k in mapping if k in text and mapping[k] != k]
    for old in sorted(keys, key=len, reverse=True):
        text = text.replace(old, mapping[old])
    return text


def transform_chunk(chunk: str, seed: str) -> str:
    chunk = normalize_legacy(chunk)
    return apply_mapping(chunk, build_mapping(seed))


def content_slice(text: str) -> tuple[str, str]:
    """Не трогаем шапку файла (автор, импорты)."""
    for pattern in (ARRAY_START, HINTS_DICT):
        m = pattern.search(text)
        if m:
            return text[: m.start()], text[m.start() :]
    return "", text


def process_text(body: str, default_seed: str = "file") -> str:
    matches = list(TASK_ID.finditer(body))
    if not matches:
        return transform_chunk(body, default_seed)

    parts: list[str] = []
    prefix = body[: matches[0].start()]
    lesson_ids = LESSON_ID.findall(prefix)
    prefix_seed = lesson_ids[-1] if lesson_ids else default_seed
    parts.append(transform_chunk(prefix, prefix_seed))

    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        chunk = body[m.start() : end]
        parts.append(transform_chunk(chunk, m.group(1)))
    return "".join(parts)


HINT_KEY = re.compile(r'"(l\d+t\d+)":\s*')


def process_hints(body: str) -> str:
    matches = list(HINT_KEY.finditer(body))
    if not matches:
        return transform_chunk(body, "hints")
    parts: list[str] = []
    parts.append(body[: matches[0].start()])
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        chunk = body[m.start() : end]
        parts.append(transform_chunk(chunk, m.group(1)))
    return "".join(parts)


def process_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    head, body = content_slice(original)
    if path.name == "hints.py":
        updated_body = process_hints(body)
    else:
        updated_body = process_text(body, path.stem)
    updated = head + updated_body
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def main() -> int:
    changed = []
    for name in FILES:
        path = CONTENT / name
        if process_file(path):
            changed.append(name)
    print("Updated:", ", ".join(changed) or "(none)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())