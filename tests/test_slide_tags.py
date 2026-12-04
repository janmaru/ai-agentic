"""Ogni flag usato in slides.md e slides-en/slides.md (<!-- tags: ... -->) deve avere il suo colore in theme.css."""

import re

import pytest

from conftest import ROOT


@pytest.mark.parametrize("folder", ["slides", "slides-en"])
def test_every_tag_has_a_color(folder):
    md = (ROOT / folder / "slides.md").read_text(encoding="utf-8")
    css = (ROOT / "slides" / "theme.css").read_text(encoding="utf-8")
    used = {
        t.strip()
        for m in re.finditer(r"<!--\s*tags:\s*([^>]*?)\s*-->", md)
        for t in m.group(1).split(",")
        if t.strip()
    }
    colored = set(re.findall(r"\.slidetags\s+\.t-([\w-]+)\s*\{[^}]*color:", css))
    assert used - colored == set(), f"flag senza colore in theme.css: {sorted(used - colored)}"
