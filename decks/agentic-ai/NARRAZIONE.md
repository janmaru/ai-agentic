# Narrazione e criteri del deck «Agentic AI»

Contesto che non si ricava dal codice. Lo stato corrente (a che punto siamo, cosa è aperto) è in `STATO.md`, accanto a questo file. Il modo di lavorare comune a tutti i deck è in `docs/NARRAZIONE.md`; le regole di questo deck in `.claude/rules/decks/agentic-ai.md`.

## Pubblico e obiettivo

Il pubblico è fatto di **sviluppatori**: vogliono leggere codice vero e capire. Obiettivo (dalla copertina): capire cos'è un agente, come funziona dentro, quali trappole ha, vederne uno dal vivo.

Quattro sezioni, in quest'ordine: 1 Che cos'è un agente, 2 Come funziona, 3 Governance, 4 Le trappole. Prima si spiega come funziona, poi come lo si governa: la governance non si capisce senza sapere come funziona un agente. Si parte dall'agente (Claude, GPT), non dall'LLM.

## Idea centrale: il genio e la gabbia

La parte deterministica sostiene il mondo stocastico dell'agente. Non lo imprigiona.

Le due pagine del genio («Il genio della lampada», «Il genio della gabbia», con la fascia «Metafora») aprono la sezione 3 Governance, subito dopo la copertina: introducono jailing, harness e la governance in generale, che servono da lì in poi (la sezione 2 non li usa). Subito dopo, «Agency, harness, jailing» li distingue dall'agency (la capacità di agire, introdotta in sezione 1 con «Senza agency» e «Con agency»): l'agency dice che l'agente può agire, harness e jailing come e fino a dove.

- **Genio** = il modello (nuvola stocastica). **Gabbia** o **lampada** = i mezzi deterministici.
- **Jailing** (blu): la parte deterministica, cioè CLI, script, librerie, permessi, hook.
- **Harness** (arancione): ciò che governa il modello, cioè `CLAUDE.md`, regole, skill, testo letto da Claude. È in `.claude/` e include anche testo non deterministico.
- Il jailing da solo non basta: bisogna lavorare anche sul genio per contenerlo.
- Una **skill** impiega entrambi (testo per Claude più script): si mostra con entrambi i colori, mai con uno solo.
- «Gabbia» in senso lato è più ampio di «harness». Nelle slide il termine inglese è **jailing**.
- Un'immagine, non un diagramma, quando il concetto è una metafora (il genio è un'immagine generata, `img/`).

Esempio reale di riferimento: la skill `azdo` con lo script `azdo.py`. I dati del cliente non vanno mai nelle slide.

## Come si lavora su questo deck

- **Il testo dell'autore resta alla lettera** (slide derivate dal deck di formazione https://github.com/mauroghiani-blx/Formazione-Sistemya). Le slide nuove sono dell'assistente.
- **Termini in inglese dove sono d'uso** (black box, jailing, harness, prompt, token).
- **Inglese:** gli estratti di file reali (il `CLAUDE.md` di Index, `SKILL.md`, commenti nel codice) restano in italiano anche in `en.md`; i prompt delle finestre live si traducono, i dati delle demo (`demo/store`, `demo/workspace`) restano in italiano.
- **Comandi `claude` e prompt in slide** sono finestre live (`data-demo`, demo in `demo/`); i comandi di Claude Code si verificano sulla documentazione ufficiale prima di metterli.
- **Immagini generate:** stile comune a tutti i deck; qui i due colori sono rosso mattone per le figure e il genio, blu notte per gli oggetti rigidi (gabbia, lampada). Dettaglio in `.claude/rules/slides.md` e `.claude/rules/decks/agentic-ai.md`.
- **Flag:** solo `all` (tutte le slide); `internal` è stato tolto l'11/12. Altri flag verranno definiti dall'autore.
