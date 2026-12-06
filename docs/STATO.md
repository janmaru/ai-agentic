# Stato del deck

Da aggiornare a fine di ogni sessione di lavoro. Narrazione e criteri: `docs/NARRAZIONE.md`.

**Ultimo aggiornamento:** 2026-12-02, deck reso bilingue (infrastruttura, vedi «Bilingue»); l'ultimo lavoro sul contenuto è del 2026-11-30 sera, commit `24fc6fa` (160 slide): sezione 2 «Governance» ampliata con le slide sulla documentazione, la sincronizzazione, rules e skill, `.claude` reale (`#/30`-`#/65`), poi `75984bb` (intervalli di sezione allineati e test) e `0fc062a` (evidenziazione su DevOps, etichetta legAIcy).

**2026-12-06:** ordine delle sezioni cambiato in entrambe le lingue: 1 Che cos'è, 2 Come funziona (prima era la 4, spostata in blocco), 3 Governance (prima 2), 4 Le trappole (prima 3). Motivo: la governance non si spiega prima di aver spiegato come funziona un agente. Il contenuto della sezione 4 (comprese «Da dove iniziare» e la citazione finale, ora a fine «Come funziona») si rivede più avanti. Gli indici della mappa qui sotto sono quelli di prima dello spostamento: le slide di «Come funziona» ora sono a `#/30`-`#/67`, quelle di «Governance» a `#/68`-`#/139` (vecchio indice + 38), quelle delle Trappole a `#/140`-`#/159`. «Chi sono» spostata prima del navigator: ora `#/1` «Chi sono», `#/2` «Di che cosa parleremo», ora lista numerata pulita (classe `path agenda` in `theme.css`: stesso navigator, senza riquadri, numeri «01»-«04» arancioni, titolo nel colore del testo, pagine grigie a destra, linea grigia sottile tra le voci); le copertine di sezione tengono il navigator orizzontale. La copertina «1. Che cos'è un agente?» è stata spostata a `#/3`, prima di «L'agente primo» (`#/4`, pag. 5; era «Il prompt e la creazione»: l'agente primo, come il motore primo, non il «primo agente»; in inglese «The prime agent»). Pag. 6 «Il prompt: claude -p» (`#/5`): nella finestra live i token nello stesso riquadro del prompt (mentre si scrive) e di ogni risposta, separati da una linea, chip blu (pezzi e ID di `tiktoken` `o200k_base` come esempio; nessuna chiamata alle API di Anthropic, le demo usano solo `claude -p`). Regola in `.claude/rules/demo.md`. Pag. 7 «Black box»: stesso disegno di prima (scatola scura con tre spinotti sotto), ma sugli spinotti al posto di «Interfaccia, Contratto, Funzionalità» (ridondanti) ci sono i metodi pubblici reali `claude -p`, `--tools`, `--continue`, con la didascalia «interfaccia pubblica» (`.seg-caption`); intorno alla scatola un layer sottile arancione staccato da un filo bianco (l'interfaccia che la ricopre; in blu non si distingueva dalla scatola) a cui si agganciano gli spinotti, arancioni anche loro. Eccezione voluta al blu della CLI deterministica. Nuova pag. 8 «Il sillogismo» / «The syllogism» (l'agente è una black box: chiunque può usarla; un prompt può generare codice; ∴ (arancione; l'autore lo legge «dunque») chiunque può fare il software engineer: il termine cambia tra premesse e conclusione, fallacia dei quattro termini); la battuta è la slide dopo, e lì (pag. 9, Ratatouille) al clic compare sopra l'immagine del topo cuoco il timbro postale arancione in SVG (doppio cerchio, «MITO» / «MYTH» al centro, «SMENTITO» / «DEBUNKED» sull'anello, righe d'annullo, effetto inchiostro) come fragment `custom` con animazione «timbrata» (classi `myth-*`, `st-*`; immagine e timbro nel contenitore `myth-pic`). Prima il timbro stava sulla pag. 8 e diceva «FALLACIA LOGICA» / «LOGICAL FALLACY»: spostato e cambiato perché «fallacia logica» in italiano suona desueto. Nuova pag. 11 «Affidabilità» / «Reliability»: la definizione «produrre risultati corretti e coerenti» (ripresa dalla scheda del ponte) con tre bersagli disegnati: cinque fasce alternate grigio chiaro/bianco con le proporzioni di un bersaglio da tiro vero (senza il 6: il cerchio centrale è il 5, r 110/89/69/47/32); colpi sparsi in modo irregolare dentro il 5 (corretti, non coerenti: ogni volta un risultato valido ma diverso), gruppetto fuori centro (coerenti, non corretti), colpi sullo stesso punto al centro con un piccolo margine («affidabile», solo la scritta e i colpi in arancione, senza cerchio intorno). Una versione con il cerchio centrale pieno e la legenda è stata scartata (sembravano biscotti). La prima versione usava il disegno di accuratezza e precisione della metrologia, dove i colpi sparsi sono giusti solo in media: scartata perché «corretti» vale per ogni singolo risultato; SVG `tg-*`. Pag. 10 ora «È affidabile?» / «Is it reliable?» (la domanda; la X risponde, la pag. 11 definisce): stesso bordino arancione dell'interfaccia intorno all'agente, senza spinotti né etichette (classe `iface`, condivisa con la pag. 7). Nuova pag. 13 «Controllo del rischio» / «Risk control» (06/12): sotto il titolo la domanda «Se il sistema è inaffidabile, come affronto i rischi?»; matrice del rischio 3×3 in SVG (probabilità in orizzontale, impatto in verticale, caselle dal grigio all'arancione, classi `rm-*`), il rischio nella casella alta e probabile con due frecce tratteggiate: «← prevenire / meno probabile», «↓ mitigare / meno danni». Il controllo è gestione del rischio; la governance, più ampia, viene dopo e lo contiene. Intervalli invariati (4-32, 33-70, 71-142, 143-162): la nuova 13 è entrata e il codice `match controllo && governance` è uscito. Nuovo ordine del filo rischio → governance: 13 controllo del rischio, 14 «Chi controlla il controllore?» / «Who watches the watchmen?» (prima «Il controllo stesso può essere inaffidabile»; solo titolo e immagine, il testo sotto ripeteva il titolo; classe `turtles`; immagine `img/tartarughe.jpg` rifatta: il globo terrestre in blu sul guscio di una tartaruga, sotto la torre di tartarughe che sfuma, la storiella «turtles all the way down»), 15 «Governance»: solo il titolo e il NIST AI Risk Management Framework (AI RMF 1.0, gennaio 2023: asterisco sul titolo e nota leggibile sotto il disegno, per ricordare la fonte se la chiedono) in SVG (classi `nist-*`): Map (mappare i rischi), Measure (controllo, in arancione come la matrice della 13), Manage (prevenire, mitigare) in fila, che poggiano sulla fascia Govern (politiche, ruoli, responsabilità, processi), la funzione trasversale. Il controllo è una funzione operativa, la governance le attraversa tutte. Scartato anche un cerchio con il controllo al centro e quattro voci simmetriche (affermava una centralità senza fonte, sembrava un CD). Scartate una riga di definizione sotto il titolo (la slide va parlata) e una prima versione a riquadri grigi in fila (troppo piatta, sembrava una tastiera). Sostituisce le tre card con immagine affidabilità/controllo/governance (le immagini `affidabilita.jpg`, `controllo.jpg`, `governance.jpg` restano in `img/`, non più usate), 16 «La governance» / «Governance»: due cartelli stradali, con le parole chiave in grassetto (affidabile, governabile), su un palo metallico (cappuccio, ombra alla base, fascette; classi `post`, `sign`): sopra, quasi dritto, bianco con filetto grigio, «Non rende un sistema affidabile.»; sotto, ruotato di 15° e sovrapposto in parte al primo, arancione con filetto bianco, «Rende governabile il rischio dell'inaffidabilità.»; dietro, tenue, l'immagine `img/campagna.jpg` (strada bianca con i solchi delle ruote e l'erba ai bordi che serpeggia tra le colline toscane con i cipressi, generata con Gemini; classe `scene`); il palo, alto, è piantato sul bordo destro della strada. Niente «non è questo ma quell'altro» (il «ma» tolto, due frasi; «derivante dalla inaffidabilità del modello» accorciato in «dell'inaffidabilità», approvato dall'autore). Scartati un'epigrafe verticale con le parole chiave in maiuscolo, la prima barrata (poco chiara, troppi colori), un paesaggio disegnato in SVG (la strada sembrava un tappeto) e cartelli verticali (coprivano il palo); 17 «E quindi?» (slitta). Il codice `match controllo && governance` → `usaAI ()` è stato tolto (classe `bigcode` e il suo CSS): dopo il controllo del rischio, la governance NIST e i cartelli non serviva più. Da rivedere una per una dalla 14. Pag. 9 (Ratatouille): titolo inglese «Everyone can code» (scelta dell'autore; l'italiano resta «Chiunque può scrivere codice»). Una prima versione con una fascia «Interfaccia pubblica» dentro la scatola è stata scartata dall'autore: troppo carica. Finestra live resa robusta (06/12): una continuazione con `--resume` a volte resta muta (2 volte su 3 nelle prove, mai fuori dal server nelle prove a mano; causa non trovata); ora dopo 90 s di silenzio Claude viene fermato, un ping SSE ogni 5 s libera la demo se la pagina si chiude, e la finestra mostra i secondi trascorsi. Da fare: la parte sulla conversazione continua (`--continue`), saltata per ora. Copertina: sottotitolo «Un anno di sviluppo senza scrivere codice» / «One year of coding without writing code».

## Bilingue (italiano e inglese)

Sorgenti: `slides/slides.md` (italiano) e `slides-en/slides.md` (inglese), stesse slide nelle stesse posizioni (gli indici `#/N` sotto valgono per entrambe), stessi flag; immagini, stile e script sono solo in `slides/`. Selettore IT | EN in alto a destra (`slides/lang.js`, testi di `pagenum.js` per lingua). In sviluppo: italiano su :8000, inglese su :8001 (`scripts/serve_lang.py`, copia in `.tmp-slides-en`); nella build `site/` e `site/en/`. Test: `tests/test_bilingual.py` (struttura), più i test su intervalli, flag e build estesi alle due lingue.

L'inglese è una traduzione dell'assistente, non ancora rivista con l'autore. Gli estratti di file reali restano in italiano; i prompt delle finestre live sono tradotti, i dati delle demo no.

Traduzione: tutto il deck (intro, sezioni 1-4 e «Thank you»), tradotto il 2026-12-02 con uno strumento esterno al repo che estrae le stringhe, le traduce e le rimette al loro posto controllando che i tag HTML restino uguali; il markup di SVG e HTML è quindi identico. Scelte da riguardare con l'autore:
- restano in italiano gli estratti di file reali: il `CLAUDE.md` di Index (`#/60`-`#/61`), la skill `azdo` (`#/69`), gli estratti di `azdo.py` e i codici di uscita (`#/70`-`#/73`), e il letterale di esenzione `Docs: non necessario — <motivo>` (`#/52`), letto da `docs-check.py`;
- nell'esempio dei metadata (`#/46`) le chiavi del frontmatter sono tradotte (`source`, `date`, `author`, `type`, `entities`, `status`), come le etichette del disegno;
- restano come sono i nomi di file, cartelle e identificatori di codice (`docs/analisi-tecnica/`, `coda-comandi.md`, `CalcolaGiacenza`, `.claude/rules/architettura.md`), i token italiani nell'esempio «Prompt IT» (`#/125`) e «Rossi» nel prompt della demo 2;
- «US» resta «US» (user story) nelle sigle e nelle etichette, «user story» nei testi;
- esempi adattati all'inglese: «Il gatto dorme sul …» → «The cat sleeps on the …» (couch, bed, roof), «Prima del rilascio esegui i …» → «Before the release, run the …» (tests), la parola di esempio «smartworkando» → «smartworkable» (13 lettere, tre pezzi), i decimali della rete (`#/23`) con il punto;
- i prompt delle finestre live (`#/4`, `#/62`, `#/76`-`#/78`, `#/86`, `#/96`, `#/97`, `#/99`) sono in inglese: la demo 7 chiede di rispondere in inglese; i dati delle demo 2 e 3 restano in italiano.
Rivista da `slide-reviewer` solo su un campione (indici 1, 2, 10, 23, 46, 52, 53, 66, 67, 87, 108, 111, 117, 125, 126, 128), non sull'intero deck; non rivista con l'autore. Difetto già presente e identico nelle due lingue: in `#/67` il riquadro «Related Work» esce dal bordo inferiore (da riverificare con Opera: gli screenshot di Edge possono differire).

## Mappa delle slide (indici da 0, come erano gli URL fino al 06/12: oggi URL ed etichetta sono N + 1)

Dal 06/12 l'URL conta da 1 (`hashOneBasedIndex`): `#/6` è la pag. 6. I numeri `#/N` scritti in questo file prima di allora, comprese le note del 06/12, sono indici da 0: la pagina è N + 1.

| # | Slide |
|---|-------|
| 1 | Di che cosa parleremo (navigator) |
| 2 | Chi sono (titolo; passaporto aperto come sfondo, `img/passaporto.jpg`; foto `img/mauro.jpg` nel riquadro, inclinato, con timbro rotondo «</>» all'angolo; «Mauro Ghiani», «Senior Software Developer», «Blexin» sulle tre righe; sotto, in corsivo grigio, «I used to write code. / Now I read context.») |
| 3 | Copertina «1. Che cos'è un agente?» |
| 4 | Black box (prompt → Agente (Claude Code) → `<code>`; sotto l'Agente tre segmenti con un punto, Interfaccia, Contratto, Funzionalità) |
| 5 | Affidabilità («crea sito ecommerce come amazon» → Agente (Claude Code) → mini mockup SVG di un sito ecommerce; al clic una X arancione lo barra, fragment) |
| 6 | Controllo && Governance («diventano condizioni necessarie per usare l'AI.») |
| 7 | (senza titolo) riquadri con immagine, tag e descrizione: Affidabilità (ponte), distanziato | Controllo (lente) ⇒ Governance (fiume con chiusa), entrambi con bordo arancione spesso (`built thick`) e freccia arancione spessa alta quanto il riquadro di Controllo; immagini `img/affidabilita.jpg`, `controllo.jpg`, `governance.jpg` |
| 8 | Il controllo stesso può essere inaffidabile (testo a sinistra: «Dobbiamo chiederci chi verifica il verificatore», regressione infinita; a destra immagine `img/tartarughe.jpg`, turtles all the way down) |
| 9 | La governance («Non rende un sistema affidabile ma rende governabile il rischio derivante dalla inaffidabilità del modello.») |
| 10 | E quindi? («Per realizzare la governance dobbiamo capire lo stato interno della black box, va aperta.»; sotto l'immagine `img/slitta.jpg`: cani da slitta con una slitta che porta un cubo chiuso da cinghie) |
| 11 | Deterministico e stocastico (interno nascosto, due caselle colorate) |
| 12 | Sistemi deterministici |
| 13 | Casuale (dado e carte; etichetta «Casuale, probabilistico, stocastico» in basso a sinistra) |
| 14 | Probabilistico (istogramma 1/6 per faccia del dado) |
| 15 | Stocastico (ventaglio di traiettorie nel tempo) |
| 16 | Stocastico (moneta con profilo, griglia di 90 lanci, 39% empirica) |
| 17 | Sistemi stocastici (ML, deep learning, LLM: testi e testo atteso → rete neurale → modello) |
| 18 | Imparare è un ciclo (grafo di strati, errore rispetto al token atteso, pesi corretti) |
| 19 | Il token successivo (uso del modello: probabilità e token estratto) |
| 20 | Una rete e i suoi pesi (SVG: ingressi, nodi nascosti, uscite, pesi sulle frecce) |
| 21 | Discesa del gradiente (SVG: curva dell'errore, pallina a passi; `peso = peso - passo * pendenza`) |
| 22 | Che cos'è Claude Code? (schema completo) |
| 23 | La definizione (tag LLM arancione, Strumenti blu, Ciclo a due colori; osservabilità parziale) |
| 24 | Il genio della lampada (Jailing blu, Harness arancione) |
| 25 | Il genio della gabbia |
| 29 | Copertina «2. Governance» |
| 30-33 | DoC («Document as Code»); «Creare la documentazione dal codice» (albero .NET con `README.md` e `docs/` mancanti); Git flow (develop evidenziato, diagramma SVG `gf-*`); branch `semantic-migration` da develop |
| 34-36 | Copertina Skill (titolo metà arancione, metà blu); voce di vocabolario «skill»; Che cos'è una skill |
| 37-40 | Skill global (percorsi per OS); «Global is evil» (oni, `img/oni.jpg`); «Soluzione nella repository» (develop, `semantic-migration`, `agent-migration`, `reconcile` in grigio-blu); la skill `doc-scanner` (SKILL.md) |
| 41-43 | Documentazione tecnica e funzionale (+ glossario, tre schede); «Il risultato: README e docs/»; «AI aware project» (albero .NET con `docs/` completo) |
| 44-46 | Embeddings (disegno chunk → embedding, `emb-*`; «Claude non li utilizza»); PageIndex (albero d'inverno, `img/albero.jpg`); Metadata Augmentation (flusso: raccolta, metadata, integrazione, QA, indici + esempio di frontmatter, `md-*`) |
| 47-49 | Sorgenti di verità (codice, `img/sorgente-codice.jpg`); Sorgenti di verità (docs, `img/sorgente-docs.jpg`, «sincronizzare»); Sincronizzazione (`img/convergenze.jpg`) |
| 50-52 | «Sincretismo» (documento sopra, codice sotto: si tiene allineato / non si duplica); «Codice e documento nello stesso commit» (commit ✓ e ✗); «Chi controlla» (quattro punti → `docs-check.py` → passa / bloccato, esenzione `Docs: non necessario`) |
| 53-54 | «Skill e rules» (limite contro capacità); «Rules» (albero di `.claude/rules/` con i 9 file scelti dall'autore e il modo in cui si caricano) |
| 55-58 | «Merge su develop e rebase dei branch aperti»; «Migrazione completata» (solo titolo); «Come si lavora a regime?» (solo titolo); «agent-migration» (rebase da develop) |
| 59-63 | «Contesto = CLAUDE.md»; due slide con il vero `CLAUDE.md` di Rytmo.Index; «Tieni la configurazione essenziale»; «Una cartella .claude reale» (Index, con `settings.local.json` barrato) |
| 64-65 | «Sharing is caring» (team di dev, `img/team.jpg`); «E la gestione della vita del software?» (solo titolo) |
| 66-75 | Il prompt e la skill azdo: board Azure DevOps, user story, flusso azdo, … «Python: un errore che istruisce», «Feedback continuo» |
| 76-99 | Il resto della sezione 2: prompt tips, sotto-agenti, permessi e hook, demo dal vivo (`#/95` copertina, `#/96`-`#/99`) |
| 100 | «Commenti senza numeri di US» (in fondo alla sezione 2) |
| 149-150 | Anatomia di un agente, Il ciclo: pensa, agisce, osserva (spostate qui dalla sezione 1) |
| 101 / 121 / 159 | Copertina sezione 3, copertina sezione 4, «Grazie» |
| 88 | Jailing e harness |

Dopo il 28/11 gli indici sono cambiati molto: per un indice preciso conta sempre lo screenshot. Per un indice preciso: `scripts/snap.sh N` e guardare lo screenshot (indice = separatori `---` con riga vuota sopra e sotto che precedono la slide).

## Come è fatto il numero di pagina

Etichetta in alto a sinistra con sezione e pagina (`slides/pagenum.js`, plugin `PageNum` in `mkslides.yml`). Numerazione unica da 1 (pagina = indice dell'URL + 1): copertina, «Chi sono» e agenda mostrano solo «pag. 1»-«pag. 3»; le slide di sezione «1 · Che cos'è un agente? · pag. 4»; l'ultima «pag. 161». Il vecchio contatore in basso a destra è spento.

Gli intervalli di pagine sotto le voci del navigator e delle cinque copertine di sezione sono scritti a mano: in pagine (da 1): sezione 1 «Che cos'è»: 4-32, 2 «Come funziona»: 33-70, 3 «Governance»: 71-142, 4 «Le trappole»: 143-162. Si aggiornano a ogni commit (regola in `.claude/rules/slides.md`). Vanno aggiornati se cambia il numero delle slide.

## Rivisto e da rivedere

- Rivisto con l'autore: dalla copertina fino alla `#/65` (sezione documentazione, RAG, rules, CLAUDE.md e `.claude`).
- Da rivedere insieme: dalla `#/66` (board Azure DevOps) in poi.

## Aperti

- Su questa macchina Windows non c'è `make` e la `.venv` ha `Scripts` invece di `bin`: i target del Makefile si lanciano a mano (`.venv\Scripts\python.exe -m pytest -q tests`, `.venv\Scripts\python.exe scripts\serve_lang.py en 8001`, `.venv\Scripts\python.exe -m mkslides serve slides`). `scripts/snap.sh` usa Opera da snap: con `OPERA=` si può puntare a Edge o Chrome.
- `#/56` «Migrazione completata», `#/57` «Come si lavora a regime?» e `#/65` «E la gestione della vita del software?»: solo il titolo, il contenuto lo scrive l'autore.
- Titolo in inglese in `#/46` «Metadata Augmentation: Enriching Context».
- `#/60`-`#/61`: il `CLAUDE.md` di Index è a carattere piccolo (classe `md-long`); `#/63` usa il rosso `--mark` per `settings.local.json` barrato (fuori dall'uso previsto del colore).
- Nell'immagine `team.jpg` un portatile ha un simbolo che somiglia al logo Apple.
- Il revisore del 30/11 ha segnalato: `#/41` e `#/45` oltre le ~40 parole, `#/49` immagine con pannello blu-ardesia fuori palette e testo inglese illeggibile (generato da Gemini).
- Immagini di Gemini con scritte inventate (`sorgente-codice`, `sorgente-docs`, `convergenze`): da ritagliare o rigenerare se disturbano.
- Il nome della skill globale `doc-scanner` e del branch `reconcile` sono scelti da me, non dall'autore.

- `#/9` «Da dove nasce l'inaffidabilità» (SVG `ur-*`: il prompt «crea sito ecommerce come amazon» con due caselle «?»; «come amazon» → Linguaggio naturale, le caselle → Specifiche, il prompt intero → Modello in arancione con tre barre di probabilità; percentuali inventate) è nuova, dopo «Affidabilità»: da rivedere con l'autore.
- Le slide 13 e 14 (rete con pesi, discesa del gradiente) sono nuove e non ancora riviste con l'autore; i pesi sulla rete sono esempi inventati.
- «(o al massimo 3 tentativi)» nella slide dell'errore che istruisce: `azdo.py` non ha retry.
- Nota «la decide chi pianifica» sulla Priority.
- Controlli di `pr-ready` fuori dal flusso azdo.
- Anatomia di un agente vs overview; sezione 2 lunga; sezione 4 mista; sforature in Tokenizer e MCP.
- Commenti in `slides/theme.css` con indici vecchi.
- Il genio e la lampada: le due slide ripetono la stessa riga sotto lo schema.
- «Prevedere il token successivo» nella sezione 2 e la nuova «Il token successivo» (`#/19`) dicono cose vicine: decidere se unirle.

## Come riprendere

`make serve` gira nella sessione tmux `deck` sulla VM (slide su :8000 italiano e :8001 inglese, demo live su :8765): `tmux attach -t deck` per vederne l'output, `tmux kill-session -t deck` per fermarlo. Non si lancia in background dal tool Bash di Claude Code, che lo chiude dopo al massimo 2 ore. Dal PC si vede con il tunnel SSH: `ssh -o ServerAliveInterval=60 -L 8000:localhost:8000 -L 8001:localhost:8001 -L 8765:localhost:8765 azureuser@<VM>`. Poi `git log --oneline -5` e questo file. La skill `riprendi` fa questi passi.
