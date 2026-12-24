import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.library_reference import reference_html, reference_markdown


def test_reference_markdown_non_empty():
    assert "pip" in reference_markdown("en").lower()
    assert reference_html("ru").startswith("<!DOCTYPE html>")
