#!/usr/bin/env python3
"""Serve il deck in un'altra lingua con live reload (l'inglese va su :8001).

Uso: scripts/serve_lang.py LANG PORT [TAG]
La copia sta in `.tmp-slides-LANG` (non in git). Un thread controlla ogni secondo `slides/` e
il testo della lingua e ricopia ciò che cambia: mkslides ricarica la pagina da solo.
"""
from __future__ import annotations

import subprocess
import sys
import threading
import time
from pathlib import Path

from filter_slides import ROOT, SOURCES, sync


def watch(tag: str, dest: Path, lang: str) -> None:
    while True:
        time.sleep(1)
        try:
            sync(tag, dest, lang)
        except (OSError, ValueError) as e:  # file a metà salvataggio: si riprova al giro dopo
            print(f"sync {lang}: {e}", file=sys.stderr)


def main(lang: str, port: str, tag: str = "all") -> None:
    if lang not in SOURCES:
        sys.exit(f"Lingua sconosciuta «{lang}»: {', '.join(SOURCES)}")
    dest = ROOT / f".tmp-slides-{lang}"
    dest.mkdir(exist_ok=True)
    sync(tag, dest, lang)
    threading.Thread(target=watch, args=(tag, dest, lang), daemon=True).start()
    subprocess.run(
        [sys.executable, "scripts/mkslides_v.py", "serve", str(dest), "-f", "mkslides.yml", "-a", f"localhost:{port}"],
        cwd=ROOT,
        check=False,
    )


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    main(*sys.argv[1:])
