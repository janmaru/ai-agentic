# Stato del motore comune

Da aggiornare quando cambia il motore (struttura, script, Makefile, regole e skill comuni). Lo stato di ogni deck è in `decks/NOME/STATO.md`; il modo di lavorare in `docs/NARRAZIONE.md`.

**Ultimo aggiornamento:** 2026-12-12, il progetto ospita più deck.

## Deck

| Deck | Cartella | Note |
|---|---|---|
| Agentic AI | `decks/agentic-ai/` | il deck di default (`DECK ?=` nel `Makefile`); unico con le demo live (`demo/`) |
| Tutto quello che avreste voluto sapere sull'AI | `decks/ai-afraid-to-ask/` | brown bag, domande di debunking; palette propria (`deck.css`, Viola e ottanio); dal 12/12, solo copertina e scaletta nel `README.md` |

## Struttura (dal 12/12)

Prima c'era un solo deck (`slides/slides.md`, `slides-en/slides.md`, `mkslides.yml`, `docs/STATO.md`, `docs/NARRAZIONE.md`); ora ogni deck ha la sua cartella e il motore è comune. File spostati con `git mv`, la storia resta:

- `decks/agentic-ai/`: `it.md` (era `slides/slides.md`), `en.md` (era `slides-en/slides.md`), `img/` (era `slides/img/`), `deck.yml` (il titolo), `STATO.md` e `NARRAZIONE.md` (erano in `docs/`; la parte comune della narrazione è ora in `docs/NARRAZIONE.md`).
- `shared/`: `theme.css`, `lang.js`, `pagenum.js`, `decor.js`, `live.js`, `codecolors.js`, `mkslides.yml` (gli sprite delle decorazioni, prima qui, sono ora del deck: vedi «Decorazioni per deck»).
- `scripts/deck.py` sostituisce `filter_slides.py` e `serve_lang.py`: per ogni lingua compone in `.tmp-decks/` una cartella con `shared/`, `img/` del deck, `deck.css` (vuoto se manca) e il testo con le slide del flag scelto, la tiene allineata ogni secondo mentre serve, e la cancella all'uscita (SIGTERM e SIGHUP diventano un'uscita normale). Unisce `shared/mkslides.yml` e `deck.yml` e sostituisce i `var(--nome)` con i colori del deck. `.tmp-decks/serving` dice quale deck è servito; `scripts/snap.sh` lo stampa.
- Makefile: `DECK ?= agentic-ai`; `make serve`, `serve-tag`, `export` prendono `DECK=`; `make build` genera tutti i deck in `site/NOME/` (inglese in `site/NOME/en/`), o solo `DECK=nome`; nuovo `make new-deck NAME=nome`.
- Export: il file si chiama `NOME-LINGUA.pdf|zip`.
- Palette unica: i colori di Mermaid in `shared/mkslides.yml` sono `var(--bg)`, `var(--accent)`, … e vengono dalle variabili CSS del deck; prima erano scritti due volte (CSS e YAML). Risolti, sono identici a prima.
- Test parametrizzati su tutti i deck (`DECKS` in `tests/conftest.py`); un deck senza navigator salta il controllo degli intervalli.
- Regole: `.claude/rules/slides.md` vale per tutti i deck; le regole di Agentic AI (esempi di sviluppo, `.claude` dalla documentazione ufficiale, finestre live, testo dell'autore con l'elenco delle slide, niente chatbot, colori di generativo/deterministico e jailing/harness, i due colori delle immagini) sono in `.claude/rules/decks/agentic-ai.md`. `slide-check` ha i punti comuni e rimanda alle regole del deck; `slide-reviewer`, `slide-screenshot` e `riprendi` lavorano su un deck per nome.
- Immagini generate: il prompt ha tre parti, lo stile comune, i due colori dalla palette del deck, il soggetto e l'azione; funziona bene con Gemini ma vale per qualsiasi AI generativa di immagini.
- Hook di revisione: il filtro `if` di `settings.json` non bastava (l'hook partiva su ogni comando Bash e, con le slide cambiate, li bloccava tutti); ora lo script controlla da sé che il comando sia un `git commit`. Guarda `decks/*/it.md`, `en.md`, `deck.*`, `img/` e `shared/`, non `STATO.md` e `NARRAZIONE.md`.
- Il vecchio `make serve` lanciato da un'altra sessione il 08/12 (fuori da tmux) è stato fermato: ora gira nella sessione tmux `deck`.
- **Un deck alla volta, cambio automatico (12/12):** `tmux kill-session` non fermava il server (i processi restavano senza terminale, come già il 08/12), e un nuovo `make serve` trovava le porte occupate. Ora `scripts/deck.py serve` registra il suo PID in `.tmp-decks/serve.pid`: un nuovo `make serve DECK=…` ferma il precedente (che cancella la sua cartella) e controlla che :8000, :8001 e :8765 siano libere prima di partire. Il server delle demo (`demo/live_server.py`) lo lancia e lo ferma `deck.py`, non più il `Makefile` (niente più `trap 'kill 0'`).

**README dei deck (12/12):** ogni deck ha un `README.md` con cosa contiene (titolo, formato, scaletta); per un deck nuovo è la bozza da cui si scrivono le slide. `make new-deck` lo crea; quello di Agentic AI è ricavato dall'agenda. Non conta per la revisione delle slide (l'hook guarda solo `it.md`, `en.md`, `deck.*`, `img/` e `shared/`).

**Decorazioni per deck (12/12):** gli sprite (`creature.jpg`, `narvalo.jpg`, `conchiglie.jpg`, `nautili-wireframe.jpg`) sono passati da `shared/img/sprite/` a `decks/agentic-ai/img/sprite/`, e i ritagli da `shared/decor.js` a `decks/agentic-ai/img/sprite/decor.json` (stesso ordine: le decorazioni di Agentic AI sono identiche, verificato con gli screenshot delle pag. 1, 37 e 66). `decor.js` legge `decor.json` all'avvio (plugin con `init` asincrono): senza, il deck non ha decorazioni. `ai-afraid-to-ask` ha le sue, a tema spaziale; per i suoi pezzi d'angolo `cut` accetta anche `tr` e `bl`.

**Decorazioni adattate al contenuto (12/12):** `shared/decor.js` misura il contenuto della slide corrente (rettangoli stretti del testo, immagini, SVG, codice, tabelle, riquadri con bordo, fondo od ombra, fragment compresi) e rimpicciolisce ogni disegno d'angolo quanto basta per restarne a 12 px; sotto il 40% il disegno non compare. Si ricalcola al cambio di slide, al ridimensionamento, al caricamento di font e immagini e dopo 250 ms. Motivo: in `ai-afraid-to-ask` il pianeta della copertina finiva sotto il sottotitolo, e in Agentic AI serviva `no-decor-bottom` a mano. Confronto prima/dopo su Agentic AI (pag. 2, 6, 10, 15, 31, 36, 60, 66, 100): cambiano solo i disegni che toccavano il contenuto (per esempio pag. 6, 15, 36), più piccoli; il resto è uguale.

**Regole di leggibilità (12/12):** in `.claude/rules/slides.md` tre regole nuove per tutti i deck: gerarchia nei diagrammi (l'elemento del messaggio pieno, il contorno neutro), l'informazione chiave non in grigio (classe `key`, nuova in `shared/theme.css`), i fondi `-soft` che si distinguono dai riquadri chiari. Nate sulla pag. 2 di `ai-afraid-to-ask`; Agentic AI non è stato toccato (si applicano alle slide nuove o modificate).

**Sezioni da `data-section` (12/12):** `shared/pagenum.js` legge la sezione anche da `<!-- .slide: data-section="N · Titolo" -->` (valida fino alla slide con `data-section-end`), per i deck senza indice come `ai-afraid-to-ask`; il titolo lungo si taglia con i puntini (32 caratteri); la regola delle copertine «# N. Titolo» ora accetta più di una cifra. Agentic AI invariato.

**Disegno in alto e elementi fissati allo sfondo (12/12):** `shared/decor.js` accetta la classe di slide `no-decor-top` (come `no-decor-bottom`, toglie il disegno in alto a destra; il disegno si estrae comunque, così le decorazioni delle slide dopo non cambiano) e sposta nello sfondo della slide un elemento con la classe `pin-bg` (la posizione la dà il CSS del deck): resta nello stesso punto in ogni pagina, mentre il contenuto si centra in verticale (`position: fixed` non basta: la slide fa da riferimento). Primo uso: la mappa «sei qui» delle ellissi in `ai-afraid-to-ask`, in alto a sinistra (con i disegni in alto a destra rimessi: `no-decor-top` per ora non è usato). Agentic AI invariato.

**Scala dei disegni per deck (12/12):** `decor.json` accetta `"scale"` (es. 0.5 = metà grandezza, in copertina e nelle pagine), letto da `shared/decor.js`; senza, 1: Agentic AI invariato. `ai-afraid-to-ask` usa 0.5 e, nel suo `deck.css`, opacità 0,30 invece dello 0,35 comune.

**Finestra «modello locale» (13/12):** nuovo `shared/gen.js` (plugin `LocalGen` in `shared/mkslides.yml`, stile `.gen*` in `theme.css`): un `<div class="gen">` con `<span class="gen-prompt-src">` (il prompt) e uno o più `<span class="gen-model">` (i modelli, vedi sotto) diventa una finestra come quelle live, ma senza server: un piccolo LLM gira nel browser con Transformers.js 3.8.1 (da jsDelivr, WASM). La risposta compare un token alla volta (chip con pezzo e ID); un clic su un token mostra i cinque candidati più probabili a quel passo, con le percentuali. Scelta deterministica (sempre il token più probabile). Il modello si scarica solo col pulsante «Scarica modello» e resta nella cache del browser: screenshot ed export non lo caricano (nel PDF la finestra è a riposo). Primo uso: `ai-afraid-to-ask`, domanda 5. Non usa `demo/live_server.py` né `claude -p`. Menu dei modelli (13/12, sul modello di AI by Hand): ogni `<span class="gen-model" data-repo data-dtype data-size data-mb data-think>Nome</span>` dentro il `div.gen` è una voce, la prima è quella predefinita; in alto un pulsante col nome apre l'elenco (pallino sul modello attivo, nome, parametri, MB; ↑↓ ↵ Esc). Due pulsanti: «⤓ Scarica modello · N MB» e «▶ Rispondi», grigio finché il modello non è pronto; all'apertura la finestra controlla la cache del browser (`transformers-cache`) e, se il modello c'è già, mostra «✓ Modello pronto». Gli spazi dei token si vedono come ␣, nei chip e nei candidati. Il token speciale di fine risposta ha il chip tratteggiato (`span.end`); se qualcosa va storto, «Rispondi» resta attivo solo se il modello è caricato. Durante il download lo stato conta i MB scaricati sul peso di `data-mb` e i secondi dal clic («Scarico il modello: 120 / 483 MB · 4s»).

**Temperatura nella finestra «modello locale» (13/12):** con `data-temp="0.7"` sul `div.gen` compare una manopola da 0 a 1,5. A 0 sceglie sempre il token più probabile; sopra 0 `gen.js` estrae ogni token a sorte, con le probabilità ricalcolate a quella temperatura, e lo fa proseguire al modello (il controllo dei punteggi di `gen.js` è l'ultimo applicato da Transformers.js; la generazione resta `do_sample: false`). I candidati mostrano le probabilità tra cui si estrae e il token estratto in grassetto; il chip di un token estratto che non era il primo ha il bordo ambra (`span.drawn`). Primo uso: `ai-afraid-to-ask`, domanda 6.

**Budget di ragionamento nella finestra «modello locale» (13/12):** con `data-budget="0,50,150"` (per un modello che ragiona, come Qwen3) compare il selettore «Ragionamento»: a 0 `enable_thinking: false`, sopra 0 il modello ragiona e, raggiunto il budget, `gen.js` forza il token `</think>`; i token del ragionamento hanno lo stile `span.think`. Colori: manopola della temperatura in ambra (`--meta`), selettore del ragionamento in verde (`--ok`).

**Export di alcune pagine (13/12):** `make export … PAGINE=…` (quinto argomento di `scripts/export.py`) sceglie le pagine, numerate come l'URL: `1-10` un intervallo, `1,3,4` pagine singole, anche insieme (`1-3,7`); senza, tutte. Con meno pagine che schede, le schede in più non si aprono. Nota: con una destinazione dal percorso molto lungo Chrome si ferma («Socket path too long»): il profilo sta dentro la destinazione.

## Aperti

- Un deck nuovo usa tutti i plugin di `shared/mkslides.yml`, anche `LiveDemo` (innocuo senza finestre live): per spegnerne uno, `deck.yml` deve riscrivere tutta la lista `plugins`.
- Il server delle demo (`demo/live_server.py`, :8765) parte con ogni `make serve`, anche per un deck senza demo.
- Una modifica a `shared/mkslides.yml` o `deck.yml` richiede di rilanciare `make serve`.
