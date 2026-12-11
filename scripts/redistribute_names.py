#!/usr/bin/env python3
"""Переразложить имена учеников по задачам (детерминированно по id задачи).

Примеры:
  python scripts/redistribute_names.py --locale ru
  python scripts/redistribute_names.py --locale en
  python scripts/redistribute_names.py --locale zh
  python scripts/redistribute_names.py --locale all

Не гоняйте повторно на уже перемешанном контенте без git checkout.
После прогона применяются правки из name_task_repairs.py.
"""

from __future__ import annotations

import argparse
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from maestro7it_trainer.content.names import (  # noqa: E402
    FIXED_NAMES,
    LEGACY_ALIASES,
    LEGACY_ALIASES_EN,
    LEGACY_ALIASES_ZH,
    NAME_POOL,
    STUDENT_NAMES_EN,
    STUDENT_NAMES_ZH,
)
sys.path.insert(0, str(ROOT / "scripts"))
from name_task_repairs import repair_chunk  # noqa: E402

CONTENT = ROOT / "maestro7it_trainer" / "content"

LOCALE_RU = {
    "files": [
        "basics.py",
        "loops_collections.py",
        "functions.py",
        "sql.py",
        "oop.py",
        "files_data.py",
        "advanced.py",
        "projects.py",
        "hints.py",
    ],
    "pool": NAME_POOL,
    "legacy": LEGACY_ALIASES,
    "mode": "python_tasks",
}

LOCALE_EN = {
    "files": ["en.py"],
    "pool": STUDENT_NAMES_EN,
    "legacy": LEGACY_ALIASES_EN,
    "mode": "translations",
}

LOCALE_ZH = {
    "files": ["zh_a.py", "zh_b.py", "zh_c.py", "zh_d.py"],
    "pool": STUDENT_NAMES_ZH,
    "legacy": LEGACY_ALIASES_ZH,
    "mode": "translations",
}

TASK_ID = re.compile(r'"id":\s*"(l\d+t\d+)"')
LESSON_ID = re.compile(r'"id":\s*"(l\d+)"')
TRANS_ENTRY = re.compile(r'"(?:task|hint)\.(l\d+t\d+)":')
TRANS_LESSON = re.compile(r'"lesson\.(l\d+)":')
ARRAY_START = re.compile(r"^\w+ = \[", re.MULTILINE)
HINTS_DICT = re.compile(r"^HINTS: Dict", re.MULTILINE)
TRANSLATIONS_DICT = re.compile(r"^TRANSLATIONS: Dict", re.MULTILINE)
HINT_KEY = re.compile(r'"(l\d+t\d+)":\s*')


def build_mapping(seed: str, pool: tuple[str, ...]) -> dict[str, str]:
    rng = random.Random(seed)
    pool_perm = list(pool)
    rng.shuffle(pool_perm)
    return {pool[i]: pool_perm[i] for i in range(len(pool))}


def normalize_legacy(text: str, legacy: dict[str, str]) -> str:
    for legacy_name in sorted(legacy, key=len, reverse=True):
        text = text.replace(legacy_name, legacy[legacy_name])
    return text


def apply_mapping(text: str, mapping: dict[str, str]) -> str:
    if not mapping:
        return text
    keys = [k for k in mapping if k in text and mapping[k] != k]
    for old in sorted(keys, key=len, reverse=True):
        text = text.replace(old, mapping[old])
    return text


def transform_chunk(chunk: str, seed: str, pool: tuple[str, ...], legacy: dict[str, str]) -> str:
    chunk = normalize_legacy(chunk, legacy)
    return apply_mapping(chunk, build_mapping(seed, pool))


def content_slice(text: str, mode: str) -> tuple[str, str]:
    if mode == "hints":
        pattern = HINTS_DICT
    elif mode == "translations":
        pattern = TRANSLATIONS_DICT
    else:
        pattern = ARRAY_START
    m = pattern.search(text)
    if m:
        return text[: m.start()], text[m.start() :]
    return "", text


def process_text(body: str, locale: str, pool: tuple[str, ...], legacy: dict[str, str], default_seed: str) -> str:
    matches = list(TASK_ID.finditer(body))
    if not matches:
        return transform_chunk(body, default_seed, pool, legacy)

    parts: list[str] = []
    prefix = body[: matches[0].start()]
    lesson_ids = LESSON_ID.findall(prefix)
    prefix_seed = lesson_ids[-1] if lesson_ids else default_seed
    parts.append(transform_chunk(prefix, prefix_seed, pool, legacy))

    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        chunk = body[m.start() : end]
        task_id = m.group(1)
        chunk = transform_chunk(chunk, task_id, pool, legacy)
        chunk = repair_chunk(task_id, locale, chunk)
        parts.append(chunk)
    return "".join(parts)


def process_translations(body: str, locale: str, pool: tuple[str, ...], legacy: dict[str, str]) -> str:
    matches = list(TRANS_ENTRY.finditer(body))
    if not matches:
        return body

    parts: list[str] = []
    parts.append(body[: matches[0].start()])
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        chunk = body[m.start() : end]
        task_id = m.group(1)
        chunk = transform_chunk(chunk, task_id, pool, legacy)
        chunk = repair_chunk(task_id, locale, chunk)
        parts.append(chunk)
    return "".join(parts)


def process_hints(body: str, locale: str, pool: tuple[str, ...], legacy: dict[str, str]) -> str:
    matches = list(HINT_KEY.finditer(body))
    if not matches:
        return transform_chunk(body, "hints", pool, legacy)
    parts: list[str] = [body[: matches[0].start()]]
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        chunk = body[m.start() : end]
        task_id = m.group(1)
        chunk = transform_chunk(chunk, task_id, pool, legacy)
        chunk = repair_chunk(task_id, locale, chunk)
        parts.append(chunk)
    return "".join(parts)


def process_file(path: Path, locale: str, cfg: dict) -> bool:
    original = path.read_text(encoding="utf-8")
    mode = cfg["mode"]
    if path.name == "hints.py":
        mode = "hints"
    head, body = content_slice(original, mode)
    pool = cfg["pool"]
    legacy = cfg["legacy"]

    if mode == "translations":
        updated_body = process_translations(body, locale, pool, legacy)
    elif mode == "hints":
        updated_body = process_hints(body, locale, pool, legacy)
    else:
        updated_body = process_text(body, locale, pool, legacy, path.stem)

    updated = head + updated_body
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def run_locale(locale_key: str) -> list[str]:
    cfg = {"ru": LOCALE_RU, "en": LOCALE_EN, "zh": LOCALE_ZH}[locale_key]
    changed: list[str] = []
    for name in cfg["files"]:
        path = CONTENT / name
        if not path.exists():
            continue
        if process_file(path, locale_key, cfg):
            changed.append(name)
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description="Перестановка имён в контенте курса")
    parser.add_argument(
        "--locale",
        choices=("ru", "en", "zh", "all"),
        default="ru",
        help="ru — русские модули; en/zh — переводы; all — всё по очереди",
    )
    args = parser.parse_args()
    locales = ["ru", "en", "zh"] if args.locale == "all" else [args.locale]
    all_changed: list[str] = []
    for loc in locales:
        all_changed.extend(run_locale(loc))
    print("Updated:", ", ".join(all_changed) or "(none)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())