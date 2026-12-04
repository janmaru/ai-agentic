"""Il deck inglese (slides-en/slides.md) ha le stesse slide dell'italiano, nelle stesse posizioni.

Regola in .claude/rules/slides.md: ogni slide si scrive in entrambe le lingue. Il test controlla la
struttura (numero di slide, flag, copertine, immagini, finestre live, fragment), non la traduzione.
"""

import re

from conftest import ROOT

SEPARATOR = re.compile(r"\r?\n\r?\n---\r?\n\r?\n")
TAGS = re.compile(r"<!--\s*tags:\s*([^>]*?)\s*-->")
FRAGMENT = re.compile(r'class="[^"]*\bfragment\b')


def _slides(folder: str) -> list[str]:
    return SEPARATOR.split((ROOT / folder / "slides.md").read_text(encoding="utf-8"))


def _skeleton(slide: str) -> dict:
    cover = re.match(r"#\s+(\d+)\.\s", slide.strip())
    return {
        "flag": [t.strip() for m in TAGS.finditer(slide) for t in m.group(1).split(",") if t.strip()],
        "copertina": cover.group(1) if cover else None,
        "img": re.findall(r'<img[^>]*\ssrc="([^"]+)"', slide),
        "data-demo": re.findall(r'data-demo="([^"]+)"', slide),
        "fragment": len(FRAGMENT.findall(slide)),
    }


def test_same_number_of_slides():
    it, en = _slides("slides"), _slides("slides-en")
    assert len(it) == len(en), f"slide italiane {len(it)}, inglesi {len(en)}: vanno scritte in entrambe le lingue"


def test_same_structure_slide_by_slide():
    it, en = _slides("slides"), _slides("slides-en")
    errors = [
        f"#/{i} {key}: it {a[key]!r}, en {b[key]!r}"
        for i, (s_it, s_en) in enumerate(zip(it, en))
        for a, b in [(_skeleton(s_it), _skeleton(s_en))]
        for key in a
        if a[key] != b[key]
    ]
    assert not errors, "slide diverse fra le due lingue (stessa posizione, stessa struttura):\n" + "\n".join(errors)


def test_english_deck_declares_its_language():
    assert "<!-- lang: en -->" in _slides("slides-en")[0]
    assert not re.search(r"<!--\s*lang:", _slides("slides")[0]), "l'italiano è la lingua predefinita: nessun commento lang"
