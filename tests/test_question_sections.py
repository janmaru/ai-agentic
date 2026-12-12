"""Ogni sezione aperta con data-section (una domanda) ha la sua chiusura, con le fasce giuste e lo stesso numero.

Regola in .claude/rules/decks/ai-afraid-to-ask.md («Inizio e fine di ogni domanda»): la prima pagina ha
data-section="N · Domanda" e la fascia «Domanda N» / «Question N»; l'ultima ha data-section-end e la fascia
«Risposta N» / «Answer N». Le domande sono numerate da 1, in ordine, una dopo l'altra. Vale per ogni deck
che usa data-section (un deck che non lo usa passa senza controlli).
"""

import re

import pytest

from conftest import DECKS, ROOT

SEPARATOR = re.compile(r"\r?\n\r?\n---\r?\n\r?\n")
OPEN = re.compile(r'data-section="(\d+)\s*·')
END = re.compile(r"data-section-end")
BAND = re.compile(r'<div class="ex-corner q"><span>([^<]+)</span>')
WORDS = {"it": ("Domanda", "Risposta"), "en": ("Question", "Answer")}


def _questions(deck: str, lang: str) -> list[str]:
    """Gli errori trovati in un file; vuota se è tutto a posto."""
    slides = SEPARATOR.split((ROOT / "decks" / deck / f"{lang}.md").read_text(encoding="utf-8"))
    ask, answer = WORDS[lang]
    errors, open_n, expected = [], None, 1
    for page, slide in enumerate(slides, start=1):
        band = BAND.search(slide)
        m = OPEN.search(slide)
        if m:
            n = int(m.group(1))
            if open_n is not None:
                errors.append(f"pag. {page}: la domanda {open_n} non è chiusa prima della {n}")
            if n != expected:
                errors.append(f"pag. {page}: domanda {n}, attesa la {expected}")
            if not band or band.group(1).strip() != f"{ask} {n}":
                errors.append(f"pag. {page}: manca la fascia «{ask} {n}»")
            open_n, expected = n, n + 1
        elif END.search(slide):
            if open_n is None:
                errors.append(f"pag. {page}: data-section-end senza una domanda aperta")
            elif not band or band.group(1).strip() != f"{answer} {open_n}":
                errors.append(f"pag. {page}: manca la fascia «{answer} {open_n}»")
            open_n = None
        elif band:
            errors.append(f"pag. {page}: fascia «{band.group(1)}» fuori dall'inizio o dalla fine di una domanda")
    if open_n is not None:
        errors.append(f"la domanda {open_n} non ha la pagina di chiusura (data-section-end)")
    return errors


@pytest.mark.parametrize("lang", ["it", "en"])
@pytest.mark.parametrize("deck", DECKS)
def test_every_question_opens_and_closes(deck, lang):
    errors = _questions(deck, lang)
    assert not errors, f"{deck} ({lang}): domande non chiuse o senza fascia:\n" + "\n".join(errors)
