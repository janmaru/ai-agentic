<!-- lang: en -->

# Everything You Always Wanted to Know About AI*

### <span class="cover-sub">*But Were Afraid to Ask</span>

<!-- tags: all -->

---

## What language does an LLM think in?

<p class="rm-q">You often hear: “it thinks in English, then translates.”</p>

<div class="pipe">
  <div class="pipe-step">Question<br><span class="muted">in Italian</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Thinks<br><span class="muted">in English</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Translates</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Answer<br><span class="muted">in Italian</span></div>
</div>

Note: The myth, as it goes around on LinkedIn. Ask the audience: who believes it? Then we take it apart in three steps: how the model is built, how much Italian costs, what research says.

<!-- tags: all -->

---

## No translation step

<p class="rm-q">One model, trained on text in many languages (mostly English), with a single vocabulary.</p>

<div class="card solo tok-cmp">
  <div class="card-title">The same answer, token by token <span class="muted">· o200k_base, example</span></div>
  <div class="tok-pair"><span class="tok-who">Italian</span><div class="tok-chips tok-ids"><span><b>E</b><i>36</i></span><span><b>cco</b><i>48819</i></span><span><b> la</b><i>557</i></span><span><b> funzione</b><i>164999</i></span><span><b> in</b><i>306</i></span><span><b> Python</b><i>26534</i></span><span><b>.</b><i>13</i></span></div><b>7</b></div>
  <div class="tok-pair"><span class="tok-who">English</span><div class="tok-chips tok-ids"><span><b>Here</b><i>12253</i></span><span><b> is</b><i>382</i></span><span><b> the</b><i>290</i></span><span><b> function</b><i>1114</i></span><span><b> in</b><i>306</i></span><span><b> Python</b><i>26534</i></span><span><b>.</b><i>13</i></span></div><b>7</b></div>
</div>

<p class="below">Each token is picked from the whole vocabulary, every language included: Italian comes out directly.<br><span class="muted"><code>in</code>, <code>Python</code> and <code>.</code> are the same tokens in both languages.</span></p>

Note: There is no model per language and no translator at the end: one training run on mixed text, one token vocabulary. At each step the model picks the next token among all of them, in any language: if the context is Italian, the most likely ones are Italian. OpenAI's open o200k_base tokenizer, as an example: Claude's is not public. For Llama 2, about 90% of the training data was English.

<!-- tags: all -->

---

## Does Italian cost more?

<p class="rm-q">Yes, but less and less: it depends on the tokenizer.</p>

<div class="card solo tok-cmp cost">
  <div class="card-title">Scrivi una funzione che calcola la media.</div>
  <div class="tok-pair"><span class="tok-who">GPT-2 · 2019</span><div class="tok-chips mech"><span>Sc</span><span>ri</span><span>vi</span><span> un</span><span>a</span><span> fun</span><span>z</span><span>ione</span><span> che</span><span> cal</span><span>col</span><span>a</span><span> la</span><span> media</span><span>.</span></div><b>15</b></div>
  <div class="tok-pair"><span class="tok-who">o200k · 2024</span><div class="tok-chips mech"><span>Scr</span><span>ivi</span><span> una</span><span> funzione</span><span> che</span><span> cal</span><span>cola</span><span> la</span><span> media</span><span>.</span></div><b>10</b></div>
  <div class="tok-pair"><span class="tok-who">English · o200k</span><div class="tok-chips mech"><span>Write</span><span> a</span><span> function</span><span> that</span><span> computes</span><span> the</span><span> average</span><span>.</span></div><b>8</b></div>
  <div class="card-title sep">Italian, 4 samples: <b>+47%</b> with GPT-2, <b>+30%</b> with cl100k, <b>+15%</b> with o200k</div>
</div>

<p class="below muted">Open tokenizers, as examples: Claude's is not public.</p>

Note: Same sentence, three tokenizers. In 2019 Italian broke into syllables; recent vocabularies, larger and trained on more languages, have whole Italian pieces (funzione, media). Measured with tiktoken on 4 sample sentences: Italian totals 50, 43 and 38 tokens, English 34, 33 and 33. More tokens means more cost and more of the context window used.

<!-- tags: all -->

---

## Inside the model

<p class="rm-q">Concepts shared across languages; language matters at the input and the output.</p>

<div class="pipe">
  <div class="pipe-step">Input<br><span class="muted">small · piccolo · 小</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">Shared concept<br><span class="muted">the opposite of “small”</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Output<br><span class="muted">large · grande · 大</span></div>
</div>

<p class="below">Anthropic (2025): the larger the model, the more concepts it shares across languages. In Llama 2 the middle layers lean towards English (Wendler et al., 2024).</p>

Note: The example comes from Anthropic's research: asking for the opposite of “small” in English, French and Chinese, the same features for “small” and “opposite” light up inside the model; language comes into play mostly at the beginning and at the end. But the middle is not neutral: in models trained mostly on English, the middle layers lean towards English.

<!-- tags: all -->

---

## Further reading

<p class="rm-q">It doesn't translate, but English carries weight.</p>

- Anthropic, “Tracing the thoughts of a large language model” (2025): concepts shared across languages.
- Wendler et al., “Do Llamas Work in English?” (ACL 2024): the language of Llama 2's middle layers.
- Touvron et al., “Llama 2” (2023): about 90% of the training data in English.

Note: The short answer for a client: the model doesn't translate, but it was trained mostly on English, so it has seen more examples in English and spends fewer tokens there. If quality in Italian matters, measure it on the use case.

<!-- tags: all -->

---

# Thank you

<!-- tags: all -->
