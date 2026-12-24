import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.traceback_short import shorten_trace_text


def test_shorten_trace_text():
    lines = [f"line {i}" for i in range(30)]
    text = "\n".join(lines)
    short = shorten_trace_text(text, max_lines=10)
    assert "omitted" in short
    assert "line 0" in short
    assert "line 29" in short


def test_shorten_trace_unchanged_when_short():
    text = "one line\n"
    assert shorten_trace_text(text) == "one line"
