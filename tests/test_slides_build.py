"""Every deck must build cleanly in both languages - catches a broken shared/mkslides.yml, deck.yml or a library upgrade."""

import re
import subprocess
import sys

import pytest

from conftest import DECKS, ROOT


@pytest.mark.parametrize("deck", DECKS)
def test_deck_builds(deck, tmp_path):
    site = tmp_path / "site"
    subprocess.run([sys.executable, "scripts/deck.py", "build", deck, str(site)], cwd=ROOT, check=True, capture_output=True)
    for html, lang in ((site / "index.html", "it"), (site / "en" / "index.html", "en")):
        text = html.read_text(encoding="utf-8")
        assert "RevealMermaid" in text
        assert "theme.css?v=" in text, "i file del deck hanno la versione in query string (scripts/mkslides_v.py)"
        assert "deck.css?v=" in text, "l'override del deck va caricato dopo il tema"
        assert "lang.js" in text
        assert ("lang: en" in text) == (lang == "en")
        assert not re.search(r'"themeVariables": \{[^}]*var\(--', text), "colori Mermaid non risolti dalla palette del deck"
        decor = ROOT / "decks" / deck / "img" / "sprite" / "decor.json"
        assert (html.parent / "img" / "sprite" / "decor.json").is_file() == decor.is_file(), \
            "le decorazioni del deck (img/sprite/) vanno copiate in ogni lingua"
    assert not list((ROOT / ".tmp-decks").glob(f"build-{deck}-*")), "la cartella di lavoro della build va cancellata"
