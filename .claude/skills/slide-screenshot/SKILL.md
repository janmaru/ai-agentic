---
name: slide-screenshot
description: Fa lo screenshot di una slide di un deck per controllarla a occhio. Usalo per verificare leggibilità e che niente esca dalla slide 1280×720.
---

# Screenshot di una slide

1. Serve il server di `make serve DECK=nome`: italiano su http://localhost:8000, inglese su http://localhost:8001. Si serve un deck alla volta. Se non risponde, fermati e chiedi di lanciarlo.
2. Lancia `scripts/snap.sh N` (italiano) o `scripts/snap.sh N en` (inglese), dove N è la pagina, uguale all'URL (`#/N`) e all'etichetta in alto: la copertina è 1.
3. Lo script stampa il deck servito (`deck: nome`) e il percorso del PNG: se il deck non è quello che stai rivedendo, fermati; altrimenti apri il PNG con Read e guardalo.

Pagina di una slide: conta i separatori `---` (riga vuota sopra e sotto) che la precedono in `decks/NOME/it.md` e aggiungi 1; è la stessa in `decks/NOME/en.md`.

Lo script usa il browser predefinito di sistema (`x-www-browser`, basato su Chromium; `BROWSER_BIN` per sceglierne un altro). Limite noto: il browser headless impagina la slide più piccola, in alto a sinistra dell'immagine. Valuta proporzioni, leggibilità e overflow dentro quell'area; il resto dell'immagine (solo sfondo) non è un errore.
