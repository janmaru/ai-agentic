# Stato del deck «Tutto quello che avreste voluto sapere sull'AI»

Da aggiornare a fine di ogni sessione di lavoro. Cosa contiene: `README.md`; narrazione e criteri: `NARRAZIONE.md`; il motore comune: `docs/STATO.md`.

**2026-12-12:** deck creato con `make new-deck NAME=ai-afraid-to-ask`. Ci sono solo la copertina (titolo in italiano e in inglese, l'asterisco rimanda al sottotitolo) e «Grazie». La scaletta delle 15 domande è in `README.md`, proposta dall'assistente e accettata dall'autore come punto di partenza.

**Decorazioni (12/12):** tema spaziale, generate dall'autore con Gemini dai prompt dell'assistente (stile comune, un colore solo, ricolorate in viola da `decor.js`): `img/sprite/spazio-1.jpg` (astronauta, robot, modulo lunare, razzo a più stadi, caccia stellare, satellite), `spazio-2.jpg` (spada laser, casco, rover lunare, stazione spaziale), `spazio-copertina.jpg` (luna in alto a destra, pianeta con gli anelli in basso a sinistra; la versione più piccola delle tre generate). Ritagli in `img/sprite/decor.json`, calcolati dai pixel e controllati a vista. Per i pezzi della copertina `decor.js` ora accetta anche i tagli `tr` e `bl` (prima solo `tl` e `br`; Agentic AI invariato). In copertina, a grandezza piena, il pianeta finiva sotto il sottotitolo (`decor.js` porta ogni disegno alla stessa area, la grandezza nell'immagine generata non conta): da qui l'adattamento al contenuto di `decor.js` (vedi `docs/STATO.md`), che ora lo rimpicciolisce da solo. Da valutare con più slide: la spada laser, molto lunga e sottile.

**Palette (12/12):** scelta dall'autore tra tre proposte la «Viola e ottanio» (`deck.css`): testo #2E1065, accento #7C3AED, secondo colore #0E7490, grigio #5B5470; contrasti sul bianco da 4,8 a 15,2. Viola = il mito, ottanio = il meccanismo reale, anche nelle immagini generate (regole in `.claude/rules/decks/ai-afraid-to-ask.md`). Scartate «Petrolio e ambra» e «Inchiostro e lampone». Verificato che `shared/theme.css` e gli script non hanno colori a mano fuori dalla palette (solo i colori da IDE del codice).

**Durata e pubblico (12/12):** 2 ore; sviluppatori senior visti come consulenti; obiettivo il debunking (vedi `NARRAZIONE.md`). Nessun vincolo sul numero di domande e di slide per domanda.

## Aperti

- Raffinare la scaletta con l'autore, poi scrivere le slide una domanda alla volta.
