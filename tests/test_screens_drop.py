"""Тесты распознавания перетащенных файлов с кодом (drag-n-drop в терминал)."""

import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.screens import _dropped_file_code


def test_plain_text_is_not_a_file():
    assert _dropped_file_code('print("привет")') is None
    assert _dropped_file_code("for i in range(10):\n    print(i)") is None
    assert _dropped_file_code("") is None
    assert _dropped_file_code("   ") is None


def test_windows_path_loads_file():
    tmpdir = tempfile.mkdtemp(prefix="m7t_drop_")
    path = os.path.join(tmpdir, "solution.py")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write('print("из файла")\n')
    assert _dropped_file_code(path) == 'print("из файла")\n'


def test_file_uri_loads_file():
    tmpdir = tempfile.mkdtemp(prefix="m7t_drop_uri_")
    path = os.path.join(tmpdir, "from_uri.py")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("y = 2\n")
    uri = Path(path).as_uri()
    assert _dropped_file_code(uri) == "y = 2\n"


def test_file_uri_with_encoded_space():
    tmpdir = tempfile.mkdtemp(prefix="m7t_drop_sp_")
    folder = os.path.join(tmpdir, "my scripts")
    os.makedirs(folder)
    path = os.path.join(folder, "a.py")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("z = 0\n")
    uri = Path(path).as_uri()
    assert _dropped_file_code(uri) == "z = 0\n"


def test_quoted_path_loads_file():
    # Терминалы часто вставляют путь в кавычках
    tmpdir = tempfile.mkdtemp(prefix="m7t_drop_q_")
    path = os.path.join(tmpdir, "code.py")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("x = 1\n")
    assert _dropped_file_code(f'"{path}"') == "x = 1\n"
    assert _dropped_file_code(f"'{path}'") == "x = 1\n"


def test_non_python_extension_ignored():
    tmpdir = tempfile.mkdtemp(prefix="m7t_drop_ext_")
    path = os.path.join(tmpdir, "notes.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("заметки")
    assert _dropped_file_code(path) is None


def test_missing_file_ignored():
    assert _dropped_file_code("D:/нет/такого/файла.py") is None


def test_directory_ignored():
    tmpdir = tempfile.mkdtemp(prefix="m7t_drop_dir_")
    assert _dropped_file_code(tmpdir) is None


def test_multiline_text_ignored():
    assert _dropped_file_code("D:/code.py\nprint(1)") is None


def test_oversized_file_ignored():
    tmpdir = tempfile.mkdtemp(prefix="m7t_drop_big_")
    path = os.path.join(tmpdir, "big.py")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("x = 1\n" * 20000)  # ~120 КБ — больше лимита 64 КБ
    assert _dropped_file_code(path) is None


def test_invalid_utf8_ignored():
    tmpdir = tempfile.mkdtemp(prefix="m7t_drop_bin_")
    path = os.path.join(tmpdir, "binary.py")
    with open(path, "wb") as fh:
        fh.write(b"\xff\xfe\x00binary")
    assert _dropped_file_code(path) is None
