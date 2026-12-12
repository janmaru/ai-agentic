# Tutto quello che avreste voluto sapere sull'AI* (*ma non avete mai osato chiedere)

In inglese: «Everything You Always Wanted to Know About AI* (*But Were Afraid to Ask)», dal titolo del film di Woody Allen.

Cosa contiene il deck: è anche la bozza da cui si scrivono le slide (`it.md`, `en.md`). Come si racconta: `NARRAZIONE.md`; a che punto siamo: `STATO.md`.

## Formato

- Brown bag: una sessione informale, con domande.
- Durata: 2 ore (la durata abituale dei brown bag).
- Pubblico: sviluppatori senior che lavorano anche come consulenti; hanno usato Claude e degli agenti, hanno un minimo di esperienza di ML e qualche conoscenza degli LLM.
- Una serie di domande (oggi 15 in scaletta; ne resteranno 5, 10 o più, a seconda del materiale e dell'impatto su chi ascolta: si decide strada facendo) che tutti pensano di sapere, ma a cui quasi nessuno sa rispondere bene. Nessun vincolo sul numero di slide per domanda: dipende dalla domanda e dal tempo che l'autore ci passa.
- Esempi concreti dove possibile, con `claude -p` (finestre live) o con altri strumenti.

## Scaletta

Da raffinare con l'autore. Per ogni domanda: la risposta in breve e cosa mostrare.

1. **In che lingua pensa un LLM?**
   Non traduce un output inglese: genera direttamente token italiani. L'addestramento però è fatto per lo più su testo inglese, e l'italiano costa più token per frase. Le ricerche di interpretabilità trovano concetti in parte comuni a tutte le lingue, e in alcuni modelli gli strati intermedi sono «vicini all'inglese»: la risposta giusta è sfumata.
   Mostrare: la stessa frase in italiano e in inglese tokenizzata, con il numero di token.
2. **Il modello sa le cose?**
   Ha dei pesi, non un database: non cerca, ricostruisce. C'è una data oltre la quale non sa niente (cutoff).
3. **Si ricorda di me?**
   No: ogni chiamata parte da zero. La «memoria» è il contesto che il software gli rimanda a ogni messaggio.
4. **Impara da quello che gli scrivo?**
   No: mentre lo usi i pesi sono fissi. Impara solo in un nuovo addestramento.
5. **Perché la stessa domanda dà risposte diverse?**
   Sceglie ogni token a sorte tra i più probabili: campionamento e temperatura.
6. **Perché non sa quante «r» ci sono in «strawberry»?**
   Non vede le lettere, vede i token.
7. **Perché inventa, e con tanta sicurezza?**
   Le allucinazioni: genera il testo più plausibile, non quello vero.
8. **Cos'è un token, e perché si paga a token?**
9. **Più contesto è sempre meglio?**
   No: costa di più e il modello guarda meno quello che sta in mezzo («lost in the middle»).
10. **LLM e agente sono la stessa cosa?**
    No: un agente è un LLM più un ciclo di controllo e degli strumenti.
11. **L'agente esegue il codice?**
    Il modello no: chiede, e lo esegue il software intorno.
12. **Più parametri vuol dire più intelligente?**
13. **«Per favore» serve? Il prompt è meglio in inglese?**
14. **Quando «pensa», pensa davvero?**
    Reasoning e thinking: altri token generati prima della risposta.
15. **Dove finiscono i miei dati?**
    Addestramento, conservazione, modelli in locale.

I punti 2-8 toccano argomenti anche del deck «Agentic AI» (token, temperatura, allucinazioni): cosa riprendere e cosa raccontare in modo diverso si decide slide per slide, mentre si scrivono. Le soluzioni grafiche si riusano (regola sulla coerenza grafica).
