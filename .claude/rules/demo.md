---
paths:
  - "demo/**"
---

# Regole per le demo

Le demo live sono del deck `agentic-ai` (`decks/agentic-ai/`); il loro meccanismo (`shared/live.js`) è nel motore comune.

- Le demo live usano `claude -p` (`make demo1|demo2|demo3`); le versioni con SDK sono `make api-demo*`.
- Prompt e output delle demo in italiano nel deck italiano, in inglese nel deck inglese (`decks/agentic-ai/en.md`, stessa demo e stesso `data-demo`). I dati delle demo (`demo/store`, `demo/workspace`) restano in italiano.
- `make clean` prima della presentazione.
- Le slide delle demo hanno una finestra live (`shared/live.js` + `demo/live_server.py`): il server esegue solo le demo predefinite, con cartella, strumenti e permessi fissi; dalla slide si cambia solo il prompt.
- Token del prompt (`data-tokens="1"` sulla finestra live, oggi solo in «Il prompt: claude -p»): i token compaiono nello stesso riquadro del prompt (aggiornati mentre si scrive) e di ogni risposta, separati da una linea, in chip blu (pezzo sopra, ID sotto; i byte che non formano un carattere intero come `\xNN`), dall'endpoint `/tokens` del server (`demo/tokens.py`). Pezzi e ID vengono da un tokenizer aperto di esempio (`tiktoken`, `o200k_base`), perché quello di Claude non è pubblico: la slide lo dichiara. Niente API di Anthropic (né `count_tokens` né altro): le demo usano solo `claude -p` con il login dell'account. Il file del tokenizer si scarica una volta in `.cache/tiktoken` (non in git), poi funziona offline.
- Robustezza della finestra live: un `claude -p` che resta muto per 90 secondi (`LIVE_DEMO_TIMEOUT`) viene fermato e la finestra mostra l'errore; ogni 5 secondi senza novità il server scrive un commento SSE (`: ping`), così una pagina chiusa o ricaricata libera subito la demo invece di lasciarla «già in esecuzione». Mentre Claude lavora la finestra mostra i secondi trascorsi. Il blocco è stato visto, in modo intermittente, su domande di continuazione (`--resume`): la causa è dentro Claude Code o nella rete, non nel server. `tests/test_claude_cli.py` e `tests/test_live_server.py` lo coprono.
- Testi della finestra live (pulsanti, stato, segnaposto, errori di rete) nella lingua del deck: `tr(it, en)` in `shared/live.js`. I messaggi d'errore che arrivano dal server (timeout, demo già in esecuzione) sono in italiano.
