---
name: riprendi
description: Riprende il lavoro su un deck all'inizio di una sessione. Usalo quando l'utente dice «riprendiamo», «lanciamo le slide» o simili.
---

# Riprendere il lavoro

1. Il deck è quello che nomina l'utente; se non ne nomina nessuno, quello di default (`DECK ?=` nel `Makefile`). I deck sono le cartelle di `decks/` (`.venv/bin/python scripts/deck.py list`).
2. Leggi `docs/STATO.md` (il motore comune), poi `README.md`, `STATO.md` e `NARRAZIONE.md` del deck (`decks/NOME/`) e le sue regole (`.claude/rules/decks/NOME.md`).
3. Controlla `git status --short` e `git log --oneline -5`: se il codice è più avanti degli `STATO.md`, dillo.
4. Se http://localhost:8000 non risponde, o serve un altro deck (`.tmp-decks/serving`), lancia `make serve DECK=nome` nella sessione tmux `deck` (`tmux new -d -s deck "cd /data/home/repos/ai-agentic && make serve DECK=nome"`; se `deck` esiste già, `tmux kill-session -t deck` prima: il nuovo `make serve` ferma da solo il server precedente, anche se è rimasto attivo fuori da tmux) e verifica che :8000 (italiano), :8001 (inglese) e :8765 rispondano. Non in background dal tool Bash: lì Claude Code lo chiude dopo al massimo 2 ore.
5. Rispondi in poche righe: quale deck, dove eravamo, cosa è aperto, nient'altro. Non fare domande e non proporre cambiamenti: aspetta cosa chiede l'utente.

A fine sessione aggiorna lo `STATO.md` del deck (ultimo commit, mappa degli indici, aperti) e, se è cambiato il motore, `docs/STATO.md`.
