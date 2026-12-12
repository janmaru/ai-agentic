# Narrazione e criteri del deck

Contesto che non si ricava dal codice. Lo stato corrente (a che punto siamo, cosa è aperto) è in `docs/STATO.md`.

## Pubblico e obiettivo

Il pubblico è fatto di **sviluppatori**: vogliono leggere codice vero e capire. Obiettivo (dalla copertina): capire cos'è un agente, come funziona dentro, quali trappole ha, vederne uno dal vivo.

Quattro sezioni, in quest'ordine: 1 Che cos'è un agente, 2 Come funziona, 3 Governance, 4 Le trappole. Prima si spiega come funziona, poi come lo si governa: la governance non si capisce senza sapere come funziona un agente. Si parte dall'agente (Claude, GPT), non dall'LLM.

## Idea centrale: il genio e la gabbia

La parte deterministica sostiene il mondo stocastico dell'agente. Non lo imprigiona.

Le due pagine del genio («Il genio della lampada», «Il genio della gabbia», con la fascia «Metafora») aprono la sezione 3 Governance, subito dopo la copertina: introducono jailing, harness e la governance in generale, che servono da lì in poi (la sezione 2 non li usa). Subito dopo, «Agency, harness, jailing» li distingue dall'agency (la capacità di agire, introdotta in sezione 1 con «Senza agency» e «Con agency»): l'agency dice che l'agente può agire, harness e jailing come e fino a dove.

- **Genio** = il modello (nuvola stocastica). **Gabbia** o **lampada** = i mezzi deterministici.
- **Jailing** (blu): la parte deterministica, cioè CLI, script, librerie, permessi, hook.
- **Harness** (arancione): ciò che governa il modello, cioè `CLAUDE.md`, regole, skill, testo letto da Claude. È in `.claude/` e include anche testo non deterministico.
- Il jailing da solo non basta: bisogna lavorare anche sul genio per contenerlo.
- Una **skill** impiega entrambi (testo per Claude più script): si mostra con entrambi i colori, mai con uno solo.
- «Gabbia» in senso lato è più ampio di «harness». Nelle slide il termine inglese è **jailing**.
- Un'immagine, non un diagramma, quando il concetto è una metafora (il genio è un'immagine generata, `slides/img/`).

Esempio reale di riferimento: la skill `azdo` con lo script `azdo.py`. I dati del cliente non vanno mai nelle slide.

## Come si lavora sulle slide

- **Fai solo quello che è scritto.** Niente modifiche, offerte o opzioni in più. Se una frase è ambigua, una sola domanda corta.
- **Leggi per intero i file forniti** prima di costruire sopra; non inventare flussi o esempi.
- **Il testo dell'autore resta alla lettera** (slide derivate dal deck di formazione https://github.com/mauroghiani-blx/Formazione-Sistemya). Le slide nuove sono dell'assistente.
- **Esempi anonimi:** niente nomi di cliente, organizzazione, progetto, ID reali (repo pubblico).
- **Coerenza grafica:** prima di inventare una soluzione grafica, riguarda le slide già fatte e riusa; se la cambi, cambiala ovunque. Regole di stile e colore in `.claude/rules/slides.md`.
- **Termini in inglese dove sono d'uso** (black box, jailing, harness, prompt, token).
- **Bilingue (italiano e inglese).** Ogni slide esiste in due file con la stessa posizione e gli stessi flag: `slides/slides.md` (italiano, testo dell'autore) e `slides-en/slides.md` (inglese, traduzione dell'assistente, fedele e senza aggiunte). Immagini, stile e script sono condivisi, cambia solo il testo. Il selettore IT | EN è in alto a destra (`slides/lang.js`; al centro copriva i titoli delle slide dense) e porta alla stessa slide nell'altra lingua: in sviluppo italiano su :8000 e inglese su :8001, nella build `site/` e `site/en/`. `tests/test_bilingual.py` controlla la struttura (numero di slide, flag, copertine, immagini, finestre live, fragment), non la traduzione. Gli estratti di file reali (il `CLAUDE.md` di Index, `SKILL.md`, commenti nel codice) restano in italiano anche nel deck inglese; i prompt delle finestre live si traducono, i dati delle demo (`demo/store`, `demo/workspace`) restano in italiano. Regola in `.claude/rules/slides.md`.
- **Comandi `claude` e prompt in slide** sono finestre live (`data-demo`); i comandi di Claude Code si verificano sulla documentazione ufficiale prima di metterli.
- **Dopo ogni modifica** si guarda lo screenshot (`scripts/snap.sh N`). Prima di ogni commit: `slide-reviewer`, `make test`, `make build`. La revisione e i suoi screenshot riguardano solo le slide modificate, in entrambe le lingue: non quelle solo spostate né quelle in cui cambia solo l'intervallo di pagine (regola in `.claude/agents/slide-reviewer.md`).
- **Docs sempre aggiornati:** ogni modifica rilevante o strutturale aggiorna `docs/` (e `.claude/rules/` se è una regola) nello stesso commit, non a fine sessione.
- **Transizioni:** si fanno con `class="fragment"` (come, con esempio e verifica, in `.claude/rules/slides.md`); si usano solo quando chieste. Dopo una modifica ricarica con Ctrl+F5.
- **Immagini:** i prompt per Gemini devono stare in piedi da soli, senza allegati.
- **Stile delle immagini generate:** rete di linee sottili (wireframe contour), rosso mattone per le figure e il genio, blu notte per gli oggetti rigidi (gabbia, lampada), sfondo bianco, 4:3. Dettaglio in `.claude/rules/slides.md`.

## Flag delle slide e filtro

- Ogni slide ha un commento HTML con i suoi flag, in fondo alla slide: `<!-- tags: all -->`. Il commento non si vede. Ogni nuova slide va creata con `all`.
- Flag in uso: solo `all` (tutte le slide); `internal` è stato tolto l'11/12. Altri flag verranno definiti dall'autore.
- Per vedere solo le slide con un flag: `make serve-tag TAG=nome` (`TAG=all` per tutte). Lo script `scripts/filter_slides.py` copia `slides/` in `.tmp-slides/` (non in git) tenendo le slide con il flag.
- Nel sottoinsieme le pagine `#/N` ripartono da 1, quindi l'etichetta in alto e gli intervalli del navigator non corrispondono a quelli della presentazione completa. Dopo una modifica a `slides/slides.md` bisogna rilanciare `make serve-tag`; l'inglese (:8001) si ricopia da solo a ogni modifica di `slides-en/slides.md` e di `slides/`. I flag sono gli stessi nelle due lingue, quindi il filtro tiene le stesse slide.
- Per distribuire il deck: `make export FORMAT=pdf DEST=cartella` (un unico PDF) o `FORMAT=zip` (uno snapshot PNG per pagina, `pag-001.png`, …), con `LINGUA=en` per l'inglese; la cartella di destinazione si chiede all'autore ogni volta. Lo script `scripts/export.py` lancia `make build`, serve `site/` in locale e fotografa ogni pagina a 1280×720 con tutte le transizioni già mostrate, senza frecce né barra di avanzamento (un solo Chrome headless con Playwright, quattro schede in parallelo). Le finestre live restano vuote. Ci vuole meno di un minuto per lingua.
- In basso a sinistra di ogni slide un'etichetta mostra i flag, nella forma `all` (con più flag `all>nome`) (`slides/pagenum.js`, stile `.slidetags` in `theme.css`, come l'etichetta della pagina in alto).
- Il colore dei flag è globale, non sta nel commento: si cambia in `slides/theme.css` (`.slidetags .t-all`); ora `all` è in grassetto con il colore del testo (`--text`, il «nero» della palette); il separatore `>`, con più flag, è `--muted`.
- **Regola:** aggiungere un flag obbliga ad aggiungere il suo colore in `theme.css`; `tests/test_slide_tags.py` lo verifica.
