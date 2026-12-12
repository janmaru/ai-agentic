# Stato del motore comune

Da aggiornare quando cambia il motore (struttura, script, Makefile, regole e skill comuni). Lo stato di ogni deck è in `decks/NOME/STATO.md`; il modo di lavorare in `docs/NARRAZIONE.md`.

**Ultimo aggiornamento:** 2026-12-12, il progetto ospita più deck.

## Deck

| Deck | Cartella | Note |
|---|---|---|
| Agentic AI | `decks/agentic-ai/` | il deck di default (`DECK ?=` nel `Makefile`); unico con le demo live (`demo/`) |

## Struttura (dal 12/12)

Prima c'era un solo deck (`slides/slides.md`, `slides-en/slides.md`, `mkslides.yml`, `docs/STATO.md`, `docs/NARRAZIONE.md`); ora ogni deck ha la sua cartella e il motore è comune. File spostati con `git mv`, la storia resta:

- `decks/agentic-ai/`: `it.md` (era `slides/slides.md`), `en.md` (era `slides-en/slides.md`), `img/` (era `slides/img/`, tranne gli sprite), `deck.yml` (il titolo), `STATO.md` e `NARRAZIONE.md` (erano in `docs/`; la parte comune della narrazione è ora in `docs/NARRAZIONE.md`).
- `shared/`: `theme.css`, `lang.js`, `pagenum.js`, `decor.js`, `live.js`, `codecolors.js`, `img/sprite/` (disegni decorativi, comuni), `mkslides.yml`.
- `scripts/deck.py` sostituisce `filter_slides.py` e `serve_lang.py`: per ogni lingua compone in `.tmp-decks/` una cartella con `shared/`, `img/` del deck, `deck.css` (vuoto se manca) e il testo con le slide del flag scelto, la tiene allineata ogni secondo mentre serve, e la cancella all'uscita (anche con il `kill 0` di `make serve`: SIGTERM diventa un'uscita normale). Unisce `shared/mkslides.yml` e `deck.yml` e sostituisce i `var(--nome)` con i colori del deck. `.tmp-decks/serving` dice quale deck è servito; `scripts/snap.sh` lo stampa.
- Makefile: `DECK ?= agentic-ai`; `make serve`, `serve-tag`, `export` prendono `DECK=`; `make build` genera tutti i deck in `site/NOME/` (inglese in `site/NOME/en/`), o solo `DECK=nome`; nuovo `make new-deck NAME=nome`.
- Export: il file si chiama `NOME-LINGUA.pdf|zip`.
- Palette unica: i colori di Mermaid in `shared/mkslides.yml` sono `var(--bg)`, `var(--accent)`, … e vengono dalle variabili CSS del deck; prima erano scritti due volte (CSS e YAML). Risolti, sono identici a prima.
- Test parametrizzati su tutti i deck (`DECKS` in `tests/conftest.py`); un deck senza navigator salta il controllo degli intervalli.
- Regole: `.claude/rules/slides.md` vale per tutti i deck; le regole di Agentic AI (esempi di sviluppo, `.claude` dalla documentazione ufficiale, finestre live, testo dell'autore con l'elenco delle slide, niente chatbot, colori di generativo/deterministico e jailing/harness, i due colori delle immagini) sono in `.claude/rules/decks/agentic-ai.md`. `slide-check` ha i punti comuni e rimanda alle regole del deck; `slide-reviewer`, `slide-screenshot` e `riprendi` lavorano su un deck per nome.
- Immagini generate: il prompt ha tre parti, lo stile comune, i due colori dalla palette del deck, il soggetto e l'azione; funziona bene con Gemini ma vale per qualsiasi AI generativa di immagini.
- Hook di revisione: il filtro `if` di `settings.json` non bastava (l'hook partiva su ogni comando Bash e, con le slide cambiate, li bloccava tutti); ora lo script controlla da sé che il comando sia un `git commit`. Guarda `decks/*/it.md`, `en.md`, `deck.*`, `img/` e `shared/`, non `STATO.md` e `NARRAZIONE.md`.
- Il vecchio `make serve` lanciato da un'altra sessione il 08/12 (fuori da tmux) è stato fermato: ora gira nella sessione tmux `deck`.

## Aperti

- Un deck nuovo usa tutti i plugin di `shared/mkslides.yml`, anche `LiveDemo` (innocuo senza finestre live): per spegnerne uno, `deck.yml` deve riscrivere tutta la lista `plugins`.
- Il server delle demo (`demo/live_server.py`, :8765) parte con ogni `make serve`, anche per un deck senza demo.
- Una modifica a `shared/mkslides.yml` o `deck.yml` richiede di rilanciare `make serve`.
