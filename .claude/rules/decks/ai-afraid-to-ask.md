---
paths:
  - "decks/ai-afraid-to-ask/**"
---

# Regole del deck «Tutto quello che avreste voluto sapere sull'AI»

Si aggiungono a `.claude/rules/slides.md`, che vale per tutti i deck. Qui vanno solo le regole di questo deck (contenuto, significato dei colori, i due colori delle immagini generate). Cosa contiene il deck: `decks/ai-afraid-to-ask/README.md`.

- **Palette: Viola e ottanio** (`decks/ai-afraid-to-ask/deck.css`): testo viola scuro, accento viola (`--accent`), secondo colore ottanio (`--accent-2`), grigi e superfici nella famiglia del viola. La fascia «Metafora» (`--meta`) è ambra (#B45309), per staccarla dall'ottanio. Valgono le regole comuni sulla palette: solo queste variabili, mai colori a mano.
- **Ogni domanda, almeno quattro passi:** il mito (come circola, con i passi del mito in viola), il meccanismo (come funziona davvero, in ottanio), cosa dicono le ricerche o le misure, «Per approfondire» con le fonti. È la struttura minima: una domanda può avere più pagine, mai meno di questi passi. L'ultima pagina di ogni domanda è la chiusura (`<!-- .slide: class="closing" -->`): il titolo ripete la domanda in viola, sotto la risposta in grande in ottanio (classe `answer`): domanda e risposta di colore diverso, tre punti numerati di riepilogo (`takeaways`, `tk`) e il box «Approfondisci» / «Go deeper» con le fonti e i link (`deep`, etichetta a linguetta `deep-tab`), come i riquadri a margine dei libri: a destra, in basso, largo 2/3, non a tutta larghezza. Esempio: «In che lingua pensa un LLM?».
- **Gerarchia: il mito è pieno.** Nei flussi il passo del mito è viola pieno con testo bianco (`pipe-step belief`); il meccanismo, quando è il messaggio della pagina, è ottanio pieno (`pipe-step mech`); gli altri passi sono neutri, su fondo bianco. Le parole chiave dentro i passi hanno la classe `key`.
- **Fondi tenui al 18%** (`--accent-soft`, `--accent-2-soft`, `--ok-soft` nel `deck.css`): con questa palette chiara il 10% della palette comune quasi non si vede.
- **Il titolo segue il significato della pagina:** viola nelle pagine del mito (come circola, da dove nasce), ottanio nelle pagine dei fatti (meccanismo, ricerche, misure, «Per approfondire»), con `<!-- .slide: class="real" -->` prima del titolo, in tutte e due le lingue.
- **Significato dei colori: il mito e il meccanismo.** Il deck fa debunking: l'accento viola (`--accent`) è il mito, ciò che si crede o che appare; l'ottanio (`--accent-2`) è il meccanismo reale, come funziona davvero.
- **Immagini generate: i due colori del deck** (la seconda parte del prompt, vedi `.claude/rules/slides.md`): viola (`--accent`, #7C3AED) per il mito e le figure di ciò che si crede; ottanio scuro (`--accent-2`, #0E7490) per il meccanismo reale, gli oggetti rigidi e deterministici.
