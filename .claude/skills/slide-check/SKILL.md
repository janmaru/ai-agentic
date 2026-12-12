---
name: slide-check
description: Checklist per rivedere una slide di un deck secondo le regole del progetto. Usala quando revisioni o scrivi slide.
---

# Checklist di una slide

Per ogni slide da rivedere, verifica i punti e annota quelli che non passano. I punti 1-7 valgono per tutti i deck (`.claude/rules/slides.md`); il punto 8 rimanda alle regole del deck della slide.

1. **Un messaggio.** La slide dice una cosa sola; il titolo la riassume.
2. **Breve.** Al massimo ~40 parole di testo (codice e diagrammi esclusi), al massimo 3 punti elenco. Se è di più, proponi di dividerla o di renderla visuale.
3. **Visuale.** Se il concetto è un confronto, un flusso o una struttura, c'è un disegno o un diagramma, non una lista.
4. **Palette.** Solo variabili della palette (`shared/theme.css` più gli override del `deck.css` del deck). Nessun colore scritto a mano nelle slide o in nuove regole CSS. Diagrammi Mermaid: colori in `shared/mkslides.yml`, come variabili.
   **Colori derivati dallo sfondo.** Se lo sfondo è colorato, testo secondario, superfici, riquadri, linee e bordi devono essere variazioni della sua tinta o bianco semitrasparente, mai grigi neutri. Un solo accento. Guarda lo screenshot: un elemento che sembra "sporco" o fuori famiglia rispetto allo sfondo non passa.
5. **Bilingue.** La slide esiste in italiano (`decks/NOME/it.md`) e in inglese (`decks/NOME/en.md`), alla stessa posizione, con gli stessi flag, immagini, finestre live e fragment. Italiano: termini tecnici in inglese solo se d'uso. Inglese: traduzione fedele, senza aggiunte; gli estratti di file reali restano nella lingua originale.
6. **Esempi dichiarati.** Numeri o tokenizzazioni non misurati sono segnati come indicativi.
7. **Coerenza grafica.** Le soluzioni grafiche (classi, fasce, colori) sono quelle già usate nelle altre slide, non nuove varianti.
8. **Regole del deck.** Applica anche le regole in `.claude/rules/decks/NOME.md` (contenuto, significato dei colori, testo dell'autore da lasciare alla lettera, …): ognuna è un punto della checklist.
