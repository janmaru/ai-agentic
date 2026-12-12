"""Ogni flag usato nelle slide di un deck (<!-- tags: ... -->) deve avere il suo colore in shared/theme.css o nel deck.css del deck."""

import re

import pytest

from conftest import DECKS, ROOT


@pytest.mark.parametrize("lang", ["it", "en"])
@pytest.mark.parametrize("deck", DECKS)
def test_every_tag_has_a_color(deck, lang):
    md = (ROOT / "decks" / deck / f"{lang}.md").read_text(encoding="utf-8")
    css = "".join(
        p.read_text(encoding="utf-8") for p in (ROOT / "shared" / "theme.css", ROOT / "decks" / deck / "deck.css") if p.is_file()
    )
    used = {
        t.strip()
        for m in re.finditer(r"<!--\s*tags:\s*([^>]*?)\s*-->", md)
        for t in m.group(1).split(",")
        if t.strip()
    }
    colored = set(re.findall(r"\.slidetags\s+\.t-([\w-]+)\s*\{[^}]*color:", css))
    assert used - colored == set(), f"flag senza colore in theme.css o deck.css: {sorted(used - colored)}"
