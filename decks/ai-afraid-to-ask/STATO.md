# Stato del deck «Tutto quello che avreste voluto sapere sull'AI»

Da aggiornare a fine di ogni sessione di lavoro. Cosa contiene: `README.md`; narrazione e criteri: `NARRAZIONE.md`; il motore comune: `docs/STATO.md`.

**2026-12-12:** deck creato con `make new-deck NAME=ai-afraid-to-ask`. Ci sono solo la copertina (titolo in italiano e in inglese, l'asterisco rimanda al sottotitolo) e «Grazie». La scaletta delle 15 domande è in `README.md`, proposta dall'assistente e accettata dall'autore come punto di partenza.

**Decorazioni (12/12):** tema spaziale, generate dall'autore con Gemini dai prompt dell'assistente (stile comune, un colore solo, ricolorate in viola da `decor.js`): `img/sprite/spazio-1.jpg` (astronauta, robot, modulo lunare, razzo a più stadi, caccia stellare, satellite), `spazio-2.jpg` (spada laser, casco, rover lunare, stazione spaziale), `spazio-copertina.jpg` (luna in alto a destra, pianeta con gli anelli in basso a sinistra; la versione più piccola delle tre generate). Ritagli in `img/sprite/decor.json`, calcolati dai pixel e controllati a vista. Per i pezzi della copertina `decor.js` ora accetta anche i tagli `tr` e `bl` (prima solo `tl` e `br`; Agentic AI invariato). In copertina, a grandezza piena, il pianeta finiva sotto il sottotitolo (`decor.js` porta ogni disegno alla stessa area, la grandezza nell'immagine generata non conta): da qui l'adattamento al contenuto di `decor.js` (vedi `docs/STATO.md`), che ora lo rimpicciolisce da solo. La spada laser è stata tolta (12/12, scelta dell'autore): nell'angolo era un bastoncino sottile tagliato dal bordo; il disegno resta in `spazio-2.jpg`, non più ritagliato.

**Palette (12/12):** scelta dall'autore tra tre proposte la «Viola e ottanio» (`deck.css`): testo #2E1065, accento #7C3AED, secondo colore #0E7490, grigio #5B5470; contrasti sul bianco da 4,8 a 15,2. Viola = il mito, ottanio = il meccanismo reale, anche nelle immagini generate (regole in `.claude/rules/decks/ai-afraid-to-ask.md`). Scartate «Petrolio e ambra» e «Inchiostro e lampone». Verificato che `shared/theme.css` e gli script non hanno colori a mano fuori dalla palette (solo i colori da IDE del codice).

**Durata e pubblico (12/12):** 2 ore; sviluppatori senior visti come consulenti; obiettivo il debunking (vedi `NARRAZIONE.md`). Nessun vincolo sul numero di domande e di slide per domanda.

**Domanda 1, pag. 2-6 (12/12):** «In che lingua pensa un LLM?» / «What language does an LLM think in?», bozza dell'assistente, da rivedere con l'autore. Il formato in quattro passi (il mito, il meccanismo, le ricerche, «Per approfondire» con le fonti) è approvato dall'autore come struttura minima di ogni domanda (regola del deck). Approvata anche la precisazione: l'addestramento è uno solo, su testi di molte lingue.
- Pag. 2: la domanda e il mito «pensa in inglese, poi traduce», flusso a passi (`pipe`) con i passi del mito in viola (`pipe-step belief`).
- Pag. 3 «Nessun passo di traduzione»: la stessa risposta in italiano e in inglese token per token con gli ID (`o200k_base`): ` in`, ` Python` e `.` hanno lo stesso ID nelle due lingue (un solo vocabolario).
- Pag. 4 «L'italiano costa di più?»: «Scrivi una funzione che calcola la media.» con GPT-2 (15 token), o200k (10) e l'inglese (8); su 4 frasi d'esempio l'italiano costa in più il 47% con GPT-2, il 30% con cl100k, il 15% con o200k (misurato con `tiktoken`: italiano 50, 43, 38 token; inglese 34, 33, 33).
- Pag. 5 «Dentro il modello»: ingresso per lingua → concetto condiviso (ottanio, `pipe-step mech`) → uscita per lingua, con l'esempio di Anthropic (il contrario di «piccolo» in più lingue).
- Pag. 6 «Per approfondire», sottotitolo «Non traduce, ma l'inglese pesa.»: Anthropic, «Tracing the thoughts of a large language model» (2025); Wendler et al., «Do Llamas Work in English?» (ACL 2024); Touvron et al., «Llama 2» (2023), circa il 90% dei dati in inglese.
- Nel `deck.css`: `pipe-step.belief` (non `.myth`, già usata dal tema comune) / `.mech` e `tok-chips.mech` (le classi comuni usano l'accento, che qui è il mito), `card.solo.tok-cmp` (più chip in una riga) e `.cost`.
- Precisazione rispetto alla bozza iniziale: l'addestramento non si fa «per ogni lingua»; è uno solo, su testi di molte lingue insieme.

## Aperti

- Raffinare la scaletta con l'autore, poi scrivere le slide una domanda alla volta.
