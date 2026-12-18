# Tutto quello che avreste voluto sapere sull'AI* (*ma non avete mai osato chiedere)

In inglese: «Everything You Always Wanted to Know About AI* (*But Were Afraid to Ask)», dal titolo del film di Woody Allen.

Cosa contiene il deck: è anche la bozza da cui si scrivono le slide (`it.md`, `en.md`). Come si racconta: `NARRAZIONE.md`; a che punto siamo: `STATO.md`.

## Formato

- Sessione di formazione, con domande.
- Durata: 2 ore.
- Alla fine un lab, «Shakespeare GPT»: un notebook Python (Colab o portatile) in cui i partecipanti costruiscono e addestrano da zero un piccolo GPT sulle opere complete di Shakespeare (`lab/`).
- Abstract della sessione, completo e breve: `ABSTRACT.md`.
- Pubblico: sviluppatori senior che lavorano anche come consulenti; hanno usato Claude e degli agenti, hanno un minimo di esperienza di ML e qualche conoscenza degli LLM.
- Una serie di domande (oggi 12 in scaletta; ne resteranno 5, 10 o più, a seconda del materiale e dell'impatto su chi ascolta: si decide strada facendo) che tutti pensano di sapere, ma a cui quasi nessuno sa rispondere bene. Nessun vincolo sul numero di slide per domanda: dipende dalla domanda e dal tempo che l'autore ci passa.
- Esempi concreti dove possibile, con `claude -p` (finestre live) o con altri strumenti.

## Scaletta

Tutte le domande della scaletta sono elencate nella pag. 2 delle slide («Di che cosa parleremo»), in due colonne: quelle fatte con il link, quelle da fare in grigio; si aggiorna quando cambia la scaletta o una domanda è fatta. In fondo alla seconda colonna, sotto la 12, la voce «13 Appendice: lo stack della presentazione» («Appendice:» in grigio), con il link alle pagine finali (pag. 141-145, etichetta «Appendice» in alto a sinistra): l'harness degli agenti (la cartella .claude, come passa una modifica) e il motore delle slide (scrivi, genera, mostra; dal testo alla pagina); con gli agenti, anche l'harness fa parte dello stack. Chiude la slide «Fine» (pag. 146).

Da raffinare con l'autore. Per ogni domanda: la risposta in breve e cosa mostrare.

1. **Che cos'è un LLM?**
   AI, machine learning, deep learning, transformer e LLM stanno uno dentro l'altro, non sono sinonimi. Un LLM fa una cosa sola: prevede il token successivo, un giro alla volta; per sceglierlo, i vettori dei token (dal training) passano per l'attenzione, che si ricalcola a ogni token.
   Mostrare: prima i token, in quattro pagine (pag. 4-7), poi i nomi (pag. 8): la «Magic Black Box» (domanda e risposta, cioè prompt e output; i loghi degli LLM più noti dentro la scatola; al clic un cono arancione con i numeri veri dei token: un LLM capisce solo numeri); il token, con la definizione (l'unità minima in cui si divide il testo) e i numeri del vocabolario; la stessa frase tagliata per parola, per carattere e per frammento, in una slide sola a passi; la definizione: un LLM è un modello che prevede il token successivo; legge tutto il testo e scrive un token alla volta, scelto tra candidati con la loro probabilità. Poi «Non solo LLM»: gli altri nomi che si sentono (AI, assistente, chatbot, GPT, Copilot, agente AI, modello), palloncini intorno all'LLM; si scambiano ma non sono sinonimi. Poi gli insiemi annidati con l'NLP («Le parole sono importanti!»); due AI che giocano a scacchi, Deep Blue (cerca) e AlphaZero (impara); la programmazione classica (il dev scrive il programma, il computer lo esegue) e il machine learning (dati e risposte attese, trial and error con costo e ottimizzatore, il modello); deep learning (layer di ingresso, nascosti, di uscita); la sigla LLM, lettera per lettera, su tre cubetti (Large, Language, Model: prevede il token successivo); l'addestramento dell'LLM, passo 1 (vocabolario, dimensioni del transformer, pesi casuali; in ogni head le matrici W_Q, W_K, W_V, disegnate come collegamenti, la matrice di attenzione nasce dal testo); prestare attenzione (l'inciso che si salta, come nell'analisi logica); il ciclo dell'addestramento (andata attraverso gli 80 layer, la parola sbagliata, l'errore che torna indietro e corregge le W di ogni layer e il vettore del token); l'embedding a fine addestramento (da numeri casuali a vettori imparati, vicini e lontani); la ricerca semantica dal vivo (LIKE contro vicinanza, con un modello di embedding nel browser); un altro transformer, MiniLM (encoder tipo BERT: niente maschera, un vettore per frase); dove resta il modello (la cache del browser); l'LLM in azione, come catena (il prompt in alto, vettori, transformer, punteggi, probabilità, scelta); la matrice di attenzione in azione (maschera e softmax); layer e head in azione; la context window come un terminale (contesto, memoria della GPU, calcolo) e la compattazione, con Claude Code come esempio; ogni token costa (GPU, energia e acqua, con tre manometri); la chiusura; poi una pausa con le domande del pubblico, «Come vi sentite?» (fascia «Q&A»).
   Spunto: «È un database / una biblioteca» fa credere che recuperi fatti archiviati; in realtà comprime pattern statistici nei pesi e genera testo probabile.
2. **Un LLM risponde alle domande?**
   Da fuori è una scatola nera: una domanda entra, una risposta esce, e l'interfaccia (chat, app, API) definisce come viene gestita la domanda. In realtà non risponde: continua il testo un token alla volta; il fine tuning gli insegna dove finisce il prompt, e quando fermarsi.
   Mostrare: la scatola nera; il testo che continua; il pre-addestramento che continua all'infinito; il fine tuning (la fine del prompt); come si fa il fine tuning (pre-addestramento, esempi, preferenze); chi scrive gli esempi (il Kenya, TIME 2023); il fine tuning in pratica (lo stesso ciclo, correzioni piccole); le preferenze e come si usano (RLHF, DPO). Slide fatte: pag. 31-41.
   Spunto: «È come Google» fa credere che cerchi risposte su fonti reali; in realtà predice token, e la ricerca web è uno strumento esterno agganciato dopo.
3. **Un LLM sa fare una moltiplicazione?**
   Da solo no: stima il numero più plausibile (2 + 2 sì, 48731 × 9267 no). Con uno strumento sì: il fine tuning gli insegna a fermarsi e chiederlo, un programma calcola. Un agente è LLM + ciclo di controllo + strumenti. Assorbe «LLM e agente sono la stessa cosa?» e «L'agente esegue il codice?».
   Spunto: «Un agente è un collega» fa credere che abbia autonomia e giudizio; in realtà è un ciclo orchestrato tra un modello probabilistico e strumenti deterministici.
   Slide fatte: pag. 43-48.
4. **In che lingua pensa un LLM?**
   Non traduce un output inglese: genera direttamente token italiani. L'addestramento però è fatto per lo più su testo inglese, e l'italiano costa più token per frase. Le ricerche di interpretabilità trovano concetti in parte comuni a tutte le lingue, e in alcuni modelli gli strati intermedi sono «vicini all'inglese»: la risposta giusta è sfumata. Dà per scontato cos'è un token (domanda 1) e spiega come si costruisce il vocabolario (byte, UTF-8).
   Mostrare: la stessa frase in italiano e in inglese tokenizzata, con il numero di token. E i traduttori (bozza, pag. 53, 55 e 57-58; tra la 53 e gli altri, a pag. 56, «Dentro il modello»: lo stesso nucleo comune dentro un LLM): il ponte inglese dei vecchi traduttori, la rete neurale dal 2016 (coppie mai viste, un nucleo indipendente dalla lingua), encoder e decoder, gli agenti che traducono.
   Prima della chiusura, pag. 64 «E Claude, in che lingua ragiona?» (bozza, 17/12): lo scambio vero di una sessione di Claude Code (domande e risposte in italiano, messaggi tra i comandi in inglese); il testo che il modello scrive esce nella lingua del contesto, il calcolo è fatto di vettori e concetti in comune.
5. **Quante «r» in strawberry?**
   Non vede le lettere, vede i token (subito dopo la domanda 4, che li ha spiegati).
   Mostrare: il mito (legge le lettere e conta male); la prova dal vivo con un modello piccolo nel browser (Qwen2.5-0.5B risponde 2) (dove resta il modello è nella domanda 1); cosa vede il modello (domanda in token di Qwen2.5: « strawberry» = 72600; tabella di tre tokenizer); lettera per lettera (ogni «r» è il token 435); come lo fa oggi Gemini (scrive un programma). Slide fatte: pag. 67-73.
6. **Una domanda, risposte diverse?**
   Sceglie ogni token a sorte tra i più probabili: campionamento e temperatura.
   Slide fatte: pag. 75-84, con «Più caldo, più disordine» (pag. 80, la fisica dei gas: temperatura ed entropia), «E in Claude?» (pag. 81, la temperatura tolta dall'API) e la demo della temperatura nel browser (pag. 82); l'effort è passato alla domanda 7. Poi «Q&A» «Che tempo fa?» (pag. 85).
7. **Quando un LLM «pensa», pensa davvero?**
   Reasoning e thinking: altri token generati prima della risposta. Qui anche il mito del «pappagallo stocastico» (Bender et al., 2021, spesso attribuito a Chomsky), tolto dalla domanda 1: è legato a «questi sistemi sono intelligenti?».
   Spunti: «È solo autocomplete» fa credere che non possa astrarre o pianificare, ma per predire bene costruisce rappresentazioni interne complesse; «Pensa e capisce» fa credere che abbia intenzioni e coscienza, ma simula coerenza linguistica senza esperienza né comprensione umana.
   Slide fatte: pag. 86-98 (apertura, «Il pappagallo stocastico», chain of thought, effort, «Cosa cambia con l'effort», demo dell'effort con Qwen3, «AI simbolica», «Reti neurali», «Hinton: empirismo», «Chomsky: platonismo», «Le lingue impossibili, alla prova», «Pensa davvero?», chiusura). Il pappagallo stocastico è tra le reazioni dell'apertura (pag. 86).
8. **Perché un LLM inventa?**
   E con tanta sicurezza? Le allucinazioni: genera il testo più plausibile, non quello vero. Mito d'apertura: i prompt che chiedono al modello di «non sbagliare» (cambiano lo stile, non la verità).
   Slide fatte (17/12, riviste con l'autore): pag. 100-107 (apertura; il mito «Basta chiederlo»; «Il più plausibile, non il vero», il sindaco di Baradili con la mappa; «Allucinazioni?!», con le giraffe; «Confabulazione?!», Geoffrey Hinton; «Come si riconosce», il testimone; «In tribunale», Mata contro Avianca come giornale; chiusura), poi «Q&A» del test di memoria (pag. 108).
9. **Un LLM si ricorda di me?**
   Impara da quello che gli scrivo? No: ogni chiamata parte da zero e la «memoria» è il contesto che il software gli rimanda a ogni messaggio; mentre lo usi i pesi sono fissi, impara solo in un nuovo addestramento.
   Spunto: «Impara parlando con te» fa credere che aggiorni il proprio cervello in chat; in realtà è stateless: la memoria è contesto rimandato a ogni messaggio o uno storage esterno.
   Slide fatte (17/12, riviste con l'autore): pag. 109-114 (apertura; il mito «Impara parlando con te»; «Ogni messaggio, da capo», i trenini; «La memoria è un testo», due chat in stile WhatsApp; «La memoria di questo deck», la cartella memory/ vera; chiusura), poi «Q&A» (pag. 115).
10. **Più parametri, più intelligenza?**
    Slide fatte (bozza, 17/12): pag. 116-121 (apertura; il mito «Basta crescere»; «Più dati, meno pesi», Chinchilla contro Gopher; «Non tutti i pesi lavorano», DeepSeek-V3 e i modelli a esperti; «Salti improvvisi?», le capacità emergenti e la misura; chiusura), poi «Q&A» (pag. 122).
11. **«Per favore» serve?**
    E il prompt è meglio in inglese?
    Slide fatte (17/12, riviste con l'autore): pag. 123-129 (apertura; il mito «Gentile con chi è gentile», con la fascia «Bias»; «Un «grazie», quanto costa?», a passi: il mito del risparmio, Altman su X, Musk e il sondaggio di Future; «Allungare il brodo»; «Ragiona o vai veloce», /think e /no_think di Qwen3; «Il pensiero magico», le frasi magiche dei prompt contro specifica, contesto, struttura e governance; chiusura), poi «Q&A» «Per favore, domande!» (pag. 130).
12. **Dove finiscono i miei dati?**
    Addestramento, conservazione, modelli in locale. Anche il copyright dei dati di addestramento: Bartz contro Anthropic (2025, fair use sui libri comprati, non su quelli scaricati da biblioteche pirata; accordo da 1,5 miliardi, approvato nel 2026) e Kadrey contro Meta (2025); Thomson Reuters contro Ross (2025, niente fair use, confermata in appello a settembre 2026).
    Slide fatte (17/12, riviste con l'autore): pag. 131-138 (apertura; il mito «Dritto nel modello»; «App, desktop e CLI», interruttore, `/privacy-settings`, pollice e sondaggio; «Chiamate API», cliente, sviluppatore e fornitore; «In locale», dati, modelli, costi e gestione; «Cancellato non vuol dire sparito», linea del tempo con la multa del Garante, i 5 mesi della causa del New York Times e i 5 anni di Claude; «E i dati degli altri?», tre risposte sul fair use: Bartz contro Anthropic, Kadrey contro Meta, Thomson Reuters contro Ross; chiusura), poi «Q&A» «La parola alla giuria» (pag. 139).

Riordinata il 12/12 con l'autore: prima che cos'è un LLM (assorbe «Il modello sa le cose?»), poi lingua e token, poi le domande che ne dipendono. «Cos'è un token, e perché si paga a token?» non è più una domanda a sé: il token è nella domanda 4, il costo nella 9. Il 12/12 aggiunte la domanda 2, «Un LLM risponde alle domande?», e la 3, «Un LLM sa fare una moltiplicazione?», che assorbe «LLM e agente sono la stessa cosa?» e «L'agente esegue il codice?». Gli «Spunti» vengono da una tabella «luogo comune / cosa fa credere / cosa succede davvero» data dall'autore: tracce per la scaletta, non slide.

Il 14/12 tolta la domanda 10, «Più contesto è sempre meglio?» (scelta dell'autore): è già nelle pag. 26 «Context window» e 27 «Compattazione» (più contesto, più calcolo e attenzione più diluita); le domande 11-13 diventano 10-12.

I punti 1-8 toccano argomenti anche del deck «Agentic AI» (token, temperatura, allucinazioni): cosa riprendere e cosa raccontare in modo diverso si decide slide per slide, mentre si scrivono. Le soluzioni grafiche si riusano (regola sulla coerenza grafica).
