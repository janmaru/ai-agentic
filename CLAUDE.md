# Agentic AI – presentazione

Slide reveal.js bilingui generate con mkslides: italiano in `slides/slides.md`, inglese in `slides-en/slides.md` (ogni slide si scrive in entrambe, selettore IT | EN in alto); demo live in `demo/`.
Regole di dettaglio in `.claude/rules/` (slide e demo).

- `make build` e `make test` devono passare prima di ogni commit.
- `.env` non va mai committato.
- **Cache e file temporanei si cancellano sempre.** Ogni script che crea cache o file temporanei (browser headless, screenshot, export) li mette in una cartella sua e la cancella alla fine, anche se qualcosa fallisce. Mai lasciarli nella home o nella cartella temporanea di sistema: la cache di Chrome headless (~12 MB per avvio) ha già riempito il disco una volta.
- Dopo ogni modifica alle slide, delega a `slide-reviewer` (`.claude/agents/`) prima del commit: un hook blocca `git commit` finché la revisione non è passata.

## Contesto

- Prima di lavorare leggi `docs/STATO.md` (a che punto siamo) e `docs/NARRAZIONE.md` (pubblico, idea centrale genio/jailing/harness, come si lavora). La skill `riprendi` lo fa e rilancia `make serve`.
- A fine sessione aggiorna `docs/STATO.md`.
- Ogni modifica rilevante o strutturale (nuovi script, target del Makefile, flag, regole, struttura delle slide o dei file) aggiorna subito i `docs/` (`STATO.md` e, se cambia il modo di lavorare, `NARRAZIONE.md`) e, se è una regola, `.claude/rules/`: nello stesso commit della modifica, non a fine sessione.
- Fai solo ciò che è scritto: niente modifiche, opzioni o offerte in più; se è ambiguo, una sola domanda corta.
