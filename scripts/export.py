#!/usr/bin/env python3
"""Esporta il deck in un formato da distribuire.

Uso: scripts/export.py FORMATO [LINGUA]
  FORMATO  `pdf` (un unico PDF, una pagina per slide) o `zip` (uno snapshot PNG per pagina, numerato)
  LINGUA   `it` (default) o `en`

Genera il sito con `make build`, lo serve in locale e fotografa ogni pagina con il browser
headless a 1280×720, con tutte le transizioni (fragment) già mostrate. Il risultato va in
`export/` (fuori da git): `agentic-ai-LINGUA.pdf` o `agentic-ai-LINGUA.zip` con `pag-001.png`, …
Le finestre live delle demo restano vuote: servono il server delle demo e `claude -p`.
"""
from __future__ import annotations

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
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = {"it": ROOT / "slides" / "slides.md", "en": ROOT / "slides-en" / "slides.md"}
SEP = re.compile(r"\r?\n\r?\n---\r?\n\r?\n")  # uguale a `separator` di mkslides.yml
FORMATS = ("pdf", "zip")
WORKERS = 3  # browser in parallelo: di più la VM (8 GiB) non regge bene
MIN_PNG = 10_000  # sotto questa dimensione lo screenshot è venuto bianco: si riprova (come scripts/snap.sh)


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


def snap(bin_: str, url: str, out: Path, work: Path) -> None:
    """Screenshot di una pagina; il profilo del browser è separato, così più browser girano insieme."""
    profile = work / f"profile-{out.stem}"
    # Chrome headless lascia in ~/.cache/google-chrome-headless una cartella da ~12 MB per avvio,
    # mai cancellata (un export intero ha riempito il disco): la cache sta nel profilo e si toglie con lui.
    env = {**os.environ, "XDG_CACHE_HOME": str(profile / "cache")}
    for _ in range(3):
        out.unlink(missing_ok=True)
        subprocess.run(
            [bin_, "--headless=new", f"--user-data-dir={profile}", "--window-size=1280,720",
             "--hide-scrollbars", "--virtual-time-budget=10000", f"--screenshot={out}", url],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90, check=False, env=env,
        )
        if out.exists() and out.stat().st_size > MIN_PNG:
            break
        time.sleep(2)
    shutil.rmtree(profile, ignore_errors=True)
    if not out.exists() or out.stat().st_size <= MIN_PNG:
        raise RuntimeError(f"Screenshot non riuscito: {url}")


def main(fmt: str, lang: str = "it") -> None:
    if fmt not in FORMATS:
        sys.exit(f"Formato sconosciuto «{fmt}»: {', '.join(FORMATS)}")
    if lang not in SOURCES:
        sys.exit(f"Lingua sconosciuta «{lang}»: {', '.join(SOURCES)}")
    pages = len(SEP.split(SOURCES[lang].read_text(encoding="utf-8")))
    bin_ = browser()
    subprocess.run(["make", "-s", "build"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)

    out_dir = ROOT / "export"
    out_dir.mkdir(exist_ok=True)
    # I file temporanei (snapshot e profili del browser) stanno in export/, sullo stesso disco del repo:
    # il disco di sistema, dove sta la home, è piccolo. Un browser installato come snap scrive solo nella home:
    # in quel caso si sposta il repo, o si usa BROWSER_BIN con un browser non snap.
    work = Path(tempfile.mkdtemp(prefix=".work-", dir=out_dir))
    server, port = serve(ROOT / "site")
    # controls e progress dall'URL (reveal.js legge la configurazione dalla query): niente frecce né barra
    base = f"http://127.0.0.1:{port}/{'en/' if lang == 'en' else ''}?controls=false&progress=false&v={int(time.time())}"
    # #/N/1/999: pagina N (l'URL conta da 1) con tutti i fragment mostrati, lo stato finale della slide
    jobs = [(f"{base}#/{n}/1/999", work / f"pag-{n:03d}.png") for n in range(1, pages + 1)]
    done = 0
    try:
        with ThreadPoolExecutor(WORKERS) as pool:
            for _ in pool.map(lambda j: snap(bin_, j[0], j[1], work), jobs):
                done += 1
                print(f"\r{done}/{pages} pagine ({lang})", end="", flush=True)
        print()
        pngs = [p for _, p in jobs]
        if fmt == "zip":
            target = out_dir / f"agentic-ai-{lang}.zip"
            with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
                for p in pngs:
                    z.write(p, p.name)
        else:
            from PIL import Image

            target = out_dir / f"agentic-ai-{lang}.pdf"
            images = [Image.open(p).convert("RGB") for p in pngs]
            images[0].save(target, save_all=True, append_images=images[1:], resolution=96)
        print(target)
    finally:
        server.shutdown()
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
