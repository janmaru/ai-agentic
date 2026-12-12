# Deck di slide – presentazioni

Più deck di slide reveal.js bilingui generati con mkslides, ognuno nella sua cartella `decks/NOME/`: italiano in `it.md`, inglese in `en.md` (ogni slide si scrive in entrambe, obbligatorio per ogni deck; selettore IT | EN in alto). Motore comune in `shared/` (stile, script, `mkslides.yml`), override facoltativi per deck in `deck.css` e `deck.yml`. Si lavora su un deck alla volta: `make serve DECK=nome`; un deck nuovo con `make new-deck NAME=nome`. Demo live del deck `agentic-ai` in `demo/`.
Regole di dettaglio in `.claude/rules/`: `slides.md` per tutti i deck, `decks/NOME.md` per un deck, `demo.md` per le demo.

- `make build` e `make test` devono passare prima di ogni commit.
- `.env` non va mai committato.
- **Cache e file temporanei si cancellano sempre.** Ogni script che crea cache o file temporanei (browser headless, screenshot, export) li mette in una cartella sua e la cancella alla fine, anche se qualcosa fallisce. Mai lasciarli nella home o nella cartella temporanea di sistema: la cache di Chrome headless (~12 MB per avvio) ha già riempito il disco una volta.
- Dopo ogni modifica alle slide, delega a `slide-reviewer` (`.claude/agents/`) prima del commit: un hook blocca `git commit` finché la revisione non è passata.

## Contesto

- Prima di lavorare leggi `docs/STATO.md` (il motore comune) e `docs/NARRAZIONE.md` (come si lavora su tutti i deck), poi `README.md`, `STATO.md` e `NARRAZIONE.md` del deck su cui lavori (`decks/NOME/`: cosa contiene, a che punto siamo, pubblico e idea centrale) e le sue regole (`.claude/rules/decks/NOME.md`). La skill `riprendi` lo fa e rilancia `make serve`.
- A fine sessione aggiorna lo `STATO.md` del deck (e `docs/STATO.md` se è cambiato il motore).
- Ogni modifica rilevante o strutturale (nuovi script, target del Makefile, flag, regole, struttura delle slide o dei file) aggiorna subito i documenti (lo `STATO.md` del deck o `docs/STATO.md` per il motore e, se cambia il modo di lavorare, la `NARRAZIONE.md` corrispondente) e, se è una regola, `.claude/rules/`: nello stesso commit della modifica, non a fine sessione.
- Fai solo ciò che è scritto: niente modifiche, opzioni o offerte in più; se è ambiguo, una sola domanda corta.
