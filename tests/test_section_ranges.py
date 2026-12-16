"""Gli intervalli di pagine nel navigator e nelle copertine devono coincidere con le sezioni reali.

Gli intervalli sono numeri di pagina, che partono da 1 come l'URL (#/N = pag. N, hashOneBasedIndex).
Le sezioni iniziano alle copertine «# N. Titolo»;
l'ultima finisce prima della slide finale: «# Grazie» («# Thank you» nel deck inglese)
o una slide con la classe `final` (`<!-- .slide: class="… final" -->`).
Vale per entrambe le lingue di ogni deck che ha un navigator con gli intervalli. Regola in .claude/rules/slides.md.
"""

import re

import pytest

from conftest import DECKS, ROOT

SEPARATOR = re.compile(r"\r?\n\r?\n---\r?\n\r?\n")
FINAL = re.compile(r'#\s+(Grazie|Thank you)|<!-- \.slide: class="[^"]*\bfinal\b')


def _real_ranges(slides):
    covers = {}
    for i, s in enumerate(slides):
        m = re.match(r"#\s+(\d+)\.\s", s.strip())
        if m:
            covers[int(m.group(1))] = i
    end = next(i for i, s in enumerate(slides) if FINAL.match(s.strip())) - 1
    nums = sorted(covers)
    return {
        n: (covers[n] + 1, (covers[nums[k + 1]] if k + 1 < len(nums) else end + 1))
        for k, n in enumerate(nums)
    }


@pytest.mark.parametrize("lang", ["it", "en"])
@pytest.mark.parametrize("deck", DECKS)
def test_section_ranges_match_real_slides(deck, lang):
    md = (ROOT / "decks" / deck / f"{lang}.md").read_text(encoding="utf-8")
    written = re.findall(r'<b>(\d+)</b>[^<]*<span class="rng">(\d+)-(\d+)</span>', md)
    if not written:
        assert not re.search(r"^#\s+\d+\.\s", md, re.M), "copertine di sezione senza intervalli nel navigator"
        pytest.skip("deck senza navigator")
    real = _real_ranges(SEPARATOR.split(md))
    errors = [
        f"sezione {n}: scritto {a}-{b}, reale {real[int(n)][0]}-{real[int(n)][1]}"
        for n, a, b in written
        if (int(a), int(b)) != real[int(n)]
    ]
    assert not errors, "intervalli sfasati (si allineano a ogni commit):\n" + "\n".join(sorted(set(errors)))
