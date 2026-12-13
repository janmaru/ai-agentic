# Come si lavora sui deck

Contesto che non si ricava dal codice e che vale per tutti i deck. Lo stato del motore comune è in `docs/STATO.md`; pubblico, idea centrale e stato di ogni deck sono in `decks/NOME/NARRAZIONE.md` e `decks/NOME/STATO.md`.

## Deck e motore

Il progetto ospita più deck, ognuno nella sua cartella (il suo «namespace»): `decks/NOME/` con le slide in italiano e in inglese (`it.md`, `en.md`), le sue immagini, i suoi documenti (`README.md`: cosa contiene, ed è la bozza da cui si parte; `STATO.md`; `NARRAZIONE.md`) e, se servono, gli override di stile (`deck.css`) e di configurazione (`deck.yml`). Tutto il resto è il motore comune: lo stile (`shared/theme.css`), gli script delle slide, i disegni decorativi, la configurazione (`shared/mkslides.yml`), gli script in `scripts/`, i test, le regole e le skill in `.claude/`. Un deck nuovo nasce con `make new-deck NAME=nome`. I tag scelgono un sottoinsieme di slide dentro un deck; un deck nuovo è un racconto diverso.

Le regole sono su due livelli: `.claude/rules/slides.md` vale per tutti i deck (forma, palette, bilingue, fasce, decorazioni, fragment, indici, export, stile delle immagini generate); `.claude/rules/decks/NOME.md` aggiunge quelle del deck (contenuto, significato dei colori, i due colori delle immagini). Lo stile è uno solo, con un override facoltativo per deck: un deck cambia le variabili della palette in `deck.css` e i diagrammi Mermaid le seguono.

## Come si lavora sulle slide

- **Fai solo quello che è scritto.** Niente modifiche, offerte o opzioni in più. Se una frase è ambigua, una sola domanda corta.
- **Leggi per intero i file forniti** prima di costruire sopra; non inventare flussi o esempi.
- **Esempi anonimi:** niente nomi di cliente, organizzazione, progetto, ID reali (repo pubblico).
- **Coerenza grafica:** prima di inventare una soluzione grafica, riguarda le slide già fatte (anche degli altri deck) e riusa; se la cambi, cambiala ovunque. Regole di stile e colore in `.claude/rules/slides.md`.
- **Bilingue (italiano e inglese), obbligatorio per ogni deck.** Ogni slide esiste in due file con la stessa posizione e gli stessi flag: `it.md` (italiano) e `en.md` (inglese, traduzione dell'assistente, fedele e senza aggiunte). Immagini, stile e script sono condivisi, cambia solo il testo. Il selettore IT | EN è in alto a destra (`shared/lang.js`; al centro copriva i titoli delle slide dense) e porta alla stessa slide nell'altra lingua: in sviluppo italiano su :8000 e inglese su :8001, nella build `site/NOME/` e `site/NOME/en/`. `tests/test_bilingual.py` controlla la struttura di ogni deck (numero di slide, flag, copertine, immagini, finestre live, fragment), non la traduzione.
- **Dopo ogni modifica** si guarda lo screenshot (`scripts/snap.sh N`, sul deck servito da `make serve DECK=nome`). Prima di ogni commit: `slide-reviewer`, `make test`, `make build`. La revisione e i suoi screenshot riguardano solo le slide modificate, in entrambe le lingue: non quelle solo spostate né quelle in cui cambia solo l'intervallo di pagine (regola in `.claude/agents/slide-reviewer.md`).
- **Docs sempre aggiornati:** ogni modifica rilevante o strutturale aggiorna i documenti nello stesso commit, non a fine sessione: lo `STATO.md` del deck se riguarda un deck, `docs/STATO.md` se riguarda il motore, e `.claude/rules/` se è una regola.
- **Transizioni:** si fanno con `class="fragment"` (come, con esempio e verifica, in `.claude/rules/slides.md`); si usano solo quando chieste. Dopo una modifica ricarica con Ctrl+F5.
- **Immagini generate:** il prompt sta in piedi da solo, senza allegati, ed è fatto di tre parti: lo stile comune (wireframe contour), i due colori presi dalla palette del deck, il soggetto e l'azione. Funziona bene con Gemini, ma va bene qualsiasi AI generativa di immagini. Dettaglio in `.claude/rules/slides.md`.

## Flag delle slide e filtro

- Ogni slide ha un commento HTML con i suoi flag, in fondo alla slide: `<!-- tags: all -->`. Il commento non si vede. Ogni nuova slide va creata con `all`.
- Per vedere solo le slide di un deck con un flag: `make serve-tag DECK=nome TAG=flag` (`TAG=all` per tutte). `scripts/deck.py` compone in `.tmp-decks/` (non in git, cancellata all'uscita) una copia del deck per lingua con le sole slide con il flag, e la ricopia a ogni modifica: italiano e inglese si aggiornano da soli.
- Nel sottoinsieme le pagine `#/N` ripartono da 1, quindi l'etichetta in alto e gli intervalli del navigator non corrispondono a quelli della presentazione completa. I flag sono gli stessi nelle due lingue, quindi il filtro tiene le stesse slide.
- Per distribuire un deck: `make export DECK=nome FORMAT=pdf DEST=cartella` (un unico PDF) o `FORMAT=zip` (uno snapshot PNG per pagina, `pag-001.png`, …), con `LINGUA=en` per l'inglese e `PAGINE=1-10` o `PAGINE=1,3,4` per esportare solo alcune pagine; la cartella di destinazione si chiede all'autore ogni volta. Lo script `scripts/export.py` lancia `make build DECK=nome`, serve `site/NOME/` in locale e fotografa ogni pagina a 1280×720 con tutte le transizioni già mostrate, senza frecce né barra di avanzamento (un solo Chrome headless con Playwright, quattro schede in parallelo). Le finestre live restano vuote. Ci vuole meno di un minuto per lingua.
- In basso a sinistra di ogni slide un'etichetta mostra i flag, nella forma `all` (con più flag `all>nome`) (`shared/pagenum.js`, stile `.slidetags` in `theme.css`, come l'etichetta della pagina in alto).
- Il colore dei flag non sta nel commento: si definisce in `shared/theme.css` (`.slidetags .t-all`, comune a tutti i deck) o nel `deck.css` per un flag di un solo deck; ora `all` è in grassetto con il colore del testo (`--text`, il «nero» della palette); il separatore `>`, con più flag, è `--muted`.
- **Regola:** aggiungere un flag obbliga ad aggiungere il suo colore; `tests/test_slide_tags.py` lo verifica.
