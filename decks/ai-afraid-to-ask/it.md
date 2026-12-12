# Tutto quello che avreste voluto sapere sull'AI*

### <span class="cover-sub">*ma non avete mai osato chiedere</span>

<!-- tags: all -->

---

## In che lingua pensa un LLM?

<p class="rm-q">Si sente dire: «pensa in inglese, poi traduce».</p>

<div class="pipe">
  <div class="pipe-step">Domanda<br><span class="muted">in italiano</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Pensa<br><span class="muted">in inglese</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Traduce</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Risposta<br><span class="muted">in italiano</span></div>
</div>

Note: Il mito, così come circola su LinkedIn. Chiedere al pubblico: chi lo pensa? Poi lo smontiamo in tre passi: com'è fatto il modello, quanto costa l'italiano, cosa dicono le ricerche.

<!-- tags: all -->

---

## Nessun passo di traduzione

<p class="rm-q">Un solo modello, addestrato su testi di molte lingue (soprattutto inglese), con un solo vocabolario.</p>

<div class="card solo tok-cmp">
  <div class="card-title">La stessa risposta, token per token <span class="muted">· o200k_base, esempio</span></div>
  <div class="tok-pair"><span class="tok-who">Italiano</span><div class="tok-chips tok-ids"><span><b>E</b><i>36</i></span><span><b>cco</b><i>48819</i></span><span><b> la</b><i>557</i></span><span><b> funzione</b><i>164999</i></span><span><b> in</b><i>306</i></span><span><b> Python</b><i>26534</i></span><span><b>.</b><i>13</i></span></div><b>7</b></div>
  <div class="tok-pair"><span class="tok-who">Inglese</span><div class="tok-chips tok-ids"><span><b>Here</b><i>12253</i></span><span><b> is</b><i>382</i></span><span><b> the</b><i>290</i></span><span><b> function</b><i>1114</i></span><span><b> in</b><i>306</i></span><span><b> Python</b><i>26534</i></span><span><b>.</b><i>13</i></span></div><b>7</b></div>
</div>

<p class="below">Ogni token si sceglie tra tutti quelli del vocabolario, di ogni lingua: l'italiano esce direttamente.<br><span class="muted"><code>in</code>, <code>Python</code> e <code>.</code> sono gli stessi token nelle due lingue.</span></p>

Note: Non c'è un modello per lingua né un traduttore in fondo: un solo addestramento su testi misti, un solo vocabolario di token. A ogni passo il modello sceglie il token successivo tra tutti, di qualunque lingua: se il contesto è italiano, i più probabili sono italiani. Tokenizer o200k_base di OpenAI, aperto, come esempio: quello di Claude non è pubblico. Per Llama 2 il 90% circa dei dati di addestramento era in inglese.

<!-- tags: all -->

---

## L'italiano costa di più?

<p class="rm-q">Sì, ma sempre meno: dipende dal tokenizer.</p>

<div class="card solo tok-cmp cost">
  <div class="card-title">Scrivi una funzione che calcola la media.</div>
  <div class="tok-pair"><span class="tok-who">GPT-2 · 2019</span><div class="tok-chips mech"><span>Sc</span><span>ri</span><span>vi</span><span> un</span><span>a</span><span> fun</span><span>z</span><span>ione</span><span> che</span><span> cal</span><span>col</span><span>a</span><span> la</span><span> media</span><span>.</span></div><b>15</b></div>
  <div class="tok-pair"><span class="tok-who">o200k · 2024</span><div class="tok-chips mech"><span>Scr</span><span>ivi</span><span> una</span><span> funzione</span><span> che</span><span> cal</span><span>cola</span><span> la</span><span> media</span><span>.</span></div><b>10</b></div>
  <div class="tok-pair"><span class="tok-who">Inglese · o200k</span><div class="tok-chips mech"><span>Write</span><span> a</span><span> function</span><span> that</span><span> computes</span><span> the</span><span> average</span><span>.</span></div><b>8</b></div>
  <div class="card-title sep">Italiano su 4 frasi d'esempio: <b>+47%</b> con GPT-2, <b>+30%</b> con cl100k, <b>+15%</b> con o200k</div>
</div>

<p class="below muted">Tokenizer aperti, come esempio: quello di Claude non è pubblico.</p>

Note: Stessa frase, tre tokenizer. Nel 2019 l'italiano si spezzava in sillabe; i vocabolari recenti, più grandi e addestrati su più lingue, hanno pezzi italiani interi (funzione, media). Misurato con tiktoken su 4 frasi d'esempio: totale italiano 50, 43 e 38 token, inglese 34, 33 e 33. Più token vuol dire più costo e più finestra di contesto occupata.

<!-- tags: all -->

---

## Dentro il modello

<p class="rm-q">Concetti in comune tra le lingue; la lingua conta all'ingresso e all'uscita.</p>

<div class="pipe">
  <div class="pipe-step">Ingresso<br><span class="muted">small · piccolo · 小</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">Concetto condiviso<br><span class="muted">il contrario di «piccolo»</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Uscita<br><span class="muted">large · grande · 大</span></div>
</div>

<p class="below">Anthropic (2025): più il modello è grande, più concetti condivide tra le lingue. In Llama 2 gli strati intermedi sono più vicini all'inglese (Wendler et al., 2024).</p>

Note: L'esempio è quello della ricerca di Anthropic: chiedendo il contrario di «piccolo» in inglese, francese e cinese, dentro il modello si attivano le stesse caratteristiche per «piccolo» e «contrario»; la lingua entra in gioco soprattutto all'inizio e alla fine. Ma il centro non è neutro: nei modelli addestrati soprattutto in inglese, gli strati intermedi pendono verso l'inglese.

<!-- tags: all -->

---

## Per approfondire

<p class="rm-q">Non traduce, ma l'inglese pesa.</p>

- Anthropic, «Tracing the thoughts of a large language model» (2025): concetti condivisi tra le lingue.
- Wendler et al., «Do Llamas Work in English?» (ACL 2024): la lingua degli strati intermedi di Llama 2.
- Touvron et al., «Llama 2» (2023): circa il 90% dei dati di addestramento in inglese.

Note: La risposta corta per un cliente: il modello non traduce, ma è stato addestrato soprattutto in inglese, quindi in inglese ha visto più esempi e spende meno token. Se la qualità in italiano conta, va misurata sul caso d'uso.

<!-- tags: all -->

---

# Grazie

<!-- tags: all -->
