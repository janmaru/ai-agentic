#!/usr/bin/env python3
"""Mette insieme un deck (`decks/NOME/`) con il motore comune (`shared/`) e lo serve, lo genera o lo crea.

Uso: scripts/deck.py serve DECK [TAG]        italiano su :8000 e inglese su :8001, con live reload, e le demo live su
                                             :8765; ferma il serve precedente (un deck alla volta)
     scripts/deck.py build DECK [DEST]       HTML statico in DEST (default site/DECK), inglese in DEST/en
     scripts/deck.py new DECK                crea un deck vuoto, bilingue
     scripts/deck.py list                    i deck esistenti

Un deck è `decks/NOME/`: `it.md` e `en.md` (le slide, obbligatorie tutte e due), `img/`, `README.md` (cosa
contiene: la scaletta, anche come bozza), `STATO.md`, `NARRAZIONE.md`, e facoltativi
`deck.css` (override dello stile, caricato dopo `shared/theme.css`) e `deck.yml` (override di
`shared/mkslides.yml`: stesse chiavi, vince il deck, le liste si sostituiscono intere).
mkslides vuole una cartella con un solo `.md`: per ogni lingua se ne compone una con `shared/` (tema, script),
`img/` del deck (con `img/sprite/` e `decor.json`, le sue decorazioni), `deck.css` e il testo della lingua, tenendo solo le slide con il flag TAG
(`all` = tutte). Nella configurazione ogni valore `var(--nome)` diventa il colore della palette del deck,
così i diagrammi Mermaid seguono gli override di `deck.css`.
Le cartelle di lavoro stanno in `.tmp-decks/` (non in git) e si cancellano alla fine, anche se qualcosa fallisce.
Il flag di una slide si scrive in un commento HTML dentro la slide: <!-- tags: all -->
"""
from __future__ import annotations

import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DECKS = ROOT / "decks"
SHARED = ROOT / "shared"
WORK = ROOT / ".tmp-decks"
LANGS = ("it", "en")
PORTS = {"it": 8000, "en": 8001}
DEMO_PORT = 8765  # demo/live_server.py
SERVING = WORK / "serving"  # il deck servito ora (lo legge scripts/snap.sh)
PIDFILE = WORK / "serve.pid"  # il processo `serve` attivo: un nuovo `serve` lo ferma
SEP = re.compile(r"(\r?\n\r?\n---\r?\n\r?\n)")  # uguale a `separator` di shared/mkslides.yml
TAGS = re.compile(r"<!--\s*tags:\s*([^>]*?)\s*-->")
NAME = re.compile(r"[a-z0-9][a-z0-9-]*")
CSS_VAR = re.compile(r"--([\w-]+)\s*:\s*([^;]+);")
VAR_REF = re.compile(r"var\(--([\w-]+)\)")


def decks() -> list[str]:
    return sorted(p.name for p in DECKS.iterdir() if (p / "it.md").is_file()) if DECKS.is_dir() else []


def deck_dir(deck: str) -> Path:
    d = DECKS / deck
    if not (d / "it.md").is_file():
        sys.exit(f"Deck sconosciuto «{deck}»: {', '.join(decks()) or 'nessuno'} (make new-deck NAME=… per crearne uno)")
    return d


def source(deck: str, lang: str) -> Path:
    if lang not in LANGS:
        sys.exit(f"Lingua sconosciuta «{lang}»: {', '.join(LANGS)}")
    return DECKS / deck / f"{lang}.md"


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


def palette(deck: str) -> dict[str, str]:
    """Le variabili CSS del deck: quelle di shared/theme.css, poi quelle di deck.css che le sostituiscono."""
    values: dict[str, str] = {}
    for css in (SHARED / "theme.css", DECKS / deck / "deck.css"):
        if css.is_file():
            text = re.sub(r"/\*.*?\*/", "", css.read_text(encoding="utf-8"), flags=re.S)
            for block in re.findall(r":root\s*\{([^}]*)\}", text):
                values.update((k, v.strip()) for k, v in CSS_VAR.findall(block))

    def resolve(name: str, seen: tuple[str, ...] = ()) -> str:
        if name not in values or name in seen:
            raise ValueError(f"Variabile CSS --{name} non definita nella palette del deck «{deck}»")
        return VAR_REF.sub(lambda m: resolve(m.group(1), seen + (name,)), values[name])

    return {k: resolve(k) for k in values}


def merge(base, over):
    if isinstance(base, dict) and isinstance(over, dict):
        return {**base, **{k: merge(base[k], v) if k in base else v for k, v in over.items()}}
    return over


def config(deck: str) -> str:
    """shared/mkslides.yml + decks/DECK/deck.yml, con i `var(--nome)` sostituiti dai colori del deck."""
    conf = yaml.safe_load((SHARED / "mkslides.yml").read_text(encoding="utf-8"))
    extra = DECKS / deck / "deck.yml"
    if extra.is_file():
        conf = merge(conf, yaml.safe_load(extra.read_text(encoding="utf-8")) or {})
    colors = palette(deck)

    def fill(node):
        if isinstance(node, dict):
            return {k: fill(v) for k, v in node.items()}
        if isinstance(node, list):
            return [fill(v) for v in node]
        if isinstance(node, str):
            return VAR_REF.sub(lambda m: colors[m.group(1)] if m.group(1) in colors else m.group(0), node)
        return node

    return yaml.safe_dump(fill(conf), allow_unicode=True, sort_keys=False)


def _copy(src: Path, target: Path) -> None:
    if not target.exists() or target.stat().st_mtime_ns != src.stat().st_mtime_ns:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)


def sync(deck: str, lang: str, tag: str, dest: Path) -> tuple[int, int]:
    """Porta `dest` allineata a shared/, img/ e deck.css del deck e al testo della lingua, ricopiando solo ciò che è cambiato."""
    d = DECKS / deck
    files: dict[Path, Path] = {}
    for base, prefix in ((SHARED, Path()), (d / "img", Path("img"))):
        for p in base.rglob("*") if base.is_dir() else ():
            if p.is_file() and p != SHARED / "mkslides.yml":
                rel = prefix / p.relative_to(base)
                if rel in files:
                    raise ValueError(f"{rel} esiste sia in shared/ sia nel deck «{deck}»: rinomina il file del deck")
                files[rel] = p
    for rel, p in files.items():
        _copy(p, dest / rel)
    css = dest / "deck.css"
    if (d / "deck.css").is_file():
        _copy(d / "deck.css", css)
    elif not css.exists():
        css.write_text("/* nessun override per questo deck */\n", encoding="utf-8")
    out, kept, total = filter_text(source(deck, lang).read_text(encoding="utf-8"), tag)
    slides_md = dest / "slides.md"
    if not slides_md.exists() or slides_md.read_text(encoding="utf-8") != out:
        slides_md.write_text(out, encoding="utf-8")
    return kept, total


def _mkslides(*args: str) -> list[str]:
    return [sys.executable, str(ROOT / "scripts" / "mkslides_v.py"), *args]


def build(deck: str, dest: str | None = None) -> None:
    deck_dir(deck)
    site = Path(dest) if dest else ROOT / "site" / deck
    WORK.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix=f"build-{deck}-", dir=WORK))
    try:
        conf = work / "mkslides.yml"
        conf.write_text(config(deck), encoding="utf-8")
        for lang in LANGS:
            src = work / lang
            src.mkdir()
            sync(deck, lang, "all", src)
            out = site if lang == "it" else site / lang
            subprocess.run(_mkslides("build", str(src), "-f", str(conf), "-d", str(out)), cwd=ROOT, check=True)
    except ValueError as e:
        sys.exit(str(e))
    finally:
        shutil.rmtree(work, ignore_errors=True)


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def stop_previous() -> None:
    """Ferma il `serve` già attivo (registrato in .tmp-decks/serve.pid), che a sua volta pulisce la sua cartella."""
    try:
        pid = int(PIDFILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return
    if pid != os.getpid() and _alive(pid):
        print(f"Fermo il server precedente (pid {pid}, deck {SERVING.read_text(encoding='utf-8') if SERVING.exists() else '?'})")
        os.kill(pid, signal.SIGTERM)
        for _ in range(100):
            if not _alive(pid):
                break
            time.sleep(0.1)


def _port_free(port: int) -> bool:
    with socket.socket() as sock:
        return sock.connect_ex(("127.0.0.1", port)) != 0


def serve(deck: str, tag: str = "all") -> None:
    deck_dir(deck)
    WORK.mkdir(exist_ok=True)
    # Un deck alla volta: un nuovo `make serve` sostituisce quello di prima, anche se gira fuori da questo terminale
    stop_previous()
    busy = [p for p in (*PORTS.values(), DEMO_PORT) if not _port_free(p)]
    if busy:
        sys.exit(f"Porte occupate da un altro processo: {', '.join(map(str, busy))} (ps -eo pid,args | grep mkslides)")
    work = Path(tempfile.mkdtemp(prefix=f"serve-{deck}-", dir=WORK))
    # `kill`, Ctrl+C o la chiusura del terminale diventano un'uscita normale, così la cartella di lavoro si cancella
    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, lambda *_: sys.exit(0))
    procs: list[subprocess.Popen] = []
    mine = str(os.getpid())
    try:
        PIDFILE.write_text(mine, encoding="utf-8")
        SERVING.write_text(deck, encoding="utf-8")
        conf = work / "mkslides.yml"
        conf.write_text(config(deck), encoding="utf-8")
        for lang in LANGS:
            kept, total = sync(deck, lang, tag, work / lang)
            print(f"{deck}: {kept} slide con il flag «{tag}» su {total} ({lang}) su http://localhost:{PORTS[lang]}")

        def watch() -> None:  # ogni secondo ricopia ciò che cambia: mkslides ricarica la pagina da solo
            while True:
                time.sleep(1)
                for lang in LANGS:
                    try:
                        sync(deck, lang, tag, work / lang)
                    except (OSError, ValueError) as e:  # file a metà salvataggio: si riprova al giro dopo
                        print(f"sync {deck} {lang}: {e}", file=sys.stderr)

        threading.Thread(target=watch, daemon=True).start()
        # Il server delle finestre live (demo/live_server.py, :8765) parte con ogni deck e si ferma con lui
        procs.append(subprocess.Popen([sys.executable, str(ROOT / "demo" / "live_server.py")], cwd=ROOT))
        for lang in LANGS:
            procs.append(subprocess.Popen(
                _mkslides("serve", str(work / lang), "-f", str(conf), "-a", f"localhost:{PORTS[lang]}"), cwd=ROOT))
        while all(p.poll() is None for p in procs):
            time.sleep(0.5)
    except ValueError as e:
        sys.exit(str(e))
    finally:
        for p in procs:
            p.terminate()
        for p in procs:
            try:
                p.wait(timeout=10)
            except subprocess.TimeoutExpired:
                p.kill()
        shutil.rmtree(work, ignore_errors=True)
        # Solo se sono ancora nostri: un server nuovo potrebbe averli già riscritti
        if PIDFILE.exists() and PIDFILE.read_text(encoding="utf-8") == mine:
            PIDFILE.unlink(missing_ok=True)
            SERVING.unlink(missing_ok=True)


NEW_SLIDES = {
    "it": "# {title}\n\n<!-- tags: all -->\n\n---\n\n# Grazie\n\n<!-- tags: all -->\n",
    "en": "<!-- lang: en -->\n\n# {title}\n\n<!-- tags: all -->\n\n---\n\n# Thank you\n\n<!-- tags: all -->\n",
}
NEW_FILES = {
    "deck.yml": "# Override di shared/mkslides.yml per questo deck: stesse chiavi, vince il deck.\nslides:\n  title: {title}\n",
    "deck.css": ("/* Override dello stile per questo deck, caricato dopo shared/theme.css.\n"
                 "   Di norma si ridefiniscono solo le variabili della palette, per esempio:\n"
                 "   :root {{ --accent: #7C3AED; }}\n"
                 "   I diagrammi Mermaid le seguono da soli (scripts/deck.py). */\n"),
    "README.md": ("# {title}\n\nCosa contiene il deck: è anche la bozza da cui si scrivono le slide (`it.md`, `en.md`).\n"
                  "Come si racconta: `NARRAZIONE.md`; a che punto siamo: `STATO.md`.\n\n"
                  "## Formato\n\n- Durata: da definire\n- Pubblico: da definire\n\n## Scaletta\n\nDa scrivere.\n"),
    "STATO.md": "# Stato del deck «{title}»\n\nDa aggiornare a fine di ogni sessione di lavoro. Narrazione e criteri: `NARRAZIONE.md`.\n\n## Aperti\n\n- Scrivere `NARRAZIONE.md` e le regole del deck in `.claude/rules/decks/{deck}.md`.\n",
    "NARRAZIONE.md": "# Narrazione e criteri del deck «{title}»\n\nContesto che non si ricava dal codice. Lo stato corrente è in `STATO.md`.\n\n## Pubblico e obiettivo\n\nDa scrivere.\n",
    "img/.gitkeep": "",
}
NEW_RULES = ("---\npaths:\n  - \"decks/{deck}/**\"\n---\n\n# Regole del deck «{title}»\n\n"
             "Si aggiungono a `.claude/rules/slides.md`, che vale per tutti i deck. Qui vanno solo le regole di questo deck "
             "(contenuto, significato dei colori, i due colori delle immagini generate).\n")


def new(deck: str) -> None:
    if not NAME.fullmatch(deck):
        sys.exit(f"Nome non valido «{deck}»: solo minuscole, cifre e trattini (es. claude-code-101)")
    d = DECKS / deck
    rules = ROOT / ".claude" / "rules" / "decks" / f"{deck}.md"
    if d.exists() or rules.exists():
        sys.exit(f"Il deck «{deck}» esiste già")
    title = deck.replace("-", " ").capitalize()
    for lang, text in NEW_SLIDES.items():
        (d / f"{lang}.md").parent.mkdir(parents=True, exist_ok=True)
        (d / f"{lang}.md").write_text(text.format(title=title), encoding="utf-8")
    for name, text in NEW_FILES.items():
        (d / name).parent.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(text.format(title=title, deck=deck), encoding="utf-8")
    rules.parent.mkdir(parents=True, exist_ok=True)
    rules.write_text(NEW_RULES.format(title=title, deck=deck), encoding="utf-8")
    print(f"Creato decks/{deck}/ e .claude/rules/decks/{deck}.md: make serve DECK={deck}")


COMMANDS = {"serve": (serve, 1, 2), "build": (build, 1, 2), "new": (new, 1, 1),
            "list": (lambda: print("\n".join(decks())), 0, 0)}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        sys.exit(__doc__)
    fn, lo, hi = COMMANDS[sys.argv[1]]
    args = sys.argv[2:]
    if not lo <= len(args) <= hi:
        sys.exit(__doc__)
    fn(*args)
