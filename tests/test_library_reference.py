import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from maestro7it_trainer.library_reference import reference_html, reference_markdown


def test_reference_markdown_non_empty():
    assert "pip" in reference_markdown("en").lower()
    assert reference_html("ru").startswith("<!DOCTYPE html>")


def test_reference_sections_parity():
    """Во всех языках справочника одинаковое число разделов второго уровня."""
    counts = {}
    for lang in ("ru", "en", "zh"):
        text = reference_markdown(lang)
        counts[lang] = len([line for line in text.splitlines() if line.startswith("## ")])
        assert counts[lang] >= 8, f"{lang}: слишком мало разделов"
    assert len(set(counts.values())) == 1, counts


def test_reference_key_modules_in_all_languages():
    for lang in ("ru", "en", "zh"):
        text = reference_markdown(lang)
        for token in ("pathlib", "subprocess", "json", "csv", "openpyxl", "pandas", "psutil"):
            assert token in text, f"{lang}: нет {token}"


def test_reference_en_zh_without_cyrillic():
    for lang in ("en", "zh"):
        text = reference_markdown(lang)
        cyrillic = [ch for ch in text if "CYRILLIC" in unicodedata.name(ch, "")]
        assert not cyrillic, f"{lang}: кириллица {cyrillic[:5]}"


def test_reference_html_wraps_content():
    html = reference_html("ru")
    assert "<pre>" in html and "</pre>" in html
    assert "Справочник библиотек" in html


def test_reference_mentions_radio_cli():
    for lang, needle in (("ru", "--radio"), ("en", "--radio"), ("zh", "--radio")):
        assert needle in reference_markdown(lang)
