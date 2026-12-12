# Agenti Artificiali Autonomi

In inglese: «Autonomous AI Agent». Sottotitolo: «Un anno di sviluppo senza scrivere codice» / «One year of coding without writing code».

Cosa contiene il deck. Come si racconta (pubblico, idea centrale del genio e della gabbia): `NARRAZIONE.md`; a che punto siamo, pagina per pagina: `STATO.md`.

## Formato

- Talk per sviluppatori, con demo dal vivo di Claude Code (`claude -p`) nelle finestre live (`demo/`).
- Circa 170 pagine, in quattro sezioni. Gli intervalli esatti sono nel navigator di «Di che cosa parleremo» (pag. 3) e cambiano a ogni slide aggiunta: qui non si ripetono.

## Scaletta

Apertura: copertina, «Chi sono», «Di che cosa parleremo».

1. **Che cos'è un agente.** La black box e la sua interfaccia pubblica, il mito del «chiunque può scrivere codice», Prompt Engineering, affidabilità e rischio, governance (NIST AI RMF), aprire la black box: deterministico e stocastico, come impara e come genera un modello, fine tuning, agency, la definizione e le parti di un agente.
2. **Come funziona un agente.** Che cos'è un LLM, token e tokenizer, prevedere il token successivo, parametri, come impara, temperatura, embedding e attention, il transformer, finestra di contesto e memoria, il ciclo dell'agente (pensa, agisce, osserva), gli strumenti e MCP, workflow o agente.
3. **Come governare un agente.** Il genio della lampada e della gabbia (jailing e harness), documentazione come codice, skill e rules, `CLAUDE.md` e la cartella `.claude`, il flusso con Azure DevOps, sotto-agenti, permessi e hook, demo dal vivo.
4. **Le trappole degli agenti.** Confabulazioni, chat lunghe, razionalità limitata, un bug fix con ancoraggio e compiacenza, Ishikawa, euristiche (familiarità, satisficing), rischi e guardrail, i limiti, cosa non delegare, la responsabilità resta nostra.

Chiusura: «Grazie»; in fondo, dopo «Grazie», la finestra live «Il prompt: claude -p».
