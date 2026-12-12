<!-- lang: en -->

# Everything You Always Wanted to Know About AI*

### <span class="cover-sub">*But Were Afraid to Ask</span>

<!-- tags: all -->

---

<!-- .slide: class="example q-open" data-section="1 · What is an LLM, really?" -->
## What is an LLM, really?

<div class="ex-corner q"><span>Question 1</span></div>

<p class="rm-q">You often hear:</p>

<div class="quotes">
  <div class="qt c0">“It's artificial intelligence.”</div>
  <div class="qt c1">“It's just an algorithm.”</div>
  <div class="qt c2">“It's a stochastic parrot.”</div>
  <div class="qt c3">“It's a search engine.”</div>
</div>

Note: Four phrases that go around on LinkedIn and in comments, each one taken apart by one of the following pages. “It's artificial intelligence”: LLM used as a synonym for AI, machine learning and deep learning; “It's just an algorithm”: as if someone had written the rules. Both are answered by the next page, “Not synonyms”. “Stochastic parrot”: the phrase is by Bender, Gebru, McMillan-Major and Mitchell (2021), often attributed to Chomsky, who in 2023 in the New York Times (with Roberts and Watumull) called it “a lumbering statistical engine for pattern matching”; it is half true, and it is the page on the next token. “It's a search engine”: in 11,429 real programming conversations (WildChat) several users expect web access, code execution and memory across sessions; it is the page on weights. Ask the audience: which of the four have you heard, or said, to a client?

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Not synonyms

<svg class="nest" viewBox="0 0 1120 480" role="img" aria-label="Sets one inside the other: AI, machine learning, deep learning, transformer, LLM">
<ellipse cx="560" cy="242" rx="556" ry="232" class="nest-b"/>
<text x="560" y="48" text-anchor="middle" class="nest-n">AI</text>
<text x="560" y="74" text-anchor="middle" class="nest-d">systems that learn, reason or decide</text>
<ellipse cx="560" cy="286" rx="480" ry="188" class="nest-b"/>
<text x="560" y="136" text-anchor="middle" class="nest-n">Machine learning</text>
<text x="560" y="162" text-anchor="middle" class="nest-d">models that learn from data</text>
<ellipse cx="560" cy="330" rx="400" ry="144" class="nest-b"/>
<text x="560" y="224" text-anchor="middle" class="nest-n">Deep learning</text>
<text x="560" y="250" text-anchor="middle" class="nest-d">multilayer neural networks</text>
<ellipse cx="560" cy="374" rx="320" ry="100" class="nest-b"/>
<text x="560" y="312" text-anchor="middle" class="nest-n">Transformer*</text>
<text x="560" y="338" text-anchor="middle" class="nest-d">attention: each token weighs all the others</text>
<ellipse cx="560" cy="418" rx="240" ry="56" class="nest-hot"/>
<text x="560" y="410" text-anchor="middle" class="nest-n hot">LLM</text>
<text x="560" y="440" text-anchor="middle" class="nest-d hot">predicts the next token</text>
</svg>

<p class="fn">* 2017, Vaswani et al. · “Attention Is All You Need”: the paper that introduced the transformer.</p>

Note: They are not synonyms: each term sits inside the previous one. AI is the whole field, including systems with hand-written rules (expert systems, classic chess engines). Machine learning: the program derives the rules from examples instead of being given them. Deep learning: machine learning with neural networks of many layers. Transformer: the architecture proposed by Google in 2017 (“Attention Is All You Need”), behind GPT, Claude, Gemini, Llama; its core is the attention mechanism: for each token the model computes how much each of the other tokens in the context weighs (the attention matrix), so “the” in “The cat climbed onto the” looks mostly at “cat” and “climbed”. LLM: a very large transformer, trained on a huge amount of text with a single task, predicting the next token. A computer vision model is deep learning but not an LLM; a classic spam filter is machine learning but not deep learning.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## AI

<p class="rm-q">Two ways to play chess.</p>

<div class="coin-row chess">
<figure><span class="vlab">Deep Blue, 1997</span><img src="img/deep-blue.jpg" alt="A grandmaster with his head in his hands in front of the chessboard; opposite, an operator moves the pieces for the computer, with a monitor and two computing cabinets"><figcaption><b class="emp">Searches</b><b>200 million positions per second</b>,<br>with parameters tuned on thousands of master games</figcaption></figure>
<figure><span class="vlab">AlphaZero, 2017</span><img src="img/alphazero.jpg" alt="Hundreds of small chessboards flow into a layered neural network, which points to a move on a large chessboard"><figcaption><b class="emp">Learns</b>Millions of games against itself,<br><b>60,000 positions per second</b></figcaption></figure>
</div>

<p class="var-foot">One calculates, the other has learned: both are AI.*</p>

<p class="fn">* Under the European AI Act (recital 12) a system with only rules written by people is not an “AI system”.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## One token at a time

<p class="rm-q">A single task: predict the next token. Then repeat.</p>

<svg class="nxt" viewBox="0 0 1120 300" role="img" aria-label="The text “The cat climbed onto the” and the probabilities of the next token: roof, sofa, bed, table">
<defs><marker id="nxt-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="nxt-ah"/></marker></defs>
<rect x="0" y="115" width="380" height="70" rx="12" class="nxt-ctx"/>
<text x="190" y="160" text-anchor="middle" class="nxt-t">The cat climbed onto the</text>
<line x1="390" y1="150" x2="490" y2="150" class="nxt-ln" marker-end="url(#nxt-a)"/>
<text x="510" y="58" class="nxt-tok">roof</text><rect x="660" y="26" width="380" height="44" rx="8" class="nxt-bar hot"/><text x="1052" y="58" class="nxt-p">42%</text>
<text x="510" y="128" class="nxt-tok">sofa</text><rect x="660" y="96" width="190" height="44" rx="8" class="nxt-bar"/><text x="862" y="128" class="nxt-p">21%</text>
<text x="510" y="198" class="nxt-tok">bed</text><rect x="660" y="166" width="109" height="44" rx="8" class="nxt-bar"/><text x="781" y="198" class="nxt-p">12%</text>
<text x="510" y="268" class="nxt-tok">table</text><rect x="660" y="236" width="72" height="44" rx="8" class="nxt-bar"/><text x="744" y="268" class="nxt-p">8%</text>
</svg>

<p class="var-foot">The chosen token is appended to the text, and it starts again.</p>

Note: That is all an LLM does: given the text so far, it computes a probability for each of the roughly 200,000 tokens in the vocabulary, picks one, appends it to the text and starts again. A 500-token answer is 500 turns of this loop. The percentages here are an example, not measured. Which token it picks, the most likely one or one at random among the most likely, is question 4 (“Why does the same question get different answers?”). Saying “it predicts the next word” does not mean “it is trivial”: to predict it well the model had to learn grammar, facts, styles, reasoning.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Weights, not a database

<p class="rm-q">Llama 3 70B (Meta, 2024): how much it read, how much it weighs.</p>

<div class="wvs">
  <div class="wv"><b>15 trillion</b><span>tokens read</span><span class="key">≈ 60 TB of text</span></div>
  <div class="wv-arrow">→<span>training</span></div>
  <div class="wv hot"><b>70 billion</b><span>weights</span><span class="key">≈ 140 GB</span></div>
</div>

<p class="var-foot">About 400 times smaller: it does not keep the texts, it reconstructs their meaning.</p>

Note: Public figures for an open model: Llama 3 70B was pretrained on over 15 trillion tokens (Meta, 2024); at about 4 bytes per token that is 60 TB of text. The model is 70 billion numbers (the weights), 140 GB at 16 bits. There is no room to keep the texts: training adjusts the weights so they predict text well, and what remains is a lossy compression (Karpathy: “a lossy zip of the internet”). That is why it does not look things up: it reconstructs, and where it has seen little it reconstructs badly (question 5, making things up). And it only knows what was in the texts up to the collection date, the cutoff: anything else it can only know if we pass it in the context (or with a search tool, which is software around the model).

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="1" -->
## What is an LLM, really?

<div class="ex-corner q"><span>Answer 1</span></div>

<p class="answer">It predicts the next token. No lookup: it reconstructs.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>AI, machine learning, deep learning, LLM: nested, not synonyms.</span></div>
  <div class="tk"><b>2</b><span>A single task: the next token, one turn at a time.</span></div>
  <div class="tk"><b>3</b><span>It knows what is in the weights, up to the cutoff: no archive to consult.</span></div>
</div>

<div class="deep long">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://arxiv.org/abs/1706.03762" target="_blank">Vaswani et al. · “Attention Is All You Need” (2017)</a></li>
    <li><a href="https://ai.meta.com/blog/meta-llama-3/" target="_blank">Meta · “Introducing Meta Llama 3” (2024)</a></li>
    <li><a href="https://www.youtube.com/watch?v=zjkBMFhNj_g" target="_blank">Karpathy · “Intro to Large Language Models” (video, 2023)</a></li>
    <li><a href="https://www.youtube.com/watch?v=wjZofJX0v4M" target="_blank">3Blue1Brown · “But what is a GPT?” (video, 2024)</a></li>
    <li><a href="https://doi.org/10.1145/3442188.3445922" target="_blank">Bender et al. · “On the Dangers of Stochastic Parrots” (2021)</a></li>
    <li><a href="https://arxiv.org/abs/2510.25662" target="_blank">O'Brien et al. · user misconceptions, from WildChat (2025)</a></li>
    <li><a href="https://doi.org/10.1016/S0004-3702(01)00129-1" target="_blank">Campbell, Hoane, Hsu · “Deep Blue” (2002)</a></li>
    <li><a href="https://doi.org/10.1126/science.aar6404" target="_blank">Silver et al. · AlphaZero, “Science” (2018)</a></li>
  </ul>
</div>

Note: The answer to take home, also for a client: an LLM is a special case of deep learning, hence of machine learning, hence of AI; it does one thing, predicting the next token, and repeats it until the end of the answer. What it knows is in the weights, lossily compressed, and stops at the cutoff: for recent or precise facts you need to give it the documents in the context. In the box: the transformer paper, the Llama 3 figures, and two videos that explain it well to developers.

<!-- tags: all -->

---

<!-- .slide: class="example q-open" data-section="2 · What language does an LLM think in?" -->
## What language does an LLM think in?

<div class="ex-corner q"><span>Question 2</span></div>

<p class="rm-q">You often hear: “it thinks in English, then translates.”</p>

<div class="pipe wide">
  <div class="pipe-step">Prompt<br><span class="key">in Italian</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Translates</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Thinks<br><span class="key">in English</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Translates</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Answer<br><span class="key">in Italian</span></div>
</div>

Note: The myth, as it goes around on LinkedIn. Ask the audience: who believes it? Then we take it apart in three steps: how the model is built, how much Italian costs, what research says.

<!-- tags: all -->

---

## Where the myth comes from

<p class="rm-q">People learning a new language start from their own and translate.</p>

<div class="pipe">
  <div class="pipe-step">Idea<br><span class="key">in Italian</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Translates<br><span class="key">word by word</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Sentence<br><span class="key">not fluent</span></div>
</div>

<div class="card solo">
  <div class="card-title">«Ho una fame da lupi.»</div>
  <div class="tok-pair"><span class="tok-who">Beginner</span><span class="muted">I have a hunger of wolves.</span></div>
  <div class="tok-pair"><span class="tok-who">Fluent</span><b>I'm starving.</b></div>
</div>

<p class="below">We assume the model does the same.</p>

Note: The myth comes from a real experience, our own. When we learn a language and have no experience in it yet, we have the idea clear in Italian and translate it: the result is language that is not fluent. Fluent speakers don't translate, they think and speak directly in the language. The myth attributes the beginner's pattern to the model.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Experience in every language

<p class="rm-q">The same concept, lived in several languages.</p>

<svg class="xp" viewBox="0 0 1190 330" role="img" aria-label="Several experiences in different languages lead to the same concept, for the fluent speaker and for the LLM">
<defs><marker id="xp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah"/></marker></defs>
<text x="0" y="26" class="xp-tag">fluent speaker</text>
<rect x="0" y="101" width="300" height="64" rx="12" class="xp-chip"/>
<text x="20" y="129" class="xp-main">«Ho una fame da lupi»</text>
<text x="20" y="153" class="xp-sub">at dinner, in Italy</text>
<line x1="300" y1="133" x2="392" y2="165" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="0" y="215" width="300" height="64" rx="12" class="xp-chip"/>
<text x="20" y="243" class="xp-main">«I'm starving»</text>
<text x="20" y="267" class="xp-sub">after work, in London</text>
<line x1="300" y1="247" x2="392" y2="165" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="398" y="125" width="180" height="80" rx="14" class="xp-c"/>
<text x="488" y="174" class="xp-ct" text-anchor="middle">the concept</text>
<text x="600" y="26" class="xp-tag">LLM</text>
<rect x="600" y="50" width="300" height="64" rx="12" class="xp-chip"/>
<text x="620" y="78" class="xp-main">«Ho fame»</text>
<text x="620" y="102" class="xp-sub">text in Italian</text>
<line x1="900" y1="82" x2="992" y2="160" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="600" y="128" width="300" height="64" rx="12" class="xp-chip"/>
<text x="620" y="156" class="xp-main">«I'm hungry»</text>
<text x="620" y="180" class="xp-sub">text in English</text>
<line x1="900" y1="160" x2="992" y2="160" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="600" y="206" width="300" height="64" rx="12" class="xp-chip"/>
<text x="620" y="234" class="xp-main">«我饿了»</text>
<text x="620" y="258" class="xp-sub">text in Chinese</text>
<line x1="900" y1="238" x2="992" y2="160" class="xp-ln" marker-end="url(#xp-a)"/>
<rect x="998" y="120" width="180" height="80" rx="14" class="xp-c"/>
<text x="1088" y="169" class="xp-ct" text-anchor="middle">the concept</text>
</svg>

<p class="var-foot">It looks redundant. It is what makes you fluent.</p>

Note: The underlying idea: you always reach the concept, but with a duplication of experience. People who speak a second language well have lived in it (abroad, with friends, with a partner): they have sensory and relational experiences in that language that they don't have in their mother tongue, and they go from the word straight to the concept without translating (revised hierarchical model, Kroll and Stewart, 1994). The LLM is the same: it is trained on the same concepts written in Italian, English, Chinese. It looks like waste, translating would be enough; instead it is exactly this redundancy that makes people and the model fluent.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Memories and training

<div class="cmp">
  <div><span class="tag det">person</span></div><div></div><div><span class="tag det">LLM</span></div>
  <div>memories in every language</div><div class="cmp-eq">↔</div><div>training in every language</div>
  <div>one brain</div><div class="cmp-eq">↔</div><div>one model</div>
  <div>shared concepts</div><div class="cmp-eq">↔</div><div>shared concepts</div>
</div>

<p class="var-foot">What is duplicated is the experience, not the brain.</p>

Note: It reconciles with the previous page: the same concept, reached from each language through its own experiences. For people these are memories: they come back more easily in the language they were lived in (Marian and Neisser, 2000), swear words hit harder in the mother tongue (Harris, Ayçiçeği and Gleason, 2003), some lived words don't translate (Pavlenko, 2005). But there is one network: at high proficiency languages largely use the same network (Perani and Abutalebi, 2005). For the LLM it is training: one model, trained on text in every language, with largely shared concepts (Anthropic, 2025).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## One vocabulary

<div class="card solo tok-cmp big">
  <div class="card-title">The same answer, token by token <span class="muted">· o200k_base, example</span></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-it.svg" alt="">Italian</span><div class="tok-chips tok-ids"><span><b>E</b><i>36</i></span><span><b>cco</b><i>48819</i></span><span><b> la</b><i>557</i></span><span><b> funzione</b><i>164999</i></span><span class="same"><b> in</b><i>306</i></span><span class="same"><b> Python</b><i>26534</i></span><span class="same"><b>.</b><i>13</i></span></div><b>7</b></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-gb.svg" alt="">English</span><div class="tok-chips tok-ids"><span><b>Here</b><i>12253</i></span><span><b> is</b><i>382</i></span><span><b> the</b><i>290</i></span><span><b> function</b><i>1114</i></span><span class="same"><b> in</b><i>306</i></span><span class="same"><b> Python</b><i>26534</i></span><span class="same"><b>.</b><i>13</i></span></div><b>7</b></div>
</div>

<p class="below">About 200,000 tokens for every language: same piece, same number.</p>

Note: There is no model per language and no translator at the end: one training run on mixed text, one token vocabulary. At each step the model picks the next token among all of them, in any language: if the context is Italian, the most likely ones are Italian. OpenAI's open o200k_base tokenizer, as an example: Claude's is not public. For Llama 2, about 90% of the training data was English.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## From characters to bytes

<p class="rm-q">A byte goes from 0 to 255 (00-FF): UTF-8 uses a single one only up to 127, then 2, 3 or 4.</p>

<div class="utf8">

| Character | Unicode number | UTF-8 bytes (hex) |
|:---:|:---:|:---|
| a | 97 | <span class="bt">61</span> |
| è | 232 | <span class="bt">C3</span> <span class="bt">A8</span> |
| 我 | 25105 | <span class="bt">E6</span> <span class="bt">88</span> <span class="bt">91</span> |
| 饿 | 39295 | <span class="bt">E9</span> <span class="bt">A5</span> <span class="bt">BF</span> |

</div>

<p class="below">The tokenizer doesn't see characters: it only sees bytes.</p>

Note: Before talking about tokens: how a text is written in a computer. Unicode gives a number to every character in every language (a = 97, è = 232, 我 = 25105, 饿 = 39295). The file, though, is made of bytes, and a byte goes from 0 to 255. UTF-8, the encoding used almost everywhere, uses a single byte only for numbers from 0 to 127 (English letters, digits, punctuation); for the others it uses 2, 3 or 4 bytes, because part of each byte says how many bytes make up the character: 2 for accented letters (è = 232 → C3 A8), 3 for Chinese characters. The tokenizer works on these bytes, not on characters.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## One dictionary for every language

<div class="card solo tok-cmp langs">
  <div class="card-title">o200k_base: piece and number</div>
  <div class="tok-pair"><span class="tok-who">Italian</span><div class="tok-chips tok-ids"><span><b>per</b><i>543</i></span><span><b>ché</b><i>27299</i></span><span><b> è</b><i>6272</i></span><span><b> già</b><i>56554</i></span><span><b> così</b><i>59440</i></span></div></div>
  <div class="tok-pair"><span class="tok-who">Hindi</span><div class="tok-chips tok-ids"><span><b>म</b><i>1637</i></span><span><b>ुझे</b><i>45001</i></span><span><b> भू</b><i>124274</i></span><span><b>ख</b><i>6087</i></span><span><b> लगी</b><i>101063</i></span><span><b> है</b><i>2487</i></span></div></div>
  <div class="tok-pair"><span class="tok-who">Urdu</span><div class="tok-chips tok-ids"><span><b>مج</b><i>95524</i></span><span><b>ھے</b><i>68133</i></span><span><b> بھ</b><i>42082</i></span><span><b>وک</b><i>78831</i></span><span><b> ل</b><i>1358</i></span><span><b>گی</b><i>15685</i></span><span><b> ہے</b><i>6825</i></span></div></div>
  <div class="tok-pair callout-row"><span class="tok-who">Chinese</span><div class="tok-chips tok-ids"><span><b>我</b><i>7522</i></span><span class="byte"><b>E9</b><i>165</i></span><span class="byte hl"><b>A5 BF</b><i>12297</i><em class="callout">↑ as in 西 (“west”): frequent, one token</em></span><span><b>了</b><i>4531</i></span></div></div>
  <div class="tok-pair callout-row"><span class="tok-who">鱻 (rare)</span><div class="tok-chips tok-ids"><div class="grp"><span class="byte"><b>E9</b><i>165</i></span><span class="byte"><b>B1</b><i>109</i></span><span class="byte"><b>BB</b><i>119</i></span><em class="callout">↑ one character, three tokens: no frequent pair</em></div></div></div>
</div>

Note: The same vocabulary of 200,019 tokens for every script: accented letters, Devanagari (Hindi: “mujhe bhookh lagi hai”, I'm hungry), Arabic script (Urdu, the same sentence), Chinese characters (我饿了, I'm hungry). In a computer every character is written as a sequence of bytes (UTF-8: a Chinese character uses 3 bytes). What is frequent in the training text has its own piece; what is rare is split into its bytes: 饿 (hungry) becomes E9 + A5 BF, the very rare 鱻 becomes E9 + B1 + BB. Byte E9 has the same number, 165, in both. This way the vocabulary can write any text; less represented languages split into more pieces and cost more tokens. Why A5 BF is a single token: the vocabulary is built (BPE) starting from the 256 bytes and merging, step by step, the most frequent pairs in the training text. A5 BF is the tail of several Chinese characters (䥿 奿 楿 祿 西 饿), including 西, “west”, very common: the pair was merged (12297). 饿 has no token of its own and uses E9 + A5 BF. In 鱻 no pair is frequent (B1 BB is not a token): the three base bytes remain. Frequent characters have a whole token: 好 = E5 A5 BD = 8061.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Does Italian cost more?

<div class="card solo tok-cmp big c9">
  <div class="card-title">Controlla che l'autenticazione funzioni correttamente.</div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-it.svg" alt=""><span>Italian<br><small class="yr">2024</small></span></span><div class="tok-chips mech"><span>Cont</span><span>roll</span><span>a</span><span> che</span><span> l</span><span>'aut</span><span>entic</span><span>azione</span><span> fun</span><span>zioni</span><span> corre</span><span>tt</span><span>amente</span><span>.</span></div><b>14</b></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-gb.svg" alt=""><span>English<br><small class="yr">2024</small></span></span><div class="tok-chips mech"><span>Check</span><span> that</span><span> authentication</span><span> works</span><span> correctly</span><span>.</span></div><b>6</b></div>
  <div class="card-title sep">An extreme example: on average, over 4 sentences, Italian costs <b>15% more</b></div>
</div>

<p class="below muted">Open tokenizer (o200k_base), as an example: Claude's is not public.</p>

Note: Same sentence, same 2024 tokenizer (o200k_base): 14 tokens in Italian, 6 in English. Long, inflected Italian words split into pieces (autenticazione, correttamente), the English ones are one token each. It is an example picked to show this: on average, over 4 sample sentences measured with tiktoken, Italian costs 15% more (38 tokens against 33); with older tokenizers the gap was larger (+30% with cl100k in 2023, +47% with GPT-2 in 2019). More tokens means more cost and more of the context window used.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Inside the model

<p class="rm-q">Anthropic's experiment (2025): “the opposite of small” in three languages.</p>

<svg class="nn2" viewBox="0 0 1120 380" role="img" aria-label="Neural network: three words in three languages go in, the same nodes for the concept light up in the middle, three words in the language of the question come out">
<text x="150" y="28" text-anchor="middle" class="nn2-h">input layer</text>
<text x="560" y="28" text-anchor="middle" class="nn2-h">inner layers</text>
<text x="970" y="28" text-anchor="middle" class="nn2-h">output layer</text>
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
<text x="560" y="200" text-anchor="middle" class="nn2-ct">small</text><text x="560" y="230" text-anchor="middle" class="nn2-ct">+ opposite</text><text x="560" y="372" text-anchor="middle" class="nn2-cl">shared concept</text>
<rect x="60" y="69" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="104" text-anchor="middle" class="nn2-t">small</text>
<rect x="60" y="164" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="199" text-anchor="middle" class="nn2-t">piccolo</text>
<rect x="60" y="259" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="294" text-anchor="middle" class="nn2-t">小</text>
<rect x="880" y="69" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="104" text-anchor="middle" class="nn2-t">large</text>
<rect x="880" y="164" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="199" text-anchor="middle" class="nn2-t">grande</text>
<rect x="880" y="259" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="294" text-anchor="middle" class="nn2-t">大</text>
</svg>

<p class="var-foot">Language matters at the input and the output; inside, the concept is the same.</p>

Note: The experiment comes from Anthropic's research “Tracing the thoughts of a large language model” (2025): Claude is asked for the opposite of “small” in English, French and Chinese (here Italian instead of French) and we look at what lights up inside. In the input layers words are still tied to their language; in the inner layers the same features for “small” and “opposite” light up, whatever the language; in the output layers the concept “large” becomes a word in the language of the question. The larger the model, the more concepts it shares across languages. The middle is not neutral though: in Llama 2 the middle layers lean towards English (Wendler et al., 2024).

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="2" -->
## What language does an LLM think in?

<div class="ex-corner q"><span>Answer 2</span></div>

<p class="answer">In concepts. But it learned mostly in English.*</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>No translation: one model, one vocabulary.</span></div>
  <div class="tk"><b>2</b><span>Shared concepts, language at the edges.</span></div>
  <div class="tk"><b>3</b><span>English dominates the data and is more compact: Italian costs 15% more.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://www.anthropic.com/research/tracing-thoughts-language-model" target="_blank">Anthropic · “Tracing the thoughts of a large language model” (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2402.10588" target="_blank">Wendler et al. · “Do Llamas Work in English?” (ACL 2024)</a></li>
    <li><a href="https://aclanthology.org/2025.findings-acl.1350" target="_blank">Zhong et al. · the inner language of non-English models (2025)</a></li>
    <li><a href="https://doi.org/10.1006/jmla.1994.1008" target="_blank">Kroll and Stewart · revised hierarchical model (1994)</a></li>
  </ul>
</div>

<p class="fn">* Measured on models trained in English (Llama 2). In Japanese and Chinese models their own language shows up too.</p>

Note: The answer to take home, also for a client: the model doesn't translate, it works on concepts largely shared across languages; but it was trained mostly on English, so it has seen more examples in English, and English is also more compact (Italian costs about 15% more tokens). The asterisk: the English “inner language” is measured on models trained mostly in English, such as Llama 2; in Japanese models (Swallow, LLM-jp) both Japanese and English show up inside (Zhong et al., ACL 2025), and in Qwen1.5 English does not show up in the middle layers (Getting More from Less, EMNLP 2024). What matters is the language the model learned most from. If quality in Italian matters, measure it on the use case. The box lists where to start: Anthropic's research on shared concepts, the study on Llama 2's middle layers, Kroll and Stewart's revised hierarchical model of bilinguals.

<!-- tags: all -->

---

# Thank you

<!-- tags: all -->
