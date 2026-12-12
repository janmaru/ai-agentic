# Tutto quello che avreste voluto sapere sull'AI*

### <span class="cover-sub">*ma non avete mai osato chiedere</span>

<!-- tags: all -->

---

<!-- .slide: class="example q-open" data-section="1 · Che cos'è, davvero, un LLM?" -->
## Che cos'è, davvero, un LLM?

<div class="ex-corner q"><span>Domanda 1</span></div>

<p class="rm-q">Si sente dire:</p>

<div class="quotes">
  <div class="qt c0">«È&nbsp;intelligenza artificiale.»</div>
  <div class="qt c1">«È solo un algoritmo.»</div>
  <div class="qt c2">«È un pappagallo stocastico.»</div>
  <div class="qt c3">«È un motore di ricerca.»</div>
</div>

Note: Quattro frasi che circolano su LinkedIn e nei commenti, ognuna smontata da una delle pagine che seguono. «È intelligenza artificiale»: LLM usato come sinonimo di AI, machine learning e deep learning; «È solo un algoritmo»: come se qualcuno avesse scritto le regole. Rispondono tutte e due alla pagina dopo, «Non sono sinonimi». «Pappagallo stocastico»: l'espressione è di Bender, Gebru, McMillan-Major e Mitchell (2021), spesso attribuita a Chomsky, che nel 2023 sul New York Times (con Roberts e Watumull) l'ha definito «un goffo motore statistico di pattern matching»; è vera a metà, ed è la pagina sul token successivo. «È un motore di ricerca»: in 11.429 conversazioni reali di programmazione (WildChat) diversi utenti si aspettano accesso al web, esecuzione di codice e memoria tra sessioni; è la pagina sui pesi. Chiedere al pubblico: quale delle quattro avete sentito, o detto, a un cliente?

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Non sono sinonimi

<svg class="nest" viewBox="0 0 1120 480" role="img" aria-label="Insiemi uno dentro l'altro: AI, machine learning, deep learning, transformer, LLM">
<ellipse cx="560" cy="242" rx="556" ry="232" class="nest-b"/>
<text x="560" y="48" text-anchor="middle" class="nest-n">AI</text>
<text x="560" y="74" text-anchor="middle" class="nest-d">sistemi che apprendono, ragionano o decidono</text>
<ellipse cx="560" cy="286" rx="480" ry="188" class="nest-b"/>
<text x="560" y="136" text-anchor="middle" class="nest-n">Machine learning</text>
<text x="560" y="162" text-anchor="middle" class="nest-d">modelli che apprendono dai dati</text>
<ellipse cx="560" cy="330" rx="400" ry="144" class="nest-b"/>
<text x="560" y="224" text-anchor="middle" class="nest-n">Deep learning</text>
<text x="560" y="250" text-anchor="middle" class="nest-d">reti neurali multilayer</text>
<ellipse cx="560" cy="374" rx="320" ry="100" class="nest-b"/>
<text x="560" y="312" text-anchor="middle" class="nest-n">Transformer*</text>
<text x="560" y="338" text-anchor="middle" class="nest-d">attention: ogni token pesa tutti gli altri</text>
<ellipse cx="560" cy="418" rx="240" ry="56" class="nest-hot"/>
<text x="560" y="410" text-anchor="middle" class="nest-n hot">LLM</text>
<text x="560" y="440" text-anchor="middle" class="nest-d hot">prevede il token successivo</text>
</svg>

<p class="fn">* 2017, Vaswani et al. · «Attention Is All You Need»: l'articolo che ha introdotto il transformer.</p>

Note: Non sono sinonimi: ogni termine sta dentro il precedente. AI è il campo intero, compresi i sistemi a regole scritte a mano (i sistemi esperti, i motori degli scacchi classici). Machine learning: il programma ricava le regole dagli esempi invece di riceverle. Deep learning: machine learning con reti neurali di molti layer. Transformer: l'architettura proposta da Google nel 2017 («Attention Is All You Need»), alla base di GPT, Claude, Gemini, Llama; il suo cuore è il meccanismo di attenzione: per ogni token il modello calcola quanto pesa ciascuno degli altri token del contesto (la matrice di attenzione), così «sul» in «Il gatto è salito sul» guarda soprattutto «gatto» e «salito». LLM: un transformer molto grande, addestrato su moltissimo testo con un solo compito, prevedere il token successivo. Un modello di computer vision è deep learning ma non è un LLM; un filtro antispam classico è machine learning ma non deep learning.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## AI

<p class="rm-q">Due modi di giocare a scacchi.</p>

<div class="coin-row chess">
<figure><span class="vlab">Deep Blue, 1997</span><img src="img/deep-blue.jpg" alt="Un grande maestro con la testa tra le mani davanti alla scacchiera; di fronte un operatore muove i pezzi per il computer, con un monitor e due armadi di calcolo"><figcaption><b class="emp">Cerca</b><b>200 milioni di posizioni al secondo</b>,<br>con parametri tarati su migliaia di partite di maestri</figcaption></figure>
<figure><span class="vlab">AlphaZero, 2017</span><img src="img/alphazero.jpg" alt="Centinaia di piccole scacchiere entrano in una rete neurale a strati, che indica una mossa su una scacchiera grande"><figcaption><b class="emp">Impara</b>Milioni di partite contro sé stesso,<br><b>60.000 posizioni al secondo</b></figcaption></figure>
</div>

<p class="var-foot">Uno calcola, l'altro ha imparato: tutti e due sono AI.*</p>

<p class="fn">* Per l'AI Act europeo (considerando 12) un sistema con sole regole scritte da persone non è un «sistema di AI».</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Un token alla volta

<p class="rm-q">Un solo compito: prevedere il token successivo. Poi ripetere.</p>

<svg class="nxt" viewBox="0 0 1120 300" role="img" aria-label="Il testo «Il gatto è salito sul» e le probabilità del token successivo: tetto, divano, letto, tavolo">
<defs><marker id="nxt-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="nxt-ah"/></marker></defs>
<rect x="0" y="115" width="380" height="70" rx="12" class="nxt-ctx"/>
<text x="190" y="160" text-anchor="middle" class="nxt-t">Il gatto è salito sul</text>
<line x1="390" y1="150" x2="490" y2="150" class="nxt-ln" marker-end="url(#nxt-a)"/>
<text x="510" y="58" class="nxt-tok">tetto</text><rect x="660" y="26" width="380" height="44" rx="8" class="nxt-bar hot"/><text x="1052" y="58" class="nxt-p">42%</text>
<text x="510" y="128" class="nxt-tok">divano</text><rect x="660" y="96" width="190" height="44" rx="8" class="nxt-bar"/><text x="862" y="128" class="nxt-p">21%</text>
<text x="510" y="198" class="nxt-tok">letto</text><rect x="660" y="166" width="109" height="44" rx="8" class="nxt-bar"/><text x="781" y="198" class="nxt-p">12%</text>
<text x="510" y="268" class="nxt-tok">tavolo</text><rect x="660" y="236" width="72" height="44" rx="8" class="nxt-bar"/><text x="744" y="268" class="nxt-p">8%</text>
</svg>

<p class="var-foot">Il token scelto si aggiunge al testo, e si ricomincia.</p>

Note: È tutto quello che fa un LLM: dato il testo fin qui, calcola una probabilità per ognuno dei circa 200.000 token del vocabolario, ne sceglie uno, lo aggiunge al testo e ricomincia. Una risposta di 500 token sono 500 giri di questo ciclo. Le percentuali qui sono un esempio, non misurate. Quale token sceglie, il più probabile o uno a sorte tra i più probabili, è la domanda 4 («Perché la stessa domanda dà risposte diverse?»). Dire «prevede la parola successiva» non vuol dire «è banale»: per prevederla bene il modello ha dovuto imparare grammatica, fatti, stili, ragionamenti.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Pesi, non un database

<p class="rm-q">Llama 3 70B (Meta, 2024): quanto ha letto, quanto pesa.</p>

<div class="wvs">
  <div class="wv"><b>15.000 miliardi</b><span>di token letti</span><span class="key">≈ 60 TB di testo</span></div>
  <div class="wv-arrow">→<span>addestramento</span></div>
  <div class="wv hot"><b>70 miliardi</b><span>di pesi</span><span class="key">≈ 140 GB</span></div>
</div>

<p class="var-foot">Circa 400 volte più piccolo: non conserva i testi, ne ricostruisce il senso.</p>

Note: Misure pubbliche di un modello aperto: Llama 3 70B è stato preaddestrato su oltre 15.000 miliardi di token (Meta, 2024); a circa 4 byte per token sono 60 TB di testo. Il modello sono 70 miliardi di numeri (i pesi), 140 GB a 16 bit. Non c'è spazio per tenere i testi: l'addestramento regola i pesi in modo che prevedano bene il testo, e quello che resta è una compressione con perdita (Karpathy: «uno zip di internet, con perdita»). Per questo non cerca: ricostruisce, e dove ha visto poco ricostruisce male (domanda 5, le invenzioni). E sa solo ciò che stava nei testi fino alla data di raccolta, il cutoff: il resto lo può sapere solo se glielo passiamo nel contesto (o con uno strumento di ricerca, che è software intorno al modello).

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="1" -->
## Che cos'è, davvero, un LLM?

<div class="ex-corner q"><span>Risposta 1</span></div>

<p class="answer">Prevede il token successivo. Non cerca: ricostruisce.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>AI, machine learning, deep learning, LLM: uno dentro l'altro, non sinonimi.</span></div>
  <div class="tk"><b>2</b><span>Un solo compito: il token successivo, un giro alla volta.</span></div>
  <div class="tk"><b>3</b><span>Sa ciò che sta nei pesi, fino al cutoff: niente archivio da consultare.</span></div>
</div>

<div class="deep long">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://arxiv.org/abs/1706.03762" target="_blank">Vaswani et al. · «Attention Is All You Need» (2017)</a></li>
    <li><a href="https://ai.meta.com/blog/meta-llama-3/" target="_blank">Meta · «Introducing Meta Llama 3» (2024)</a></li>
    <li><a href="https://www.youtube.com/watch?v=zjkBMFhNj_g" target="_blank">Karpathy · «Intro to Large Language Models» (video, 2023)</a></li>
    <li><a href="https://www.youtube.com/watch?v=wjZofJX0v4M" target="_blank">3Blue1Brown · «But what is a GPT?» (video, 2024)</a></li>
    <li><a href="https://doi.org/10.1145/3442188.3445922" target="_blank">Bender et al. · «On the Dangers of Stochastic Parrots» (2021)</a></li>
    <li><a href="https://arxiv.org/abs/2510.25662" target="_blank">O'Brien et al. · i fraintendimenti degli utenti, da WildChat (2025)</a></li>
    <li><a href="https://doi.org/10.1016/S0004-3702(01)00129-1" target="_blank">Campbell, Hoane, Hsu · «Deep Blue» (2002)</a></li>
    <li><a href="https://doi.org/10.1126/science.aar6404" target="_blank">Silver et al. · AlphaZero, «Science» (2018)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa, anche per un cliente: un LLM è un caso particolare di deep learning, quindi di machine learning, quindi di AI; fa una cosa sola, prevedere il token successivo, e la ripete fino alla fine della risposta. Quello che sa sta nei pesi, compresso con perdita, e si ferma al cutoff: per i fatti recenti o precisi serve dargli i documenti nel contesto. Nel box: l'articolo del transformer, i numeri di Llama 3, e due video che lo spiegano bene a chi sviluppa.

<!-- tags: all -->

---

<!-- .slide: class="example q-open" data-section="2 · In che lingua pensa un LLM?" -->
## In che lingua pensa un LLM?

<div class="ex-corner q"><span>Domanda 2</span></div>

<p class="rm-q">Si sente dire: «pensa in inglese, poi traduce».</p>

<div class="pipe wide">
  <div class="pipe-step">Prompt<br><span class="key">in italiano</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Traduce</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Pensa<br><span class="key">in inglese</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Traduce</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Risposta<br><span class="key">in italiano</span></div>
</div>

Note: Il mito, così come circola su LinkedIn. Chiedere al pubblico: chi lo pensa? Poi lo smontiamo in tre passi: com'è fatto il modello, quanto costa l'italiano, cosa dicono le ricerche.

<!-- tags: all -->

---

## Da dove nasce il mito

<p class="rm-q">Chi impara una lingua nuova parte dalla propria e traduce.</p>

<div class="pipe">
  <div class="pipe-step">Idea<br><span class="key">in italiano</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Traduce<br><span class="key">parola per parola</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Frase<br><span class="key">poco fluida</span></div>
</div>

<div class="card solo">
  <div class="card-title">«Ho una fame da lupi.»</div>
  <div class="tok-pair"><span class="tok-who">Chi inizia</span><span class="muted">I have a hunger of wolves.</span></div>
  <div class="tok-pair"><span class="tok-who">Chi è fluente</span><b>I'm starving.</b></div>
</div>

<p class="below">Pensiamo che il modello faccia lo stesso.</p>

Note: Il mito nasce da un'esperienza vera, la nostra. Quando impariamo una lingua e non abbiamo ancora esperienza in quella lingua, abbiamo l'idea chiara in italiano e la traduciamo: il risultato è una lingua poco fluida. Chi è fluente non traduce, pensa e parla direttamente nella lingua. Il mito attribuisce al modello lo schema di chi inizia.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Un'esperienza per ogni lingua

<p class="rm-q">Lo stesso concetto, vissuto in più lingue.</p>

<svg class="xp" viewBox="0 0 1190 330" role="img" aria-label="Più esperienze in lingue diverse portano allo stesso concetto, per la persona fluente e per l'LLM">
<defs><marker id="xp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah"/></marker></defs>
<text x="0" y="26" class="xp-tag">persona fluente</text>
<rect x="0" y="101" width="300" height="64" rx="12" class="xp-chip"/>
<text x="20" y="129" class="xp-main">«Ho una fame da lupi»</text>
<text x="20" y="153" class="xp-sub">a cena, in Italia</text>
<line x1="300" y1="133" x2="392" y2="165" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="0" y="215" width="300" height="64" rx="12" class="xp-chip"/>
<text x="20" y="243" class="xp-main">«I'm starving»</text>
<text x="20" y="267" class="xp-sub">dopo il lavoro, a Londra</text>
<line x1="300" y1="247" x2="392" y2="165" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="398" y="125" width="180" height="80" rx="14" class="xp-c"/>
<text x="488" y="174" class="xp-ct" text-anchor="middle">il concetto</text>
<text x="600" y="26" class="xp-tag">LLM</text>
<rect x="600" y="50" width="300" height="64" rx="12" class="xp-chip"/>
<text x="620" y="78" class="xp-main">«Ho fame»</text>
<text x="620" y="102" class="xp-sub">testi in italiano</text>
<line x1="900" y1="82" x2="992" y2="160" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="600" y="128" width="300" height="64" rx="12" class="xp-chip"/>
<text x="620" y="156" class="xp-main">«I'm hungry»</text>
<text x="620" y="180" class="xp-sub">testi in inglese</text>
<line x1="900" y1="160" x2="992" y2="160" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="600" y="206" width="300" height="64" rx="12" class="xp-chip"/>
<text x="620" y="234" class="xp-main">«我饿了»</text>
<text x="620" y="258" class="xp-sub">testi in cinese</text>
<line x1="900" y1="238" x2="992" y2="160" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="998" y="120" width="180" height="80" rx="14" class="xp-c"/>
<text x="1088" y="169" class="xp-ct" text-anchor="middle">il concetto</text>
</svg>

<p class="var-foot">Sembra ridondante. È ciò che rende fluenti.</p>

Note: L'idea di fondo: si arriva sempre al concetto, ma con una duplicazione dell'esperienza. Chi parla bene una seconda lingua ci ha vissuto (all'estero, con amici, con un partner): ha esperienze sensoriali e relazionali in quella lingua, che non ha nella lingua madre, e dalla parola va dritto al concetto senza tradurre (modello gerarchico rivisto, Kroll e Stewart, 1994). L'LLM è uguale: è addestrato sugli stessi concetti scritti in italiano, in inglese, in cinese. Sembra uno spreco, basterebbe tradurre; invece è proprio questa ridondanza che rende fluenti, le persone e il modello.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Ricordi e training

<div class="cmp">
  <div><span class="tag det">persona</span></div><div></div><div><span class="tag det">LLM</span></div>
  <div>ricordi in ogni lingua</div><div class="cmp-eq">↔</div><div>training in ogni lingua</div>
  <div>un solo cervello</div><div class="cmp-eq">↔</div><div>un solo modello</div>
  <div>concetti in comune</div><div class="cmp-eq">↔</div><div>concetti in comune</div>
</div>

<p class="var-foot">Il duplicato è l'esperienza, non il cervello.</p>

Note: Riconcilia con la pagina prima: lo stesso concetto, raggiunto da ogni lingua con le sue esperienze. Per le persone sono i ricordi: tornano meglio nella lingua in cui sono stati vissuti (Marian e Neisser, 2000), le parolacce colpiscono di più nella lingua madre (Harris, Ayçiçeği e Gleason, 2003), certe parole vissute non si traducono (Pavlenko, 2005). Ma la rete è una sola: ad alta competenza le lingue usano in gran parte la stessa rete (Perani e Abutalebi, 2005). Per l'LLM è il training: un solo modello, addestrato su testi di ogni lingua, con concetti in gran parte condivisi (Anthropic, 2025).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Un solo vocabolario

<div class="card solo tok-cmp big">
  <div class="card-title">La stessa risposta, token per token <span class="muted">· o200k_base, esempio</span></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-it.svg" alt="">Italiano</span><div class="tok-chips tok-ids"><span><b>E</b><i>36</i></span><span><b>cco</b><i>48819</i></span><span><b> la</b><i>557</i></span><span><b> funzione</b><i>164999</i></span><span class="same"><b> in</b><i>306</i></span><span class="same"><b> Python</b><i>26534</i></span><span class="same"><b>.</b><i>13</i></span></div><b>7</b></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-gb.svg" alt="">Inglese</span><div class="tok-chips tok-ids"><span><b>Here</b><i>12253</i></span><span><b> is</b><i>382</i></span><span><b> the</b><i>290</i></span><span><b> function</b><i>1114</i></span><span class="same"><b> in</b><i>306</i></span><span class="same"><b> Python</b><i>26534</i></span><span class="same"><b>.</b><i>13</i></span></div><b>7</b></div>
</div>

<p class="below">Circa 200.000 token per tutte le lingue: stesso pezzo, stesso numero.</p>

Note: Non c'è un modello per lingua né un traduttore in fondo: un solo addestramento su testi misti, un solo vocabolario di token. A ogni passo il modello sceglie il token successivo tra tutti, di qualunque lingua: se il contesto è italiano, i più probabili sono italiani. Tokenizer o200k_base di OpenAI, aperto, come esempio: quello di Claude non è pubblico. Per Llama 2 il 90% circa dei dati di addestramento era in inglese.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Dal carattere ai byte

<p class="rm-q">Un byte va da 0 a 255 (00-FF): UTF-8 ne usa uno solo fino a 127, poi 2, 3 o 4.</p>

<div class="utf8">

| Carattere | Numero Unicode | Byte UTF-8 (esadecimali) |
|:---:|:---:|:---|
| a | 97 | <span class="bt">61</span> |
| è | 232 | <span class="bt">C3</span> <span class="bt">A8</span> |
| 我 | 25105 | <span class="bt">E6</span> <span class="bt">88</span> <span class="bt">91</span> |
| 饿 | 39295 | <span class="bt">E9</span> <span class="bt">A5</span> <span class="bt">BF</span> |

</div>

<p class="below">Il tokenizer non vede caratteri: vede solo byte.</p>

Note: Prima di parlare di token: come si scrive un testo nel computer. Unicode dà un numero a ogni carattere di ogni lingua (a = 97, è = 232, 我 = 25105, 饿 = 39295). Il file però è fatto di byte, e un byte va da 0 a 255. UTF-8, la codifica usata quasi ovunque, usa un byte solo per i numeri da 0 a 127 (le lettere inglesi, i numeri, la punteggiatura); per gli altri usa 2, 3 o 4 byte, perché una parte di ogni byte serve a dire quanti byte compongono il carattere: 2 per le lettere accentate (è = 232 → C3 A8), 3 per i caratteri cinesi. Il tokenizer lavora su questi byte, non sui caratteri.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Un dizionario per tutte le lingue

<div class="card solo tok-cmp langs">
  <div class="card-title">o200k_base: pezzo e numero</div>
  <div class="tok-pair"><span class="tok-who">Italiano</span><div class="tok-chips tok-ids"><span><b>per</b><i>543</i></span><span><b>ché</b><i>27299</i></span><span><b> è</b><i>6272</i></span><span><b> già</b><i>56554</i></span><span><b> così</b><i>59440</i></span></div></div>
  <div class="tok-pair"><span class="tok-who">Hindi</span><div class="tok-chips tok-ids"><span><b>म</b><i>1637</i></span><span><b>ुझे</b><i>45001</i></span><span><b> भू</b><i>124274</i></span><span><b>ख</b><i>6087</i></span><span><b> लगी</b><i>101063</i></span><span><b> है</b><i>2487</i></span></div></div>
  <div class="tok-pair"><span class="tok-who">Urdu</span><div class="tok-chips tok-ids"><span><b>مج</b><i>95524</i></span><span><b>ھے</b><i>68133</i></span><span><b> بھ</b><i>42082</i></span><span><b>وک</b><i>78831</i></span><span><b> ل</b><i>1358</i></span><span><b>گی</b><i>15685</i></span><span><b> ہے</b><i>6825</i></span></div></div>
  <div class="tok-pair callout-row"><span class="tok-who">Cinese</span><div class="tok-chips tok-ids"><span><b>我</b><i>7522</i></span><span class="byte"><b>E9</b><i>165</i></span><span class="byte hl"><b>A5 BF</b><i>12297</i><em class="callout">↑ come in 西 («ovest»): frequente, un token</em></span><span><b>了</b><i>4531</i></span></div></div>
  <div class="tok-pair callout-row"><span class="tok-who">鱻 (raro)</span><div class="tok-chips tok-ids"><div class="grp"><span class="byte"><b>E9</b><i>165</i></span><span class="byte"><b>B1</b><i>109</i></span><span class="byte"><b>BB</b><i>119</i></span><em class="callout">↑ un carattere, tre token: nessuna coppia frequente</em></div></div></div>
</div>

Note: Lo stesso vocabolario di 200.019 token per tutte le scritture: lettere accentate, devanagari (hindi: «mujhe bhookh lagi hai», ho fame), scrittura araba (urdu, la stessa frase), caratteri cinesi (我饿了, ho fame). Ogni carattere nel computer è scritto come una sequenza di byte (UTF-8: un carattere cinese usa 3 byte). Ciò che è frequente nei testi di addestramento ha il suo pezzo; ciò che è raro viene spezzato nei suoi byte: 饿 (affamato) diventa E9 + A5 BF, il rarissimo 鱻 diventa E9 + B1 + BB. Il byte E9 ha lo stesso numero, 165, in tutti e due. Così il vocabolario scrive qualsiasi testo; le lingue meno presenti si spezzano in più pezzi e costano più token. Perché A5 BF è un token solo: il vocabolario si costruisce (BPE) partendo dai 256 byte e unendo, un passo alla volta, le coppie più frequenti nei testi di addestramento. A5 BF è la coda di più caratteri cinesi (䥿 奿 楿 祿 西 饿), tra cui 西, «ovest», comunissimo: la coppia è stata unita (12297). 饿 non ha un token suo e usa E9 + A5 BF. Di 鱻 nessuna coppia è frequente (B1 BB non è un token): restano i tre byte di base. Caratteri frequenti hanno il token intero: 好 = E5 A5 BD = 8061.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## L'italiano costa di più?

<div class="card solo tok-cmp big c9">
  <div class="card-title">Controlla che l'autenticazione funzioni correttamente.</div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-it.svg" alt=""><span>Italiano<br><small class="yr">2024</small></span></span><div class="tok-chips mech"><span>Cont</span><span>roll</span><span>a</span><span> che</span><span> l</span><span>'aut</span><span>entic</span><span>azione</span><span> fun</span><span>zioni</span><span> corre</span><span>tt</span><span>amente</span><span>.</span></div><b>14</b></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-gb.svg" alt=""><span>Inglese<br><small class="yr">2024</small></span></span><div class="tok-chips mech"><span>Check</span><span> that</span><span> authentication</span><span> works</span><span> correctly</span><span>.</span></div><b>6</b></div>
  <div class="card-title sep">Esempio estremo: in media, su 4 frasi, l'italiano costa <b>il 15% in più</b></div>
</div>

<p class="below muted">Tokenizer aperto (o200k_base), come esempio: quello di Claude non è pubblico.</p>

Note: Stessa frase, stesso tokenizer del 2024 (o200k_base): 14 token in italiano, 6 in inglese. Le parole lunghe e flesse dell'italiano si spezzano (autenticazione, correttamente), quelle inglesi sono un token ciascuna. È un esempio scelto per mostrarlo: in media, su 4 frasi d'esempio misurate con tiktoken, l'italiano costa il 15% in più (38 token contro 33); con i tokenizer più vecchi la differenza era maggiore (+30% con cl100k nel 2023, +47% con GPT-2 nel 2019). Più token vuol dire più costo e più finestra di contesto occupata.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Dentro il modello

<p class="rm-q">L'esperimento di Anthropic (2025): «il contrario di piccolo» in tre lingue.</p>

<svg class="nn2" viewBox="0 0 1120 380" role="img" aria-label="Rete neurale: tre parole in tre lingue entrano, al centro si accendono gli stessi nodi per il concetto, escono tre parole nella lingua della domanda">
<text x="150" y="28" text-anchor="middle" class="nn2-h">layer di ingresso</text>
<text x="560" y="28" text-anchor="middle" class="nn2-h">layer interni</text>
<text x="970" y="28" text-anchor="middle" class="nn2-h">layer di uscita</text>
<line x1="240" y1="95" x2="470" y2="80" class="nn2-l"/>
<line x1="240" y1="95" x2="470" y2="130" class="nn2-l"/>
<line x1="240" y1="95" x2="470" y2="180" class="nn2-l"/>
<line x1="240" y1="95" x2="470" y2="230" class="nn2-l"/>
<line x1="240" y1="95" x2="470" y2="280" class="nn2-l"/>
<line x1="240" y1="95" x2="470" y2="330" class="nn2-l"/>
<line x1="240" y1="190" x2="470" y2="80" class="nn2-l"/>
<line x1="240" y1="190" x2="470" y2="130" class="nn2-l"/>
<line x1="240" y1="190" x2="470" y2="180" class="nn2-l"/>
<line x1="240" y1="190" x2="470" y2="230" class="nn2-l"/>
<line x1="240" y1="190" x2="470" y2="280" class="nn2-l"/>
<line x1="240" y1="190" x2="470" y2="330" class="nn2-l"/>
<line x1="240" y1="285" x2="470" y2="80" class="nn2-l"/>
<line x1="240" y1="285" x2="470" y2="130" class="nn2-l"/>
<line x1="240" y1="285" x2="470" y2="180" class="nn2-l"/>
<line x1="240" y1="285" x2="470" y2="230" class="nn2-l"/>
<line x1="240" y1="285" x2="470" y2="280" class="nn2-l"/>
<line x1="240" y1="285" x2="470" y2="330" class="nn2-l"/>
<line x1="470" y1="80" x2="650" y2="80" class="nn2-l"/>
<line x1="470" y1="80" x2="650" y2="130" class="nn2-l"/>
<line x1="470" y1="80" x2="650" y2="180" class="nn2-l"/>
<line x1="470" y1="80" x2="650" y2="230" class="nn2-l"/>
<line x1="470" y1="80" x2="650" y2="280" class="nn2-l"/>
<line x1="470" y1="80" x2="650" y2="330" class="nn2-l"/>
<line x1="470" y1="130" x2="650" y2="80" class="nn2-l"/>
<line x1="470" y1="130" x2="650" y2="130" class="nn2-l"/>
<line x1="470" y1="130" x2="650" y2="180" class="nn2-l"/>
<line x1="470" y1="130" x2="650" y2="230" class="nn2-l"/>
<line x1="470" y1="130" x2="650" y2="280" class="nn2-l"/>
<line x1="470" y1="130" x2="650" y2="330" class="nn2-l"/>
<line x1="470" y1="180" x2="650" y2="80" class="nn2-l"/>
<line x1="470" y1="180" x2="650" y2="130" class="nn2-l"/>
<line x1="470" y1="180" x2="650" y2="180" class="nn2-l"/>
<line x1="470" y1="180" x2="650" y2="230" class="nn2-l"/>
<line x1="470" y1="180" x2="650" y2="280" class="nn2-l"/>
<line x1="470" y1="180" x2="650" y2="330" class="nn2-l"/>
<line x1="470" y1="230" x2="650" y2="80" class="nn2-l"/>
<line x1="470" y1="230" x2="650" y2="130" class="nn2-l"/>
<line x1="470" y1="230" x2="650" y2="180" class="nn2-l"/>
<line x1="470" y1="230" x2="650" y2="230" class="nn2-l"/>
<line x1="470" y1="230" x2="650" y2="280" class="nn2-l"/>
<line x1="470" y1="230" x2="650" y2="330" class="nn2-l"/>
<line x1="470" y1="280" x2="650" y2="80" class="nn2-l"/>
<line x1="470" y1="280" x2="650" y2="130" class="nn2-l"/>
<line x1="470" y1="280" x2="650" y2="180" class="nn2-l"/>
<line x1="470" y1="280" x2="650" y2="230" class="nn2-l"/>
<line x1="470" y1="280" x2="650" y2="280" class="nn2-l"/>
<line x1="470" y1="280" x2="650" y2="330" class="nn2-l"/>
<line x1="470" y1="330" x2="650" y2="80" class="nn2-l"/>
<line x1="470" y1="330" x2="650" y2="130" class="nn2-l"/>
<line x1="470" y1="330" x2="650" y2="180" class="nn2-l"/>
<line x1="470" y1="330" x2="650" y2="230" class="nn2-l"/>
<line x1="470" y1="330" x2="650" y2="280" class="nn2-l"/>
<line x1="470" y1="330" x2="650" y2="330" class="nn2-l"/>
<line x1="650" y1="80" x2="880" y2="95" class="nn2-l"/>
<line x1="650" y1="80" x2="880" y2="190" class="nn2-l"/>
<line x1="650" y1="80" x2="880" y2="285" class="nn2-l"/>
<line x1="650" y1="130" x2="880" y2="95" class="nn2-l"/>
<line x1="650" y1="130" x2="880" y2="190" class="nn2-l"/>
<line x1="650" y1="130" x2="880" y2="285" class="nn2-l"/>
<line x1="650" y1="180" x2="880" y2="95" class="nn2-l"/>
<line x1="650" y1="180" x2="880" y2="190" class="nn2-l"/>
<line x1="650" y1="180" x2="880" y2="285" class="nn2-l"/>
<line x1="650" y1="230" x2="880" y2="95" class="nn2-l"/>
<line x1="650" y1="230" x2="880" y2="190" class="nn2-l"/>
<line x1="650" y1="230" x2="880" y2="285" class="nn2-l"/>
<line x1="650" y1="280" x2="880" y2="95" class="nn2-l"/>
<line x1="650" y1="280" x2="880" y2="190" class="nn2-l"/>
<line x1="650" y1="280" x2="880" y2="285" class="nn2-l"/>
<line x1="650" y1="330" x2="880" y2="95" class="nn2-l"/>
<line x1="650" y1="330" x2="880" y2="190" class="nn2-l"/>
<line x1="650" y1="330" x2="880" y2="285" class="nn2-l"/>
<rect x="440" y="150" width="240" height="110" rx="18" class="nn2-cb"/><rect x="440" y="150" width="240" height="110" rx="18" class="nn2-c"/>
<circle cx="470" cy="80" r="13" class="nn2-n"/>
<circle cx="470" cy="130" r="13" class="nn2-n"/>
<circle cx="470" cy="180" r="13" class="nn2-n hot"/>
<circle cx="470" cy="230" r="13" class="nn2-n hot"/>
<circle cx="470" cy="280" r="13" class="nn2-n"/>
<circle cx="470" cy="330" r="13" class="nn2-n"/>
<circle cx="650" cy="80" r="13" class="nn2-n"/>
<circle cx="650" cy="130" r="13" class="nn2-n"/>
<circle cx="650" cy="180" r="13" class="nn2-n hot"/>
<circle cx="650" cy="230" r="13" class="nn2-n hot"/>
<circle cx="650" cy="280" r="13" class="nn2-n"/>
<circle cx="650" cy="330" r="13" class="nn2-n"/>
<text x="560" y="200" text-anchor="middle" class="nn2-ct">piccolo</text><text x="560" y="230" text-anchor="middle" class="nn2-ct">+ contrario</text><text x="560" y="372" text-anchor="middle" class="nn2-cl">concetto condiviso</text>
<rect x="60" y="69" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="104" text-anchor="middle" class="nn2-t">small</text>
<rect x="60" y="164" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="199" text-anchor="middle" class="nn2-t">piccolo</text>
<rect x="60" y="259" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="294" text-anchor="middle" class="nn2-t">小</text>
<rect x="880" y="69" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="104" text-anchor="middle" class="nn2-t">large</text>
<rect x="880" y="164" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="199" text-anchor="middle" class="nn2-t">grande</text>
<rect x="880" y="259" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="294" text-anchor="middle" class="nn2-t">大</text>
</svg>

<p class="var-foot">La lingua conta all'ingresso e all'uscita; dentro, il concetto è lo stesso.</p>

Note: L'esperimento è della ricerca di Anthropic «Tracing the thoughts of a large language model» (2025): si chiede a Claude il contrario di «piccolo» in inglese, francese e cinese (qui l'italiano al posto del francese) e si guarda che cosa si accende dentro. Nei layer di ingresso le parole sono ancora legate alla loro lingua; nei layer interni si accendono le stesse caratteristiche per «piccolo» e per «contrario», qualunque sia la lingua; nei layer di uscita il concetto «grande» diventa una parola nella lingua della domanda. Più il modello è grande, più concetti condivide tra le lingue. Il centro però non è neutro: in Llama 2 gli strati intermedi sono più vicini all'inglese (Wendler et al., 2024).

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="2" -->
## In che lingua pensa un LLM?

<div class="ex-corner q"><span>Risposta 2</span></div>

<p class="answer">Per concetti. Ma ha imparato soprattutto in inglese.*</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>Non traduce: un modello, un vocabolario.</span></div>
  <div class="tk"><b>2</b><span>Concetti condivisi, la lingua ai bordi.</span></div>
  <div class="tk"><b>3</b><span>L'inglese domina i dati ed è più sintetico: l'italiano costa il 15% in più.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://www.anthropic.com/research/tracing-thoughts-language-model" target="_blank">Anthropic · «Tracing the thoughts of a large language model» (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2402.10588" target="_blank">Wendler et al. · «Do Llamas Work in English?» (ACL 2024)</a></li>
    <li><a href="https://aclanthology.org/2025.findings-acl.1350" target="_blank">Zhong et al. · la lingua interna dei modelli non inglesi (2025)</a></li>
    <li><a href="https://doi.org/10.1006/jmla.1994.1008" target="_blank">Kroll e Stewart · modello gerarchico rivisto (1994)</a></li>
  </ul>
</div>

<p class="fn">* Misurato su modelli addestrati in inglese (Llama 2). Nei modelli giapponesi e cinesi compare anche la loro lingua.</p>

Note: La risposta da portare a casa, anche per un cliente: il modello non traduce, lavora su concetti in gran parte condivisi tra le lingue; ma è addestrato soprattutto in inglese, quindi ha visto più esempi in inglese, e l'inglese è anche più sintetico (l'italiano costa circa il 15% di token in più). L'asterisco: la «lingua interna» inglese è misurata su modelli addestrati soprattutto in inglese, come Llama 2; nei modelli giapponesi (Swallow, LLM-jp) dentro compaiono sia il giapponese sia l'inglese (Zhong et al., ACL 2025), e in Qwen1.5 negli strati intermedi l'inglese non compare (Getting More from Less, EMNLP 2024). Conta la lingua su cui il modello ha imparato di più. Se la qualità in italiano conta, va misurata sul caso d'uso. Nel box le fonti da cui partire: la ricerca di Anthropic sui concetti condivisi, lo studio sugli strati intermedi di Llama 2, il modello gerarchico rivisto di Kroll e Stewart sui bilingui.

<!-- tags: all -->

---

# Grazie

<!-- tags: all -->
