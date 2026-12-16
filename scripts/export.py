#!/usr/bin/env python3
"""Esporta un deck in un formato da distribuire.

Uso: scripts/export.py FORMATO DESTINAZIONE [LINGUA] [DECK] [PAGINE]
  FORMATO       `pdf` (un unico PDF, una pagina per slide) o `zip` (uno snapshot PNG per pagina, numerato)
  DESTINAZIONE  la cartella dove scrivere il risultato, scelta da chi esporta (nessun percorso fisso:
                cambia da macchina a macchina); i file temporanei stanno lì dentro e si cancellano alla fine
  LINGUA        `it` (default) o `en`
  DECK          il nome in `decks/` (default `agentic-ai`)
  PAGINE        quali pagine, numerate come l'URL: `1-10` (dalla 1 alla 10), `1,3,4` (solo la 1, la 3 e la 4),
                anche insieme (`1-3,7`); default tutte

Genera il sito con `make build DECK=…`, lo serve in locale e fotografa ogni pagina a 1280×720, con tutte
le transizioni (fragment) già mostrate. Una slide «a passi» (classe `steps`, `<!-- .slide: class="… steps" -->`),
dove ogni transizione sostituisce la precedente, esce invece in più pagine, una per passaggio: lo stato iniziale
e poi uno dopo ogni clic. Con PASSI=tutti nell'ambiente (`make export … PASSI=tutti`) si fa così per ogni slide. Un solo browser headless (Playwright, con il Chrome di sistema)
e più schede in parallelo: ogni scheda carica il deck una volta e poi passa di pagina in pagina
cambiando l'indirizzo (#/N), come con le frecce. Il risultato va in
DESTINAZIONE: `DECK-LINGUA.pdf` o `DECK-LINGUA.zip` con `pag-001.png`, …
Le finestre live delle demo restano vuote: servono il server delle demo e `claude -p`.
"""
from __future__ import annotations

import asyncio
import functools
import http.server
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("it", "en")
SEP = re.compile(r"\r?\n\r?\n---\r?\n\r?\n")  # uguale a `separator` di shared/mkslides.yml
FORMATS = ("pdf", "zip")
TABS = 4  # schede in parallelo nello stesso browser: ognuna tiene in memoria un deck intero
SETTLE_MS = 300  # dopo il cambio di pagina: decorazioni, etichetta della pagina e immagini si assestano
ALL_STEPS = os.environ.get("PASSI") == "tutti"  # ogni slide una pagina per passaggio, non solo quelle con la classe `steps`


def browser() -> str:
    """Browser basato su Chromium: $BROWSER_BIN o quello predefinito di sistema (come scripts/snap.sh)."""
    b = os.environ.get("BROWSER_BIN") or shutil.which("x-www-browser")
    if not b:
        sys.exit("Nessun browser predefinito (x-www-browser): imposta BROWSER_BIN")
    return b


def serve(folder: Path) -> tuple[http.server.ThreadingHTTPServer, int]:
    """Serve `folder` su una porta libera di localhost, in un thread."""
    handler = functools.partial(QuietHandler, directory=str(folder))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, server.server_address[1]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args) -> None:
        pass


async def shoot(context, base: str, pages: list[int], work: Path, progress) -> None:
    """Una scheda: carica il deck una volta, poi per ogni pagina cambia l'indirizzo e fotografa."""
    tab = await context.new_page()
    # networkidle: anche i disegni degli angoli (immagini dentro SVG) sono già scaricati
    await tab.goto(f"{base}#/{pages[0]}", wait_until="networkidle")
    await tab.wait_for_function("window.Reveal && Reveal.isReady()")
    # Niente animazione dei fragment: le schede in secondo piano non fanno avanzare le transizioni CSS e la foto
    # usciva con i fragment ancora trasparenti (succedeva con più pagine esportate insieme)
    await tab.add_style_tag(content=".reveal .slides .fragment { transition: none !important; }")
    for n in pages:
        # Pagina N (l'URL conta da 1), poi tutti i fragment uno per uno, come i clic: lo stato finale della slide
        await tab.evaluate(f"location.hash = '#/{n}'")
        await tab.wait_for_function(f"Reveal.getIndices().h === {n - 1}")
        # Ogni stato si raggiunge direttamente con Reveal.slide(pagina, 0, indice): -1 = nessuna transizione, poi gli
        # indici dei fragment della slide, in ordine (non sempre da 0). Non con nextFragment(): sulla prima pagina di
        # una scheda (aperta con goto) a volte non rispondeva e la foto usciva senza transizioni
        idx = await tab.evaluate(
            "[...new Set([...Reveal.getCurrentSlide().querySelectorAll('.fragment')]"
            ".map(f => parseInt(f.dataset.fragmentIndex || '0')))].sort((a, b) => a - b)"
        )
        if ALL_STEPS or await tab.evaluate("Reveal.getCurrentSlide().classList.contains('steps')"):
            # Slide a passi: una foto per lo stato iniziale e una dopo ogni clic (pag-006-00, pag-006-01, …)
            for step, f in enumerate([-1] + idx):
                await tab.evaluate(f"Reveal.slide({n - 1}, 0, {f})")
                await tab.wait_for_timeout(SETTLE_MS)
                await tab.screenshot(path=str(work / f"pag-{n:03d}-{step:02d}.png"))
        else:
            await tab.evaluate(f"Reveal.slide({n - 1}, 0, {idx[-1] if idx else -1})")
            await tab.wait_for_timeout(SETTLE_MS)
            await tab.screenshot(path=str(work / f"pag-{n:03d}.png"))
        progress()
    await tab.close()


def page_range(spec: str, total: int) -> list[int]:
    """Pagine separate da virgole, ognuna `N` o `A-B` (es. `1-3,7`), dentro 1…total; vuoto = tutte."""
    if not spec:
        return list(range(1, total + 1))
    nums: set[int] = set()
    for part in spec.split(","):
        m = re.fullmatch(r"(\d+)(?:-(\d+))?", part.strip())
        if not m:
            sys.exit(f"Pagine non valide «{spec}»: es. 1-10, 1,3,4 o 1-3,7")
        first, last = int(m[1]), int(m[2] or m[1])
        if not 1 <= first <= last <= total:
            sys.exit(f"Pagine «{part}» fuori dal deck: va da 1 a {total}")
        nums.update(range(first, last + 1))
    return sorted(nums)


async def snap_all(bin_: str, base: str, nums: list[int], work: Path, lang: str) -> None:
    from playwright.async_api import async_playwright

    done = 0

    def progress() -> None:
        nonlocal done
        done += 1
        print(f"\r{done}/{len(nums)} pagine ({lang})", end="", flush=True)

    # Profilo e cache del browser nella cartella di lavoro, cancellata alla fine (regola sulla cache in CLAUDE.md)
    env = {**os.environ, "XDG_CACHE_HOME": str(work / "cache")}
    async with async_playwright() as pw:
        context = await pw.chromium.launch_persistent_context(
            str(work / "profile"), executable_path=bin_, headless=True, env=env,
            viewport={"width": 1280, "height": 720}, device_scale_factor=1,
        )
        try:
            # Le pagine si dividono a turno tra le schede: 1, 5, 9… alla prima, 2, 6, 10… alla seconda
            # (con meno pagine che schede, le schede in più non partono)
            await asyncio.gather(*(shoot(context, base, nums[k::TABS], work, progress)
                                   for k in range(TABS) if nums[k::TABS]))
        finally:
            await context.close()
    print()


def main(fmt: str, dest: str, lang: str = "it", deck: str = "agentic-ai", spec: str = "") -> None:
    if fmt not in FORMATS:
        sys.exit(f"Formato sconosciuto «{fmt}»: {', '.join(FORMATS)}")
    if lang not in LANGS:
        sys.exit(f"Lingua sconosciuta «{lang}»: {', '.join(LANGS)}")
    source = ROOT / "decks" / deck / f"{lang}.md"
    if not source.is_file():
        sys.exit(f"Deck sconosciuto «{deck}»: manca {source.relative_to(ROOT)}")
    nums = page_range(spec, len(SEP.split(source.read_text(encoding="utf-8"))))
    bin_ = browser()
    subprocess.run(["make", "-s", "build", f"DECK={deck}"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)

    out_dir = Path(dest).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    # I file temporanei (snapshot, profili e cache del browser) stanno nella destinazione, non nella home
    # né nella cartella temporanea di sistema, e si cancellano alla fine (regola sulla cache in CLAUDE.md).
    work = Path(tempfile.mkdtemp(prefix=".work-", dir=out_dir))
    server, port = serve(ROOT / "site" / deck)
    # Dalla query (reveal.js ci legge la configurazione): niente frecce, barra né animazioni tra le slide
    # (backgroundTransition: lo sfondo, dove stanno i disegni degli angoli, ha una sua dissolvenza)
    base = (f"http://127.0.0.1:{port}/{'en/' if lang == 'en' else ''}"
            f"?controls=false&progress=false&transition=none&backgroundTransition=none&v={int(time.time())}")
    # Anche i file temporanei di Playwright vanno nella cartella di lavoro, non in quella di sistema
    os.environ["TMPDIR"] = str(work)
    try:
        asyncio.run(snap_all(bin_, base, nums, work, lang))
        # Per ogni pagina la sua foto, o le sue foto in ordine se è a passi
        pngs = [q for n in nums for q in sorted(work.glob(f"pag-{n:03d}*.png"))]
        if fmt == "zip":
            target = out_dir / f"{deck}-{lang}.zip"
            with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
                for p in pngs:
                    z.write(p, p.name)
        else:
            from PIL import Image

            target = out_dir / f"{deck}-{lang}.pdf"
            images = [Image.open(p).convert("RGB") for p in pngs]
            images[0].save(target, save_all=True, append_images=images[1:], resolution=96)
        print(target)
    finally:
        server.shutdown()
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4, 5, 6):
        sys.exit(__doc__)
    main(*sys.argv[1:])
