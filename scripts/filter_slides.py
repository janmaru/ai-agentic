#!/usr/bin/env python3
"""Copia `slides/` in una cartella temporanea tenendo solo le slide con il flag richiesto.

Uso: scripts/filter_slides.py TAG DEST [LANG]
  TAG   `all` copia tutte le slide
  LANG  `it` (default, `slides/slides.md`) o `en` (`slides-en/slides.md`); immagini, stile e
        script sono sempre quelli di `slides/`: l'inglese ha solo il testo delle slide

Il flag si scrive in un commento HTML dentro la slide: <!-- tags: internal -->
Una slide senza commento ha solo il flag implicito `all`.
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = {"it": ROOT / "slides" / "slides.md", "en": ROOT / "slides-en" / "slides.md"}
SEP = re.compile(r"(\r?\n\r?\n---\r?\n\r?\n)")  # uguale a `separator` di mkslides.yml
TAGS = re.compile(r"<!--\s*tags:\s*([^>]*?)\s*-->")


def tags_of(slide: str) -> set[str]:
    return {t.strip() for m in TAGS.finditer(slide) for t in m.group(1).split(",") if t.strip()}


def filter_text(text: str, tag: str) -> tuple[str, int, int]:
    """Il testo con le sole slide che hanno il flag, più quante ne tiene e quante ce n'erano."""
    parts = SEP.split(text)
    slides, seps = parts[0::2], parts[1::2]
    keep = [i for i, s in enumerate(slides) if tag == "all" or tag in tags_of(s)]
    if not keep:
        raise ValueError(f"Nessuna slide con il flag «{tag}»")
    out = "".join(slides[i] + (seps[i] if i < len(seps) else "") for i in keep[:-1]) + slides[keep[-1]]
    return out, len(keep), len(slides)


def sync(tag: str, dest: Path, lang: str = "it") -> tuple[int, int]:
    """Porta `dest` allineata a `slides/` e al testo della lingua, ricopiando solo ciò che è cambiato."""
    src = ROOT / "slides"
    for p in src.rglob("*"):
        target = dest / p.relative_to(src)
        if p.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        elif p.name != "slides.md" or p.parent != src:
            if not target.exists() or target.stat().st_mtime_ns != p.stat().st_mtime_ns:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, target)
    out, kept, total = filter_text(SOURCES[lang].read_text(encoding="utf-8"), tag)
    slides_md = dest / "slides.md"
    if not slides_md.exists() or slides_md.read_text(encoding="utf-8") != out:
        slides_md.write_text(out, encoding="utf-8")
    return kept, total


def main(tag: str, dest: str, lang: str = "it") -> None:
    if lang not in SOURCES:
        sys.exit(f"Lingua sconosciuta «{lang}»: {', '.join(SOURCES)}")
    dest_path = Path(dest)
    if dest_path.exists():
        shutil.rmtree(dest_path)
    dest_path.mkdir(parents=True)
    try:
        kept, total = sync(tag, dest_path, lang)
    except ValueError as e:
        sys.exit(str(e))
    print(f"{kept} slide con il flag «{tag}» su {total} ({lang})")


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    main(*sys.argv[1:])
