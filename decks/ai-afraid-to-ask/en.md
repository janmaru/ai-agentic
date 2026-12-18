<!-- lang: en -->

# Everything You Always Wanted to Know About AI*

### <span class="cover-sub">*But Were Afraid to Ask</span>

<!-- tags: all -->

---

<!-- .slide: class="toc" -->
## What we will talk about

<div class="path agenda two">
  <div><b>01</b><a href="#/d1">What is an LLM?</a></div>
  <div><b>02</b><a href="#/d2">Does an LLM answer questions?</a></div>
  <div><b>03</b><a href="#/d3">Can an LLM multiply?</a></div>
  <div><b>04</b><a href="#/d4">What language does an LLM think in?</a></div>
  <div><b>05</b><a href="#/d5">How many r's in strawberry?</a></div>
  <div><b>06</b><a href="#/d6">One question, different answers?</a></div>
  <div><b>07</b><a href="#/d7">When an LLM “thinks”, does it really think?</a></div>
  <div><b>08</b><a href="#/d8">Why does an LLM make things up?</a></div>
  <div><b>09</b><a href="#/d9">Does an LLM remember me?</a></div>
  <div><b>10</b><a href="#/d10">More parameters, more superintelligence?</a></div>
  <div><b>11</b><a href="#/d11">Does “please” help?</a></div>
  <div><b>12</b><a href="#/d12">Where does my data go?</a></div>
  <div class="ap"><b>13</b><a href="#/stack"><span>Appendix:</span> the presentation stack</a></div>
</div>

<!-- tags: all -->

---

<!-- .slide: id="d1" class="example q-open" data-section="1 · What is an LLM?" -->
## What is an LLM?

<div class="ex-corner q"><span>Question 1</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0"><span>“It's a word thief.”<small class="qt-c">Copyright: Anthropic pays $1.5&nbsp;billion for pirated books; Meta wins on fair use.</small></span></div>
  <div class="qt c2">“The Algorithm is the boss.”</div>
  <div class="qt c3"><span>“It's a search engine.”<small class="qt-c">Google AI Mode: Search answers with an LLM, Gemini.</small></span></div>
</div>

<p class="fn tip">💡 And the output? It's protected by copyright only if it's the result of your intellectual work (Italian law 132/2025).</p>

Note: Three phrases that go around on LinkedIn and in comments, three misconceptions that the following pages take apart. “It's a word thief”: the copyright cases (Bartz v. Anthropic, a $1.5 billion settlement for books downloaded from pirate libraries; Kadrey v. Meta, fair use) are about where the data comes from; the training text corrects the weights, and as a rule no copy of it remains (question 1), but very repeated texts can be memorized (GEMA v. OpenAI, Munich 2025: song lyrics). “The Algorithm is the boss”: as if someone had written the rules; the machine finds them in the examples (page “Machine learning”). “It's a search engine”: several users expect web access and memory (WildChat, 11,429 conversations); an LLM does one thing only, it predicts the next token (page “LLM (in action)”). Ask the audience: which of the three have you heard, or said, to a client?

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Magic Black Box

<p class="rm-q">A magic box that answers everything.</p>

<div class="cli-frame bb plain">
  <div class="agent">
    <div class="agent-io wide"><span class="io-l"><span>question (prompt)</span></span><b>“Why doesn't the cat jump?”</b></div>
    <div class="agent-arrow">→</div>
    <div class="agent-core black"><div class="black-q">LLM</div><svg class="bb-cone fragment" data-fragment-index="1" viewBox="0 0 760 540" aria-hidden="true"><defs><linearGradient id="bc-g" gradientUnits="userSpaceOnUse" x1="247" y1="481" x2="428" y2="300"><stop offset="0" class="bc-s0"/><stop offset="0.42" class="bc-s1"/><stop offset="1" class="bc-s2"/></linearGradient></defs><path d="M150,203 L246.9,480.9 A43.5,128 45.0 0 0 427.9,299.9 Z" fill="url(#bc-g)" class="bc-shape"/><ellipse cx="337.4" cy="390.4" rx="43.5" ry="128" transform="rotate(45.0 337.4 390.4)" class="bc-mouth"/><text x="266" y="368" transform="rotate(2 266 362)" font-size="17" class="bc-a">4275</text><text x="256" y="321" transform="rotate(-3 256 315)" font-size="16" class="bc-a">25920</text><text x="277" y="292" transform="rotate(-8 277 286)" font-size="16" class="bc-q">8740</text><text x="318" y="320" transform="rotate(-8 318 314)" font-size="17" class="bc-q">30</text><text x="214" y="290" transform="rotate(-7 214 285)" font-size="15" class="bc-q">9059</text><text x="347" y="391" transform="rotate(8 347 385)" font-size="19" class="bc-q">13843</text><text x="296" y="445" transform="rotate(-8 296 438)" font-size="19" class="bc-q">290</text><text x="231" y="264" transform="rotate(4 231 259)" font-size="15" class="bc-q">13903</text><text x="277" y="344" transform="rotate(3 277 339)" font-size="17" class="bc-a">13</text><text x="326" y="416" transform="rotate(-9 326 410)" font-size="19" class="bc-a">34013</text></svg><div class="llm-logos"><span class="ll-ar">↓</span><svg viewBox="0 0 24 24" role="img" aria-label="ChatGPT (OpenAI)"><path d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z"/></svg><svg viewBox="0 0 24 24" role="img" aria-label="Claude (Anthropic)"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></svg><svg viewBox="0 0 24 24" role="img" aria-label="Gemini (Google)"><path d="M11.04 19.32Q12 21.51 12 24q0-2.49.93-4.68.96-2.19 2.58-3.81t3.81-2.55Q21.51 12 24 12q-2.49 0-4.68-.93a12.3 12.3 0 0 1-3.81-2.58 12.3 12.3 0 0 1-2.58-3.81Q12 2.49 12 0q0 2.49-.96 4.68-.93 2.19-2.55 3.81a12.3 12.3 0 0 1-3.81 2.58Q2.49 12 0 12q2.49 0 4.68.96 2.19.93 3.81 2.55t2.55 3.81"/></svg><svg viewBox="0 0 24 24" role="img" aria-label="Llama (Meta)"><path d="M6.915 4.03c-1.968 0-3.683 1.28-4.871 3.113C.704 9.208 0 11.883 0 14.449c0 .706.07 1.369.21 1.973a6.624 6.624 0 0 0 .265.86 5.297 5.297 0 0 0 .371.761c.696 1.159 1.818 1.927 3.593 1.927 1.497 0 2.633-.671 3.965-2.444.76-1.012 1.144-1.626 2.663-4.32l.756-1.339.186-.325c.061.1.121.196.183.3l2.152 3.595c.724 1.21 1.665 2.556 2.47 3.314 1.046.987 1.992 1.22 3.06 1.22 1.075 0 1.876-.355 2.455-.843a3.743 3.743 0 0 0 .81-.973c.542-.939.861-2.127.861-3.745 0-2.72-.681-5.357-2.084-7.45-1.282-1.912-2.957-2.93-4.716-2.93-1.047 0-2.088.467-3.053 1.308-.652.57-1.257 1.29-1.82 2.05-.69-.875-1.335-1.547-1.958-2.056-1.182-.966-2.315-1.303-3.454-1.303zm10.16 2.053c1.147 0 2.188.758 2.992 1.999 1.132 1.748 1.647 4.195 1.647 6.4 0 1.548-.368 2.9-1.839 2.9-.58 0-1.027-.23-1.664-1.004-.496-.601-1.343-1.878-2.832-4.358l-.617-1.028a44.908 44.908 0 0 0-1.255-1.98c.07-.109.141-.224.211-.327 1.12-1.667 2.118-2.602 3.358-2.602zm-10.201.553c1.265 0 2.058.791 2.675 1.446.307.327.737.871 1.234 1.579l-1.02 1.566c-.757 1.163-1.882 3.017-2.837 4.338-1.191 1.649-1.81 1.817-2.486 1.817-.524 0-1.038-.237-1.383-.794-.263-.426-.464-1.13-.464-2.046 0-2.221.63-4.535 1.66-6.088.454-.687.964-1.226 1.533-1.533a2.264 2.264 0 0 1 1.088-.285z"/></svg></div></div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out wide"><span class="io-l"><span>answer (output)</span></span><b>“Maybe it's tired.”</b></div>
  </div>
</div>

<p class="var-foot fragment" data-fragment-index="1">Models don't understand <span class="bb-tx">text</span>:<br>they only understand <span class="bb-nu">numbers</span>.*</p>

<p class="fn fragment" data-fragment-index="1">* These are the real numbers GPT-4o uses for these two sentences.</p>

Note: From the outside the LLM is a black box: a question goes in, the prompt, and an answer comes out, the output. We use it like this every day, in a chat or through the APIs. The problem is that inside the box there is no text: an LLM only works on numbers. So first of all the text has to be split into small pieces, which then become numbers.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Token

<p class="rm-q">The model doesn't see the text: it sees numbers, one per token.</p>

<div class="lkp" style="--n:6"><span class="lkp-l">text</span><span class="t">The</span><span class="t">␣cat</span><span class="t">␣sun</span><span class="t">bath</span><span class="t">es</span><span class="t">.</span><span class="lkp-l v">vocabulary*</span><span class="a">↓</span><span class="a">↓</span><span class="a">↓</span><span class="a">↓</span><span class="a">↓</span><span class="a">↓</span><span class="lkp-l">the model receives</span><span class="n">976</span><span class="n">9059</span><span class="n">7334</span><span class="n">137354</span><span class="n">268</span><span class="n">13</span></div>

<div class="tube-row"><svg class="tube2" viewBox="0 0 540 270" role="img" aria-label="A toothpaste tube with “token” on the band at the end; the definition next to it"><defs><linearGradient id="tb2-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="tb2-s0"/><stop offset="0.32" class="tb2-s1"/><stop offset="0.55" class="tb2-s1"/><stop offset="1" class="tb2-s2"/></linearGradient><linearGradient id="tb2-o" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="tb2-o0"/><stop offset="0.35" class="tb2-o1"/><stop offset="1" class="tb2-o2"/></linearGradient></defs><g transform="translate(28 196) rotate(-15)"><path d="M70,-24 C88,-24 92,-34 105,-34 L470,-62 L470,62 L105,34 C92,34 88,24 70,24 Z" fill="url(#tb2-g)" class="tb2-body"/><polygon points="340,-52 470,-62 470,62 340,52" class="tb2-band"/><polygon points="340,-52 470,-62 470,62 340,52" fill="url(#tb2-o)"/><rect x="469" y="-65" width="16" height="130" rx="3" class="tb2-seal"/><line x1="472" y1="-58" x2="484" y2="-58" class="tb2-sr"/><line x1="472" y1="-50" x2="484" y2="-50" class="tb2-sr"/><line x1="472" y1="-42" x2="484" y2="-42" class="tb2-sr"/><line x1="472" y1="-34" x2="484" y2="-34" class="tb2-sr"/><line x1="472" y1="-26" x2="484" y2="-26" class="tb2-sr"/><line x1="472" y1="-18" x2="484" y2="-18" class="tb2-sr"/><line x1="472" y1="-10" x2="484" y2="-10" class="tb2-sr"/><line x1="472" y1="-2" x2="484" y2="-2" class="tb2-sr"/><line x1="472" y1="6" x2="484" y2="6" class="tb2-sr"/><line x1="472" y1="14" x2="484" y2="14" class="tb2-sr"/><line x1="472" y1="22" x2="484" y2="22" class="tb2-sr"/><line x1="472" y1="30" x2="484" y2="30" class="tb2-sr"/><line x1="472" y1="38" x2="484" y2="38" class="tb2-sr"/><line x1="472" y1="46" x2="484" y2="46" class="tb2-sr"/><line x1="472" y1="54" x2="484" y2="54" class="tb2-sr"/><rect x="0" y="-28" width="72" height="56" rx="7" fill="url(#tb2-g)" class="tb2-cap"/><line x1="8" y1="-27" x2="8" y2="27" class="tb2-rib"/><line x1="14" y1="-27" x2="14" y2="27" class="tb2-rib"/><line x1="20" y1="-27" x2="20" y2="27" class="tb2-rib"/><line x1="26" y1="-27" x2="26" y2="27" class="tb2-rib"/><line x1="32" y1="-27" x2="32" y2="27" class="tb2-rib"/><line x1="38" y1="-27" x2="38" y2="27" class="tb2-rib"/><line x1="44" y1="-27" x2="44" y2="27" class="tb2-rib"/><line x1="50" y1="-27" x2="50" y2="27" class="tb2-rib"/><line x1="56" y1="-27" x2="56" y2="27" class="tb2-rib"/><line x1="62" y1="-27" x2="62" y2="27" class="tb2-rib"/><text x="405" y="12" text-anchor="middle" class="tb2-w">token</text></g></svg><p class="tube-def">The smallest unit the text is split into. For the model it is an <b>indivisible atom</b> tied to a single number.</p></div>

<p class="fn">* Vocabulary o200k_base (OpenAI): 200,019 pieces, each with its own number; measured with tiktoken.</p>

Note: The vocabulary is a fixed list of pieces of text, each with its own number: o200k_base has 200,019 of them, including the special tokens at the end (like &lt;|endofprompt|&gt;, which we see in question 2). The text is cut into pieces, each piece is looked up in the list, and the model only receives the sequence of numbers: 976, 9059, 7334, 137354, 268, 13.

<!-- tags: all -->

---

<!-- .slide: class="real steps example" -->
## Token

<div class="ex-corner lab fragment current-visible" data-fragment-index="1"><span>Lab</span></div>

<div class="spl">
  <div class="sp-l fragment fade-out" data-fragment-index="1"><div class="sp-row"><div class="tok-chips sp-chips"><span>The</span><span class="on">cat</span><span>sunbathes</span><span>.</span></div><div class="sp-n w"><span class="sp-ar">↙</span><b>4</b> tokens</div></div><div class="sp-h w">Word</div><div class="sp-pc"><span class="ok">✓ simple, readable</span><span class="ko">✗ huge vocabulary: every inflected form is a separate token*</span><span class="ko ex">✗ <span class="sp-ex"><span class="lab">new word:</span><span class="w">doomscrolling</span><span class="arr">→</span><span class="unk">[UNK]</span></span></span></div><p class="fn sp-fn">* Here the <b>vocabulary</b> is the list of tokens, not a dictionary: where the dictionary has only “sunbathe”, here you need <b>sunbathes, sunbathed, sunbathing…</b></p></div>
  <div class="sp-l fragment current-visible" data-fragment-index="1"><div class="sp-row"><div class="tok-chips sp-chips sm"><span>T</span><span>h</span><span>e</span><span>␣</span><span class="on">c</span><span class="on">a</span><span class="on">t</span><span>␣</span><span>s</span><span>u</span><span>n</span><span>b</span><span>a</span><span>t</span><span>h</span><span>e</span><span>s</span><span>.</span></div><div class="sp-n c"><span class="sp-ar">↙</span><b>18</b> tokens</div></div><div class="sp-h c">Character</div><div class="sp-pc"><span class="ok">✓ small vocabulary: 100 symbols*</span><span class="ko">✗ long sequences: a letter alone says nothing</span><span class="ok ex">✓ <span class="sp-ex"><span class="lab">new word:</span><span class="w">doomscrolling</span><span class="arr">→</span><span class="ch">d</span><span class="ch">o</span><span class="ch">o</span><span class="ch">m</span><span class="ch">s</span><span class="ch">c</span><span class="ch">r</span><span class="ch">o</span><span class="ch">l</span><span class="ch">l</span><span class="ch">i</span><span class="ch">n</span><span class="ch">g</span></span></span></div><p class="fn sp-fn">* The vocabulary of the <b>Shakespeare GPT lab</b>, which cuts by character.</p></div>
  <div class="sp-l fragment" data-fragment-index="2"><div class="sp-row"><div class="tok-chips sp-chips"><span>The</span><span class="on">␣cat</span><span>␣sun</span><span>bath</span><span>es</span><span>.</span></div><div class="sp-n f"><span class="sp-ar">↙</span><b>6</b> tokens</div></div><div class="sp-h f">Subword</div><div class="sp-pc"><span class="ok">✓ vocabulary: about 200,000 subwords*</span><span class="ko">✗ the pieces depend on the training texts</span><span class="ok ex">✓ <span class="sp-ex"><span class="lab">new word:</span><span class="w">doomscrolling</span><span class="arr">→</span><span class="fr">doom</span><span class="fr">scroll</span><span class="fr">ing</span></span></span></div><p class="fn sp-fn">* <b>o200k_base</b> by OpenAI (GPT-4o): <b>GPT, Claude and Llama</b> all use subwords. <b>␣</b> is the space, which is part of the token.</p></div>
</div>

Note: The same sentence cut in three ways. By word: 4 pieces, but the vocabulary must contain every word of every language, with all its forms (sunbathe, sunbathes, sunbathing…), and a word that isn't there becomes [UNK], “unknown”. By character: 18 pieces, the vocabulary is tiny (in the Shakespeare GPT lab it is 100 symbols), but sequences are long and the model has to learn from scratch that c-a-t is a cat. By subword: 6 pieces, frequent words stay whole, the others are built from smaller recurring pieces (roots, prefixes, suffixes); the vocabulary is learned from the training texts, so how efficient it is depends on those texts (we'll see it in question 4). It is the choice of every LLM today. Subwords measured with tiktoken (o200k_base).

<!-- tags: all -->

---

<!-- .slide: class="real steps" -->
## LLM

<p class="ld-def">A model that <b>predicts the next token</b>.</p>

<p class="ld-sub">It reads the whole text, it writes one token at a time.</p>

<div class="ld-row"><div class="ld-q">“Why doesn't the cat jump?”</div><div class="ld-ar">→</div><div class="ld-box">LLM</div><div class="ld-ar">→</div><div class="tok-chips sp-chips ld-out"><span class="fragment" data-fragment-index="1">Maybe</span><span class="fragment" data-fragment-index="2">␣it's</span><span class="fragment" data-fragment-index="4">␣tired</span><span class="fragment" data-fragment-index="5">.</span></div></div>

<div class="ld-wrap fragment fade-out" data-fragment-index="5"><div class="ld-dist fragment" data-fragment-index="3"><svg class="ld-link fragment current-visible" data-fragment-index="4" viewBox="0 0 530 120" aria-hidden="true"><defs><marker id="ld-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="ld-ah"/></marker></defs><path d="M70,70 C70,40 445,66 445,24" class="ld-lp" marker-end="url(#ld-a)"/></svg><div class="ld-c on"><b>tired</b><i style="--p:62"></i><span>62%*</span></div><div class="ld-c"><b>sick</b><i style="--p:18"></i><span>18%</span></div><div class="ld-c"><b>lazy</b><i style="--p:9"></i><span>9%</span></div><div class="ld-c"><b>upset</b><i style="--p:5"></i><span>5%</span></div></div><p class="fn ld-pfn fragment" data-fragment-index="3">* Example percentages, to show the idea.</p></div>

<p class="fn ld-fn">The token can be a word, a subword or a character: it depends on the tokenizer (here, whole words).</p>

Note: The definition, without the how yet: an LLM computes the next token. The answer doesn't come out all at once but one token at a time (here, for simplicity, as whole words: “Maybe”, “ it's”, “ tired”, “.”, which are also GPT-4o's real tokens), one per click. How it computes it (training, attention) we see in the following pages. After “Maybe it's” the distribution of the next token appears: the model gives each candidate a probability (here example percentages: tired 62%, sick 18%, lazy 9%, upset 5%) and one is chosen; why not always the first is question 6.

<!-- tags: all -->


---

<!-- .slide: class="real" -->
## Not just LLM

<p class="rm-q">The other names people use for it.</p>

<svg class="bubs" viewBox="0 -170 1180 800" role="img" aria-label="AI, Assistant, Chatbot, LLM, GPT, Copilot, AI agent, Model"><g class="bub c3"><path d="M80,514 L590,615" class="bs"/></g><g class="bub c1"><path d="M215,350 L590,615" class="bs"/></g><g class="bub c2"><path d="M400,460 L590,615" class="bs"/></g><g class="bub llm"><path d="M590,356 L590,615" class="bs"/></g><g class="bub c6"><path d="M750,447 L590,615" class="bs"/></g><g class="bub c7"><path d="M940,288 L590,615" class="bs"/></g><g class="bub c4"><path d="M1080,406 L590,615" class="bs"/></g><g class="bub c5"><path d="M1105,592 L590,615" class="bs"/></g><g class="bub c3"><ellipse cx="80" cy="430" rx="66" ry="72"/><path d="M71,514 L80,500 L89,514 Z" class="bk"/><ellipse cx="54" cy="398" rx="11" ry="17" class="bh"/><text x="80" y="440" text-anchor="middle">AI</text></g><g class="bub c1"><ellipse cx="215" cy="240" rx="92" ry="98"/><path d="M206,350 L215,336 L224,350 Z" class="bk"/><ellipse cx="178" cy="196" rx="15" ry="24" class="bh"/><text x="215" y="250" text-anchor="middle">Assistant</text></g><g class="bub c2"><ellipse cx="400" cy="370" rx="72" ry="78"/><path d="M391,460 L400,446 L409,460 Z" class="bk"/><ellipse cx="371" cy="335" rx="12" ry="19" class="bh"/><text x="400" y="380" text-anchor="middle">Chatbot</text></g><g class="bub llm"><image href="img/palloncino-llm.jpg" x="331" y="-211" width="518" height="691" class="fl-img"/></g><g class="bub c6"><ellipse cx="750" cy="375" rx="56" ry="60"/><path d="M741,447 L750,433 L759,447 Z" class="bk"/><ellipse cx="728" cy="348" rx="9" ry="14" class="bh"/><text x="750" y="385" text-anchor="middle">GPT</text></g><g class="bub c7"><ellipse cx="940" cy="200" rx="70" ry="76"/><path d="M931,288 L940,274 L949,288 Z" class="bk"/><ellipse cx="912" cy="166" rx="11" ry="18" class="bh"/><text x="940" y="210" text-anchor="middle">Copilot</text></g><g class="bub c4"><ellipse cx="1080" cy="300" rx="88" ry="94"/><path d="M1071,406 L1080,392 L1089,406 Z" class="bk"/><ellipse cx="1045" cy="258" rx="14" ry="23" class="bh"/><text x="1080" y="310" text-anchor="middle">AI agent</text></g><g class="bub c5"><ellipse cx="1105" cy="505" rx="70" ry="75"/><path d="M1096,592 L1105,578 L1114,592 Z" class="bk"/><ellipse cx="1077" cy="471" rx="11" ry="18" class="bh"/><text x="1105" y="515" text-anchor="middle">Model</text></g><circle cx="590" cy="615" r="7" class="bkn"/></svg>

Note: In newspapers, on social media and in meetings these words are swapped all the time: “AI”, “ChatGPT”, “the chatbot”, “the agent” mean the same thing. They are not synonyms: the LLM is the model; generative AI is the wider family (images and audio too); foundation model is Stanford's term for a general model to be adapted, today almost always an LLM; the chatbot is the interface that converses; the assistant does simple actions on request; the agent has a control loop and tools and completes a task. The consultant's job: speak the client's language, but use the right terms when designing with specialists.

<!-- tags: all -->


---

<!-- .slide: class="real" -->
## Words matter!*

<svg class="nest" viewBox="0 0 1120 480" role="img" aria-label="Sets one inside the other: AI, machine learning, deep learning, transformer, LLM; a tilted dashed ellipse, NLP, crosses the levels from the top right and contains the LLM; an arrow: tokens are born here">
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
<defs><pattern id="nlp-h" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="12" class="nest-hatch"/></pattern></defs>
<ellipse cx="885" cy="293" rx="211" ry="62" transform="rotate(-51.1 885 293)" class="nest-nlpf"/>
<text x="560" y="312" text-anchor="middle" class="nest-n">Transformer</text>
<text x="560" y="338" text-anchor="middle" class="nest-d">architectures where tokens weigh each other</text>
<ellipse cx="560" cy="418" rx="240" ry="56" class="nest-hot"/>
<text x="560" y="400" text-anchor="middle" class="nest-n hot">LLM</text>
<text x="560" y="425" text-anchor="middle" class="nest-d hot">models that predict</text><text x="560" y="449" text-anchor="middle" class="nest-d hot">the next token</text>
<ellipse cx="885" cy="293" rx="211" ry="62" transform="rotate(-51.1 885 293)" class="nest-nlp"/>
<g transform="rotate(-51.1 898 277)"><rect x="708" y="260" width="380" height="32" rx="10" class="nest-nlpbg"/><text x="898" y="283" text-anchor="middle" class="nest-n nlp nlp-in">Natural Language Processing – NLP</text></g>
<defs><marker id="nlp-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nest-nlpm"/></marker></defs>
<text x="1112" y="30" text-anchor="end" class="nest-tok">tokens are born here</text>
<path d="M1062 42 Q1064 92 1016 118" class="nest-arr" marker-end="url(#nlp-m)"/>
</svg>

<div class="pn"><img src="img/pallanuoto.jpg" alt="A water polo player in a pool stretches his arm towards the ball"><p class="fn">* Nanni Moretti,<br>“Palombella rossa” (1989).</p></div>

Note: Words matter (Nanni Moretti, “Palombella rossa”, 1989): they are not synonyms, each term sits inside the previous one. NLP, natural language processing, is a field of AI that crosses the levels: rule-based (grammars, regular expressions), statistical (n-grams, spam filters), with neural networks (word2vec), with transformers (BERT); the LLM sits entirely inside it, and the tokenization of the previous pages comes from there. AI is the whole field, including systems with hand-written rules (expert systems, classic chess engines). Machine learning: the program derives the rules from examples instead of being given them. Deep learning: machine learning with neural networks of many layers. Transformer: the architecture proposed by Google in 2017 (“Attention Is All You Need”), behind GPT, Claude, Gemini, Llama; its core is the attention mechanism: for each token the model computes how much each of the other tokens in the context weighs (the attention matrix), so “the” in “The cat climbed onto the” looks mostly at “cat” and “climbed”. LLM: a very large transformer, trained on a huge amount of text with a single task, predicting the next token. A computer vision model is deep learning but not an LLM; a classic spam filter is machine learning but not deep learning.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## AI

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: AI, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e on"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t on">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<p class="rm-q">Two ways to play chess.</p>

<div class="coin-row chess">
<figure><span class="vlab">Deep Blue, 1997</span><img src="img/deep-blue.jpg" alt="A grandmaster with his head in his hands in front of the chessboard; opposite, an operator moves the pieces for the computer, with a monitor and two computing cabinets"><figcaption><b class="emp">Searches</b><b>200 million positions per second</b>,<br>with parameters tuned on thousands of master games</figcaption></figure>
<figure><span class="vlab">AlphaZero, 2017</span><img src="img/alphazero.jpg" alt="Hundreds of small chessboards flow into a layered neural network, which points to a move on a large chessboard"><figcaption><b class="emp">Learns</b>Millions of games against itself,<br><b>60,000 positions per second</b></figcaption></figure>
</div>

<p class="var-foot">One calculates, the other has learned: both are AI.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Classic programming

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: outside the ellipses of “Words matter!”, before machine learning">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<p class="rm-q">The dev writes the program, the computer runs it.</p>

<div class="mlg one">
  <div class="mlg-in"><div class="ml-box focus det">Program – Rules</div><div class="ml-box">Data</div></div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Computer</div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Computed answers</div>
</div>

<p class="fn tip">💡 European AI Act, <b>art. 3(1)</b> (definition of “AI system”) and <b>recital 12</b>: a system with <b>only rules written by people</b> is not an “AI system”.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Machine learning

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: machine learning, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e on"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t on">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<p class="rm-q">The model learns from the data, starting from the examples.</p>

<div class="mlg one">
  <div class="mlg-in"><div class="ml-box">Data<span class="mlg-ex">“The cat doesn't jump because it's …”</span></div><div class="ml-box">Expected answers<span class="mlg-ex">“tired”</span></div></div>
  <div class="agent-arrow">→</div>
  <div class="mlg-train"><svg class="mlt" viewBox="0 0 450 250" role="img" aria-label="Training is a trial-and-error loop: the model predicts “happy”, wrong; the cost measures the error and falls round after round; the optimizer corrects the weights, and it starts again">
<defs><marker id="mlt-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="mlt-ah"/></marker></defs>
<text x="225" y="26" text-anchor="middle" class="mlt-h">↺ trial and error</text>
<rect x="115" y="40" width="220" height="74" rx="10" class="mlt-b"/>
<text x="225" y="70" text-anchor="middle" class="mlt-t">prediction</text>
<text x="225" y="100" text-anchor="middle" class="mlt-bad">happy ✗</text>
<rect x="250" y="164" width="192" height="80" rx="10" class="mlt-b"/>
<text x="346" y="194" text-anchor="middle" class="mlt-t">cost (error)</text>
<polyline points="282,208 296,218 310,225 324,229 338,232 352,234 366,235 380,236 394,236 408,236" class="mlt-c"/>
<rect x="8" y="164" width="210" height="80" rx="10" class="mlt-b"/>
<text x="113" y="198" text-anchor="middle" class="mlt-t">optimizer</text>
<text x="113" y="226" text-anchor="middle" class="mlt-s">corrects the weights</text>
<path d="M335 98 Q384 120 366 160" class="mlt-ar" marker-end="url(#mlt-a)"/>
<path d="M246 204 H222" class="mlt-ar" marker-end="url(#mlt-a)"/>
<path d="M80 160 Q62 122 111 94" class="mlt-ar" marker-end="url(#mlt-a)"/>
</svg></div>
  <div class="agent-arrow">→</div>
  <div class="ml-box focus det">Model – Rules</div>
</div>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Deep learning

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: deep learning, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e on"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t on">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<p class="rm-q">Multilayer neural networks: from pixels to cat, one layer at a time.</p>

<svg class="nn-svg dl" viewBox="-230 0 1410 440" role="img" aria-label="Neural network with three hidden layers: pixels as input, then edges, shapes and parts, as output cat with probability 0.94 and dog 0.05; some connections show their weight">
<defs><marker id="dl-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="dl-ah"/></marker></defs>
<image href="img/gatto-pixel.jpg" x="-225" y="125" width="190" height="200"><title>A sitting cat covered by a pixel grid</title></image>
<line x1="-25" y1="225" x2="130" y2="225" class="dl-in" marker-end="url(#dl-a)"/>
<polygon points="-140,239.4 -135.1,239.4 -159,355 -215,355" class="dl-cone"/>
<rect x="-140.05" y="234.8" width="4.9" height="4.6" class="dl-px"/>
<rect x="-215" y="355" width="56" height="56" rx="4" class="dl-pxbig"/>
<text x="-148" y="373" class="dl-rgb">R 124</text>
<text x="-148" y="393" class="dl-rgb">G 58</text>
<text x="-148" y="413" class="dl-rgb">B 237</text>
<line x1="170" y1="110" x2="400" y2="95" class="nn-edge"/>
<line x1="170" y1="110" x2="400" y2="160" class="nn-edge hot"/>
<line x1="170" y1="110" x2="400" y2="225" class="nn-edge"/>
<line x1="170" y1="110" x2="400" y2="290" class="nn-edge"/>
<line x1="170" y1="110" x2="400" y2="355" class="nn-edge"/>
<line x1="170" y1="187" x2="400" y2="95" class="nn-edge"/>
<line x1="170" y1="187" x2="400" y2="160" class="nn-edge"/>
<line x1="170" y1="187" x2="400" y2="225" class="nn-edge"/>
<line x1="170" y1="187" x2="400" y2="290" class="nn-edge"/>
<line x1="170" y1="187" x2="400" y2="355" class="nn-edge"/>
<line x1="170" y1="263" x2="400" y2="95" class="nn-edge"/>
<line x1="170" y1="263" x2="400" y2="160" class="nn-edge"/>
<line x1="170" y1="263" x2="400" y2="225" class="nn-edge"/>
<line x1="170" y1="263" x2="400" y2="290" class="nn-edge"/>
<line x1="170" y1="263" x2="400" y2="355" class="nn-edge"/>
<line x1="170" y1="340" x2="400" y2="95" class="nn-edge"/>
<line x1="170" y1="340" x2="400" y2="160" class="nn-edge"/>
<line x1="170" y1="340" x2="400" y2="225" class="nn-edge"/>
<line x1="170" y1="340" x2="400" y2="290" class="nn-edge"/>
<line x1="170" y1="340" x2="400" y2="355" class="nn-edge"/>
<line x1="400" y1="95" x2="590" y2="95" class="nn-edge"/>
<line x1="400" y1="95" x2="590" y2="160" class="nn-edge"/>
<line x1="400" y1="95" x2="590" y2="225" class="nn-edge"/>
<line x1="400" y1="95" x2="590" y2="290" class="nn-edge"/>
<line x1="400" y1="95" x2="590" y2="355" class="nn-edge"/>
<line x1="400" y1="160" x2="590" y2="95" class="nn-edge"/>
<line x1="400" y1="160" x2="590" y2="160" class="nn-edge"/>
<line x1="400" y1="160" x2="590" y2="225" class="nn-edge"/>
<line x1="400" y1="160" x2="590" y2="290" class="nn-edge"/>
<line x1="400" y1="160" x2="590" y2="355" class="nn-edge"/>
<line x1="400" y1="225" x2="590" y2="95" class="nn-edge"/>
<line x1="400" y1="225" x2="590" y2="160" class="nn-edge"/>
<line x1="400" y1="225" x2="590" y2="225" class="nn-edge hot"/>
<line x1="400" y1="225" x2="590" y2="290" class="nn-edge"/>
<line x1="400" y1="225" x2="590" y2="355" class="nn-edge"/>
<line x1="400" y1="290" x2="590" y2="95" class="nn-edge"/>
<line x1="400" y1="290" x2="590" y2="160" class="nn-edge"/>
<line x1="400" y1="290" x2="590" y2="225" class="nn-edge"/>
<line x1="400" y1="290" x2="590" y2="290" class="nn-edge"/>
<line x1="400" y1="290" x2="590" y2="355" class="nn-edge"/>
<line x1="400" y1="355" x2="590" y2="95" class="nn-edge"/>
<line x1="400" y1="355" x2="590" y2="160" class="nn-edge"/>
<line x1="400" y1="355" x2="590" y2="225" class="nn-edge"/>
<line x1="400" y1="355" x2="590" y2="290" class="nn-edge"/>
<line x1="400" y1="355" x2="590" y2="355" class="nn-edge"/>
<line x1="590" y1="95" x2="780" y2="95" class="nn-edge"/>
<line x1="590" y1="95" x2="780" y2="160" class="nn-edge"/>
<line x1="590" y1="95" x2="780" y2="225" class="nn-edge"/>
<line x1="590" y1="95" x2="780" y2="290" class="nn-edge"/>
<line x1="590" y1="95" x2="780" y2="355" class="nn-edge"/>
<line x1="590" y1="160" x2="780" y2="95" class="nn-edge"/>
<line x1="590" y1="160" x2="780" y2="160" class="nn-edge"/>
<line x1="590" y1="160" x2="780" y2="225" class="nn-edge"/>
<line x1="590" y1="160" x2="780" y2="290" class="nn-edge hot"/>
<line x1="590" y1="160" x2="780" y2="355" class="nn-edge"/>
<line x1="590" y1="225" x2="780" y2="95" class="nn-edge"/>
<line x1="590" y1="225" x2="780" y2="160" class="nn-edge"/>
<line x1="590" y1="225" x2="780" y2="225" class="nn-edge"/>
<line x1="590" y1="225" x2="780" y2="290" class="nn-edge"/>
<line x1="590" y1="225" x2="780" y2="355" class="nn-edge"/>
<line x1="590" y1="290" x2="780" y2="95" class="nn-edge"/>
<line x1="590" y1="290" x2="780" y2="160" class="nn-edge"/>
<line x1="590" y1="290" x2="780" y2="225" class="nn-edge"/>
<line x1="590" y1="290" x2="780" y2="290" class="nn-edge"/>
<line x1="590" y1="290" x2="780" y2="355" class="nn-edge"/>
<line x1="590" y1="355" x2="780" y2="95" class="nn-edge"/>
<line x1="590" y1="355" x2="780" y2="160" class="nn-edge"/>
<line x1="590" y1="355" x2="780" y2="225" class="nn-edge"/>
<line x1="590" y1="355" x2="780" y2="290" class="nn-edge"/>
<line x1="590" y1="355" x2="780" y2="355" class="nn-edge"/>
<line x1="780" y1="95" x2="980" y2="170" class="nn-edge"/>
<line x1="780" y1="95" x2="980" y2="280" class="nn-edge"/>
<line x1="780" y1="160" x2="980" y2="170" class="nn-edge"/>
<line x1="780" y1="160" x2="980" y2="280" class="nn-edge"/>
<line x1="780" y1="225" x2="980" y2="170" class="nn-edge"/>
<line x1="780" y1="225" x2="980" y2="280" class="nn-edge"/>
<line x1="780" y1="290" x2="980" y2="170" class="nn-edge hot"/>
<line x1="780" y1="290" x2="980" y2="280" class="nn-edge"/>
<line x1="780" y1="355" x2="980" y2="170" class="nn-edge"/>
<line x1="780" y1="355" x2="980" y2="280" class="nn-edge"/>
<text x="285" y="125" class="nn-w">0.8</text>
<text x="495" y="215" class="nn-w">−0.3</text>
<text x="685" y="215" class="nn-w">1.2</text>
<text x="880" y="220" class="nn-w">−0.7</text>
<rect x="110" y="4" width="120" height="432" rx="14" class="dl-io"/>
<rect x="930" y="4" width="240" height="432" rx="14" class="dl-io"/>
<text x="170" y="30" class="nn-h" text-anchor="middle">input</text>
<text x="170" y="58" class="nn-hs" text-anchor="middle">pixels</text>
<circle cx="170" cy="110" r="20" class="nn-bg"/><circle cx="170" cy="110" r="20" class="nn-node edge"/>
<circle cx="170" cy="187" r="20" class="nn-bg"/><circle cx="170" cy="187" r="20" class="nn-node edge"/>
<circle cx="170" cy="263" r="20" class="nn-bg"/><circle cx="170" cy="263" r="20" class="nn-node edge"/>
<circle cx="170" cy="340" r="20" class="nn-bg"/><circle cx="170" cy="340" r="20" class="nn-node edge"/>
<text x="400" y="30" class="nn-h" text-anchor="middle">layer 1</text>
<text x="400" y="58" class="nn-hs" text-anchor="middle">edges</text>
<circle cx="400" cy="95" r="20" class="nn-bg"/><circle cx="400" cy="95" r="20" class="nn-node"/>
<circle cx="400" cy="160" r="20" class="nn-bg"/><circle cx="400" cy="160" r="20" class="nn-node"/>
<circle cx="400" cy="225" r="20" class="nn-bg"/><circle cx="400" cy="225" r="20" class="nn-node"/>
<circle cx="400" cy="290" r="20" class="nn-bg"/><circle cx="400" cy="290" r="20" class="nn-node"/>
<circle cx="400" cy="355" r="20" class="nn-bg"/><circle cx="400" cy="355" r="20" class="nn-node"/>
<text x="590" y="30" class="nn-h" text-anchor="middle">layer 2</text>
<text x="590" y="58" class="nn-hs" text-anchor="middle">shapes</text>
<circle cx="590" cy="95" r="20" class="nn-bg"/><circle cx="590" cy="95" r="20" class="nn-node"/>
<circle cx="590" cy="160" r="20" class="nn-bg"/><circle cx="590" cy="160" r="20" class="nn-node"/>
<circle cx="590" cy="225" r="20" class="nn-bg"/><circle cx="590" cy="225" r="20" class="nn-node"/>
<circle cx="590" cy="290" r="20" class="nn-bg"/><circle cx="590" cy="290" r="20" class="nn-node"/>
<circle cx="590" cy="355" r="20" class="nn-bg"/><circle cx="590" cy="355" r="20" class="nn-node"/>
<text x="780" y="30" class="nn-h" text-anchor="middle">layer 3</text>
<text x="780" y="58" class="nn-hs" text-anchor="middle">parts</text>
<circle cx="780" cy="95" r="20" class="nn-bg"/><circle cx="780" cy="95" r="20" class="nn-node"/>
<circle cx="780" cy="160" r="20" class="nn-bg"/><circle cx="780" cy="160" r="20" class="nn-node"/>
<circle cx="780" cy="225" r="20" class="nn-bg"/><circle cx="780" cy="225" r="20" class="nn-node"/>
<circle cx="780" cy="290" r="20" class="nn-bg"/><circle cx="780" cy="290" r="20" class="nn-node"/>
<circle cx="780" cy="355" r="20" class="nn-bg"/><circle cx="780" cy="355" r="20" class="nn-node"/>
<text x="980" y="30" class="nn-h" text-anchor="middle">output</text>
<circle cx="980" cy="170" r="20" class="nn-bg"/><circle cx="980" cy="170" r="20" class="nn-node out"/>
<circle cx="980" cy="280" r="20" class="nn-bg"/><circle cx="980" cy="280" r="20" class="nn-node edge"/>
<text x="1016" y="179" class="nn-tok key">cat 0.94</text>
<text x="1016" y="289" class="nn-tok">dog 0.05</text>
<path d="M380 385 V398 H800 V385" class="nn-brace"/>
<text x="590" y="432" class="nn-hs" text-anchor="middle">hidden layers: “deep” means many</text>
</svg>

<p class="var-foot">Each connection is a weight, a number: learning means finding the right ones.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## <span class="ini-b">L</span>arge <span class="ini-t">L</span>anguage <span class="ini-m">M</span>odel

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<div class="llm3">
  <div class="l3"><svg class="cube" viewBox="0 0 200 192" aria-hidden="true"><path d="M8 48 L46 12 H190 L152 48 Z" class="cb-top"/><path d="M152 48 L190 12 V150 L152 186 Z" class="cb-side"/><rect x="8" y="48" width="144" height="138" rx="4" class="cb-front"/><text x="80" y="160" text-anchor="middle" class="cb-l">L</text></svg><span class="l3-w">Large</span><span class="l3-d">billions of weights, trained on trillions of tokens*</span></div>
  <div class="l3"><svg class="cube" viewBox="0 0 200 192" aria-hidden="true"><path d="M8 48 L46 12 H190 L152 48 Z" class="cb-top"/><path d="M152 48 L190 12 V150 L152 186 Z" class="cb-side"/><rect x="8" y="48" width="144" height="138" rx="4" class="cb-front"/><text x="80" y="160" text-anchor="middle" class="cb-l">L</text></svg><span class="l3-w">Language</span><span class="l3-d">text in, text out, in tokens, as in the black box</span></div>
  <div class="l3"><svg class="cube" viewBox="0 0 200 192" aria-hidden="true"><path d="M8 48 L46 12 H190 L152 48 Z" class="cb-top"/><path d="M152 48 L190 12 V150 L152 186 Z" class="cb-side"/><rect x="8" y="48" width="144" height="138" rx="4" class="cb-front"/><text x="80" y="160" text-anchor="middle" class="cb-l">M</text></svg><span class="l3-w">Model</span><span class="l3-d">rules learned from data, not written by the dev</span></div>
</div>

<p class="var-foot">As we have seen: given a text, it predicts the next token.</p>

<p class="fn">* Llama 3 (Meta, 2024): about 70 billion weights in the 70B model, trained on over 15 trillion tokens.</p>

Note: Before seeing how it is trained and how it is used, the acronym. Large: large in number of weights, billions, and in the amount of text it is trained on, trillions of tokens. Language: it works on language, text in and text out, cut into tokens as in the token pages. Model: a model in the machine learning sense, rules learned from data and not written by the dev. It all comes down to one thing: given a text, it predicts the next token. Training teaches it to do this, inference does it.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## LLM <span class="ttl-phase">(training)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<p class="rm-q">Setup: vocabulary and transformer fixed, weights random.</p>

<div class="cut3">
  <div class="c3">
    <div class="c3-h">Vocabulary</div>
    <div class="tok-chips one"><span>The</span><span>␣cat</span><span>␣sun</span><span>bath</span><span>es</span><span>…</span></div>
    <div class="c3-n"><b>128,000</b> tokens*</div>
    <div class="c3-pc"><span>the fragments from the token pages</span></div>
  </div>
  <div class="c3">
    <div class="c3-h">Transformer</div>
    <div class="tok-chips stack"><span>layer 80 · 64 heads</span><span>…</span><span>layer 3 · 64 heads</span><span>layer 2 · 64 heads</span><span>layer 1 · 64 heads</span></div>
    <div class="c3-n"><b>8,192</b> numbers per vector*</div>
    <div class="c3-pc"><span>transformer dimensions: chosen first, then fixed</span></div>
  </div>
  <div class="c3 on">
    <div class="c3-h">Weights</div>
    <svg class="tv" viewBox="0 0 420 180" role="img" aria-label="A token and its vector as a column: 0.02, −0.71, dots, 0.44; 8,192 numbers in all">
<defs><marker id="tv-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" class="tv-ah"/></marker></defs>
<rect x="2" y="64" width="104" height="48" class="tv-box"/><text x="54" y="96" text-anchor="middle" class="tv-tok">token</text>
<path d="M114 88 H160" class="tv-ar" marker-start="url(#tv-a)" marker-end="url(#tv-a)"/>
<path d="M186 6 Q162 88 186 170" class="tv-par"/><path d="M290 6 Q314 88 290 170" class="tv-par"/>
<text x="238" y="40" text-anchor="middle" class="tv-n">0.02</text>
<text x="238" y="78" text-anchor="middle" class="tv-n">−0.71</text>
<text x="238" y="114" text-anchor="middle" class="tv-n">⋮</text>
<text x="238" y="160" text-anchor="middle" class="tv-n">0.44</text>
<path d="M318 12 H326 V164 H318" class="tv-br"/>
<text x="334" y="84" class="tv-l">8,192</text><text x="334" y="108" class="tv-l">numbers</text>
</svg>
    <div class="c3-pc"><span>at the start the weights are random</span></div>
    <svg class="tv-more" viewBox="0 0 200 84" role="img" aria-label="Other weights, still to discover: a card with a question mark"><rect x="4" y="22" width="186" height="56" rx="8" class="tv-mbox"/><text x="104" y="57" text-anchor="middle" class="tv-mt">other weights</text><g transform="rotate(-12 4 50)"><rect x="-24" y="10" width="56" height="79" rx="7" class="tv-card"/><text x="4" y="67" text-anchor="middle" class="tv-q">?</text></g></svg>
  </div>
</div>

<p class="var-foot">The model knows nothing yet: it predicts at random.</p>

<p class="fn">* Llama 3 (Meta, 2024): vocabulary of <b>128,256 tokens</b>; in the 70B model, <b>80 layers</b>, <b>64 heads</b> per layer, <b>8,192 numbers</b> per vector, about <b>70 billion weights</b>. <b>8,192 = 64 heads × 128 numbers</b>: the vector is split among the heads; it is a <b>power of 2</b>, convenient for <b>GPUs</b>.</p>

Note: First step of training: the setup. Before training, three things are decided. The vocabulary: the list of tokens, the fragments seen on the token pages; in Llama 3 there are 128,256 and they never change. The transformer dimensions: how many layers (80 in Llama 3 70B), how many heads in each layer (64) and how many numbers each vector has (8,192); these are design choices too, fixed. The weights: all the numbers the model will use to compute, about 70 billion; at the start they are random, all of them, not only the embeddings. With random weights the model predicts the next token at random: training is there to correct them.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## LLM <span class="ttl-phase">(training)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<p class="rm-q">In each head, three matrices of random weights: W<sub>Q</sub>, W<sub>K</sub>, W<sub>V</sub>.</p>

<svg class="wq" viewBox="0 0 1200 420" role="img" aria-label="Layer 1 with its 64 heads (head 1, 2, 3, …, 64), and so on for 80 layers; inside head 1 the W_Q matrix drawn as a network: the 8,192 numbers of the token vector connected to the 128 of the query, each line is a weight (one highlighted, 0.8); the same network as a table is the W_Q grid, with the same cell highlighted; next to it W_K and W_V, the same, for the key and the value; random weights in grey. With a text they produce the attention matrix, in dashed amber: it is not saved, it comes from the text">
<defs><marker id="wq-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="wq-ah"/></marker></defs>
<rect x="0" y="4" width="160" height="50" rx="10" class="wq-layer"/><text x="80" y="37" text-anchor="middle" class="wq-lt">layer 1</text>
<rect x="200" y="4" width="112" height="50" rx="10" class="eb-tok"/><text x="256" y="37" text-anchor="middle" class="eb-w">head 1</text>
<rect x="330" y="4" width="112" height="50" rx="10" class="eb-tok far"/><text x="386" y="37" text-anchor="middle" class="eb-w">head 2</text>
<rect x="460" y="4" width="112" height="50" rx="10" class="eb-tok far"/><text x="516" y="37" text-anchor="middle" class="eb-w">head 3</text>
<rect x="720" y="4" width="112" height="50" rx="10" class="eb-tok far"/><text x="776" y="37" text-anchor="middle" class="eb-w">head 64</text>
<text x="646" y="37" text-anchor="middle" class="eb-more">…</text>
<text x="850" y="37" class="wq-x">… × 80 layers</text>
<path d="M200 54 L60 96 M312 54 L860 96" class="wq-z"/>
<rect x="60" y="96" width="800" height="290" rx="14" class="wq-zone"/>
<g transform="rotate(-12 60 382)"><rect x="35" y="347" width="50" height="70" rx="6" class="tv-card"/><text x="60" y="396" text-anchor="middle" class="wq-q">?</text></g><text x="96" y="410" class="wq-more">other weights</text>
<text x="160" y="134" text-anchor="middle" class="wq-cl">token vector</text>
<text x="330" y="134" text-anchor="middle" class="wq-cl">query</text>
<line x1="160" y1="165" x2="330" y2="175" class="nn-edge"/>
<line x1="160" y1="165" x2="330" y2="228" class="nn-edge"/>
<line x1="160" y1="165" x2="330" y2="318" class="nn-edge"/>
<line x1="160" y1="212" x2="330" y2="228" class="nn-edge"/>
<line x1="160" y1="212" x2="330" y2="318" class="nn-edge"/>
<line x1="160" y1="259" x2="330" y2="175" class="nn-edge"/>
<line x1="160" y1="259" x2="330" y2="228" class="nn-edge"/>
<line x1="160" y1="259" x2="330" y2="318" class="nn-edge"/>
<line x1="160" y1="335" x2="330" y2="175" class="nn-edge"/>
<line x1="160" y1="335" x2="330" y2="228" class="nn-edge"/>
<line x1="160" y1="335" x2="330" y2="318" class="nn-edge"/>
<line x1="160" y1="212" x2="330" y2="175" class="wq-hot"/>
<circle cx="160" cy="165" r="13" class="wq-node"/>
<circle cx="160" cy="212" r="13" class="wq-node"/>
<circle cx="160" cy="259" r="13" class="wq-node"/>
<circle cx="160" cy="335" r="13" class="wq-node"/>
<circle cx="330" cy="175" r="13" class="wq-node"/>
<circle cx="330" cy="228" r="13" class="wq-node"/>
<circle cx="330" cy="318" r="13" class="wq-node"/>
<text x="160" y="303" text-anchor="middle" class="eb-more">⋮</text>
<text x="330" y="279" text-anchor="middle" class="eb-more">⋮</text>
<text x="238" y="186" text-anchor="middle" class="wq-w">0.8</text>
<text x="160" y="368" text-anchor="middle" class="wq-cs">8,192</text>
<text x="330" y="368" text-anchor="middle" class="wq-cs">128</text>
<path d="M366 240 H420" class="wq-ar" marker-end="url(#wq-a)"/>
<text x="393" y="226" text-anchor="middle" class="wq-cs">as a table</text>
<text x="502" y="134" text-anchor="middle" class="wq-n">W<tspan class="wq-sub" dy="6">Q</tspan><tspan class="wq-nm" dy="-6"> weights for the query</tspan></text>
<rect x="440" y="150" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="461" y="150" width="18" height="18" rx="3" class="eb-c dim" opacity="0.75"/>
<rect x="482" y="150" width="18" height="18" rx="3" class="eb-c dim" opacity="0.4"/>
<rect x="503" y="150" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="524" y="150" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="545" y="150" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="440" y="171" width="18" height="18" rx="3" class="eb-c wq-hc"/>
<rect x="461" y="171" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="482" y="171" width="18" height="18" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="503" y="171" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="524" y="171" width="18" height="18" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="545" y="171" width="18" height="18" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="440" y="192" width="18" height="18" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="461" y="192" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="482" y="192" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="503" y="192" width="18" height="18" rx="3" class="eb-c dim" opacity="0.4"/>
<rect x="524" y="192" width="18" height="18" rx="3" class="eb-c dim" opacity="0.52"/>
<rect x="545" y="192" width="18" height="18" rx="3" class="eb-c dim" opacity="0.52"/>
<rect x="440" y="213" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="461" y="213" width="18" height="18" rx="3" class="eb-c dim" opacity="0.52"/>
<rect x="482" y="213" width="18" height="18" rx="3" class="eb-c dim" opacity="0.75"/>
<rect x="503" y="213" width="18" height="18" rx="3" class="eb-c dim" opacity="0.35"/>
<rect x="524" y="213" width="18" height="18" rx="3" class="eb-c dim" opacity="0.35"/>
<rect x="545" y="213" width="18" height="18" rx="3" class="eb-c dim" opacity="0.75"/>
<rect x="440" y="234" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="461" y="234" width="18" height="18" rx="3" class="eb-c dim" opacity="0.35"/>
<rect x="482" y="234" width="18" height="18" rx="3" class="eb-c dim" opacity="0.25"/>
<rect x="503" y="234" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="524" y="234" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="545" y="234" width="18" height="18" rx="3" class="eb-c dim" opacity="0.52"/>
<rect x="440" y="255" width="18" height="18" rx="3" class="eb-c dim" opacity="0.25"/>
<rect x="461" y="255" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="482" y="255" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="503" y="255" width="18" height="18" rx="3" class="eb-c dim" opacity="0.4"/>
<rect x="524" y="255" width="18" height="18" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="545" y="255" width="18" height="18" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="440" y="276" width="18" height="18" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="461" y="276" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="482" y="276" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="503" y="276" width="18" height="18" rx="3" class="eb-c dim" opacity="0.52"/>
<rect x="524" y="276" width="18" height="18" rx="3" class="eb-c dim" opacity="0.35"/>
<rect x="545" y="276" width="18" height="18" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="440" y="297" width="18" height="18" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="461" y="297" width="18" height="18" rx="3" class="eb-c dim" opacity="0.75"/>
<rect x="482" y="297" width="18" height="18" rx="3" class="eb-c dim" opacity="0.4"/>
<rect x="503" y="297" width="18" height="18" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="524" y="297" width="18" height="18" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="545" y="297" width="18" height="18" rx="3" class="eb-c dim" opacity="0.4"/>
<text x="432" y="187" class="wq-w" text-anchor="end">0.8</text>
<text x="502" y="345" text-anchor="middle" class="wq-cs">each cell is a weight:</text>
<text x="502" y="370" text-anchor="middle" class="wq-cs">8,192 × 128, random*</text>
<text x="758" y="140" text-anchor="middle" class="wq-n sm">W<tspan class="wq-sub" dy="5">K</tspan><tspan class="wq-nm" dy="-5"> weights for the key</tspan></text>
<rect x="720" y="152" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="736" y="152" width="13" height="13" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="752" y="152" width="13" height="13" rx="3" class="eb-c dim" opacity="0.75"/>
<rect x="768" y="152" width="13" height="13" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="784" y="152" width="13" height="13" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="720" y="168" width="13" height="13" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="736" y="168" width="13" height="13" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="752" y="168" width="13" height="13" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="768" y="168" width="13" height="13" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="784" y="168" width="13" height="13" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="720" y="184" width="13" height="13" rx="3" class="eb-c dim" opacity="0.25"/>
<rect x="736" y="184" width="13" height="13" rx="3" class="eb-c dim" opacity="0.35"/>
<rect x="752" y="184" width="13" height="13" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="768" y="184" width="13" height="13" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="784" y="184" width="13" height="13" rx="3" class="eb-c dim" opacity="0.75"/>
<rect x="720" y="200" width="13" height="13" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="736" y="200" width="13" height="13" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="752" y="200" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="768" y="200" width="13" height="13" rx="3" class="eb-c dim" opacity="0.35"/>
<rect x="784" y="200" width="13" height="13" rx="3" class="eb-c dim" opacity="0.75"/>
<text x="758" y="250" text-anchor="middle" class="wq-n sm">W<tspan class="wq-sub" dy="5">V</tspan><tspan class="wq-nm" dy="-5"> weights for the value</tspan></text>
<rect x="720" y="262" width="13" height="13" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="736" y="262" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="752" y="262" width="13" height="13" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="768" y="262" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="784" y="262" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="720" y="278" width="13" height="13" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="736" y="278" width="13" height="13" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="752" y="278" width="13" height="13" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="768" y="278" width="13" height="13" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="784" y="278" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="720" y="294" width="13" height="13" rx="3" class="eb-c dim" opacity="0.6"/>
<rect x="736" y="294" width="13" height="13" rx="3" class="eb-c dim" opacity="0.4"/>
<rect x="752" y="294" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="768" y="294" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="784" y="294" width="13" height="13" rx="3" class="eb-c dim" opacity="0.3"/>
<rect x="720" y="310" width="13" height="13" rx="3" class="eb-c dim" opacity="0.35"/>
<rect x="736" y="310" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="752" y="310" width="13" height="13" rx="3" class="eb-c dim" opacity="0.46"/>
<rect x="768" y="310" width="13" height="13" rx="3" class="eb-c dim" opacity="0.67"/>
<rect x="784" y="310" width="13" height="13" rx="3" class="eb-c dim" opacity="0.25"/>
<text x="758" y="352" text-anchor="middle" class="wq-cs">like W<tspan class="wq-sub" dy="4">Q</tspan></text>
<path d="M872 240 H962" class="wq-ar" marker-end="url(#wq-a)"/>
<text x="917" y="226" text-anchor="middle" class="wq-ql">+ a text</text>
<rect x="975" y="165" width="150" height="150" rx="8" class="wq-att"/>
<g transform="rotate(-12 978 168)"><rect x="953" y="133" width="50" height="70" rx="6" class="wq-card"/><text x="978" y="182" text-anchor="middle" class="wq-q">?</text></g>
<text x="1050" y="236" text-anchor="middle" class="wq-at">attention</text>
<text x="1050" y="262" text-anchor="middle" class="wq-at">matrix</text>
<text x="1050" y="350" text-anchor="middle" class="wq-as">not saved: it comes from the text</text>
</svg>

<p class="var-foot">W matrices are saved (same for every text); attention is not (new for every sentence).</p>

<p class="fn">* Llama 3 70B: <b>80 layers × 64 heads = 5,120 heads</b>; <b>8,192 / 64 = 128</b>. In Llama 3 the heads <b>share K and V</b> in <b>groups of 8</b>.</p>

Note: Still the setup. Inside each layer there are 64 heads, and each head has three weight matrices: W_Q, W_K, W_V. Each one turns a token's vector (8,192 numbers) into a shorter vector of 128 numbers (8,192 divided by 64 heads): the query, the key and the value. At the start the numbers of the three matrices are random, like all the other weights. The attention matrix, instead, is not here: it only comes when a text passes through, from the queries and keys of its tokens, and it changes with every sentence. That is why training saves the W matrices, not the attention. 80 layers times 64 heads make 5,120 heads, each with its three matrices. Out loud, on the card with the question mark: we too, when we build a sentence with an aside, must keep track of what was said before to go on, the subject, the verb, the object. “The cat, seen by the neighbour, doesn't jump because it's tired”: to say “tired” you must remember the cat, skipping the aside. That is the job of the attention matrix, which comes with the transformer.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Paying attention

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<svg class="att0" viewBox="0 0 1200 370" role="img" aria-label="The sentence “The cat, seen by the neighbour, doesn't jump because it's tired”: an amber arc goes from “tired” to “cat”, skipping the aside in grey. At the top the card with the question mark from the previous page">
<defs><marker id="at-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="at-ah"/></marker></defs>
<rect x="1030" y="6" width="130" height="120" rx="8" class="wq-att"/><text x="1095" y="62" text-anchor="middle" class="at-at">attention</text><text x="1095" y="86" text-anchor="middle" class="at-at">matrix</text>
<g transform="rotate(-12 1032 2)"><rect x="1007" y="-33" width="50" height="70" rx="6" class="wq-card"/><text x="1032" y="16" text-anchor="middle" class="wq-q">?</text></g>
<text x="1095" y="150" text-anchor="middle" class="wq-as">it comes from the text</text>
<g transform="translate(0,70)"><path d="M1106 176 C 1106 60, 146 60, 146 172" class="at-arc" marker-end="url(#at-a)"/>
<text x="626" y="76" text-anchor="middle" class="at-l">“tired” looks at “cat”</text>
<text x="33" y="210" class="at-s" xml:space="preserve"><tspan>“The </tspan><tspan class="at-k">cat</tspan><tspan class="at-i">, seen by the neighbour,</tspan><tspan> doesn't jump because it's </tspan><tspan class="at-k">tired</tspan><tspan>”</tspan></text>
<path d="M190 228 V236 H574 V228" class="at-br"/>
<text x="382" y="264" text-anchor="middle" class="at-il">the aside: skipped</text>
</g>
</svg>

<p class="var-foot">Sentence analysis: subject, verb, object.</p>

Note: An aside before the training loop: the card with the question mark from the previous page. We too, when we build a sentence with an aside, must keep track of what was said before to go on: the subject, the verb, the object. To say “tired” you must remember that we are talking about the cat, skipping the whole aside: the neighbour doesn't matter. The attention matrix does this, for every token: it decides how much to look at each of the tokens before. Here only the idea; the numbers and the real matrix come with the transformer.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## LLM <span class="ttl-phase">(training)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<svg class="tr loop" viewBox="0 0 1200 370" role="img" aria-label="The sentence “The cat doesn't jump because it's …” enters the embedding table (one row per token); the vector goes from layer 1 to layer 2 up to layer 80, each with its own W_Q, W_K, W_V, always 8,192 numbers; the model predicts “lazy”, the true word is “tired”: error. Backward: the error goes down from layer 80 to layer 1, corrects the W of every layer and finally the row of “cat” in the embedding table. And again, sentence after sentence">
<defs><marker id="trm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="tr-f"/></marker><marker id="trh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="tr-fh"/></marker></defs>
<rect x="0" y="0" width="1200" height="56" rx="10" class="tr-in"/><text x="600" y="37" class="tr-m big">“The cat doesn't jump because it's …”</text>
<g transform="translate(0,50)">
<path d="M80 6 V84" class="tr-l" marker-end="url(#trm)"/>
<rect x="0" y="90" width="160" height="60" rx="10" class="tr-mod"/><text x="80" y="116" class="tr-t s">embedding</text><text x="80" y="140" class="tr-n" text-anchor="middle">one row per token</text>
<path d="M202 68 V60 H726 V68" class="tr-br"/><text x="464" y="52" class="tr-n h fx" text-anchor="middle">the vector goes from layer to layer: always 8,192 numbers</text>
<path d="M166 120 H196" class="tr-l" marker-end="url(#trm)"/>
<path d="M348 120 H378" class="tr-l" marker-end="url(#trm)"/>
<text x="555" y="128" class="tr-dots" text-anchor="middle">…</text>
<path d="M732 120 H762" class="tr-l" marker-end="url(#trm)"/>
<rect x="202" y="90" width="140" height="60" rx="10" class="tr-mod"/><text x="272" y="116" class="tr-t s">layer 1</text><text x="272" y="140" class="tr-n" text-anchor="middle">W<tspan class="tr-sub" dy="4">Q</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">K</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">V</tspan></text>
<rect x="384" y="90" width="140" height="60" rx="10" class="tr-mod"/><text x="454" y="116" class="tr-t s">layer 2</text><text x="454" y="140" class="tr-n" text-anchor="middle">W<tspan class="tr-sub" dy="4">Q</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">K</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">V</tspan></text>
<rect x="586" y="90" width="140" height="60" rx="10" class="tr-mod"/><text x="656" y="116" class="tr-t s">layer 80</text><text x="656" y="140" class="tr-n" text-anchor="middle">W<tspan class="tr-sub" dy="4">Q</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">K</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">V</tspan></text>
<text x="823" y="80" class="tr-n" text-anchor="middle">predicts</text><rect x="768" y="90" width="110" height="60" rx="8" class="tr-bad"/><text x="823" y="127" class="tr-m s">lazy</text>
<text x="947" y="80" class="tr-n" text-anchor="middle">true word</text><rect x="892" y="90" width="110" height="60" rx="8" class="tr-ok"/><text x="947" y="127" class="tr-m s">tired</text>
<path d="M1006 120 H1026" class="tr-l" marker-end="url(#trm)"/>
<rect x="1032" y="90" width="130" height="60" rx="10" class="tr-err"/><text x="1097" y="127" class="tr-t s in">error</text>
<path d="M1097 156 V236 H80 V158" class="tr-l h back" marker-end="url(#trh)"/>
<path d="M656 236 V158" class="tr-l h back" marker-end="url(#trh)"/>
<path d="M454 236 V158" class="tr-l h back" marker-end="url(#trh)"/>
<path d="M272 236 V158" class="tr-l h back" marker-end="url(#trh)"/>
<text x="1085" y="224" class="tr-n h fx" text-anchor="end">← backward: from layer 80 to layer 1</text>
<text x="0" y="262" class="tr-n h fx">corrects the row of “cat”</text>
<text x="464" y="262" class="tr-n h fx" text-anchor="middle">corrects the W of every layer</text>
<text x="0" y="306" class="tr-rep">↺ and again, sentence after sentence: over 15 trillion tokens*</text>
</g>
</svg>

<p class="var-foot">Every sentence corrects all the weights a little: vectors and W matrices.</p>

<p class="fn">* Llama 3 (Meta, 2024): over <b>15 trillion tokens</b> of training.</p>

Note: Second step of training: the loop. Forward: the text goes in, each token takes its row from the embedding table, which sits at the input, before layer 1 (random at the start); the vector goes from layer to layer, from layer 1 to 80, always 8,192 numbers, and each layer has its own W_Q, W_K, W_V matrices; and the model predicts the next token, here “lazy”. The true word was “tired”: there is an error. Backward: the error goes back from layer 80 to layer 1 and the optimizer corrects a little all the weights that contributed, the W matrices and the vectors of the tokens of that sentence. Each correction depends on the sentence: that is why cat and kitty, which appear in similar sentences, end up close. Then it starts again with the next sentence, for trillions of tokens. The attention matrices and query, key, value are not corrected: they are recomputed every time from the updated W.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Embedding <span class="ttl-phase">(end of training)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<p class="rm-q">Each token has its vector, saved in the model.</p>

<svg class="eb" viewBox="0 0 1200 340" role="img" aria-label="On the left the vector of cat at the start of training, random numbers in grey; after training the vectors of cat, kitty and invoice as strips of coloured squares: each number is a weight; cat and kitty have almost identical strips, invoice a different one. On the right the space of meanings in two dimensions: an ellipse around cat, kitty and dog, close together; a lighter one around tired and lazy; invoice and bill far away">
<path d="M160 26 V18 H518 V26" class="eb-br dim"/><text x="339" y="11" text-anchor="middle" class="eb-wl dim">at the start: random numbers</text>
<rect x="0" y="41" width="110" height="40" rx="10" class="eb-tok dim"/><text x="55" y="68" text-anchor="middle" class="eb-w dim">cat</text><text x="124" y="69" class="eb-ar">→</text>
<rect x="160" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.41"/>
<text x="183.0" y="39" text-anchor="middle" class="eb-cn dim">0.02</text>
<rect x="212" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.30"/>
<text x="235.0" y="39" text-anchor="middle" class="eb-cn dim">−0.71</text>
<rect x="264" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.47"/>
<text x="287.0" y="39" text-anchor="middle" class="eb-cn dim">0.44</text>
<rect x="316" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.36"/>
<rect x="368" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.50"/>
<rect x="420" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.40"/>
<rect x="472" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.44"/>
<text x="524" y="68" class="eb-more">…</text>
<text x="160" y="99" class="eb-h">↓ training</text>
<path d="M160 140 V132 H518 V140" class="eb-br"/><text x="339" y="125" text-anchor="middle" class="eb-wl">each number is a weight, saved in the model</text>
<rect x="0" y="163" width="110" height="40" rx="10" class="eb-tok near"/><text x="55" y="190" text-anchor="middle" class="eb-w">cat</text><text x="124" y="191" class="eb-ar">→</text>
<rect x="160" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.76"/>
<text x="183.0" y="161" text-anchor="middle" class="eb-cn">0.37</text>
<rect x="212" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.14"/>
<text x="235.0" y="161" text-anchor="middle" class="eb-cn">−1.24</text>
<rect x="264" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.93"/>
<text x="287.0" y="161" text-anchor="middle" class="eb-cn">0.82</text>
<rect x="316" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.67"/>
<rect x="368" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.39"/>
<rect x="420" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.96"/>
<rect x="472" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.54"/>
<text x="524" y="190" class="eb-more">…</text>
<rect x="0" y="221" width="110" height="40" rx="10" class="eb-tok near"/><text x="55" y="248" text-anchor="middle" class="eb-w">kitty</text><text x="124" y="249" class="eb-ar">→</text>
<rect x="160" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.75"/>
<text x="183.0" y="219" text-anchor="middle" class="eb-cn">0.35</text>
<rect x="212" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.20"/>
<text x="235.0" y="219" text-anchor="middle" class="eb-cn">−1.10</text>
<rect x="264" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.92"/>
<text x="287.0" y="219" text-anchor="middle" class="eb-cn">0.79</text>
<rect x="316" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.69"/>
<rect x="368" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.41"/>
<rect x="420" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.94"/>
<rect x="472" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.52"/>
<text x="524" y="248" class="eb-more">…</text>
<rect x="0" y="279" width="110" height="40" rx="10" class="eb-tok far"/><text x="55" y="306" text-anchor="middle" class="eb-w">invoice</text><text x="124" y="307" class="eb-ar">→</text>
<rect x="160" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.27"/>
<text x="183.0" y="277" text-anchor="middle" class="eb-cn">−0.91</text>
<rect x="212" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.79"/>
<text x="235.0" y="277" text-anchor="middle" class="eb-cn">0.44</text>
<rect x="264" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.57"/>
<text x="287.0" y="277" text-anchor="middle" class="eb-cn">−0.12</text>
<rect x="316" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.92"/>
<rect x="368" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.89"/>
<rect x="420" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.27"/>
<rect x="472" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.85"/>
<text x="524" y="306" class="eb-more">…</text>
<rect x="560" y="30" width="640" height="300" rx="14" class="eb-sp"/><text x="580" y="60" class="eb-h">the space of meanings (2 dimensions out of 8,192*)</text>
<ellipse cx="706" cy="188" rx="136" ry="86" class="eb-cl"/><ellipse cx="918" cy="280" rx="92" ry="40" class="eb-cl lt"/>
<path d="M645 165 L705 215 L768 160 Z" class="eb-near"/><line x1="880" y1="265" x2="935" y2="290" class="eb-near"/>
<text x="852" y="196" text-anchor="start" class="eb-nl">close</text>
<circle cx="645" cy="165" r="8" class="eb-p near"/><text x="645" y="149" text-anchor="middle" class="eb-pl">cat</text>
<circle cx="705" cy="215" r="8" class="eb-p near"/><text x="705" y="245" text-anchor="middle" class="eb-pl">kitty</text>
<circle cx="768" cy="160" r="8" class="eb-p"/><text x="768" y="144" text-anchor="middle" class="eb-pl">dog</text>
<circle cx="880" cy="265" r="8" class="eb-p"/><text x="894" y="255" text-anchor="start" class="eb-pl">tired</text>
<circle cx="935" cy="290" r="8" class="eb-p"/><text x="949" y="280" text-anchor="start" class="eb-pl">lazy</text>
<circle cx="1060" cy="120" r="8" class="eb-p far"/><text x="1074" y="110" text-anchor="start" class="eb-pl far">invoice</text>
<circle cx="1095" cy="165" r="8" class="eb-p far"/><text x="1109" y="155" text-anchor="start" class="eb-pl far">bill</text>
</svg>

<p class="var-foot sm">Close = used in the same contexts. Training learns the numbers.</p>

<p class="fn">* The size is a design choice: 768 numbers in GPT-2, 4,096 in Llama 3 8B, 8,192 in Llama 3 70B. Example numbers and positions.</p>

Note: The model has a table: one row for each token in the vocabulary, and in each row a vector (8,192 numbers in Llama 3 70B). The token takes its row: it is always the same, whatever the sentence. A single number means nothing: they count all together, as the coordinates of a point in a space with thousands of dimensions. Nobody computes the distances: the only goal of training is still to predict the next token, and to do it well tokens used in the same contexts end up close (cat, kitty, dog), the others far (invoice). At the start of training the numbers are random, then they are corrected together with all the other weights. The drawing shows 2 of the 8,192 dimensions, with example positions. The attention score, which we see next, is exactly a product between vectors: the more they point the same way, the higher the weight.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Searching by meaning

<div class="ex-corner"><span>Demo</span></div>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<p class="rm-q">Close texts, not equal letters: a word, a sentence, a paragraph.</p>

<div class="q-ovw"><svg class="q-ov" viewBox="0 0 400 260" aria-hidden="true"><defs><marker id="qov" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="qov-ah"/></marker></defs><path d="M170 106 C 70 130, 40 200, 108 232" class="qov-ar" marker-end="url(#qov)"/><rect x="166" y="66" width="146" height="38" rx="8" class="qov-box"/><text x="204" y="92" class="qov-t">what is it?</text><g transform="rotate(-12 166 66)"><rect x="142" y="33" width="48" height="67" rx="6" class="qov-card"/><text x="166" y="80" text-anchor="middle" class="qov-q">?</text></g></svg></div>

<div class="sem" data-repo="Xenova/paraphrase-multilingual-MiniLM-L12-v2" data-dtype="q8" data-mb="118" data-name="multilingual MiniLM*">
  <span class="sem-q">car</span>
  <span class="sem-doc">Fine particulate matter exceeds the limits in many northern cities.</span>
  <span class="sem-doc">Diesel vehicle traffic is the main source of nitrogen dioxide.</span>
  <span class="sem-doc">Wood-burning heating weighs on winter pollution.</span>
  <span class="sem-doc">Low-emission zones ban older vehicles from entering.</span>
  <span class="sem-doc">Trees in the city absorb part of the smog.</span>
  <span class="sem-doc">Factories must filter the fumes from their chimneys.</span>
  <span class="sem-doc">Those who cycle to work breathe fewer pollutants than people think.</span>
  <span class="sem-doc">Rain cleans the air, but only for a few hours.</span>
</div>

<p class="fn">* Embedding model already trained: paraphrase-multilingual-MiniLM-L12-v2, about <b>118 MB</b>.</p>

Note: A practical example of the embedding we just saw. The text is an article on pollution in eight sentences, and it never contains “car” or “automobile”. The search by word (in SQL, WHERE sentence LIKE '%car%') finds nothing: it only looks for those letters. The search by meaning turns every sentence and the query into a vector, with an embedding model already trained that runs in the browser, and sorts the sentences by closeness: at the top diesel vehicle traffic and older vehicles. This is how vector databases work (pgvector, the VECTOR type of SQL Server 2025 and Azure SQL, Qdrant…) and RAG. Here the model gives one vector per sentence, not per token. Press “Download model” before the talk (about 118 MB, then it stays in the browser cache). Also try: “clean air”, “industry”, “pedalling”. Careful: semantic search always gives a ranking, even when no sentence is relevant.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Another transformer

<div class="ex-corner"><span>Demo</span></div>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: transformer, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e on"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t on">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<div class="q-ovw"><svg class="q-ov" viewBox="0 0 400 260" aria-hidden="true"><defs><marker id="qov" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="qov-ah"/></marker><marker id="mna" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="mn-ah"/></marker></defs><path d="M250 100 C 254 110, 254 116, 252 126" class="qov-ar" marker-end="url(#qov)"/><rect x="166" y="60" width="146" height="38" rx="8" class="qov-box"/><text x="204" y="86" class="qov-t">what is it?</text><g transform="rotate(-12 166 60)"><rect x="142" y="27" width="48" height="67" rx="6" class="qov-card"/><text x="166" y="74" text-anchor="middle" class="qov-q">?</text></g></svg></div>

<p class="rm-q">MiniLM*, the demo's model: BERT-like, not GPT-like.</p>

<svg class="tr mini" viewBox="0 0 1200 400" role="img" aria-label="On the left the training, already done: one, hidden words, “The cat ? on the roof”, the model looks at the words before and after, with no mask: its attention matrix is full, an LLM's is triangular; two, close sentences, “Traffic pollutes” and “Il traffico inquina” have close vectors. On the right what happens with the demo's text: a sentence, the tokens, embeddings of 384 numbers, 12 layers where each token looks at all, the average giving one vector per sentence, the cosine with the query vector">
<defs><marker id="mnm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="tr-f"/></marker><marker id="mnh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="tr-fh"/></marker></defs>
<rect x="0" y="0" width="585" height="400" rx="16" class="mn-box"/>
<text x="20" y="34" class="mn-h">training (already done)</text>
<text x="20" y="72" class="mn-s">① hidden words</text>
<rect x="20" y="84" width="56" height="40" rx="8" class="mn-chip"/><text x="48" y="111" class="tr-m s">The</text>
<rect x="84" y="84" width="100" height="40" rx="8" class="mn-chip"/><text x="134" y="111" class="tr-m s">cat</text>
<rect x="192" y="84" width="76" height="40" rx="8" class="mn-chip q"/><text x="230" y="111" class="tr-m s">?</text>
<rect x="276" y="84" width="62" height="40" rx="8" class="mn-chip"/><text x="307" y="111" class="tr-m s">on</text>
<rect x="346" y="84" width="112" height="40" rx="8" class="mn-chip"/><text x="402" y="111" class="tr-m s">the roof</text>
<path d="M134 126 C 150 154, 210 154, 226 128" class="tr-l mn-arc" marker-end="url(#mna)"/>
<path d="M307 126 C 290 154, 246 154, 234 128" class="tr-l mn-arc" marker-end="url(#mna)"/>
<text x="468" y="111" class="mn-a">→ “sleeps”</text>
<text x="20" y="180" class="mn-n">it looks at the words before and after: no mask</text>
<rect x="80" y="196" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="310" y="196" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="94" y="196" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="108" y="196" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="122" y="196" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="136" y="196" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="80" y="210" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="310" y="210" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="94" y="210" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="324" y="210" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="108" y="210" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="122" y="210" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="136" y="210" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="80" y="224" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="310" y="224" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="94" y="224" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="324" y="224" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="108" y="224" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="338" y="224" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="122" y="224" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="136" y="224" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="80" y="238" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="310" y="238" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="94" y="238" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="324" y="238" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="108" y="238" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="338" y="238" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="122" y="238" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="352" y="238" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="136" y="238" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="80" y="252" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="310" y="252" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="94" y="252" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="324" y="252" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="108" y="252" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="338" y="252" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="122" y="252" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="352" y="252" width="12" height="12" rx="2" class="mn-cell dim"/>
<rect x="136" y="252" width="12" height="12" rx="2" class="mn-cell"/>
<rect x="366" y="252" width="12" height="12" rx="2" class="mn-cell dim"/>
<text x="115" y="290" class="mn-n h" text-anchor="middle">MiniLM: all see all</text>
<text x="345" y="290" class="mn-n" text-anchor="middle">LLM: only the words before</text>
<text x="20" y="320" class="mn-s">② close sentences</text>
<rect x="20" y="330" width="230" height="40" rx="8" class="mn-chip"/><text x="135" y="356" class="tr-m xs2">“Traffic pollutes”</text>
<text x="272" y="358" class="mn-a" text-anchor="middle">≈</text>
<rect x="296" y="330" width="230" height="40" rx="8" class="mn-chip"/><text x="411" y="356" class="tr-m xs2">«Il traffico inquina»</text>
<rect x="615" y="0" width="585" height="400" rx="16" class="mn-box"/>
<text x="635" y="34" class="mn-h">with your text (the demo)</text>
<rect x="635" y="52" width="300" height="40" rx="8" class="tr-in"/><text x="785" y="78" class="mn-b">a sentence</text>
<text x="950" y="78" class="mn-n">“Factories must…”</text>
<path d="M785 93 V104" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="108" width="300" height="40" rx="8" class="tr-in"/><text x="785" y="134" class="mn-b">tokens</text>
<text x="950" y="134" class="mn-n">up to 128 tokens</text>
<path d="M785 149 V160" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="164" width="300" height="40" rx="8" class="tr-in"/><text x="785" y="190" class="mn-b">embedding: 384 numbers per token</text>
<text x="950" y="190" class="mn-n">as in the LLM</text>
<path d="M785 205 V216" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="220" width="300" height="40" rx="8" class="tr-mod"/><text x="785" y="246" class="mn-b">12 layers: each token looks at all</text>
<text x="950" y="246" class="mn-n h">as in the LLM, no mask</text>
<path d="M785 261 V272" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="276" width="300" height="40" rx="8" class="tr-mod"/><text x="785" y="302" class="mn-b">average → 1 vector per sentence</text>
<text x="950" y="302" class="mn-n h">only here</text>
<path d="M785 317 V328" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="332" width="300" height="40" rx="8" class="tr-in"/><text x="785" y="358" class="mn-b">cosine with the query vector</text>
<text x="950" y="358" class="mn-n h">the demo's number</text>
</svg>

<p class="var-foot">Same transformer, different job: the LLM predicts the next token, MiniLM makes a vector.</p>

<p class="fn">* paraphrase-multilingual-MiniLM-L12-v2 (Reimers and Gurevych, 2019-2020): <b>12 layers</b>, <b>384 numbers</b> per vector, about <b>250,000 tokens</b>, up to 128 per sentence.</p>

Note: The demo's model is a transformer too, but of another kind. LLMs like GPT, Llama, Claude are decoders: each token sees only the ones before (the mask) and the job is to predict the next token. MiniLM is an encoder, like BERT: each token sees all the others, before and after, and the result is not a token but a vector. It was trained in two phases, already done by others: first to guess hidden words in the middle of a sentence, then on pairs of sentences with the same meaning, translations too, so that they get close vectors. In the demo each sentence goes through tokens, embeddings, 12 layers, and then the token vectors are averaged: one vector per sentence. The number you see is the cosine between that vector and the query's. It reads at most 128 tokens: long texts are split into pieces, as in vector databases.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Where the model is kept

<div class="ex-corner"><span>Demo</span></div>

<p class="rm-q devt-path">F12 → Application → Cache storage</p>

<div class="devt">
  <div class="devt-tabs"><span>Elements</span><span>Console</span><span>Sources</span><span>Network</span><span>Performance</span><span>Memory</span><span class="on">Application</span><span>Security</span></div>
  <div class="devt-body">
    <div class="devt-side">
      <div class="devt-h">Application</div>
      <div>Manifest</div>
      <div>Service workers</div>
      <div>Storage</div>
      <div class="devt-h">Storage</div>
      <div>▸ Local storage</div>
      <div>▸ Session storage</div>
      <div>▸ Extension storage</div>
      <div>IndexedDB</div>
      <div>▸ Cookies</div>
      <div class="open">▾ Cache storage</div>
      <div class="sel">transformers-cache - http://localhost:8001</div>
      <div>Storage buckets</div>
    </div>
    <div class="devt-main">
      <div class="devt-origin">http://localhost:8001</div>
      <div class="devt-table">
        <div class="devt-row devt-th"><span>#</span><span>Name</span><span>Content-Length</span></div>
        <div class="devt-row"><span>0</span><span>/Xenova/paraphrase-multilingual-MiniLM-L12-v2/…/config.json</span><span>673</span></div>
        <div class="devt-row hl"><span>1</span><span>/Xenova/paraphrase-multilingual-MiniLM-L12-v2/…/onnx/model_quantized.onnx</span><span>118308126</span></div>
        <div class="devt-row"><span>2</span><span>/Xenova/paraphrase-multilingual-MiniLM-L12-v2/…/tokenizer.json</span><span>17082913</span></div>
        <div class="devt-row"><span>3</span><span>/Xenova/paraphrase-multilingual-MiniLM-L12-v2/…/tokenizer_config.json</span><span>496</span></div>
      </div>
      <div class="devt-total">Total entries: 4</div>
    </div>
  </div>
</div>

<p class="below">Downloaded once, it stays in the browser: every slide at the same address finds it.*</p>

<p class="fn">* F12 opens the developer tools (Chrome, Edge). Each address has its own cache: the Italian deck, on another port, downloads it again.</p>

Note: Open the developer tools with F12 (not F11: that is full screen), Application tab, on the left Cache storage, entry transformers-cache. Inside are the files of the demo's model downloaded from Hugging Face: four entries; the big file, 118 MB, is the model (onnx/model_quantized.onnx), tokenizer.json (17 MB) is its vocabulary. It stays there even after closing the browser, until the site data is cleared. The cache is per address: all the deck's slides served from localhost:8000 share it, and the models of the later demos end up there too; the English deck on localhost:8001 has its own. If the panel says “No cache storage detected”, right-click Cache storage → Refresh Caches.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## LLM <span class="ttl-phase">(in action)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<p class="rm-q">One task only: predict the next token. Then repeat.</p>

<svg class="lc2" viewBox="-50 0 1154 590" role="img" aria-label="At the top the prompt “The cat doesn't jump because it's …”; it goes down into the model, which top to bottom has the input layer (vectors: from tokens to vectors, green), the hidden layers (transformer, 80 layers, closed box) and the output layer (scores: from vectors to scores, green); on the right the probabilities: tired 42%, lazy 21%, hurt 12%, old 8%; an arrow goes back to the prompt: “tired” is appended, and it starts again">
<defs><marker id="lc2-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ch6-ah"/></marker></defs>
<rect x="0" y="0" width="1100" height="76" rx="14" class="ch6-b"/><text x="22" y="45" class="ch6-t" text-anchor="start">prompt</text>
<rect x="276" y="18" width="71" height="40" rx="8" class="lc2-chip"/><text x="312" y="45" text-anchor="middle" class="lc2-w">The</text>
<rect x="355" y="18" width="71" height="40" rx="8" class="lc2-chip"/><text x="390" y="45" text-anchor="middle" class="lc2-w">cat</text>
<rect x="434" y="18" width="131" height="40" rx="8" class="lc2-chip"/><text x="500" y="45" text-anchor="middle" class="lc2-w">doesn't</text>
<rect x="573" y="18" width="86" height="40" rx="8" class="lc2-chip"/><text x="616" y="45" text-anchor="middle" class="lc2-w">jump</text>
<rect x="667" y="18" width="131" height="40" rx="8" class="lc2-chip"/><text x="732" y="45" text-anchor="middle" class="lc2-w">because</text>
<rect x="806" y="18" width="86" height="40" rx="8" class="lc2-chip"/><text x="849" y="45" text-anchor="middle" class="lc2-w">it's</text>
<rect x="900" y="18" width="44" height="40" rx="8" class="lc2-chip more"/><text x="922" y="45" text-anchor="middle" class="lc2-w">…</text>
<line x1="515" y1="78" x2="515" y2="104" class="ch6-ar" marker-end="url(#lc2-a)"/>
<g transform="translate(0,110)">
<rect x="350" y="0" width="330" height="372" rx="16" class="lc2-m"/><text x="515" y="28" text-anchor="middle" class="ch6-bl">the model</text>
<rect x="376" y="44" width="278" height="92" rx="12" class="ch6-b io"/>
<text x="390" y="64" class="lc2-cap io">input</text>
<text x="515" y="94" text-anchor="middle" class="ch6-t io">vectors</text><text x="515" y="121" text-anchor="middle" class="ch6-s io">from tokens to vectors</text>
<line x1="515" y1="138" x2="515" y2="152" class="ch6-ar" marker-end="url(#lc2-a)"/>
<rect x="376" y="154" width="278" height="74" rx="12" class="ch6-b tr"/>
<text x="390" y="172" class="lc2-cap tr">hidden layers</text>
<text x="515" y="196" text-anchor="middle" class="ch6-t tr">transformer</text><text x="515" y="219" text-anchor="middle" class="ch6-s tr">80 layers*</text>
<rect x="376" y="233" width="278" height="13" rx="4" class="lc2-slice"/>
<line x1="515" y1="248" x2="515" y2="262" class="ch6-ar" marker-end="url(#lc2-a)"/>
<rect x="376" y="264" width="278" height="92" rx="12" class="ch6-b io"/>
<text x="390" y="284" class="lc2-cap io">output</text>
<text x="515" y="314" text-anchor="middle" class="ch6-t io">scores</text><text x="515" y="341" text-anchor="middle" class="ch6-s io">from vectors to scores*</text>
<path d="M656 310 H736" class="ch6-ar" marker-end="url(#lc2-a)"/>
<rect x="740" y="190" width="360" height="190" rx="14" class="ch6-b"/><text x="920" y="226" text-anchor="middle" class="ch6-t">probabilities</text><line x1="760" y1="242" x2="1080" y2="242" class="ch6-sep"/>
<text x="760" y="275" class="lc2-bw top">tired</text><rect x="868" y="261" width="151" height="18" rx="5" class="lc2-bar top"/><text x="1027" y="276" class="lc2-bp top">42%</text>
<text x="760" y="305" class="lc2-bw">lazy</text><rect x="868" y="291" width="76" height="18" rx="5" class="lc2-bar"/><text x="952" y="306" class="lc2-bp">21%</text>
<text x="760" y="335" class="lc2-bw">hurt</text><rect x="868" y="321" width="43" height="18" rx="5" class="lc2-bar"/><text x="919" y="336" class="lc2-bp">12%</text>
<text x="760" y="365" class="lc2-bw">old</text><rect x="868" y="351" width="29" height="18" rx="5" class="lc2-bar"/><text x="905" y="366" class="lc2-bp">8%</text>
<polygon points="376,233 376,246 280,452 280,266" class="lc2-cone"/>
<rect x="40" y="266" width="240" height="186" rx="12" class="lc2-zb"/><g transform="rotate(-12 40 266)"><rect x="10" y="224" width="60" height="84" rx="7" class="wq-card"/><text x="40" y="285" text-anchor="middle" class="lc2-q">?</text></g><text x="78" y="290" class="lc2-zt">a layer: attention</text>
<text x="128" y="317" text-anchor="end" class="lc2-mw">The</text>
<rect x="136" y="302" width="20" height="20" class="lyr-c" fill-opacity="1.00"/>
<text x="128" y="339" text-anchor="end" class="lc2-mw">cat</text>
<rect x="136" y="324" width="20" height="20" class="lyr-c" fill-opacity="0.18"/>
<rect x="158" y="324" width="20" height="20" class="lyr-c" fill-opacity="0.94"/>
<text x="128" y="361" text-anchor="end" class="lc2-mw">doesn't</text>
<rect x="136" y="346" width="20" height="20" class="lyr-c" fill-opacity="0.15"/>
<rect x="158" y="346" width="20" height="20" class="lyr-c" fill-opacity="0.84"/>
<rect x="180" y="346" width="20" height="20" class="lyr-c" fill-opacity="0.26"/>
<text x="128" y="383" text-anchor="end" class="lc2-mw">jump</text>
<rect x="136" y="368" width="20" height="20" class="lyr-c" fill-opacity="0.14"/>
<rect x="158" y="368" width="20" height="20" class="lyr-c" fill-opacity="0.81"/>
<rect x="180" y="368" width="20" height="20" class="lyr-c" fill-opacity="0.13"/>
<rect x="202" y="368" width="20" height="20" class="lyr-c" fill-opacity="0.28"/>
<text x="128" y="405" text-anchor="end" class="lc2-mw">because</text>
<rect x="136" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.14"/>
<rect x="158" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.57"/>
<rect x="180" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.25"/>
<rect x="202" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.37"/>
<rect x="224" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.16"/>
<text x="128" y="427" text-anchor="end" class="lc2-mw on">it's</text>
<rect x="136" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.15"/>
<rect x="158" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.54"/>
<rect x="180" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.21"/>
<rect x="202" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.24"/>
<rect x="224" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.25"/>
<rect x="246" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.21"/>
<rect x="133" y="409" width="136" height="26" rx="3" class="lc2-row"/>

</g>
<path d="M920 492 V576 H-34 V38 H-4" class="ch6-ar" marker-end="url(#lc2-a)"/><text x="610" y="572" text-anchor="middle" class="ch6-loop">↺ choice: “tired” is appended to the text, and it starts again</text></svg>

<p class="fn">* Llama 3 70B: 80 layers; one score for each token in the vocabulary (Llama 3: about 128,000). Example percentages.</p>

Note: The whole path of an LLM, with the transformer still closed. The text becomes tokens (the token pages); each token becomes a vector, its embedding; the vectors go through the central block, which in today's models is a transformer (in Mamba or RWKV it is another architecture, but vectors go in and vectors come out); the vector of the last token is compared with every token in the vocabulary and gives a score for each; softmax turns the scores into probabilities; the program around the model picks a token, appends it to the text and starts again. The model is steps two to five: the weights from training. A 500-token answer is 500 rounds. Saying “it predicts the next word” doesn't mean “it's trivial”: to predict it well the model had to learn grammar, facts, styles, reasoning. In neural-network terms, as in “Deep learning”: the vectors are the input layer (from tokens to vectors), the transformer is the hidden layers, the scores are the output layer (from vectors to scores). If someone thinks of the autoencoder or the VAE: there the encoder compresses the input into a narrow neck and the decoder generates from a point drawn in that neck (a new 3); here there is no funnel, the vector stays 8,192 numbers in all 80 layers, and GPT, Llama and Claude use only the decoder part of the transformer: generation comes from repeating the next token, drawn at random.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Attention matrix <span class="ttl-phase">(in action)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: transformer, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e on"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t on">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<p class="rm-q">Attention: each word weighs all the ones before it.</p>

<svg class="att" viewBox="0 0 1420 500" role="img" aria-label="Attention matrix of “The cat doesn't jump because it's tired”: from the query “tired” lines go to every word, thicker where the weight is high (52% to “cat”); below, the matrix with the weights in percent of each word towards the ones before it; on the right the row of “cat”: scores 1.15, 2.0, −∞, −∞ become with softmax 30%, 70%, 0, 0">
<g transform="rotate(-12 95 105)"><rect x="67" y="66" width="56" height="78" rx="7" class="wq-card"/><text x="95" y="123" text-anchor="middle" class="att-qc">?</text></g>
<text x="917.0" y="18" class="att-ax" text-anchor="middle">query</text>
<line x1="917.0" y1="66" x2="209.0" y2="150" class="att-q" stroke-width="1.4" stroke-opacity="0.40"/>
<line x1="917.0" y1="66" x2="327.0" y2="150" class="att-q" stroke-width="7.2" stroke-opacity="1.00"/>
<line x1="917.0" y1="66" x2="445.0" y2="150" class="att-q" stroke-width="1.6" stroke-opacity="0.43"/>
<line x1="917.0" y1="66" x2="563.0" y2="150" class="att-q" stroke-width="2.4" stroke-opacity="0.55"/>
<line x1="917.0" y1="66" x2="681.0" y2="150" class="att-q" stroke-width="1.7" stroke-opacity="0.45"/>
<line x1="917.0" y1="66" x2="799.0" y2="150" class="att-q" stroke-width="2.7" stroke-opacity="0.58"/>
<line x1="917.0" y1="66" x2="917.0" y2="150" class="att-q" stroke-width="2.0" stroke-opacity="0.48"/>
<rect x="859.0" y="26" width="116" height="40" rx="10" class="att-qbox"/><text x="917.0" y="54" class="att-qt" text-anchor="middle">tired</text>
<text x="150" y="88" class="att-side">thickness = attention weight</text>
<rect x="156" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="209.0" y="178" class="att-c" text-anchor="middle">The</text>
<rect x="274" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="327.0" y="178" class="att-c key" text-anchor="middle">cat</text>
<rect x="392" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="445.0" y="178" class="att-c" text-anchor="middle">doesn't</text>
<rect x="510" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="563.0" y="178" class="att-c" text-anchor="middle">jump</text>
<rect x="628" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="681.0" y="178" class="att-c" text-anchor="middle">because</text>
<rect x="746" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="799.0" y="178" class="att-c" text-anchor="middle">it's</text>
<rect x="864" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="917.0" y="178" class="att-c" text-anchor="middle">tired</text>
<text x="138" y="176" class="att-ax" text-anchor="end">key</text><text x="138" y="224" class="att-ax" text-anchor="end">query</text>
<text x="138" y="254.5" class="att-r" text-anchor="end">The</text>
<rect x="152" y="234" width="114" height="27" rx="4" class="att-cell" fill-opacity="1.00"/>
<text x="209.0" y="253.5" class="att-v in" text-anchor="middle">100</text>
<text x="327.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="445.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="563.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="681.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="799.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="917.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="138" y="285.5" class="att-r" text-anchor="end">cat</text>
<rect x="152" y="265" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.48"/>
<text x="209.0" y="284.5" class="att-v" text-anchor="middle">30</text>
<rect x="270" y="265" width="114" height="27" rx="4" class="att-cell" fill-opacity="1.00"/>
<text x="327.0" y="284.5" class="att-v in" text-anchor="middle">70</text>
<text x="445.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="563.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="681.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="799.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="917.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="138" y="316.5" class="att-r" text-anchor="end">doesn't</text>
<rect x="152" y="296" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.21"/>
<text x="209.0" y="315.5" class="att-v" text-anchor="middle">10</text>
<rect x="270" y="296" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.81"/>
<text x="327.0" y="315.5" class="att-v in" text-anchor="middle">55</text>
<rect x="388" y="296" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.55"/>
<text x="445.0" y="315.5" class="att-v" text-anchor="middle">35</text>
<text x="563.0" y="315.5" class="att-dot" text-anchor="middle">–</text>
<text x="681.0" y="315.5" class="att-dot" text-anchor="middle">–</text>
<text x="799.0" y="315.5" class="att-dot" text-anchor="middle">–</text>
<text x="917.0" y="315.5" class="att-dot" text-anchor="middle">–</text>
<text x="138" y="347.5" class="att-r" text-anchor="end">jump</text>
<rect x="152" y="327" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.19"/>
<text x="209.0" y="346.5" class="att-v" text-anchor="middle">8</text>
<rect x="270" y="327" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.61"/>
<text x="327.0" y="346.5" class="att-v in" text-anchor="middle">40</text>
<rect x="388" y="327" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.24"/>
<text x="445.0" y="346.5" class="att-v" text-anchor="middle">12</text>
<rect x="506" y="327" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.61"/>
<text x="563.0" y="346.5" class="att-v in" text-anchor="middle">40</text>
<text x="681.0" y="346.5" class="att-dot" text-anchor="middle">–</text>
<text x="799.0" y="346.5" class="att-dot" text-anchor="middle">–</text>
<text x="917.0" y="346.5" class="att-dot" text-anchor="middle">–</text>
<text x="138" y="378.5" class="att-r" text-anchor="end">because</text>
<rect x="152" y="358" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.15"/>
<text x="209.0" y="377.5" class="att-v" text-anchor="middle">5</text>
<rect x="270" y="358" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.35"/>
<text x="327.0" y="377.5" class="att-v" text-anchor="middle">20</text>
<rect x="388" y="358" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.21"/>
<text x="445.0" y="377.5" class="att-v" text-anchor="middle">10</text>
<rect x="506" y="358" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.55"/>
<text x="563.0" y="377.5" class="att-v" text-anchor="middle">35</text>
<rect x="624" y="358" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.48"/>
<text x="681.0" y="377.5" class="att-v" text-anchor="middle">30</text>
<text x="799.0" y="377.5" class="att-dot" text-anchor="middle">–</text>
<text x="917.0" y="377.5" class="att-dot" text-anchor="middle">–</text>
<text x="138" y="409.5" class="att-r" text-anchor="end">it's</text>
<rect x="152" y="389" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.12"/>
<text x="209.0" y="408.5" class="att-v" text-anchor="middle">3</text>
<rect x="270" y="389" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.72"/>
<text x="327.0" y="408.5" class="att-v in" text-anchor="middle">48</text>
<rect x="388" y="389" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.21"/>
<text x="445.0" y="408.5" class="att-v" text-anchor="middle">10</text>
<rect x="506" y="389" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.27"/>
<text x="563.0" y="408.5" class="att-v" text-anchor="middle">14</text>
<rect x="624" y="389" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.28"/>
<text x="681.0" y="408.5" class="att-v" text-anchor="middle">15</text>
<rect x="742" y="389" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.21"/>
<text x="799.0" y="408.5" class="att-v" text-anchor="middle">10</text>
<text x="917.0" y="408.5" class="att-dot" text-anchor="middle">–</text>
<text x="138" y="440.5" class="att-r key" text-anchor="end">tired</text>
<rect x="152" y="420" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.12"/>
<text x="209.0" y="439.5" class="att-v" text-anchor="middle">3</text>
<rect x="270" y="420" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.77"/>
<text x="327.0" y="439.5" class="att-v in" text-anchor="middle">52</text>
<rect x="388" y="420" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.15"/>
<text x="445.0" y="439.5" class="att-v" text-anchor="middle">5</text>
<rect x="506" y="420" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.24"/>
<text x="563.0" y="439.5" class="att-v" text-anchor="middle">12</text>
<rect x="624" y="420" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.16"/>
<text x="681.0" y="439.5" class="att-v" text-anchor="middle">6</text>
<rect x="742" y="420" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.27"/>
<text x="799.0" y="439.5" class="att-v" text-anchor="middle">14</text>
<rect x="860" y="420" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.19"/>
<text x="917.0" y="439.5" class="att-v" text-anchor="middle">8</text>
<rect x="150" y="418" width="826" height="31" rx="5" class="att-row"/>
<text x="150" y="479" class="att-side">each row sums to 100 · above the diagonal –: the mask hides the words after</text>
<rect x="146" y="262" width="842" height="33" rx="5" class="sm-rowmark"/>
<polygon points="988,264 988,293 1072,170 1072,440" class="sm-cone"/>
<g transform="translate(1072,170) scale(0.9) translate(-1030,-150)">
<rect x="1030" y="150" width="380" height="300" rx="14" class="sm-box"/>
<text x="1050" y="180" class="att-ax">one row: “cat”</text>
<text x="1080" y="214" text-anchor="middle" class="sm-col">The</text>
<text x="1150" y="214" text-anchor="middle" class="sm-col">cat</text>
<text x="1220" y="214" text-anchor="middle" class="sm-col">doesn't</text>
<text x="1290" y="214" text-anchor="middle" class="sm-col">jump</text>
<text x="1050" y="236" class="sm-lab">scores</text>
<rect x="1050" y="244" width="60" height="34" rx="6" class="sm-c"/><text x="1080" y="267" text-anchor="middle" class="sm-v">1.15</text>
<rect x="1120" y="244" width="60" height="34" rx="6" class="sm-c"/><text x="1150" y="267" text-anchor="middle" class="sm-v">2.0</text>
<rect x="1190" y="244" width="60" height="34" rx="6" class="sm-c off"/><text x="1220" y="267" text-anchor="middle" class="sm-v off">−∞</text>
<rect x="1260" y="244" width="60" height="34" rx="6" class="sm-c off"/><text x="1290" y="267" text-anchor="middle" class="sm-v off">−∞</text>
<rect x="1330" y="244" width="60" height="34" rx="6" class="sm-c gap"/><text x="1360" y="267" text-anchor="middle" class="sm-v gap">…</text>
<text x="1050" y="310" class="sm-arr">↓ softmax</text>
<text x="1050" y="338" class="sm-lab">percentages</text>
<rect x="1050" y="346" width="60" height="34" rx="6" class="att-cell" fill-opacity="0.45"/><text x="1080" y="369" text-anchor="middle" class="att-v">30%</text>
<rect x="1120" y="346" width="60" height="34" rx="6" class="att-cell" fill-opacity="1.0"/><text x="1150" y="369" text-anchor="middle" class="att-v in">70%</text>
<rect x="1190" y="346" width="60" height="34" rx="6" class="sm-c z"/><text x="1220" y="369" text-anchor="middle" class="sm-v z">0</text>
<rect x="1260" y="346" width="60" height="34" rx="6" class="sm-c z"/><text x="1290" y="369" text-anchor="middle" class="sm-v z">0</text>
<rect x="1330" y="346" width="60" height="34" rx="6" class="sm-c gap"/><text x="1360" y="369" text-anchor="middle" class="sm-v gap">…</text>
<text x="1050" y="412" class="att-side">percentages that sum to 100;</text><text x="1050" y="436" class="att-side">−∞ becomes 0</text>
</g>
</svg>

<p class="var-foot">The attention matrix is recomputed for every text, in every layer.*</p>

<p class="fn">* Example values; in real models the rows are tokens and there are many matrices, one per attention “head”.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Layers and heads <span class="ttl-phase">(in action)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: transformer, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e on"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t on">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<p class="rm-q">Each layer has its own attention matrices.</p>

<svg class="lyr" viewBox="-24 0 1124 430" role="img" aria-label="At the top the input text “The cat doesn't jump because it's …”; on the left the stack of layers: it goes down through layer 1, layer 2 and so on up to layer 80, and the probabilities come out at the bottom, tired 42%. On the right the zoom on one layer: attention with 64 heads, one matrix per head, one highlighted (the matrix from the previous page), then the feed-forward network">
<defs><marker id="lyr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lyr-ah"/></marker></defs>
<rect x="-10" y="0" width="1090" height="50" rx="10" class="lyr-io"/><text x="4" y="18" class="lyr-cap">input</text><text x="535" y="33" text-anchor="middle" class="lyr-t lyr-in">“The cat doesn't jump because it's …”</text>
<rect x="40" y="372" width="400" height="44" rx="10" class="lyr-io"/><text x="52" y="388" class="lyr-cap">output</text><text x="262" y="401" text-anchor="middle" class="lyr-t">probabilities: <tspan class="lyr-win">tired</tspan> 42% …</text>
<rect x="40" y="72" width="400" height="48" rx="10" class="lyr-l"/><text x="240" y="103" text-anchor="middle" class="lyr-t in">layer 1</text>
<rect x="40" y="138" width="400" height="48" rx="10" class="lyr-l z"/><text x="240" y="169" text-anchor="middle" class="lyr-t in">layer 2</text>
<text x="240" y="238" text-anchor="middle" class="lyr-dots">⋮</text>
<rect x="40" y="270" width="400" height="48" rx="10" class="lyr-l"/><text x="240" y="301" text-anchor="middle" class="lyr-t in">layer 80</text>
<path d="M30 72 H20 V318 H30" class="lyr-br"/><text x="12" y="195" text-anchor="middle" transform="rotate(-90 12 195)" class="lyr-cap">hidden layers</text>
<line x1="240" y1="52" x2="240" y2="70" class="lyr-ar" marker-end="url(#lyr-a)"/>
<line x1="240" y1="122" x2="240" y2="136" class="lyr-ar" marker-end="url(#lyr-a)"/>
<line x1="240" y1="320" x2="240" y2="370" class="lyr-ar" marker-end="url(#lyr-a)"/>
<line x1="240" y1="188" x2="240" y2="206" class="lyr-ar" marker-end="url(#lyr-a)"/>
<line x1="240" y1="250" x2="240" y2="268" class="lyr-ar" marker-end="url(#lyr-a)"/>
<path d="M440 138 L520 76" class="lyr-zl"/><path d="M440 186 L520 410" class="lyr-zl"/>
<rect x="520" y="76" width="560" height="334" rx="14" class="lyr-zb"/><text x="540" y="98" class="lyr-zt">inside a layer</text>
<text x="800" y="132" text-anchor="middle" class="lyr-h">attention matrix · 64 heads</text>
<rect x="560" y="150" width="11" height="11" class="lyr-c" fill-opacity="1.00"/>
<rect x="560" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.37"/>
<rect x="572" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.78"/>
<rect x="560" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.36"/>
<rect x="572" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.77"/>
<rect x="584" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.17"/>
<rect x="560" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.15"/>
<rect x="572" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.83"/>
<rect x="584" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.24"/>
<rect x="596" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.23"/>
<rect x="560" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.33"/>
<rect x="572" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.46"/>
<rect x="584" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.30"/>
<rect x="596" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.24"/>
<rect x="608" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.27"/>
<rect x="560" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.18"/>
<rect x="572" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.48"/>
<rect x="584" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.30"/>
<rect x="596" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.24"/>
<rect x="608" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.28"/>
<rect x="620" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.27"/>
<rect x="556" y="146" width="79" height="79" rx="5" class="lyr-m"/>
<rect x="652" y="150" width="11" height="11" class="lyr-c" fill-opacity="1.00"/>
<rect x="652" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.20"/>
<rect x="664" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.95"/>
<rect x="652" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.22"/>
<rect x="664" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.74"/>
<rect x="676" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.34"/>
<rect x="652" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.35"/>
<rect x="664" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.59"/>
<rect x="676" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.32"/>
<rect x="688" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.20"/>
<rect x="652" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.33"/>
<rect x="664" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.65"/>
<rect x="676" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.21"/>
<rect x="688" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.19"/>
<rect x="700" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.22"/>
<rect x="652" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.31"/>
<rect x="664" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.49"/>
<rect x="676" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.29"/>
<rect x="688" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.28"/>
<rect x="700" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.18"/>
<rect x="712" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.20"/>
<rect x="648" y="146" width="79" height="79" rx="5" class="lyr-m on"/>
<rect x="744" y="150" width="11" height="11" class="lyr-c" fill-opacity="1.00"/>
<rect x="744" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.38"/>
<rect x="756" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.77"/>
<rect x="744" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.36"/>
<rect x="756" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.58"/>
<rect x="768" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.36"/>
<rect x="744" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.16"/>
<rect x="756" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.58"/>
<rect x="768" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.39"/>
<rect x="780" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.32"/>
<rect x="744" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.37"/>
<rect x="756" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.47"/>
<rect x="768" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.26"/>
<rect x="780" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.21"/>
<rect x="792" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.28"/>
<rect x="744" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.27"/>
<rect x="756" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.41"/>
<rect x="768" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.20"/>
<rect x="780" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.21"/>
<rect x="792" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.35"/>
<rect x="804" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.31"/>
<rect x="740" y="146" width="79" height="79" rx="5" class="lyr-m"/>
<rect x="836" y="150" width="11" height="11" class="lyr-c" fill-opacity="1.00"/>
<rect x="836" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.43"/>
<rect x="848" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.72"/>
<rect x="836" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.25"/>
<rect x="848" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.63"/>
<rect x="860" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.42"/>
<rect x="836" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.26"/>
<rect x="848" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.62"/>
<rect x="860" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.24"/>
<rect x="872" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.33"/>
<rect x="836" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.21"/>
<rect x="848" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.58"/>
<rect x="860" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.31"/>
<rect x="872" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.24"/>
<rect x="884" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.27"/>
<rect x="836" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.28"/>
<rect x="848" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.41"/>
<rect x="860" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.25"/>
<rect x="872" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.30"/>
<rect x="884" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.20"/>
<rect x="896" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.30"/>
<rect x="832" y="146" width="79" height="79" rx="5" class="lyr-m"/>
<text x="934" y="196" text-anchor="middle" class="lyr-dots s">…</text>
<rect x="974" y="150" width="11" height="11" class="lyr-c" fill-opacity="1.00"/>
<rect x="974" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.34"/>
<rect x="986" y="162" width="11" height="11" class="lyr-c" fill-opacity="0.81"/>
<rect x="974" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.44"/>
<rect x="986" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.55"/>
<rect x="998" y="174" width="11" height="11" class="lyr-c" fill-opacity="0.32"/>
<rect x="974" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.38"/>
<rect x="986" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.47"/>
<rect x="998" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.29"/>
<rect x="1010" y="186" width="11" height="11" class="lyr-c" fill-opacity="0.31"/>
<rect x="974" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.16"/>
<rect x="986" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.53"/>
<rect x="998" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.32"/>
<rect x="1010" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.26"/>
<rect x="1022" y="198" width="11" height="11" class="lyr-c" fill-opacity="0.33"/>
<rect x="974" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.19"/>
<rect x="986" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.48"/>
<rect x="998" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.18"/>
<rect x="1010" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.27"/>
<rect x="1022" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.36"/>
<rect x="1034" y="210" width="11" height="11" class="lyr-c" fill-opacity="0.28"/>
<rect x="970" y="146" width="79" height="79" rx="5" class="lyr-m"/>
<text x="688" y="262" text-anchor="middle" class="lyr-mine">↑ the matrix from the previous page</text>
<line x1="800" y1="282" x2="800" y2="312" class="lyr-ar" marker-end="url(#lyr-a)"/>
<rect x="620" y="314" width="360" height="70" rx="10" class="lyr-ff"/><text x="800" y="344" text-anchor="middle" class="lyr-t">feed-forward network</text><text x="800" y="370" text-anchor="middle" class="lyr-s">processes each token</text>
</svg>

<p class="var-foot sm">The matrix from the previous page is one of 5,120: 64 heads in each of the 80 layers.*</p>

<p class="fn">* Llama 3 70B (Meta, 2024).</p>

Note: A step back, to connect the two previous pages: the transformer is a neural network made of many identical blocks in a row, the layers (like the hidden layers of “Deep learning”). The text enters at the bottom, the vector of each token goes through all the layers and gets richer at each pass; from the last one the probabilities of the next token come out. Inside each layer there are two parts: attention, with several heads in parallel, each with its own matrix (one may follow grammar, another who a pronoun refers to), and a feed-forward network that processes each token. In Llama 3 70B there are 80 layers with 64 heads each: 5,120 attention matrices, and with every new token a row is added to each of them.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Context window

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: transformer, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e on"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t on">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<p class="rm-q">Every token in the context is a row and a column of the matrix.</p>

<svg class="cw2" viewBox="0 0 1200 400" role="img" aria-label="A terminal shows the model context: a bar filled to 62%, 620k tokens out of 1M, split into system prompt and tools (18k), instructions and memory (6k), conversation (410k), files read and results (186k), free (380k). On the right the resources: GPU memory for the KV cache and compute for each new token, both at 62%, grow with the context">
<rect x="0" y="0" width="740" height="400" rx="16" class="cw2-term"/>
<circle cx="26" cy="24" r="7" class="cw2-dot"/><circle cx="48" cy="24" r="7" class="cw2-dot"/><circle cx="70" cy="24" r="7" class="cw2-dot"/>
<text x="370" y="30" text-anchor="middle" class="cw2-tt">model context</text><line x1="0" y1="46" x2="740" y2="46" class="cw2-sep"/>
<text x="30" y="92" class="cw2-l">context window</text><text x="710" y="92" text-anchor="end" class="cw2-pct">62%</text>
<rect x="30.0" y="108" width="12.2" height="38" class="cw2-s1"/>
<rect x="42.2" y="108" width="4.1" height="38" class="cw2-s2"/>
<rect x="46.3" y="108" width="278.8" height="38" class="cw2-s3"/>
<rect x="325.1" y="108" width="126.5" height="38" class="cw2-s4"/>
<rect x="451.6" y="108" width="258.4" height="38" class="cw2-free"/>
<rect x="30" y="108" width="680" height="38" rx="4" class="cw2-bar"/>
<text x="30" y="176" class="cw2-u">620k / 1M tokens</text>
<rect x="30" y="198" width="18" height="18" rx="3" class="cw2-s1"/><text x="60" y="214" class="cw2-r">system prompt and tools</text><text x="710" y="214" text-anchor="end" class="cw2-n">18k</text>
<rect x="30" y="234" width="18" height="18" rx="3" class="cw2-s2"/><text x="60" y="250" class="cw2-r">instructions and memory</text><text x="710" y="250" text-anchor="end" class="cw2-n">6k</text>
<rect x="30" y="270" width="18" height="18" rx="3" class="cw2-s3"/><text x="60" y="286" class="cw2-r">conversation</text><text x="710" y="286" text-anchor="end" class="cw2-n">410k</text>
<rect x="30" y="306" width="18" height="18" rx="3" class="cw2-s4"/><text x="60" y="322" class="cw2-r">files read and results</text><text x="710" y="322" text-anchor="end" class="cw2-n">186k</text>
<rect x="30" y="342" width="18" height="18" rx="3" class="cw2-free"/><text x="60" y="358" class="cw2-r">free</text><text x="710" y="358" text-anchor="end" class="cw2-n">380k</text>
<rect x="780" y="40" width="420" height="320" rx="16" class="cw2-card"/><text x="804" y="78" class="cw2-h">resources</text>
<text x="804" y="124" class="cw2-rl">GPU memory · KV cache</text>
<rect x="804" y="138" width="372" height="26" rx="6" class="cw2-gt"/><rect x="804" y="138" width="231" height="26" rx="6" class="cw2-gf"/><text x="1176" y="190" text-anchor="end" class="cw2-gp">62%</text>
<text x="804" y="190" class="cw2-rs">grows with every token*</text>
<text x="804" y="244" class="cw2-rl">compute for each new token</text>
<rect x="804" y="258" width="372" height="26" rx="6" class="cw2-gt"/><rect x="804" y="258" width="231" height="26" rx="6" class="cw2-gf"/><text x="1176" y="310" text-anchor="end" class="cw2-gp">62%</text>
<text x="804" y="310" class="cw2-rs">the new row is as long as the context</text>
</svg>

<p class="var-foot">More context: longer rows, more memory, more compute, and more diluted attention.</p>

<p class="fn">* Example numbers. In recent models the context reaches 1M tokens. The KV cache keeps the keys and values of the tokens already read: in Llama 3 70B about 0.33 MB per token, 42 GB at 128,000 tokens.</p>

Note: The context window is all the text the model rereads at every token: instructions, tools, memory, the conversation, the files read. Each token is a row and a column of the attention matrix: for every new token a row as long as the whole context is computed. To avoid redoing the rest, the model keeps in memory the keys and values of the tokens already read, the KV cache, which grows with the context: in Llama 3 70B about 0.33 MB per token (80 layers × 8 heads for keys and values × 128 numbers × 2 × 2 bytes), 42 GB at 128,000 tokens, on top of the model. That is why the context has a limit and costs: more GPU memory, more compute per token, and more diluted attention. The bar numbers are an example; in recent models the limit reaches 1M tokens.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Compaction

<div class="ex-corner"><span>Example</span></div>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: transformer, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e on"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t on">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t">LLM</text>
</svg>

<p class="rm-q">In Claude Code: at the threshold, summarize and go on.</p>

<svg class="lx cw cmp" viewBox="0 -16 1192 372" role="img" aria-label="Before: the bar of the context used fills up to 93%, close to the threshold: system prompt and tools, CLAUDE.md and memory, a long conversation, files read and tool results. On the first click compaction starts: a separate request, the model writes the summary. On the second click, after: the bar with system prompt and tools, CLAUDE.md and memory reloaded from disk, the summary, the latest files and the free space.">
<defs><marker id="cw1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker><marker id="cw2r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="cmp-ah"/></marker></defs>
<text x="20" y="14" class="lx-h prog">before: almost full</text><text x="1172" y="16" class="cw-pct">93%</text><path d="M12 34 V26 H1180 V34" class="cmp-br"/><text x="596" y="16" text-anchor="middle" class="cmp-max">1M tokens</text>
<rect x="12" y="38" width="1168" height="92" rx="14" class="cw-frame"/>
<rect x="20" y="46" width="178.3" height="76" rx="8" class="ft-st"/><text x="109.2" y="79.0" class="ft-d">system prompt</text><text x="109.2" y="105.0" class="ft-s">and tools</text>
<rect x="204.3" y="46" width="166.8" height="76" rx="8" class="ft-st c2"/><text x="287.7" y="79.0" class="ft-d">CLAUDE.md</text><text x="287.7" y="105.0" class="ft-s">and memory</text>
<rect x="377.1" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="443.3" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="509.6" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="575.8" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="642.0" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="708.3" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="774.5" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="840.8" y="46" width="60.2" height="76" rx="8" class="cw-blk"/>
<text x="639.0" y="152" class="cw-lab">long conversation: hours of messages, commands, attempts</text>
<rect x="907.0" y="46" width="178.4" height="76" rx="8" class="ft-st c4"/><text x="996.2" y="79.0" class="ft-d">files read</text><text x="996.2" y="105.0" class="ft-s">tool results</text>
<rect x="1091.4" y="46" width="80.6" height="76" rx="8" class="cmp-free"/><path d="M1114.4 32 V136" class="cw-thr"/><text x="1114.4" y="152" class="cw-thr-l">threshold</text>
<g class="fragment" data-fragment-index="1"><text x="368" y="190" class="lx-s">compaction: Claude Code asks the model</text><text x="368" y="214" class="lx-s">for a summary, in a separate request</text><path d="M1114.4 158 V172" class="cmp-ar" marker-end="url(#cw2r)"/><text x="1188" y="194" text-anchor="end" class="cmp-n">Claude Code notices</text></g>
<g class="fragment fade-in-then-out" data-fragment-index="1"><g class="cw-spin"><circle cx="330" cy="190" r="20" class="cw-spin-bg"/><path d="M330 170 A20 20 0 0 1 350 190" class="cw-spin-arc"/></g></g>
<g class="fragment" data-fragment-index="2"><path d="M330 166 V214" class="lx-arc" marker-end="url(#cw1)"/></g>
<g class="fragment" data-fragment-index="2"><text x="20" y="242" class="lx-h">after</text><rect x="12" y="254" width="1168" height="92" rx="14" class="cw-frame"/><rect x="20" y="262" width="178.3" height="76" rx="8" class="ft-st"/><text x="109.2" y="295.0" class="ft-d">system prompt</text><text x="109.2" y="321.0" class="ft-s">and tools</text><rect x="204.3" y="262" width="235.9" height="76" rx="8" class="ft-st soft c2"/><text x="322.2" y="295.0" class="ft-d">CLAUDE.md, memory</text><text x="322.2" y="321.0" class="ft-s">reloaded from disk</text><rect x="446.2" y="262" width="201.4" height="76" rx="8" class="ft-st hot"/><text x="546.9" y="295.0" class="ft-d in">summary</text><text x="546.9" y="321.0" class="ft-s in">asked by Claude Code</text><rect x="653.6" y="262" width="132.2" height="76" rx="8" class="cw-blk c4"/><text x="719.7" y="295.0" class="ft-d">latest files</text><text x="719.7" y="321.0" class="ft-s">up to 5</text><rect x="791.8" y="262" width="380.2" height="76" rx="8" class="lx-chip base"/><text x="981.9" y="307.0" class="cw-free">free space</text><path d="M1114.4 248 V352" class="cw-thr"/></g>
</svg>

<p class="cw-cmd"><code>/compact focus on …</code> summarizes now · <code>/autocompact</code> moves the threshold · <code>/clear</code> starts from scratch</p>

<p class="var-foot">A summary chooses what to keep: what must always stay goes in CLAUDE.md.*</p>

<p class="fn">* The project-root CLAUDE.md, the memory and the rules without <code>paths:</code> are reloaded from disk; of the files read or edited, the 5 most recent come back (Claude Code documentation). Indicative percentage. 1M tokens in recent models (Opus 4.7 and later, Sonnet 5 and later), 200,000 in earlier ones.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Every token has a cost

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Where we are: LLM, in the ellipses of “Words matter!”">
<ellipse cx="200" cy="130" rx="198" ry="120" class="where-e"/>
<ellipse cx="200" cy="154" rx="165" ry="96" class="where-e"/>
<ellipse cx="200" cy="178" rx="132" ry="72" class="where-e"/>
<ellipse cx="200" cy="202" rx="99" ry="48" class="where-e"/>
<ellipse cx="200" cy="224" rx="64" ry="26" class="where-e on"/>
<text x="200" y="34" text-anchor="middle" class="where-t">AI</text>
<text x="200" y="82" text-anchor="middle" class="where-t">ML</text>
<text x="200" y="130" text-anchor="middle" class="where-t">DL</text>
<text x="200" y="178" text-anchor="middle" class="where-t">TR</text>
<text x="200" y="231" text-anchor="middle" class="where-t on">LLM</text>
</svg>

<p class="rm-q">An answer of 500 tokens: 500 runs through the whole model, on GPUs.</p>

<svg class="gg" viewBox="0 0 1200 400" role="img" aria-label="Three gauges. First: one Gemini text request, median, 0.24 watt-hours on a 0 to 1 scale, plus 0.26 ml of water. Second: one ChatGPT request, on average, 0.34 watt-hours. Third: data centres worldwide in 2025, 485 terawatt-hours on a 0 to 1,000 scale, with the 2030 mark at about 950">
<g transform="translate(176 0) scale(2)" class="gg-c1"><path d="M11.04 19.32Q12 21.51 12 24q0-2.49.93-4.68.96-2.19 2.58-3.81t3.81-2.55Q21.51 12 24 12q-2.49 0-4.68-.93a12.3 12.3 0 0 1-3.81-2.58 12.3 12.3 0 0 1-2.58-3.81Q12 2.49 12 0q0 2.49-.96 4.68-.93 2.19-2.55 3.81a12.3 12.3 0 0 1-3.81 2.58Q2.49 12 0 12q2.49 0 4.68.96 2.19.93 3.81 2.55t2.55 3.81" class="gg-ic"/></g>
<g transform="translate(576 0) scale(2)" class="gg-c2"><path d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z" class="gg-ic"/></g>
<g transform="translate(976 2)" class="gg-fac gg-c3"><circle cx="36" cy="6" r="4" class="gg-smoke"/><circle cx="43" cy="2" r="3" class="gg-smoke"/><circle cx="30" cy="-1" r="2.5" class="gg-smoke"/><path d="M0 46 V26 L12 18 V26 L24 18 V26 L32 21 V12 H40 V46 Z" class="gg-ic"/><rect x="5" y="33" width="5" height="5" class="gg-win"/><rect x="15" y="33" width="5" height="5" class="gg-win"/><rect x="25" y="33" width="5" height="5" class="gg-win"/></g>
<g transform="translate(0,35)">
<path d="M80.0 170.0 A120 120 0 0 1 320.0 170.0" class="gg-bg"/>
<path d="M80.0 170.0 A120 120 0 0 1 112.5 87.9" class="gg-on gg-c1"/>
<line x1="104.0" y1="170.0" x2="120.0" y2="170.0" class="gg-tick"/>
<line x1="108.7" y1="140.3" x2="118.2" y2="143.4" class="gg-tick"/>
<line x1="122.3" y1="113.6" x2="130.4" y2="119.5" class="gg-tick"/>
<line x1="143.6" y1="92.3" x2="149.5" y2="100.4" class="gg-tick"/>
<line x1="170.3" y1="78.7" x2="173.4" y2="88.2" class="gg-tick"/>
<line x1="200.0" y1="74.0" x2="200.0" y2="90.0" class="gg-tick"/>
<line x1="229.7" y1="78.7" x2="226.6" y2="88.2" class="gg-tick"/>
<line x1="256.4" y1="92.3" x2="250.5" y2="100.4" class="gg-tick"/>
<line x1="277.7" y1="113.6" x2="269.6" y2="119.5" class="gg-tick"/>
<line x1="291.3" y1="140.3" x2="281.8" y2="143.4" class="gg-tick"/>
<line x1="296.0" y1="170.0" x2="280.0" y2="170.0" class="gg-tick"/>
<line x1="200" y1="170" x2="134.4" y2="108.4" class="gg-needle"/><circle cx="200" cy="170" r="10" class="gg-hub"/>
<text x="80" y="194" class="gg-lim" text-anchor="middle">0</text><text x="320" y="194" class="gg-lim" text-anchor="middle">1 Wh</text>
<text x="200" y="228" class="gg-big gg-c1" text-anchor="middle">0.24<tspan class="gg-u"> Wh</tspan></text>
<text x="200" y="258" class="gg-cap" text-anchor="middle">one Gemini text</text>
<text x="200" y="282" class="gg-cap" text-anchor="middle">request, median*</text>

<path d="M480.0 170.0 A120 120 0 0 1 720.0 170.0" class="gg-bg"/>
<path d="M480.0 170.0 A120 120 0 0 1 542.2 64.8" class="gg-on gg-c2"/>
<line x1="504.0" y1="170.0" x2="520.0" y2="170.0" class="gg-tick"/>
<line x1="508.7" y1="140.3" x2="518.2" y2="143.4" class="gg-tick"/>
<line x1="522.3" y1="113.6" x2="530.4" y2="119.5" class="gg-tick"/>
<line x1="543.6" y1="92.3" x2="549.5" y2="100.4" class="gg-tick"/>
<line x1="570.3" y1="78.7" x2="573.4" y2="88.2" class="gg-tick"/>
<line x1="600.0" y1="74.0" x2="600.0" y2="90.0" class="gg-tick"/>
<line x1="629.7" y1="78.7" x2="626.6" y2="88.2" class="gg-tick"/>
<line x1="656.4" y1="92.3" x2="650.5" y2="100.4" class="gg-tick"/>
<line x1="677.7" y1="113.6" x2="669.6" y2="119.5" class="gg-tick"/>
<line x1="691.3" y1="140.3" x2="681.8" y2="143.4" class="gg-tick"/>
<line x1="696.0" y1="170.0" x2="680.0" y2="170.0" class="gg-tick"/>
<line x1="600" y1="170" x2="556.6" y2="91.1" class="gg-needle"/><circle cx="600" cy="170" r="10" class="gg-hub"/>
<text x="480" y="194" class="gg-lim" text-anchor="middle">0</text><text x="720" y="194" class="gg-lim" text-anchor="middle">1 Wh</text>
<text x="600" y="228" class="gg-big gg-c2" text-anchor="middle">0.34<tspan class="gg-u"> Wh</tspan></text>
<text x="600" y="258" class="gg-cap" text-anchor="middle">one ChatGPT request,</text>
<text x="600" y="282" class="gg-cap" text-anchor="middle">on average*</text>

<path d="M880.0 170.0 A120 120 0 0 1 1120.0 170.0" class="gg-bg"/>
<path d="M880.0 170.0 A120 120 0 0 1 994.3 50.1" class="gg-on gg-c3"/>
<line x1="904.0" y1="170.0" x2="920.0" y2="170.0" class="gg-tick"/>
<line x1="908.7" y1="140.3" x2="918.2" y2="143.4" class="gg-tick"/>
<line x1="922.3" y1="113.6" x2="930.4" y2="119.5" class="gg-tick"/>
<line x1="943.6" y1="92.3" x2="949.5" y2="100.4" class="gg-tick"/>
<line x1="970.3" y1="78.7" x2="973.4" y2="88.2" class="gg-tick"/>
<line x1="1000.0" y1="74.0" x2="1000.0" y2="90.0" class="gg-tick"/>
<line x1="1029.7" y1="78.7" x2="1026.6" y2="88.2" class="gg-tick"/>
<line x1="1056.4" y1="92.3" x2="1050.5" y2="100.4" class="gg-tick"/>
<line x1="1077.7" y1="113.6" x2="1069.6" y2="119.5" class="gg-tick"/>
<line x1="1091.3" y1="140.3" x2="1081.8" y2="143.4" class="gg-tick"/>
<line x1="1096.0" y1="170.0" x2="1080.0" y2="170.0" class="gg-tick"/>
<line x1="1132.4" y1="149.0" x2="1104.7" y2="153.4" class="gg-mark"/><text x="1148" y="147" class="gg-ml">2030: ~950</text>
<line x1="1000" y1="170" x2="995.8" y2="80.1" class="gg-needle"/><circle cx="1000" cy="170" r="10" class="gg-hub"/>
<text x="880" y="194" class="gg-lim" text-anchor="middle">0</text><text x="1120" y="194" class="gg-lim" text-anchor="middle">1,000 TWh</text>
<text x="1000" y="228" class="gg-big gg-c3" text-anchor="middle">485<tspan class="gg-u"> TWh</tspan></text>
<text x="1000" y="258" class="gg-cap" text-anchor="middle">data centres worldwide,</text>
<text x="1000" y="282" class="gg-cap" text-anchor="middle">2025 (+17% in a year)*</text>


</g>
<g transform="translate(0,-20)"><path d="M0 372 Q 25 362, 50 372 Q 75 382, 100 372 Q 125 362, 150 372 Q 175 382, 200 372 Q 225 362, 250 372 Q 275 382, 300 372 Q 325 362, 350 372 Q 375 382, 400 372 Q 425 362, 450 372 Q 475 382, 500 372 Q 525 362, 550 372 Q 575 382, 600 372 Q 625 362, 650 372 Q 675 382, 700 372 Q 725 362, 750 372 Q 775 382, 800 372 Q 825 362, 850 372 Q 875 382, 900 372 Q 925 362, 950 372 Q 975 382, 1000 372 Q 1025 362, 1050 372 Q 1075 382, 1100 372 Q 1125 362, 1150 372 Q 1175 382, 1200 372 V420 H0 Z" class="gg-sea"/><path d="M84 368 C 70 386, 70 398, 84 398 C 98 398, 98 386, 84 368 Z" class="gg-drop"/><text x="108" y="404" class="gg-dl">+ 0.26 ml of water per request (Gemini): it cools the data centres*</text></g>
</svg>

<p class="var-foot">Little for one answer, a lot for billions of requests a day.</p>

<p class="fn">* Google (August 2025, May data, text only); OpenAI, Sam Altman (June 2025); IEA (April 2026): about 3% of world electricity in 2030.</p>

Note: The consequence of what we saw with the matrix and the layers: for every added token the model redoes the whole computation, all the layers and their attention matrices (80 in Llama 3 70B; for Gemini and ChatGPT it is not public), on GPUs (the KV cache avoids recomputing the old rows, but every new token still goes through the whole model). A trained model is not enough: using it takes GPUs switched on, so electricity, and water to cool the data centres. One answer costs little: Google states 0.24 Wh and 0.26 ml of water for the median Gemini text request (about nine seconds of TV, five drops); OpenAI 0.34 Wh for an average ChatGPT request. But multiplied by billions of requests a day it makes the 485 TWh of data centres in 2025 according to the IEA (+17% in a year; those for AI +50%), towards about 950 TWh in 2030, about 3% of world electricity. Tokens measure this too. More context means more computation (Context window). These are figures stated by the companies, with their own methods.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="1" -->
## What is an LLM?

<div class="ex-corner q"><span>Answer 1</span></div>

<p class="answer">A model trained on huge amounts of text that predicts the next token.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>It is a neural network: a transformer.</span></div>
  <div class="tk"><b>2</b><span>It learns from huge amounts of text, starting from random weights: it gets it wrong, the error goes back and corrects vectors and matrices.*</span></div>
  <div class="tk"><b>3</b><span>It does one thing only: it predicts the next token, one turn at a time.</span></div>
  <div class="tk"><b>4</b><span>To choose it, it pays attention to all the preceding text.</span></div>
</div>

<p class="fn">* Llama 3: over 15 trillion tokens from public sources (Meta, 2024).</p>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://arxiv.org/abs/1706.03762" target="_blank">Vaswani et al. · “Attention Is All You Need” (2017)</a></li>
    <li><a href="https://ai.meta.com/blog/meta-llama-3/" target="_blank">Meta · “Introducing Meta Llama 3” (2024)</a></li>
    <li><a href="https://www.youtube.com/watch?v=zjkBMFhNj_g" target="_blank">Karpathy · “Intro to Large Language Models” (video, 2023)</a></li>
    <li><a href="https://www.youtube.com/watch?v=wjZofJX0v4M" target="_blank">3Blue1Brown · “But what is a GPT?” (video, 2024)</a></li>
    <li><a href="https://arxiv.org/abs/1908.10084" target="_blank">Reimers, Gurevych · “Sentence-BERT” (2019)</a></li>
    <li><a href="https://arxiv.org/abs/2510.25662" target="_blank">O'Brien et al. · user misconceptions, from WildChat (2025)</a></li>
    <li><a href="https://doi.org/10.1016/S0004-3702(01)00129-1" target="_blank">Campbell, Hoane, Hsu · “Deep Blue” (2002)</a></li>
    <li><a href="https://doi.org/10.1126/science.aar6404" target="_blank">Silver et al. · AlphaZero, “Science” (2018)</a></li>
  </ul>
</div>

Note: The answer to take home, also for a client: an LLM is a special case of deep learning, hence of machine learning, hence of AI; it is a neural network, a transformer. It learns from huge amounts of text starting from random weights: it gets the word wrong, the error goes back from layer 80 to layer 1 and corrects the W matrices and the token vectors; at the end the weights are saved. In use it does one thing only, predicting the next token, and repeats it until the end of the answer; to choose it, at every token attention rereads all the text before. What it knows is in the weights, lossily compressed, and stops at the cutoff: for recent or precise facts you need to give it the documents in the context. In the box: the transformer paper, the Llama 3 figures, two videos that explain it well to developers, Sentence-BERT (the semantic search model), the WildChat study on user misconceptions (the opening reactions) and the two papers on Deep Blue and AlphaZero (the “AI” page).

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## How are you feeling?

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="mood-scene">
<img src="img/pubblico.jpg" alt="Six developers sitting in a row at the end of a long talk: one rubs his eyes, one yawns, one holds her head; only one, in the middle, is awake and smiling" class="mood-img">
<div class="nwp one mood mood-bubble">
  <div class="nw">
    <div class="nw-in">After so many slides, the audience is <span class="nw-gap"></span></div>
    <div class="nw-row top"><code>tired</code><span class="nw-bar" style="--p:100"></span><b>87%</b></div>
    <div class="nw-row"><code>confused</code><span class="nw-bar" style="--p:10"></span><b>9%</b></div>
    <div class="nw-row"><code>enlightened</code><span class="nw-bar" style="--p:5"></span><b>4%</b></div>
  </div>
</div>
</div>

Note: A break to lighten things up, after about 24 dense pages. The same probability box as “LLM (in action)” and “A loaded die”, but about the audience: “tired” is the word the cat has used for the whole question. After answer 1: really ask how they feel and open the floor to questions (the “Q&A” band), then question 2. Image generated with Gemini from the assistant's prompt, the probability box is HTML.

<!-- tags: all -->

---

<!-- .slide: id="d2" class="example q-open" data-section="2 · Does an LLM answer questions?" -->
## Does an LLM answer questions?

<div class="ex-corner q"><span>Question 2</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“It understood my question.”</div>
  <div class="qt c3">“It reads the question, then thinks about the answer.”</div>
</div>

Note: Two phrases that go around, both about the same myth: the model receives a question, understands it and thinks about it, then answers. The following pages open the box: for the model there is no question, there is a text, and it adds the next token as it would to any sentence; there are no two phases, it is always the same loop.

<!-- tags: all -->

---

## Black box

<p class="rm-q">A question goes in, an answer comes out.</p>

<div class="cli-frame bb">
  <div class="agent">
    <div class="agent-io wide">prompt<br><b>“Why doesn't the cat jump?”</b></div>
    <div class="agent-arrow">→</div>
    <div class="agent-core black iface">
      <div class="black-q">LLM</div>
      <div class="seg-row">
        <div class="seg"><span class="seg-dot"></span>chat</div>
        <div class="seg"><span class="seg-dot"></span>app</div>
        <div class="seg"><span class="seg-dot"></span><code>API</code></div>
      </div>
      <div class="seg-caption">the interface: it defines how the question is handled</div>
    </div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out wide"><b>“Maybe it's tired.”</b></div>
  </div>
</div>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## It continues the text

<p class="rm-q">An LLM doesn't really answer: it <b>starts over</b> from the prompt and simply adds the next token.</p>

<svg class="lx cx" viewBox="0 0 829 250" role="img" aria-label="The prompt “Why doesn't the cat jump?” and the answer written so far, “Maybe it's”, token by token; an arc goes from the first token to the new token, “tired”">
<defs><marker id="lx1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker><marker id="lx1h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<rect x="20" y="80" width="62" height="56" rx="8" class="lx-chip p"/><text x="51.0" y="115.0" class="lx-tok p">Why</text>
<rect x="88" y="80" width="114" height="56" rx="8" class="lx-chip p"/><text x="145.0" y="115.0" class="lx-tok p">doesn't</text>
<rect x="208" y="80" width="62" height="56" rx="8" class="lx-chip p"/><text x="239.0" y="115.0" class="lx-tok p">the</text>
<rect x="276" y="80" width="62" height="56" rx="8" class="lx-chip p"/><text x="307.0" y="115.0" class="lx-tok p">cat</text>
<rect x="344" y="80" width="75" height="56" rx="8" class="lx-chip p"/><text x="381.5" y="115.0" class="lx-tok p">jump</text>
<rect x="425" y="80" width="35" height="56" rx="8" class="lx-chip p"/><text x="442.5" y="115.0" class="lx-tok p">?</text>
<rect x="480" y="80" width="88" height="56" rx="8" class="lx-chip r"/><text x="524.0" y="115.0" class="lx-tok r">Maybe</text>
<rect x="574" y="80" width="75" height="56" rx="8" class="lx-chip r"/><text x="611.5" y="115.0" class="lx-tok r">it's</text>
<path d="M20 66 V58 H460 V66" class="lx-br"/><text x="240.0" y="46" class="lx-bl">your prompt</text>
<path d="M480 66 V58 H649 V66" class="lx-br r"/><text x="564.5" y="46" class="lx-bl r">the answer so far</text>
<path d="M663 108 H709" class="lx-arr" marker-end="url(#lx1)"/>
<rect x="721" y="80" width="88" height="56" rx="8" class="lx-chip out"/><text x="765.0" y="115.0" class="lx-tok out">tired</text>
<path d="M50 140 V176 Q50 190 64 190 H751.0 Q765.0 190 765.0 176 V146" class="lx-arc" marker-end="url(#lx1h)"/><text x="70" y="216" class="lx-s">from scratch, from the first token</text>
</svg>

<p class="lx-loop">↺ “tired” is appended to the answer, and it starts again</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Pre-training

<p class="rm-q">The freshly trained model continues the text, forever.</p>

<svg class="lx tall" viewBox="0 0 1000 455" role="img" aria-label="The model after pre-training, after “Why doesn't the cat jump?”, continues with more questions, “Why doesn't the dog bark? …”, never stopping">
<defs><marker id="lx2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker></defs>
<rect x="254" y="0" width="70" height="56" rx="8" class="lx-chip p"/><text x="288.5" y="37" class="lx-tok p">Why</text>
<rect x="330" y="0" width="128" height="56" rx="8" class="lx-chip p"/><text x="393.5" y="37" class="lx-tok p">doesn't</text>
<rect x="464" y="0" width="70" height="56" rx="8" class="lx-chip p"/><text x="498.5" y="37" class="lx-tok p">the</text>
<rect x="540" y="0" width="70" height="56" rx="8" class="lx-chip p"/><text x="574.5" y="37" class="lx-tok p">cat</text>
<rect x="616" y="0" width="84" height="56" rx="8" class="lx-chip p"/><text x="657.5" y="37" class="lx-tok p">jump</text>
<rect x="706" y="0" width="41" height="56" rx="8" class="lx-chip p"/><text x="726.0" y="37" class="lx-tok p">?</text>
<path d="M500 62 V92" class="lx-arr" marker-end="url(#lx2)"/>
<rect x="254" y="100" width="70" height="56" rx="8" class="lx-chip r"/><text x="288.5" y="137" class="lx-tok r">Why</text>
<rect x="330" y="100" width="128" height="56" rx="8" class="lx-chip r"/><text x="393.5" y="137" class="lx-tok r">doesn't</text>
<rect x="464" y="100" width="70" height="56" rx="8" class="lx-chip r"/><text x="498.5" y="137" class="lx-tok r">the</text>
<rect x="540" y="100" width="70" height="56" rx="8" class="lx-chip r"/><text x="574.5" y="137" class="lx-tok r">dog</text>
<rect x="616" y="100" width="84" height="56" rx="8" class="lx-chip r"/><text x="657.5" y="137" class="lx-tok r">bark</text>
<rect x="706" y="100" width="41" height="56" rx="8" class="lx-chip r"/><text x="726.0" y="137" class="lx-tok r">?</text>
<path d="M500 162 V192" class="lx-arr" marker-end="url(#lx2)"/>
<rect x="224" y="200" width="70" height="56" rx="8" class="lx-chip r fade"/><text x="259.0" y="237" class="lx-tok r fade">Why</text>
<rect x="300" y="200" width="128" height="56" rx="8" class="lx-chip r fade"/><text x="364.0" y="237" class="lx-tok r fade">doesn't</text>
<rect x="434" y="200" width="70" height="56" rx="8" class="lx-chip r fade"/><text x="469.0" y="237" class="lx-tok r fade">the</text>
<rect x="510" y="200" width="99" height="56" rx="8" class="lx-chip r fade"/><text x="559.5" y="237" class="lx-tok r fade">mouse</text>
<rect x="615" y="200" width="114" height="56" rx="8" class="lx-chip r fade"/><text x="672.0" y="237" class="lx-tok r fade">squeak</text>
<rect x="735" y="200" width="41" height="56" rx="8" class="lx-chip r fade"/><text x="755.5" y="237" class="lx-tok r fade">?</text>
<text x="500" y="300" text-anchor="middle" class="lx-dots">⋮</text>
<text x="500" y="412" text-anchor="middle" class="lx-inf">∞</text>
<text x="500" y="450" text-anchor="middle" class="lx-n bad">it doesn't know where the question ends: it never stops</text>
</svg>

Note: The model from the loop in question 1, right after pre-training: it has learned to continue text, not to answer. After “Why doesn't the cat jump?” the most likely thing, in the texts it has seen, is another question, then another: it doesn't know where the question ends and it never stops.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Fine tuning

<p class="rm-q">After pre-training: the model learns where to stop.</p>

<svg class="lx big" viewBox="0 0 1403 150" role="img" aria-label="After fine tuning the prompt ends with the special token &lt;|endofprompt|&gt;, where the question ends; the model answers “Maybe it's tired.” and stops with &lt;|endoftext|&gt;">
<defs><marker id="lx2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker></defs>
<rect x="20" y="20" width="70" height="62" rx="8" class="lx-chip p"/><text x="55.0" y="61.0" class="lx-tok p">Why</text>
<rect x="96" y="20" width="128" height="62" rx="8" class="lx-chip p"/><text x="160.0" y="61.0" class="lx-tok p">doesn't</text>
<rect x="230" y="20" width="70" height="62" rx="8" class="lx-chip p"/><text x="265.0" y="61.0" class="lx-tok p">the</text>
<rect x="306" y="20" width="70" height="62" rx="8" class="lx-chip p"/><text x="341.0" y="61.0" class="lx-tok p">cat</text>
<rect x="382" y="20" width="84" height="62" rx="8" class="lx-chip p"/><text x="424.0" y="61.0" class="lx-tok p">jump</text>
<rect x="472" y="20" width="41" height="62" rx="8" class="lx-chip p"/><text x="492.5" y="61.0" class="lx-tok p">?</text>
<rect x="519" y="20" width="245" height="62" rx="8" class="lx-chip sp"/><text x="641.5" y="61.0" class="lx-tok sp">&lt;|endofprompt|&gt;</text>
<text x="641.5" y="112" class="lx-lab">the question ends here</text><text x="641.5" y="136" class="lx-id">200018</text>
<path d="M772 51 H808" class="lx-arr" marker-end="url(#lx2)"/>
<rect x="820" y="20" width="99" height="62" rx="8" class="lx-chip r"/><text x="869.5" y="61.0" class="lx-tok r">Maybe</text>
<rect x="925" y="20" width="84" height="62" rx="8" class="lx-chip r"/><text x="967.0" y="61.0" class="lx-tok r">it's</text>
<rect x="1015" y="20" width="99" height="62" rx="8" class="lx-chip r"/><text x="1064.5" y="61.0" class="lx-tok r">tired</text>
<rect x="1120" y="20" width="41" height="62" rx="8" class="lx-chip r"/><text x="1140.5" y="61.0" class="lx-tok r">.</text>
<rect x="1167" y="20" width="216" height="62" rx="8" class="lx-chip sp"/><text x="1275.0" y="61.0" class="lx-tok sp">&lt;|endoftext|&gt;</text>
<text x="1275.0" y="112" class="lx-lab">it stops here</text><text x="1275.0" y="136" class="lx-id">199999</text>

</svg>

<p class="lx-loop">Fine tuning teaches it two tokens*: where the question ends and where the answer ends.</p>

<p class="fn">* Tokens of o200k_base (OpenAI). Each model family has its own names and numbers (ChatML format, Llama…).</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## How fine tuning is done

<p class="rm-q">Same training, different data: few, chosen, written by people.</p>

<svg class="lx ft" viewBox="0 0 1200 430" role="img" aria-label="Three stages: pretraining on trillions of tokens, the base model continues the text; examples, tens of thousands of dialogues written by people, the model answers and stops; preferences, tens of thousands of comparisons between two answers. Below, an example of stage 2: the prompt with the end-of-prompt special token and the answer “Maybe it's tired.” with the end-of-text token; the error counts only on the answer">
<defs><marker id="ftm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker><marker id="ftl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<rect x="0" y="0" width="360" height="172" rx="14" class="ft-st"/><path d="M14 0 H346 Q360 0 360 14 V56 H0 V14 Q0 0 14 0 Z" class="ft-band b1"/><rect x="0" y="186" width="360" height="42" rx="10" class="ft-res"/>
<text x="180.0" y="38" class="ft-h hd">1 · Pre-training</text>
<text x="180.0" y="94" class="ft-d big">trillions</text><text x="180.0" y="124" class="ft-d big">of tokens</text>
<text x="180.0" y="154" class="ft-s it">web, books, code</text>
<text x="180.0" y="214" class="ft-r ftb">→ base model: continues the text</text>
<path d="M368 100 H412" class="lx-arr" marker-end="url(#ftm)"/>
<rect x="420" y="0" width="360" height="172" rx="14" class="ft-st hot"/><path d="M434 0 H766 Q780 0 780 14 V56 H420 V14 Q420 0 434 0 Z" class="ft-band b2"/><rect x="420" y="186" width="360" height="42" rx="10" class="ft-res"/>
<text x="600.0" y="38" class="ft-h hd">2 · Examples</text>
<text x="600.0" y="94" class="ft-d big in">tens of thousands</text><text x="600.0" y="124" class="ft-d big in">of dialogues</text>
<text x="600.0" y="154" class="ft-s it in">written by people</text>
<text x="600.0" y="214" class="ft-r ftb">→ answers and stops</text>
<path d="M788 100 H832" class="lx-arr" marker-end="url(#ftm)"/>
<rect x="840" y="0" width="360" height="172" rx="14" class="ft-st soft"/><path d="M854 0 H1186 Q1200 0 1200 14 V56 H840 V14 Q840 0 854 0 Z" class="ft-band b3"/><rect x="840" y="186" width="360" height="42" rx="10" class="ft-res"/>
<text x="1020.0" y="38" class="ft-h hd">3 · Preferences</text>
<text x="1020.0" y="94" class="ft-d big">tens of thousands</text><text x="1020.0" y="124" class="ft-d big">of comparisons</text>
<text x="1020.0" y="154" class="ft-s it">“A or B, which is better?”</text>
<text x="1020.0" y="214" class="ft-r ftb">→ more helpful answers</text>
<g class="fragment">
<path d="M560 230 L524 288" class="ft-link" marker-end="url(#ftl)"/><path d="M640 230 L1047 288" class="ft-link" marker-end="url(#ftl)"/>
<g transform="translate(56 30)">
<text x="0" y="246" class="lx-n">an example of step 2</text>
<rect x="0" y="262" width="352" height="46" rx="8" class="lx-chip p"/><text x="176.0" y="292" class="lx-tok p">Why doesn't the cat jump?</text>
<rect x="358" y="262" width="220" height="46" rx="8" class="lx-chip sp"/><text x="468.0" y="292" class="lx-tok sp">&lt;|endofprompt|&gt;</text>
<rect x="584" y="262" width="88" height="46" rx="8" class="lx-chip r"/><text x="628.0" y="292" class="lx-tok r">Maybe</text>
<rect x="678" y="262" width="75" height="46" rx="8" class="lx-chip r"/><text x="715.5" y="292" class="lx-tok r">it's</text>
<rect x="759" y="262" width="88" height="46" rx="8" class="lx-chip r"/><text x="803.0" y="292" class="lx-tok r">tired</text>
<rect x="853" y="262" width="35" height="46" rx="8" class="lx-chip r"/><text x="870.5" y="292" class="lx-tok r">.</text>
<rect x="894" y="262" width="194" height="46" rx="8" class="lx-chip sp"/><text x="991.0" y="292" class="lx-tok sp">&lt;|endoftext|&gt;</text>
<path d="M584 322 V332 H1088 V322" class="lx-br r"/><text x="836.0" y="358" class="lx-bl r">the error counts only here</text>
</g>
</g>
</svg>

<div class="ftw">
<p class="var-foot sm">The model still learns to predict the next token: what changes is the text it sees.*</p>
<p class="fn">* InstructGPT (OpenAI, 2022): about 13,000 written examples and 33,000 prompts with answers ranked by people. RLHF (with a reward model) and DPO (directly on the preferences) are two ways of using the comparisons.</p>
</div>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Who cleans the data?

<svg class="ke" viewBox="-340 150 1492 560" role="img" aria-label="From Kenya on the map a cone opens towards three figures: 1.32 dollars an hour, 9 hours a day, 150-250 violent texts per shift; next to it a young Kenyan man at the computer, tired and troubled">
<image href="img/kenya.jpg" x="0" y="0" width="1152" height="864"><title>The outline of Africa with Kenya highlighted and, next to it, a young Kenyan man, tired and troubled, at a computer in a crowded office</title></image>
<polygon points="400,412 446,440 -20,500 -20,180" class="ke-cone"/>
<rect x="-330" y="180" width="310" height="320" rx="14" class="ke-box"/>
<text x="-305" y="216" class="ke-pl">Nairobi, Kenya</text>
<text x="-305" y="272" class="ke-n">$1.32</text><text x="-305" y="298" class="ke-l">an hour</text>
<text x="-305" y="352" class="ke-n">9 hours</text><text x="-305" y="378" class="ke-l">a day</text>
<text x="-305" y="432" class="ke-n">150–250</text><text x="-305" y="458" class="ke-l">violent texts per shift</text>
</svg>

<p class="var-foot">To make ChatGPT “polite”.*</p>

<p class="fn">* TIME (Billy Perrigo, January 2023): about 36 Sama workers for OpenAI, in 2021-2022, for the filter that detects toxic texts; $1.32-1.44 an hour after tax. Sama says the texts were 70 a day.</p>

Note: Fine tuning and filters don't come from nowhere: there are people behind them. In 2021-2022 OpenAI worked with Sama, a San Francisco company with offices in Nairobi: about 36 people read and labeled texts describing violence and abuse, to build the filter that lets ChatGPT recognize toxic content. According to TIME's investigation (Billy Perrigo, January 2023, payslips and internal documents) they had to read between 150 and 250 texts in a nine-hour shift, for 1.32-1.44 dollars an hour after tax; some said they were left scarred. Sama says the texts were 70 a day. OpenAI confirmed the work. For InstructGPT, instead, the dialogue examples were written by 40 contractors, through Upwork and Scale AI. The same work now extends to robots: in India thousands of people film themselves with head cameras doing household chores, for about 3 dollars an hour (Al Jazeera, NPR, 2026).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## How fine tuning is done, in practice

<p class="rm-q">The same loop as in question 1, with three differences.</p>

<svg class="tr ftp" viewBox="0 0 1200 365" role="img" aria-label="The same loop as in question 1, with three differences.">
<defs><marker id="ftq" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<rect x="60" y="20" width="240" height="56" rx="10" class="tr-mod"/><text x="180" y="56" class="tr-t s">example</text>
<path d="M304 48 H326" class="tr-l h" marker-end="url(#ftq)"/>
<rect x="330" y="20" width="240" height="56" rx="10" class="tr-mod"/><text x="450" y="56" class="tr-t s">prediction</text>
<path d="M574 48 H596" class="tr-l h" marker-end="url(#ftq)"/>
<rect x="600" y="20" width="240" height="56" rx="10" class="tr-err"/><text x="720" y="56" class="tr-t s in">error</text>
<path d="M844 48 H866" class="tr-l h" marker-end="url(#ftq)"/>
<rect x="870" y="20" width="240" height="56" rx="10" class="tr-mod"/><text x="990" y="56" class="tr-t s">corrects the weights</text>
<path d="M990 80 V104 H180 V82" class="tr-l h back" marker-end="url(#ftq)"/>
<text x="585" y="126" class="tr-n h fx" text-anchor="middle">↺ the same loop</text>
<rect x="0" y="160" width="380" height="200" rx="14" class="ft-st"/><path d="M14 160 H366 Q380 160 380 174 V206 H0 V174 Q0 160 14 160 Z" class="ft-band b2"/><text x="190" y="192" class="ft-h hd sm">1 · Error only on the answer</text>
<rect x="410" y="160" width="380" height="200" rx="14" class="ft-st"/><path d="M424 160 H776 Q790 160 790 174 V206 H410 V174 Q410 160 424 160 Z" class="ft-band b2"/><text x="600" y="192" class="ft-h hd sm">2 · Small corrections*</text>
<rect x="820" y="160" width="380" height="200" rx="14" class="ft-st"/><path d="M834 160 H1186 Q1200 160 1200 174 V206 H820 V174 Q820 160 834 160 Z" class="ft-band b2"/><text x="1010" y="192" class="ft-h hd sm">3 · Few passes</text>
<rect x="20" y="240" width="160" height="50" rx="8" class="lx-chip p"/><text x="100" y="273" class="lx-tok p">prompt</text>
<rect x="190" y="240" width="170" height="50" rx="8" class="lx-chip r"/><text x="275" y="273" class="lx-tok r">answer</text>
<path d="M190 302 V312 H360 V302" class="lx-br r"/><text x="275" y="338" class="lx-bl r">error</text>
<text x="430" y="252" class="ft-cl">pre-training</text><path d="M430 270 H740" class="ft-step"/><path d="M740 258 L770 270 L740 282 Z" class="ft-head"/>
<text x="430" y="312" class="ft-cl">fine tuning</text><path d="M430 330 H452" class="ft-step"/><path d="M452 318 L482 330 L452 342 Z" class="ft-head"/>
<text x="1010" y="262" class="ft-cl c">once over trillions of tokens</text><text x="1010" y="318" class="ft-cl c on">1-3 times over 13,000 examples</text>
</svg>

<p class="var-foot">It doesn't erase what it knows: it changes how it says it.</p>

<p class="fn">* In open models the correction step (learning rate) of fine tuning is usually much smaller than in pre-training; the values depend on the model.</p>

Note: Fine tuning is not a new training: it is the same loop as in question 1, forward, error, backward correcting the weights, resumed on the same weights. Three differences. One: the example is prompt plus answer, and the error counts only on the answer tokens, including the end token; the prompt is read but not corrected. Two: the corrections are small, the step (learning rate) is much lower, so the model doesn't forget what it knows. Three: little data, passed once, twice, three times. That is why 13,000 examples don't erase trillions of tokens: they move the weights very slightly, enough to change the shape of the answer, not the knowledge. Like an etiquette class for someone who has read a whole library: they learn to answer politely and to stop, the books remain.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Preferences

<p class="rm-q">Among several answers, a person picks the best one.*</p>

<svg class="pf" viewBox="0 0 1210 300" role="img" aria-label="Two prompts. The first, “Explain recursion”, has three answers A, B, C: a simple example, a formula, a joke; a person picks A. The second, “My cat isn't eating”, has three answers: advice and the vet, a confident diagnosis, “I don't know”; a person picks B">
<rect x="90" y="0" width="420" height="50" rx="10" class="pf-p"/><text x="300" y="33" class="pf-pt">“Explain recursion.”</text>
<path d="M300 50 C 300 80, 100 80, 100 108" class="pf-e on"/>
<path d="M300 50 C 300 80, 300 80, 300 108" class="pf-e"/>
<path d="M300 50 C 300 80, 500 80, 500 108" class="pf-e"/>
<g class="pf-sheet">
<path d="M205 110 H369 L395 136 V260 H205 Z" class="pf-pg"/>
<path d="M369 110 V136 H395" class="pf-fold"/>
<circle cx="229" cy="134" r="15" class="pf-dot"/><text x="229" y="141" class="pf-lt">B</text>
<text x="300" y="180" class="pf-tx">a formula</text>
<line x1="227" y1="228" x2="373" y2="228" class="pf-rl"/>
<line x1="227" y1="242" x2="333" y2="242" class="pf-rl"/>
<path d="M235 150 L365 240 M365 150 L235 240" class="pf-x"/>
</g>
<g class="pf-sheet">
<path d="M405 110 H569 L595 136 V260 H405 Z" class="pf-pg"/>
<path d="M569 110 V136 H595" class="pf-fold"/>
<circle cx="429" cy="134" r="15" class="pf-dot"/><text x="429" y="141" class="pf-lt">C</text>
<text x="500" y="180" class="pf-tx">a joke</text>
<line x1="427" y1="228" x2="573" y2="228" class="pf-rl"/>
<line x1="427" y1="242" x2="533" y2="242" class="pf-rl"/>
<path d="M435 150 L565 240 M565 150 L435 240" class="pf-x"/>
</g>
<g class="pf-sheet on" transform="rotate(-4 100 185.0)">
<path d="M5 110 H169 L195 136 V260 H5 Z" class="pf-pg"/>
<path d="M169 110 V136 H195" class="pf-fold"/>
<circle cx="29" cy="134" r="15" class="pf-dot"/><text x="29" y="141" class="pf-lt">A</text>
<text x="100" y="180" class="pf-tx">a simple</text>
<text x="100" y="208" class="pf-tx">example</text>
<line x1="27" y1="228" x2="173" y2="228" class="pf-rl"/>
<line x1="27" y1="242" x2="133" y2="242" class="pf-rl"/>
</g>
<g transform="rotate(-12 140 254)"><rect x="80" y="234" width="120" height="40" rx="6" class="pf-st"/><text x="140" y="262" class="pf-stt">✓ picked</text></g>
<rect x="700" y="0" width="420" height="50" rx="10" class="pf-p"/><text x="910" y="33" class="pf-pt">“My cat isn't eating.”</text>
<path d="M910 50 C 910 80, 710 80, 710 108" class="pf-e"/>
<path d="M910 50 C 910 80, 910 80, 910 108" class="pf-e on"/>
<path d="M910 50 C 910 80, 1110 80, 1110 108" class="pf-e"/>
<g class="pf-sheet">
<path d="M615 110 H779 L805 136 V260 H615 Z" class="pf-pg"/>
<path d="M779 110 V136 H805" class="pf-fold"/>
<circle cx="639" cy="134" r="15" class="pf-dot"/><text x="639" y="141" class="pf-lt">A</text>
<text x="710" y="180" class="pf-tx">a confident</text>
<text x="710" y="208" class="pf-tx">diagnosis</text>
<line x1="637" y1="228" x2="783" y2="228" class="pf-rl"/>
<line x1="637" y1="242" x2="743" y2="242" class="pf-rl"/>
<path d="M645 150 L775 240 M775 150 L645 240" class="pf-x"/>
</g>
<g class="pf-sheet">
<path d="M1015 110 H1179 L1205 136 V260 H1015 Z" class="pf-pg"/>
<path d="M1179 110 V136 H1205" class="pf-fold"/>
<circle cx="1039" cy="134" r="15" class="pf-dot"/><text x="1039" y="141" class="pf-lt">C</text>
<text x="1110" y="180" class="pf-tx">“I don't know”</text>
<line x1="1037" y1="228" x2="1183" y2="228" class="pf-rl"/>
<line x1="1037" y1="242" x2="1143" y2="242" class="pf-rl"/>
<path d="M1045 150 L1175 240 M1175 150 L1045 240" class="pf-x"/>
</g>
<g class="pf-sheet on" transform="rotate(-4 910 185.0)">
<path d="M815 110 H979 L1005 136 V260 H815 Z" class="pf-pg"/>
<path d="M979 110 V136 H1005" class="pf-fold"/>
<circle cx="839" cy="134" r="15" class="pf-dot"/><text x="839" y="141" class="pf-lt">B</text>
<text x="910" y="180" class="pf-tx">advice and</text>
<text x="910" y="208" class="pf-tx">the vet</text>
<line x1="837" y1="228" x2="983" y2="228" class="pf-rl"/>
<line x1="837" y1="242" x2="943" y2="242" class="pf-rl"/>
</g>
<g transform="rotate(-12 950 254)"><rect x="890" y="234" width="120" height="40" rx="6" class="pf-st"/><text x="950" y="262" class="pf-stt">✓ picked</text></g>
</svg>

<p class="var-foot">The model learns to give the picked answers more often: same format, different taste.</p>

<p class="fn">* Made-up example. In InstructGPT people ranked from 4 to 9 answers per prompt; RLHF (with a reward model) and DPO (directly on the preferences) are two ways of using the choices.</p>

Note: The third phase teaches no new tokens: the format is already the one of the examples. For the same prompt the model generates several answers, and a person picks the best one, or ranks them. The model learns to give the picked kind of answer more often: clearer, more useful, more careful. Here two made-up prompts, three answers each: for recursion the simple example wins, for the cat answer B wins, the advice to see the vet, not the confident diagnosis.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Preferences: how they are used

<p class="rm-q">Two ways to make the picked answers more likely.</p>

<svg class="tr pfm" viewBox="0 0 1200 345" role="img" aria-label="Two ways to make the picked answers more likely.">
<defs><marker id="pfq" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<rect x="0" y="0" width="580" height="270" rx="14" class="ft-st rlhf"/><path d="M14 0 H566 Q580 0 580 14 V50 H0 V14 Q0 0 14 0 Z" class="ft-band rlhf"/><text x="290" y="35" class="ft-h hd">RLHF</text>
<rect x="620" y="0" width="580" height="270" rx="14" class="ft-st dpo"/><path d="M634 0 H1186 Q1200 0 1200 14 V50 H620 V14 Q620 0 634 0 Z" class="ft-band dpo"/><text x="910" y="35" class="ft-h hd">DPO</text>
<rect x="30" y="100" width="140" height="56" rx="10" class="tr-mod"/><text x="100" y="135" class="tr-t s">answer</text>
<path d="M174 128 H214" class="tr-l h" marker-end="url(#pfq)"/>
<rect x="220" y="86" width="150" height="84" rx="10" class="pf-judge"/><text x="295" y="135" class="tr-t s">⚖ judge</text>
<text x="295" y="196" class="pf-sm">a model trained on people's votes</text>
<path d="M374 128 H414" class="tr-l h" marker-end="url(#pfq)"/>
<text x="490" y="122" class="pf-vote" text-anchor="middle">★★★★☆</text><text x="480" y="152" class="pf-sm sm2">high score → more likely</text>
<rect x="650" y="90" width="190" height="56" rx="10" class="pf-good dpo"/><text x="745" y="125" class="tr-t s in">✓ picked</text><text x="870" y="125" class="pf-up">▲ more likely</text>
<rect x="650" y="166" width="190" height="56" rx="10" class="pf-bad"/><text x="745" y="201" class="tr-t s">✗ discarded</text><text x="870" y="201" class="pf-down">▼ less likely</text>
<text x="910" y="252" class="pf-sm">no judge</text>
<rect x="200" y="290" width="800" height="50" rx="25" class="pf-brake"/><text x="600" y="322" class="pf-bt">🛑 for both, a brake: don't drift too far from the starting model</text>
</svg>

<p class="var-foot">Same goal: the answers people prefer become more likely.*</p>

<p class="fn">* RLHF: InstructGPT (OpenAI, 2022). DPO: Rafailov et al. (2023), now widely used in open models too.</p>

Note: Preferences are used in two ways. RLHF, the InstructGPT method: first a second model is trained, the judge (reward model), on the comparisons made by people, so it gives a higher score to the picked answers; then the main model generates answers, the judge scores them, and the weights are corrected to make the high-scoring ones more likely. DPO, since 2023: no judge; for each pair, picked and discarded, the weights are corrected directly, the picked one a bit more likely, the discarded one a bit less. Both have a brake: the model must not drift too far from how it was after the examples, otherwise it learns to please the judge instead of answering well.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="2" -->
## Does an LLM answer questions?

<div class="ex-corner q"><span>Answer 2</span></div>

<p class="answer">It doesn't answer: it continues the text, and fine tuning teaches it to stop.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>There is no question: there is a text, and the model adds the next token.</span></div>
  <div class="tk"><b>2</b><span>After pre-training it would go on forever.</span></div>
  <div class="tk"><b>3</b><span>Fine tuning, with examples written by people, teaches it where the question ends and when to stop.</span></div>
  <div class="tk"><b>4</b><span>Preferences, picked by people, make the better answers more likely.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://arxiv.org/abs/2203.02155" target="_blank">Ouyang et al. · InstructGPT, “Training language models to follow instructions with human feedback” (2022)</a></li>
    <li><a href="https://arxiv.org/abs/2305.18290" target="_blank">Rafailov et al. · “Direct Preference Optimization” (DPO, 2023)</a></li>
    <li><a href="https://huggingface.co/blog/rlhf" target="_blank">Hugging Face · “Illustrating Reinforcement Learning from Human Feedback” (RLHF, 2022)</a></li>
    <li><a href="https://github.com/openai/openai-python/blob/release-v0.28.0/chatml.md" target="_blank">OpenAI · ChatML, the special tokens of the chat format</a></li>
    <li><a href="https://time.com/6247678/openai-chatgpt-kenya-workers/" target="_blank">TIME · the workers in Kenya behind ChatGPT's filter (2023)</a></li>
    <li><a href="https://www.aljazeera.com/gallery/2026/6/11/photos-indias-workers-are-training-ai-robots-to-take-their-jobs" target="_blank">Al Jazeera · India's workers training robots (2026)</a></li>
  </ul>
</div>

Note: The answer to take home: the model doesn't receive a question, it receives a text and adds the next token, as in any sentence. Right after pre-training it would go on forever, one question after another. Fine tuning, the same weight-correcting loop with few examples written by people and small steps, teaches it the tokens that mark where the question ends and where to stop; it doesn't erase what it knows, it changes how it says it. Preferences, picked by people (RLHF with a judge, DPO directly on the pairs), make the answers we prefer more likely. Behind all this there is human work, often poorly paid. In the box: InstructGPT, DPO, an illustrated guide to RLHF, the ChatML format and the two investigations on the work.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Thoughts from the couch

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-joke divano">
<img src="img/divano.jpg" alt="A bald man sits sunk into a couch, hands on his knees, staring ahead lost in thought">
<svg class="qj-tail" viewBox="0 0 425 80" aria-hidden="true"><path d="M425 18 L4 24 L425 58"/></svg><div class="qj-said"><p>I keep having <b>opinions</b><br>I don't agree with.*</p><p class="fn">* Altan.</p></div>
</div>

Note: "Q&A" page after answer 2: questions from the audience. The joke is by Altan: we too have thoughts we don't agree with, and that is no reason to say them; before answering, we think.

<!-- tags: all -->

---

<!-- .slide: id="d3" class="example q-open" data-section="3 · Can an LLM multiply?" -->
## Can an LLM multiply?

<div class="ex-corner q"><span>Question 3</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“It's a computer: it can do&nbsp;sums.”</div>
  <div class="qt c3">“It has a calculator inside.”</div>
</div>

Note: Two answers you often hear: an LLM runs on a computer, so it can count; or it has a built-in calculator. Ask the audience to try 48731 × 9267 in their head: the model does roughly the same.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Without tools

<p class="rm-q">On its own, the model generates text: it estimates the arithmetic.</p>

<svg class="ma" viewBox="0 0 1200 310" role="img" aria-label="Two rows. “2 + 2 = ?” goes into the LLM, which answers 4: right, it has seen it countless times in training. “48731 × 9267 = ?” goes into the LLM, which answers 451,583,977: wrong, it has never seen it and estimates it">
<defs><marker id="ma1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ma-f"/></marker></defs>
<rect x="0" y="0" width="1200" height="120" rx="16" class="ma-row good"/>
<rect x="20" y="20" width="290" height="80" rx="14" class="ma-in"/><text x="165" y="68" class="ma-m">2 + 2 = ?</text>
<path d="M318 60 H372" class="ma-l" marker-end="url(#ma1)"/>
<rect x="380" y="20" width="150" height="80" rx="14" class="ma-llm"/><text x="455" y="69" class="ma-t">LLM</text>
<path d="M538 60 H592" class="ma-l" marker-end="url(#ma1)"/>
<rect x="600" y="20" width="210" height="80" rx="14" class="ma-out good"/><text x="705" y="68" class="ma-m">4</text>
<text x="835" y="54" class="ma-v ok">✓ right</text><text x="835" y="82" class="ma-n">seen countless times in training</text>
<rect x="0" y="180" width="1200" height="120" rx="16" class="ma-row bad"/>
<rect x="20" y="200" width="290" height="80" rx="14" class="ma-in"/><text x="165" y="248" class="ma-m">48731 × 9267 = ?</text>
<path d="M318 240 H372" class="ma-l" marker-end="url(#ma1)"/>
<rect x="380" y="200" width="150" height="80" rx="14" class="ma-llm"/><text x="455" y="249" class="ma-t">LLM</text>
<path d="M538 240 H592" class="ma-l" marker-end="url(#ma1)"/>
<rect x="600" y="200" width="210" height="80" rx="14" class="ma-out bad"/><text x="705" y="248" class="ma-m">451,583,977*</text>
<text x="835" y="234" class="ma-v ko">✗ wrong</text><text x="835" y="262" class="ma-n">never seen: start and end right,</text><text x="835" y="284" class="ma-n">the middle made up</text>
</svg>

<p class="fn">* Example wrong answer. The right one is <b>451,590,177</b>. With <b>reasoning</b> on it often gets there, writing out the steps. Getting the start and end right <b>is not a rule</b>: <b>Anthropic (2025)</b> saw in Claude 3.5 Haiku, <b>on an addition</b>, one path that estimates the <b>magnitude</b> and one that computes the <b>last digit</b>; <b>it depends on how the model was trained</b>.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Fine tuning

<p class="rm-q">Stopping for a tool*</p>

<svg class="lx" viewBox="0 0 1240 440" role="img" aria-label="Three rows. The model, after “48731 × 9267 = ?”, generates the special token &lt;|python_tag|&gt;, the call calc(48731*9267) and the token &lt;|eom_id|&gt;: it stops and waits for the tool. The program runs calc(48731*9267) and returns 451590177, which goes back to the model as a tool message. The model answers 451,590,177 and closes with &lt;|eot_id|&gt;: it's done">
<defs><marker id="lx3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker><marker id="lx3h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<text x="168" y="34" class="lx-h">the model</text>
<rect x="168" y="48" width="233" height="52" rx="8" class="lx-chip p"/><text x="285.0" y="81.0" class="lx-tok p">48731 × 9267 = ?</text>
<path d="M412 74 H448" class="lx-arr" marker-end="url(#lx3)"/>
<rect x="460" y="48" width="207" height="52" rx="8" class="lx-chip sp"/><text x="563.0" y="81.0" class="lx-tok sp">&lt;|python_tag|&gt;</text>
<rect x="672" y="48" width="233" height="52" rx="8" class="lx-chip r"/><text x="789.0" y="81.0" class="lx-tok r">calc(48731*9267)</text>
<rect x="912" y="48" width="154" height="52" rx="8" class="lx-chip sp"/><text x="988.5" y="81.0" class="lx-tok sp">&lt;|eom_id|&gt;</text>
<text x="988" y="124" class="lx-lab">stops and waits for the tool</text>
<path d="M789 102 V166" class="lx-arr" marker-end="url(#lx3)"/>
<text x="672" y="188" class="lx-h prog">the program</text>
<rect x="672" y="200" width="233" height="52" rx="8" class="lx-chip prog"/><text x="789.0" y="233.0" class="lx-tok prog">calc(48731*9267)</text>
<path d="M916 226 H952" class="lx-arr" marker-end="url(#lx3)"/>
<rect x="964" y="200" width="141" height="52" rx="8" class="lx-chip prog"/><text x="1034.0" y="233.0" class="lx-tok prog">451590177</text>
<text x="1034" y="190" class="lx-n" text-anchor="middle">runs it and returns the result</text>
<rect x="336" y="366" width="35" height="52" rx="8" class="lx-chip p"/><text x="354.0" y="399.0" class="lx-tok p">…</text>
<rect x="378" y="366" width="141" height="52" rx="8" class="lx-chip prog"/><text x="448.0" y="399.0" class="lx-tok prog">451590177</text>
<path d="M1034 254 V306 H448 V360" class="lx-back" marker-end="url(#lx3h)"/><text x="1020" y="296" class="lx-back-l" text-anchor="end">back to the model as a tool message</text>
<path d="M528 392 H564" class="lx-arr" marker-end="url(#lx3)"/>
<rect x="576" y="366" width="167" height="52" rx="8" class="lx-chip out"/><text x="660.0" y="399.0" class="lx-tok out">451,590,177</text>
<text x="576" y="352" class="lx-h">the model, with the result in the context</text>
<rect x="750" y="366" width="154" height="52" rx="8" class="lx-chip sp"/><text x="826.5" y="399.0" class="lx-tok sp">&lt;|eot_id|&gt;</text>
<text x="826" y="438" class="lx-lab">it's done</text>
</svg>

<p class="fn">* Llama 3.1 tokens (Meta): <code>&lt;|python_tag|&gt;</code> opens the call, <code>&lt;|eom_id|&gt;</code> “I stop, waiting for the result”, <code>&lt;|eot_id|&gt;</code> “I'm done”. Other models use different tags for the same thing.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Agency

<p class="rm-q">The model asks, a program computes, the model writes the answer.</p>

<svg class="ma" viewBox="0 0 1160 300" role="img" aria-label="A loop. The user asks “48731 × 9267 = ?”. The LLM understands it is a calculation and asks for the tool: calc(48731*9267). The program, deterministic, computes 451590177, which goes back to the model. The model writes the answer to the user: 451,590,177">
<defs><marker id="ma2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ma-f"/></marker><marker id="ma2h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ma-fh"/></marker></defs>
<rect x="20" y="70" width="160" height="210" rx="16" class="ma-in"/><image href="img/user-1.jpg" x="28" y="80" width="144" height="160" preserveAspectRatio="xMidYMid meet" class="ma-img"/><text x="100" y="268" class="ma-t u sm">user</text>
<rect x="380" y="70" width="400" height="210" rx="18" class="ma-llm"/><text x="580" y="118" class="ma-t">LLM</text>
<circle cx="420" cy="172" r="16" class="ma-n1"/><text x="420" y="179" class="ma-nt">1</text><text x="448" y="179" class="ma-s">understands it is a calculation</text>
<circle cx="420" cy="228" r="16" class="ma-n1"/><text x="420" y="235" class="ma-nt">2</text><text x="448" y="235" class="ma-s">asks for the tool</text>
<rect x="980" y="70" width="160" height="210" rx="16" class="ma-prog"/><text x="1060" y="128" class="ma-t u">program</text><text x="1060" y="175" class="ma-m">calc()</text><text x="1060" y="222" class="ma-n c">deterministic</text>
<path d="M188 130 H372" class="ma-l" marker-end="url(#ma2)"/><text x="280" y="108" class="ma-m s">48731 × 9267 = ?</text><text x="280" y="152" class="ma-n c">prompt</text>
<path d="M788 130 H972" class="ma-l h" marker-end="url(#ma2h)"/><text x="880" y="108" class="ma-m s">calc(48731*9267)</text><text x="880" y="152" class="ma-n c">the request</text>
<path d="M972 222 H788" class="ma-l" marker-end="url(#ma2)"/><text x="880" y="208" class="ma-m s">451590177</text><text x="880" y="250" class="ma-n c">back to the model</text>
<path d="M372 222 H188" class="ma-l h" marker-end="url(#ma2h)"/><text x="280" y="208" class="ma-m s hot">451,590,177</text><text x="280" y="250" class="ma-n c">answer</text>
</svg>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## From LLM to Agent

<p class="rm-q">An agent is a software system, not a smarter model.</p>

<div class="ad"><div class="ad-card hot"><b>LLM</b><span>generates <strong>one token at a time</strong> and, thanks to <strong>fine tuning</strong>, can <strong>ask for a tool</strong></span></div><div class="ad-plus">+</div><div class="ad-card loop"><b>Control loop</b><span><strong>runs</strong> the model's requests and <strong>sends the result back</strong> into the context, <strong>until it answers</strong></span></div><div class="ad-plus">+</div><div class="ad-card tools"><b>Tools</b><span>ordinary programs: <strong>calculator</strong>, <strong>web search</strong>, <strong>code</strong></span></div></div>

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="3" -->
## Can an LLM multiply?

<div class="ex-corner q"><span>Answer 3</span></div>

<p class="answer">Not on its own: it estimates. With a tool, yes: it asks, and a program computes.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>On its own it generates the number as text: for a calculation never seen, start and end right, the middle made up.</span></div>
  <div class="tk"><b>2</b><span>Fine tuning teaches it to stop and ask for a tool, with special tokens.</span></div>
  <div class="tk"><b>3</b><span>A program does the computation and sends the result back.</span></div>
  <div class="tk"><b>4</b><span>LLM + control loop + tools = an agent: a software system, not a smarter model.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://www.anthropic.com/research/building-effective-agents" target="_blank">Anthropic · “Building effective agents” (2024)</a></li>
    <li><a href="https://arxiv.org/abs/2302.04761" target="_blank">Schick et al. · “Toolformer” (2023)</a></li>
    <li><a href="https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview" target="_blank">Anthropic · “Tool use” documentation</a></li>
    <li><a href="https://www.anthropic.com/research/tracing-thoughts-language-model" target="_blank">Anthropic · “Tracing the thoughts of a large language model”: how it does arithmetic (2025)</a></li>
    <li><a href="https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_1/" target="_blank">Meta · Llama 3.1, the special tokens for tools</a></li>
  </ul>
</div>

Note: The answer to take home: on its own an LLM doesn't compute, it generates the number like any text; for a calculation never seen it usually gets the start and the end right and makes up the middle (Anthropic's research shows two internal paths, one approximate and one precise on the last digits). Fine tuning teaches it to stop and ask for a tool with special tokens (in Llama 3.1 <|python_tag|> and <|eom_id|>); a program does the calculation and the result goes back into the context. LLM, control loop and tools together are an agent: a software system, not a smarter model. With reasoning on, recent models often reach the result on their own, writing out the steps. In the box: Anthropic on agents, Toolformer, the tool-use documentation, the research on arithmetic and the Llama 3.1 format.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Shall we do the maths?

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-joke lavagna">
<img src="img/robot-lavagna.jpg" alt="A robot in front of an empty blackboard, chalk in hand, scratches its head; next to it a teacher with folded arms waits">
<div class="qj-said"><p><span class="qj-who">Teacher:</span> What's 347 × 829?</p><p><span class="qj-who">Robot:</span> Can I use the calculator?</p><p><span class="qj-who">Teacher:</span> No.</p><p><span class="qj-who">Robot:</span> Then it's <b>42</b>.*</p></div>
</div>

<p class="fn">* Douglas Adams, “The Hitchhiker's Guide to the Galaxy” (1979).</p>

Note: "Q&A" page after answer 3: questions from the audience. The model generates the next token: without a tool it gives the answer that seems most plausible to it, and it can be wrong; for an exact result you need a deterministic tool, like the calculator. 42 is the answer to the "ultimate question of life, the universe and everything" by Douglas Adams. The real result: 347 × 829 = 287,663.

<!-- tags: all -->

---

<!-- .slide: id="d4" class="example q-open" data-section="4 · What language does an LLM think in?" -->
## What language does an LLM think in?

<div class="ex-corner q"><span>Question 4</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“It thinks in English, then translates.”</div>
  <div class="qt c3">“It thinks in Italian, the language of the dolce stil novo.”</div>
</div>

Note: Two opposite answers: the model thinks in English and then translates (the speaker says into what), or it thinks in Italian, the language of the dolce stil novo. Ask the audience: who believes the first, who the second? In the following pages we take both apart.

<!-- tags: all -->

---

## The translation myth

<p class="rm-q">The way many people picture it:</p>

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

<div class="pin-bg pin-badge human"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/><path d="M17.599 6.5a3 3 0 0 0 .399-1.375"/><path d="M6.003 5.125A3 3 0 0 0 6.401 6.5"/><path d="M3.477 10.896a4 4 0 0 1 .585-.396"/><path d="M19.938 10.5a4 4 0 0 1 .585.396"/><path d="M6 18a4 4 0 0 1-1.967-.516"/><path d="M19.967 17.484A4 4 0 0 1 18 18"/></svg><span>Human brain</span></div>

<p class="rm-q">People learning a new language start from their own and translate.</p>

<div class="pipe">
  <div class="pipe-step">Idea<br><span class="key">in Italian</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Translates<br><span class="key">word by word</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Sentence<br><span class="key">not fluent</span></div>
</div>

<div class="fl-wrap">
  <div class="fl-it">«Ho una fame da lupi.»</div>
  <svg class="fl-ar" viewBox="0 0 920 58" aria-hidden="true"><defs><marker id="fl-ab" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="fl-hb"/></marker><marker id="fl-af" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="fl-hf"/></marker></defs><path class="fl-b" d="M410,0 C410,36 235,22 235,58" marker-end="url(#fl-ab)"/><path class="fl-f" d="M510,0 C510,36 685,22 685,58" marker-end="url(#fl-af)"/></svg>
  <div class="ad fl"><div class="ad-card fl-b"><b>Beginner</b><span><strong>I have a hunger of wolves.</strong><br><small>translates word by word</small></span></div><div class="ad-card fl-f"><b>Fluent</b><span><strong>I'm starving.</strong><br><small>thinks directly in English</small></span></div></div>
</div>

<p class="below">We assume the model does the same.</p>

Note: The myth comes from a real experience, our own. When we learn a language and have no experience in it yet, we have the idea clear in Italian and translate it: the result is language that is not fluent. Fluent speakers don't translate, they think and speak directly in the language. The myth attributes the beginner's pattern to the model.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## The English bridge

<div class="pin-bg pin-badge machine"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M15 2v2M15 20v2M2 15h2M2 9h2M20 15h2M20 9h2M9 2v2M9 20v2"/></svg><span>Machine</span></div>

<p class="rm-q">In the old translators the myth was true: they went through English.</p>

<img class="bridge-img" src="img/ponte-inglese.jpg" alt="A large bridge with two towers over a river: people cross it in single file, holding the cards with their sentences">

<p class="mt-lab">Google Translate, until 2016 · phrase-based*</p>
<div class="pipe wide lab-pipe">
  <div class="pipe-step txt">Text<br><span class="key">in Portuguese</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step trs">Translates<br><span class="key">in pieces</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Bridge<br><span class="key">in English</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step trs">Translates<br><span class="key">in pieces</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step txt">Text<br><span class="key">in Spanish</span></div>
</div>

<p class="fn">* Statistical phrase-based translation: between two languages with little shared text it went through English (<b>pivot</b>).</p>

Note: DRAFT. The myth on the page "The translation myth" describes the earlier translators well: Google Translate was born in 2006 as phrase-based (statistical): it split the sentence into pieces and translated them almost one by one, and between two languages without enough shared text it went through English (pivot), for example Russian→English→Spanish. Source: Wu et al. 2016 (arXiv 1609.08144), Google Research blog on the move to the neural network.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Experience in every language

<div class="pin-bg pin-badge human"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/><path d="M17.599 6.5a3 3 0 0 0 .399-1.375"/><path d="M6.003 5.125A3 3 0 0 0 6.401 6.5"/><path d="M3.477 10.896a4 4 0 0 1 .585-.396"/><path d="M19.938 10.5a4 4 0 0 1 .585.396"/><path d="M6 18a4 4 0 0 1-1.967-.516"/><path d="M19.967 17.484A4 4 0 0 1 18 18"/></svg><span>Human brain</span></div>

<p class="rm-q">The same concept, lived in several languages.*</p>

<svg class="xp" viewBox="0 0 1190 330" role="img" aria-label="Several experiences in different languages lead to the same concept, for the fluent speaker and for the LLM">
<defs><marker id="xp-a-it" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah it"/></marker><marker id="xp-a-en" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah en"/></marker><marker id="xp-a-zh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah zh"/></marker><marker id="xp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah"/></marker></defs>
<text x="0" y="26" class="xp-tag">fluent speaker</text>
<rect x="0" y="101" width="300" height="64" rx="12" class="xp-chip it"/>
<text x="20" y="129" class="xp-main">«Ho una fame da lupi»</text>
<text x="20" y="153" class="xp-sub">at dinner, in Italy</text>
<line x1="300" y1="133" x2="392" y2="165" class="xp-ln it" marker-end="url(#xp-a-it)"/>
<rect x="0" y="215" width="300" height="64" rx="12" class="xp-chip en"/>
<text x="20" y="243" class="xp-main">«I'm starving»</text>
<text x="20" y="267" class="xp-sub">after work, in London</text>
<line x1="300" y1="247" x2="392" y2="165" class="xp-ln en" marker-end="url(#xp-a-en)"/>
<rect x="398" y="125" width="180" height="80" rx="14" class="xp-c"/>
<text x="488" y="174" class="xp-ct" text-anchor="middle">the concept</text>
<text x="600" y="26" class="xp-tag">LLM</text>
<rect x="600" y="50" width="300" height="64" rx="12" class="xp-chip it"/>
<text x="620" y="78" class="xp-main">«Ho fame»</text>
<text x="620" y="102" class="xp-sub">text in Italian</text>
<line x1="900" y1="82" x2="992" y2="160" class="xp-ln it" marker-end="url(#xp-a-it)"/>
<rect x="600" y="128" width="300" height="64" rx="12" class="xp-chip en"/>
<text x="620" y="156" class="xp-main">«I'm hungry»</text>
<text x="620" y="180" class="xp-sub">text in English</text>
<line x1="900" y1="160" x2="992" y2="160" class="xp-ln en" marker-end="url(#xp-a-en)"/>
<rect x="600" y="206" width="300" height="64" rx="12" class="xp-chip zh"/>
<text x="620" y="234" class="xp-main">«我饿了»</text>
<text x="620" y="258" class="xp-sub">text in Chinese</text>
<line x1="900" y1="238" x2="992" y2="160" class="xp-ln zh" marker-end="url(#xp-a-zh)"/>
<rect x="998" y="120" width="180" height="80" rx="14" class="xp-c"/>
<text x="1088" y="169" class="xp-ct" text-anchor="middle">the concept</text>
</svg>

<p class="var-foot">It looks redundant. It is what makes you fluent.</p>

<p class="fn">* Kroll and Stewart (1994): fluent speakers go from the word to the concept, without going through their first language.</p>

Note: The underlying idea: you always reach the concept, but with a duplication of experience. People who speak a second language well have lived in it (abroad, with friends, with a partner): they have sensory and relational experiences in that language that they don't have in their mother tongue, and they go from the word straight to the concept without translating (revised hierarchical model, Kroll and Stewart, 1994). The LLM is the same: it is trained on the same concepts written in Italian, English, Chinese. It looks like waste, translating would be enough; instead it is exactly this redundancy that makes people and the model fluent.

<!-- tags: all -->


---

<!-- .slide: class="real" -->
## Since 2016: the neural network

<div class="pin-bg pin-badge machine"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M15 2v2M15 20v2M2 15h2M2 9h2M20 15h2M20 9h2M9 2v2M9 20v2"/></svg><span>Machine</span></div>

<p class="rm-q">Everything changes: one model, with a core independent of the language.*</p>

<svg class="xp" viewBox="0 0 1200 330" role="img" aria-label="Trained on Portuguese-English and English-Spanish, the model goes through a shared core and also translates Portuguese-Spanish, never seen">
<defs><marker id="zs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah"/></marker></defs>
<text x="0" y="40" class="xp-tag">trained on</text>
<rect x="0" y="60" width="330" height="64" rx="12" class="xp-chip"/>
<text x="20" y="88" class="xp-main">Portuguese → English</text>
<text x="20" y="112" class="xp-sub">translated examples</text>
<line x1="330" y1="92" x2="440" y2="150" class="xp-ln" marker-end="url(#zs-a)"/>
<rect x="0" y="190" width="330" height="64" rx="12" class="xp-chip"/>
<text x="20" y="218" class="xp-main">English → Spanish</text>
<text x="20" y="242" class="xp-sub">translated examples</text>
<line x1="330" y1="222" x2="440" y2="166" class="xp-ln" marker-end="url(#zs-a)"/>
<rect x="446" y="103" width="300" height="110" rx="14" class="xp-c"/>
<text x="596" y="152" class="xp-ct" text-anchor="middle">a shared core</text>
<text x="596" y="184" class="xp-ct sm" text-anchor="middle">independent of the language</text>
<defs><pattern id="bm-dots" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.2" class="bm-dot"/></pattern></defs><g transform="translate(0 -10)"><g class="bm"><g transform="translate(988 168) scale(0.8) translate(-988 -168)"><line x1="1078" y1="168" x2="1193" y2="168" class="bm-ray"/><line x1="1075" y1="185" x2="1186" y2="209" class="bm-ray"/><line x1="1066" y1="201" x2="1166" y2="247" class="bm-ray"/><line x1="1052" y1="215" x2="1133" y2="280" class="bm-ray"/><line x1="1033" y1="225" x2="1090" y2="305" class="bm-ray"/><line x1="1011" y1="232" x2="1041" y2="321" class="bm-ray"/><line x1="988" y1="234" x2="988" y2="326" class="bm-ray"/><line x1="965" y1="232" x2="935" y2="321" class="bm-ray"/><line x1="943" y1="225" x2="886" y2="305" class="bm-ray"/><line x1="924" y1="215" x2="843" y2="280" class="bm-ray"/><line x1="910" y1="201" x2="810" y2="247" class="bm-ray"/><line x1="901" y1="185" x2="790" y2="209" class="bm-ray"/><line x1="898" y1="168" x2="783" y2="168" class="bm-ray"/><line x1="901" y1="151" x2="790" y2="127" class="bm-ray"/><line x1="910" y1="135" x2="810" y2="89" class="bm-ray"/><line x1="924" y1="121" x2="843" y2="56" class="bm-ray"/><line x1="943" y1="111" x2="885" y2="31" class="bm-ray"/><line x1="965" y1="104" x2="935" y2="15" class="bm-ray"/><line x1="988" y1="102" x2="988" y2="10" class="bm-ray"/><line x1="1011" y1="104" x2="1041" y2="15" class="bm-ray"/><line x1="1033" y1="111" x2="1090" y2="31" class="bm-ray"/><line x1="1052" y1="121" x2="1133" y2="56" class="bm-ray"/><line x1="1066" y1="135" x2="1166" y2="89" class="bm-ray"/><line x1="1075" y1="151" x2="1186" y2="127" class="bm-ray"/><ellipse cx="988" cy="168" rx="190" ry="140" fill="url(#bm-dots)"/><polygon points="984,36 1015,80 1064,43 1056,90 1120,69 1090,119 1178,121 1109,154 1191,186 1106,197 1133,239 1076,232 1097,271 1043,255 1035,307 986,260 951,295 944,253 875,279 896,233 831,236 865,194 798,187 859,158 817,123 886,118 840,70 910,95 899,39 966,75" class="bm-burst"/><circle cx="888" cy="176" r="42" class="bm-ce"/><circle cx="930" cy="134" r="46" class="bm-ce"/><circle cx="988" cy="122" r="50" class="bm-ce"/><circle cx="1046" cy="136" r="46" class="bm-ce"/><circle cx="1090" cy="174" r="42" class="bm-ce"/><circle cx="1054" cy="212" r="42" class="bm-ce"/><circle cx="988" cy="220" r="46" class="bm-ce"/><circle cx="924" cy="212" r="42" class="bm-ce"/><circle cx="988" cy="170" r="80" class="bm-ce"/><circle cx="888" cy="176" r="42" class="bm-cf"/><circle cx="930" cy="134" r="46" class="bm-cf"/><circle cx="988" cy="122" r="50" class="bm-cf"/><circle cx="1046" cy="136" r="46" class="bm-cf"/><circle cx="1090" cy="174" r="42" class="bm-cf"/><circle cx="1054" cy="212" r="42" class="bm-cf"/><circle cx="988" cy="220" r="46" class="bm-cf"/><circle cx="924" cy="212" r="42" class="bm-cf"/><circle cx="988" cy="170" r="80" class="bm-cf"/></g><text x="988" y="164" text-anchor="middle" class="bm-main">Portuguese</text><text x="988" y="196" text-anchor="middle" class="bm-main">→ Spanish</text></g><text x="988" y="28" text-anchor="middle" class="xp-tag bm-out">also translates</text><text x="988" y="326" text-anchor="middle" class="bm-below">never seen in training</text></g>
<line x1="752" y1="158" x2="812" y2="158" class="xp-ln" marker-end="url(#zs-a)"/>
</svg>

<p class="var-foot">It translates language pairs never seen together: the meaning is in the network, not in a language.</p>

<p class="fn">* Johnson et al. (Google, 2016): trained on Portuguese→English and English→Spanish, it translates Portuguese→Spanish; inside, a representation shared by the languages (<b>interlingua</b>).</p>

Note: DRAFT. In 2016 Google Translate moves to a neural network (GNMT, September 2016: errors reduced by 60% on average on simple sentences). In November 2016 Google shows a single model for many languages: trained with Portuguese→English and English→Spanish examples, it also translates Portuguese→Spanish, a pair it has never seen (zero-shot). For the authors, the sign is that inside the network there is a representation of meaning shared by the languages, a core independent of the language (the authors call it interlingua). It is the same idea as "Experience in every language": you reach the concept, not another language. Sources: Wu et al. 2016 (arXiv 1609.08144), Johnson et al. 2016 (arXiv 1611.04558).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Inside the model

<div class="pin-bg pin-badge machine"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M15 2v2M15 20v2M2 15h2M2 9h2M20 15h2M20 9h2M9 2v2M9 20v2"/></svg><span>Machine</span></div>

<p class="rm-q">Anthropic's experiment (2025): “the opposite of small” in three languages.</p>

<svg class="nn2 lens" viewBox="0 0 1120 560" role="img" aria-label="Neural network: three words in three languages go in, the same nodes for the concept light up in the middle, three words in the language of the question come out">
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
<text x="560" y="200" text-anchor="middle" class="nn2-ct">small</text><text x="560" y="230" text-anchor="middle" class="nn2-ct">+ opposite</text>
<rect x="60" y="69" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="104" text-anchor="middle" class="nn2-t">small</text>
<rect x="60" y="164" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="199" text-anchor="middle" class="nn2-t">piccolo</text>
<rect x="60" y="259" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="294" text-anchor="middle" class="nn2-t">小</text>
<rect x="880" y="69" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="104" text-anchor="middle" class="nn2-t">large</text>
<rect x="880" y="164" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="199" text-anchor="middle" class="nn2-t">grande</text>
<rect x="880" y="259" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="294" text-anchor="middle" class="nn2-t">大</text>
<polygon points="532,296 588,296 990,398 130,398" class="ln-cone"/><rect x="130" y="398" width="860" height="156" rx="16" class="ln-box"/><text x="560" y="436" text-anchor="middle" class="ln-t">Shared representation · how it is observed</text><text x="560" y="472" text-anchor="middle" class="ln-l">The activations are recorded while the model answers: the weights stay fixed.</text><text x="560" y="502" text-anchor="middle" class="ln-l">They are split into features; switch one off and the answer changes.</text><text x="560" y="532" text-anchor="middle" class="ln-l">The larger the model, the more is shared: Claude 3.5 Haiku more than small models.</text><line x1="582" y1="314" x2="606" y2="338" class="ln-h"/><circle cx="560" cy="292" r="30" class="ln-g"/>
</svg>

<p class="var-foot">Language matters at the input and the output; inside, the representation is largely shared.</p>

Note: The experiment comes from Anthropic's research “Tracing the thoughts of a large language model” (2025): Claude is asked for the opposite of “small” in English, French and Chinese (here Italian instead of French) and we look at what lights up inside. In the input layers words are still tied to their language; in the inner layers the same features for “small” and “opposite” light up, whatever the language; in the output layers the concept “large” becomes a word in the language of the question. The larger the model, the more concepts it shares across languages. The middle is not neutral though: in Llama 2 the middle layers lean towards English (Wendler et al., 2024). How they look inside: after training the weights are fixed; they record the activations (the numbers each layer produces while the model answers), a second, smaller model (cross-layer transcoder) splits them into readable features, a graph (attribution graph) shows which features activate which; finally they intervene: switching off or swapping a feature (French for Chinese) changes the answer as predicted. The shared part grows with model size (Claude 3.5 Haiku shares more concepts than smaller models).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Encoder and decoder

<p class="rm-q">The transformer was born to translate: it reads the whole sentence, then writes.*</p>

<div class="pipe wide lab-pipe">
  <div class="pipe-step">«Ho una fame<br>da lupi.»</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">Encoder<br><span class="key">reads<br>the whole sentence</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">vectors<br><span class="key">the meaning</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">Decoder<br><span class="key">writes one token<br>at a time</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">«I'm<br>starving.»</div>
</div>

<p class="below">Trained on pairs of already translated sentences: this is all it can do.</p>

<p class="below">An LLM keeps only the decoder: it continues the text, as in question 2.</p>

<p class="fn">* Vaswani et al. (2017): the first transformer translated English→German and English→French. Built this way today: Meta's <b>NLLB-200</b> (2022, 200 languages in one model), OPUS-MT.</p>

Note: DRAFT. Dedicated translators are transformers with two parts: the encoder reads the whole source sentence (it looks before and after, with no mask, like MiniLM in question 1), the decoder writes the translation one token at a time, looking at what the encoder read. They are trained on parallel corpora, sentence and translation. They are smaller than an LLM, they don't converse and don't follow instructions. An LLM like GPT or Claude has only the decoder: it translates because it has read text in many languages, translations included, not because it was trained to. Since 12/12/2025 Google Translate also uses Gemini for text translation (first in the US and India, into about 20 languages). Sources: Vaswani et al. 2017; Meta, "No Language Left Behind" (2022, Nature 2024); Google blog, December 2025.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Translation agents

<p class="rm-q">An LLM in several steps: it translates, rereads, corrects.*</p>

<div class="pipe wide lab-pipe">
  <div class="pipe-step">Text<br><span class="key">to translate</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">LLM<br><span class="key">translates</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">LLM<br><span class="key">rereads and critiques</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">LLM<br><span class="key">corrects</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Translation</div>
</div>

<p class="below">The model is the same: the program around it changes, as in question 3.</p>

<p class="fn">* translation-agent, Andrew Ng (2024, open source). There are also LLMs fine-tuned to translate: <b>DeepL</b> (2024), Unbabel's <b>Tower</b> (2024, from Llama 2), Google's <b>TranslateGemma</b> (2026, from Gemma 3).</p>

Note: DRAFT. A "translation agent" is usually not a new model: it is an LLM called several times by a program, like the agent in question 3. In Andrew Ng's project (June 2024) there are three steps, in sequence: translate, critique your translation and suggest improvements, rewrite; tone, regional variant and a glossary go in the prompt. Ng himself says it is sometimes on par with commercial services, sometimes worse. Meanwhile translators are moving to LLMs: in July 2024 DeepL announced its own LLM, built only to translate; Unbabel fine-tuned Llama 2 on translation (Tower); in January 2026 Google released TranslateGemma (4B, 12B, 27B, 55 languages). Sources: github.com/andrewyng/translation-agent; DeepL press release of 17/07/2024; Alves et al. 2024 (arXiv 2402.17733); Google blog, January 2026.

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

Note: It reconciles with "Experience in every language": the same concept, reached from each language through its own experiences. For people these are memories: they come back more easily in the language they were lived in (Marian and Neisser, 2000), swear words hit harder in the mother tongue (Harris, Ayçiçeği and Gleason, 2003), some lived words don't translate (Pavlenko, 2005). But there is one network: at high proficiency languages largely use the same network (Perani and Abutalebi, 2005). For the LLM it is training: one model, trained on text in every language, with largely shared concepts (Anthropic, 2025).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## One vocabulary

<div class="card solo tok-cmp big">
  <div class="card-title">The same answer, token by token <span class="muted">· o200k_base, example</span></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-it.svg" alt="">Italian</span><div class="tok-chips tok-ids"><span><b>E</b><i>36</i></span><span><b>cco</b><i>48819</i></span><span><b>␣la</b><i>557</i></span><span><b>␣funzione</b><i>164999</i></span><span class="same"><b>␣in</b><i>306</i></span><span class="same"><b>␣Python</b><i>26534</i></span><span class="same"><b>.</b><i>13</i></span></div><b>7</b></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-gb.svg" alt="">English</span><div class="tok-chips tok-ids"><span><b>Here</b><i>12253</i></span><span><b>␣is</b><i>382</i></span><span><b>␣the</b><i>290</i></span><span><b>␣function</b><i>1114</i></span><span class="same"><b>␣in</b><i>306</i></span><span class="same"><b>␣Python</b><i>26534</i></span><span class="same"><b>.</b><i>13</i></span></div><b>7</b></div>
</div>

<p class="below">About 200,000 tokens for every language: same piece, same number.</p>

<p class="fn">␣ = space: it is part of the token.</p>

Note: There is no model per language and no translator at the end: one training run on mixed text, one token vocabulary. At each step the model picks the next token among all of them, in any language: if the context is Italian, the most likely ones are Italian. OpenAI's open o200k_base tokenizer, as an example: Claude's is not public. For Llama 2, about 90% of the training data was English.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## From characters to bytes

<p class="rm-q">A byte goes from 0 to 255 (00-FF).</p>

<div class="utf8">

| Character | Unicode number | UTF-8 bytes (hex and bits) |
|:---:|:---:|:---|
| <span class="lo">a</span> | 97 | <span class="bt bits">61<small><u>0</u>1100001</small></span> |
| è | 232 | <span class="bt bits">C3<small><u>110</u>00011</small></span> <span class="bt bits">A8<small><u>10</u>101000</small></span> |
| 我 | 25105 | <span class="bt bits">E6<small><u>1110</u>0110</small></span> <span class="bt bits">88<small><u>10</u>001000</small></span> <span class="bt bits">91<small><u>10</u>010001</small></span> |
| 饿 | 39295 | <span class="bt bits">E9<small><u>1110</u>1001</small></span> <span class="bt bits">A5<small><u>10</u>100101</small></span> <span class="bt bits">BF<small><u>10</u>111111</small></span> |

</div>

<p class="below utf8-rule">The first bits are a signal: <b>0</b> = single byte, 7 bits are left, so up to 127 (<span class="lo">in red</span>).<br>The tokenizer starts from the UTF-8 bytes, not the characters, and groups them into the most frequent tokens.</p>

Note: Before talking about tokens: how a text is written in a computer. Unicode gives a number to every character in every language (a = 97, è = 232, 我 = 25105, 饿 = 39295). The file, though, is made of bytes, and a byte goes from 0 to 255. UTF-8, the encoding used almost everywhere, uses a single byte only for numbers from 0 to 127 (English letters, digits, punctuation); for the others it uses 2, 3 or 4 bytes, because part of each byte says how many bytes make up the character: 2 for accented letters (è = 232 → C3 A8), 3 for Chinese characters. The tokenizer works on these bytes, not on characters.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## One dictionary for every language

<div class="card solo tok-cmp langs">
  <div class="card-title">o200k_base: piece and number</div>
  <div class="tok-pair"><span class="tok-who">Italian</span><div class="tok-chips tok-ids"><span><b>per</b><i>543</i></span><span><b>ché</b><i>27299</i></span><span><b>␣è</b><i>6272</i></span><span><b>␣già</b><i>56554</i></span><span><b>␣così</b><i>59440</i></span></div></div>
  <div class="tok-pair"><span class="tok-who">Hindi</span><div class="tok-chips tok-ids"><span><b>म</b><i>1637</i></span><span><b>ुझे</b><i>45001</i></span><span><b>␣भू</b><i>124274</i></span><span><b>ख</b><i>6087</i></span><span><b>␣लगी</b><i>101063</i></span><span><b>␣है</b><i>2487</i></span></div></div>
  <div class="tok-pair"><span class="tok-who">Urdu</span><div class="tok-chips tok-ids"><span><b>مج</b><i>95524</i></span><span><b>ھے</b><i>68133</i></span><span><b>␣بھ</b><i>42082</i></span><span><b>وک</b><i>78831</i></span><span><b>␣ل</b><i>1358</i></span><span><b>گی</b><i>15685</i></span><span><b>␣ہے</b><i>6825</i></span></div></div>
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
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-it.svg" alt=""><span>Italian<br><small class="yr">2024</small></span></span><div class="tok-chips mech"><span>Cont</span><span>roll</span><span>a</span><span>␣che</span><span>␣l</span><span>'aut</span><span>entic</span><span>azione</span><span>␣fun</span><span>zioni</span><span>␣corre</span><span>tt</span><span>amente</span><span>.</span></div><b>14</b></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-gb.svg" alt=""><span>English<br><small class="yr">2024</small></span></span><div class="tok-chips mech"><span>Check</span><span>␣that</span><span>␣authentication</span><span>␣works</span><span>␣correctly</span><span>.</span></div><b>6</b></div>
  <div class="card-title sep">An extreme example: on average, over 4 sentences, Italian costs <b>15% more</b></div>
</div>

<p class="below muted">Open tokenizer (o200k_base), as an example: Claude's is not public.</p>

Note: Same sentence, same 2024 tokenizer (o200k_base): 14 tokens in Italian, 6 in English. Long, inflected Italian words split into pieces (autenticazione, correttamente), the English ones are one token each. It is an example picked to show this: on average, over 4 sample sentences measured with tiktoken, Italian costs 15% more (38 tokens against 33); with older tokenizers the gap was larger (+30% with cl100k in 2023, +47% with GPT-2 in 2019). More tokens means more cost and more of the context window used.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## And Claude, in what language?

<div class="ex-corner cc"><span>Example</span></div>

<div class="cc-win">
  <div class="live-head"><span class="live-dots">● ● ●</span><code class="live-cmd">Claude Code · a session on this deck*</code></div>
  <div class="cc-row"><span class="cc-who">author</span><span>Non si potrebbe mettere una sorta di loader?</span></div>
  <div class="cc-row en"><span class="cc-who">between commands</span><span>I'll check with Playwright: I slow down the Mermaid download…</span></div>
  <div class="cc-row"><span class="cc-who">answer</span><span>Fatto: al refresh ora compare un loader…</span></div>
</div>

<div class="cmp">
  <div><span class="tag det">the text it writes</span></div><div></div><div><span class="tag det">the computation</span></div>
  <div>tokens,<br>in the language of the context</div><div class="cmp-eq">·</div><div>vectors,<br>not tied to a language</div>
</div>

<p class="fn">* Claude Code, 17/12/2026, while this deck was being prepared: system instructions and tools in English, the project's in Italian.</p>

Note: Draft, to be discussed. A real case: during a Claude Code session on the deck, the author wrote in Italian and the answers were in Italian, but the short messages between one command and the next came out in English. Asked "why?", Claude gave its own explanation: its written reasoning, before acting, was in English, and the intermediate messages took its language. It is the model's account of itself, not a measurement: plausible, but to be taken as such. Two levels: the text the model writes (visible reasoning, messages, answer) is made of tokens, and comes out in the language that dominates the context: the context was mixed (the project instructions in Italian, Claude Code's system instructions, the tools and the error messages in English), and training is mostly in English. The computation underneath is made of vectors, with concepts partly shared across all languages, as in "Inside the model": they are not tied to a language, even if in some models the middle layers are close to English. "Reasoning in English" means the written notes come out in English, not that there is a voice inside speaking English.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="4" -->
## What language does an LLM think in?

<div class="ex-corner q"><span>Answer 4</span></div>

<p class="answer">In concepts. But it learned mostly in English.*</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>No translation: one model, one vocabulary.</span></div>
  <div class="tk"><b>2</b><span>Shared concepts, language at the edges.</span></div>
  <div class="tk"><b>3</b><span>English dominates the data and is more compact: Italian costs 15% more.</span></div>
</div>

<p class="fn">* Measured on models trained in English (Llama 2). In Japanese and Chinese models their own language shows up too.</p>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://www.anthropic.com/research/tracing-thoughts-language-model" target="_blank">Anthropic · “Tracing the thoughts of a large language model” (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2402.10588" target="_blank">Wendler et al. · “Do Llamas Work in English?” (ACL 2024)</a></li>
    <li><a href="https://aclanthology.org/2025.findings-acl.1350" target="_blank">Zhong et al. · the inner language of non-English models (2025)</a></li>
    <li><a href="https://arxiv.org/abs/1611.04558" target="_blank">Johnson et al. · Google's multilingual neural translation (2016)</a></li>
    <li><a href="https://doi.org/10.1006/jmla.1994.1008" target="_blank">Kroll and Stewart · revised hierarchical model (1994)</a></li>
  </ul>
</div>

Note: The answer to take home, also for a client: the model doesn't translate, it works on concepts largely shared across languages; but it was trained mostly on English, so it has seen more examples in English, and English is also more compact (Italian costs about 15% more tokens). The asterisk: the English “inner language” is measured on models trained mostly in English, such as Llama 2; in Japanese models (Swallow, LLM-jp) both Japanese and English show up inside (Zhong et al., ACL 2025), and in Qwen1.5 English does not show up in the middle layers (Getting More from Less, EMNLP 2024). What matters is the language the model learned most from. If quality in Italian matters, measure it on the use case. The box lists where to start: Anthropic's research on shared concepts, the study on Llama 2's middle layers, Kroll and Stewart's revised hierarchical model of bilinguals.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## What language does an LLM dream in?

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top"><img src="img/lettino.jpg" alt="In an old-fashioned psychoanalyst's study a robot lies on the couch; next to it, in the armchair, an elderly psychoanalyst with a notebook looks at it; on the wall a “Certificate of Advanced AI Therapy”"><p>When did you first realize you loved someone?</p></div>

Note: "Q&A" page after answer 4: questions from the audience. The psychoanalyst asks the robot a question that has nothing to do with language: as with every concept, the model can talk about it in every language, but it has never lived it.

<!-- tags: all -->

---

<!-- .slide: id="d5" class="example q-open" data-section="5 · How many r's in strawberry?" -->
## How many <span class="r-hl">r</span>'s in st<span class="r-hl">r</span>awbe<span class="r-hl">rr</span>y?

<div class="ex-corner q"><span>Question 5</span></div>

<p class="rm-q">The most common reactions:*</p>

<div class="quotes">
  <div class="qt c0">“It can't even count.”</div>
  <div class="qt c3">“It's a bug: they'll fix&nbsp;it.”</div>
</div>

<p class="fn">* “There are 2.” was the answer of many chatbots in 2024, which went viral. There are three r's.</p>

Note: The “strawberry” test went viral in 2024: many chatbots answered that there are two r's. Ask the audience: who has tried it? Why does it get it wrong?

<!-- tags: all -->

---

## The strawberry test

<p class="rm-q">The way many people picture it:</p>

<div class="pipe wide">
  <div class="pipe-step">Prompt<br><span class="key">“st<span class="r-hl">r</span>awbe<span class="r-hl">r</span><span class="r-hl">r</span>y”</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Reads<br><span class="key">s·t·<span class="r-hl">r</span>·a·w·b·e·<span class="r-hl">r</span>·<span class="r-hl">r</span>·y</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Miscounts</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Answer<br><span class="key">“2”</span></div>
</div>

Note: The myth: the model reads the word letter by letter, as we do, and then miscounts. If that were true, it would really be a counting flaw. On the next page we see what it actually reads.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## A model in the browser

<div class="ex-corner"><span>Demo</span></div>

<p class="rm-q">The same question, to a small model.*</p>

<div class="gen"><span class="gen-prompt-src">How many r's are in strawberry?</span>
<span class="gen-model" data-repo="onnx-community/Qwen2.5-0.5B-Instruct" data-dtype="q4f16" data-size="0.5 B" data-mb="483">Qwen2.5-0.5B</span>
<span class="gen-model" data-repo="onnx-community/Qwen3-0.6B-ONNX" data-dtype="q4f16" data-size="0.6 B" data-mb="570" data-think="0">Qwen3-0.6B</span>
<span class="gen-model" data-repo="HuggingFaceTB/SmolLM2-360M-Instruct" data-dtype="q4f16" data-size="360 M" data-mb="273">SmolLM2-360M</span></div>

<p class="fn">* Models from 360 million to 0.6 billion parameters, chosen from the menu: they always take the most likely token. Question in English: in Italian, models this small wander off.</p>

Note: The model runs in the browser, with no server: pick it from the menu at the top (Qwen2.5-0.5B answers 2, Qwen3-0.6B “two”, SmolLM2-360M 4). Press “Download model” before the talk (480 MB for Qwen2.5), then it stays in the cache. Press “Answer”: the tokens appear one at a time; Qwen2.5 answers 2. Click the token “2”: 3 was the second candidate, with just over 20%. It did not count: it picked the most likely number.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## What the model sees

<div class="card solo tok-cmp vocab-q">
  <div class="card-title">The question for Qwen2.5, token by token</div>
  <div class="tok-chips tok-ids"><span><b>How</b><i>4340</i></span><span><b>␣many</b><i>1657</i></span><span><b>␣r</b><i>435</i></span><span><b>'s</b><i>594</i></span><span><b>␣are</b><i>525</i></span><span><b>␣in</b><i>304</i></span><span class="same"><b>␣strawberry</b><i>72600</i></span><span><b>?</b><i>30</i></span></div>
</div>

<div class="utf8 vocab">

| Tokenizer* | Vocabulary | “␣strawberry” | “strawberry” | “Strawberry” |
|:---|---:|:---:|:---|:---|
| o200k_base (GPT-4o) | 200,019 | <span class="bt one">101830</span> | <span class="bt pc">st</span> <span class="bt pc">raw</span> <span class="bt pc">berry</span> | <span class="bt pc">Str</span> <span class="bt pc">aw</span> <span class="bt pc">berry</span> |
| <b>Qwen2.5 (demo)</b> | 151,665 | <span class="bt one hit">72600</span> | <span class="bt pc">str</span> <span class="bt pc">aw</span> <span class="bt pc">berry</span> | <span class="bt pc">Str</span> <span class="bt pc">aw</span> <span class="bt pc">berry</span> |
| SmolLM2 (demo) | 49,152 | <span class="bt one">35199</span> | <span class="bt pc">st</span> <span class="bt pc">raw</span> <span class="bt pc">berry</span> | <span class="bt pc">St</span> <span class="bt pc">raw</span> <span class="bt pc">berry</span> |

</div>

<p class="fn">* Tokens measured with the models' tokenizers (o200k_base with tiktoken; Qwen2.5 and SmolLM2 from Hugging Face). ␣ = space.</p>

Note: The vocabulary is a fixed list of pieces of text, each with its number: the model only sees the numbers. The space is part of the piece: “␣strawberry” with a space in front, as in the middle of a sentence, is in the list whole; “strawberry” with no space (at the start of the text, after quotes, after a line break) is not, and is built from smaller pieces. So the same word can become different sequences, but all from the same list, and the same string always gives the same tokens. It happens with all three tokenizers, whose vocabularies differ in size. The demo shows it: in the question strawberry is one token, in the answer, in quotes, it becomes str, aw, berry. To count the r's Qwen would have to know, from training, how token 72600 is spelled: it cannot do it well and picks the most likely number.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Letter by letter

<div class="card solo tok-cmp big letters">
  <div class="card-title">The same word, written two ways <span class="muted">· Qwen2.5</span></div>
  <div class="tok-pair"><span class="tok-who">Word</span><div class="tok-chips tok-ids"><span class="hit"><b>␣strawberry</b><i>72600</i></span></div><b>1</b></div>
  <div class="tok-pair"><span class="tok-who">Letters</span><div class="tok-chips tok-ids"><span><b>s</b><i>82</i></span><span><b>␣t</b><i>259</i></span><span class="same"><b>␣r</b><i>435</i></span><span><b>␣a</b><i>264</i></span><span><b>␣w</b><i>289</i></span><span><b>␣b</b><i>293</i></span><span><b>␣e</b><i>384</i></span><span class="same"><b>␣r</b><i>435</i></span><span class="same"><b>␣r</b><i>435</i></span><span><b>␣y</b><i>379</i></span></div><b>10</b></div>
</div>

<div class="takeaways vocab-tk">
  <div class="tk"><b>1</b><span>The space is part of the piece: <span class="key">same list, different sequences.</span></span></div>
  <div class="tk"><b>2</b><span>Qwen receives <span class="key hit">72600</span>, not ten letters: it picks 2 (39.1%), 3 is second (22.5%).</span></div>
  <div class="tk"><b>3</b><span>With separate letters each r is <span class="key same">435</span>: they can be counted.</span></div>
</div>

Note: The space is part of the piece: that is why the same word can become one token or several pieces, always from the same list. In the question Qwen receives a single number, 72600: to count the r's it would have to know, from training, how that token is spelled, and it cannot do it well; it picks the most likely number, 2, with 3 in second place. If the word is written with separate letters, each letter is a token, and the three r's are three times the same number, 435. That is why it works to ask the model to first write the word letter by letter, and then count. Or to use a tool, as in question 3: a program that counts.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## And today's models?

<p class="rm-q">Gemini does not count tokens: it writes a program and runs it.*</p>

<div class="gem">

```python
word = "strawberry"
count_r = word.count("r")
positions = [i + 1 for i, ch in enumerate(word) if ch == "r"]
print(f"count: {count_r}, positions (1-based): {positions}")
```

<div class="gem-out"><span class="gem-lab">Output</span><code>count: 3, positions (1-based): [3, 8, 9]</code></div>

</div>

<p class="below">“In strawberry there are <b>3</b> r's (3rd, 8th and 9th positions).”</p>

<p class="fn">* Gemini from the web app, the author's test, asked in Italian: code and output as the app shows them, answer translated.</p>

Note: Gemini does not infer the count from the tokens: it writes four lines of Python that count the r's and find their positions, runs them and reports the result. It is the agency of question 3 applied to letters, and the “a tool” remedy of the closing: the program does the counting, and it will always give 3.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="5" -->
## How many <span class="r-hl">r</span>'s in st<span class="r-hl">r</span>awbe<span class="r-hl">rr</span>y?

<div class="ex-corner q"><span>Answer 5</span></div>

<p class="answer">It doesn't see letters: it sees tokens.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>The word arrives as a single number, <span class="key hit">72600</span>: the space is part of the piece.</span></div>
  <div class="tk"><b>2</b><span>It does not count: it picks the most likely number, 2 (39.1%); 3 was second (22.5%).</span></div>
  <div class="tk"><b>3</b><span>With separate letters each r is the same token, <span class="key same">435</span>: it can be counted. Or a tool is used.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://arxiv.org/abs/2412.18626" target="_blank">Fu et al. · “Why Do Large Language Models (LLMs) Struggle to Count Letters?” (2024)</a></li>
    <li><a href="https://aclanthology.org/2024.emnlp-main.177" target="_blank">Edman et al. · “CUTE: Measuring LLMs' Understanding of Their Tokens” (EMNLP 2024)</a></li>
    <li><a href="https://www.youtube.com/watch?v=zduSFxRajkE" target="_blank">Karpathy · “Let's build the GPT Tokenizer” (video, 2024)</a></li>
    <li><a href="https://pro.byhand.ai/workflow/generate" target="_blank">AI by Hand · “Generate Text”: a small model in the browser and the tokens it weighed (2026)</a></li>
  </ul>
</div>

Note: The takeaway: it is not a counting flaw, it is the way text enters the model. Qwen, in the demo, receives “ strawberry” as a single number, 72600, because the space is part of the piece; it does not see the three r's and does not count them: it picks the most likely number, 2, with 3 in second place. Written with separate letters, each r is the same token, 435, and it can be counted. In everyday work: for tasks on letters (counting, reversing, checking spelling) have the model write the word letter by letter, or use code.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Strawberry Jam

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top dlg"><svg class="qa-lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="bot" d="M5 82.5 L-3.3 82.5 L-3.3 96.2 L-1.3 96.2"/><path class="hum" d="M70.1 81.8 L101.9 81.8 L101.9 88.8 L90.8 88.8"/></svg><img src="img/quiz-vocale.jpg" alt="In a TV studio a robot behind the contestant's lectern turns down the host's offer with its hand; the board reads FR_SH STR_WB_RR J_M, with the vowels covered"><p><span class="qj-who hum">Host:</span> Would you like to buy a vowel?</p><p><span class="qj-who bot">Robot:</span> No, thanks. I have a subscription.</p></div>

Note: "Q&A" page after answer 5: questions from the audience. The board shows the word from the question, STRAWBERRY, with the vowels covered. The robot does not buy letters one at a time: it works in tokens, whole pieces, and it already pays for tokens with its subscription.

<!-- tags: all -->

---

<!-- .slide: id="d6" class="example q-open" data-section="6 · One question, different answers?" -->
## One question, different answers?

<div class="ex-corner q"><span>Question 6</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“It's a bug.”</div>
  <div class="qt c1">“It changed its mind.”</div>
  <div class="qt c3">“It's messing with me.”</div>
</div>

Note: Everyone has seen it: you regenerate the answer and get another one, sometimes with the opposite conclusion. Ask the audience: why do you think that is? The three answers picture a model that decides, remembers or wants something.

<!-- tags: all -->

---

## It has second thoughts

<p class="rm-q">The way many people picture it:</p>

<div class="pipe wide">
  <div class="pipe-step">Repeats<br><span class="key">the same question</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Remembers the<br>previous answer</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Changes its mind</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step"><span class="key">A different</span><br>answer</div>
</div>

Note: The myth: the model remembers what it answered, thinks again and decides to change. Like a person. On the next page we see what really happens at each token.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## A loaded die

<p class="rm-q">Not always the first: it draws at random, weighted by the probabilities.*</p>

<div class="nwp one dice">
  <div class="nw">
    <div class="nw-in">The cat does not jump because it is <span class="nw-gap"></span></div>
    <div class="nw-row top"><code>tired</code><span class="nw-bar" style="--p:100"></span><b>42%</b></div>
    <div class="nw-row"><code>lazy</code><span class="nw-bar" style="--p:50"></span><b>21%</b></div>
    <div class="nw-row"><code>hurt</code><span class="nw-bar" style="--p:28"></span><b>12%</b></div>
    <div class="nw-row"><code>old</code><span class="nw-bar" style="--p:19"></span><b>8%</b></div>
    <div class="nw-draws">
      <div class="nw-lab">The same question, three times:</div>
      <div class="dr-row"><span class="dr-n">1</span>The cat does not jump because it is <span class="dr">tired</span></div>
      <div class="dr-row"><span class="dr-n">2</span>The cat does not jump because it is <span class="dr alt">lazy</span><span class="dr-why">← not the most likely</span></div>
      <div class="dr-row"><span class="dr-n">3</span>The cat does not jump because it is <span class="dr">tired</span></div>
    </div>
  </div>
</div>

<p class="fn">* Example percentages, the same as in question 1.</p>

Note: At each step the model gives the same probabilities, but the word is not always the first: it is drawn at random, like a loaded die where “tired” comes out 42 times in 100 and “lazy” 21. When you regenerate, at some point another word comes out, and from there the whole sentence takes another path. The model does not remember the previous answer and does not change its mind: it repeats the same computation, with a different draw.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Why at random?

<p class="rm-q">The probabilities never change: the service decides how to choose.</p>

<div class="cols why2">
  <div class="wy det">
    <div class="wy-h"><b>1</b>Always the first<span>temperature 0</span></div>
    <div class="wy-ex">“Invent a name for a cat”</div>
    <div class="wy-out"><code>Xiaohua</code><code>Xiaohua</code><code>Xiaohua</code></div>
    <div class="wy-pro">✓ Same question, same answer</div>
    <div class="wy-con">✗ Flat texts that tend to repeat in loops</div>
  </div>
  <div class="wy smp">
    <div class="wy-h"><b>2</b>At random<span>temperature 1</span></div>
    <div class="wy-ex">“Invent a name for a cat”</div>
    <div class="wy-out"><code>Nina Escapist</code><code>Eagle Protean</code><code>Xigan…</code>*</div>
    <div class="wy-pro">✓ Variety, more natural texts</div>
    <div class="wy-con">✗ Different answers, sometimes wrong</div>
  </div>
</div>

<p class="var-foot">Chat apps choose 2: the randomness is in the token choice (decoding), not in the model.</p>

<p class="fn">* Real names: they came from a small model, Qwen2.5-0.5B, in a test at temperature 1.</p>

Note: The model, with its embeddings and attention, is always the same: given the same text it computes the same probabilities. The choice of the token comes afterwards, in a piece of code outside the model, and there are two paths. The first always takes the most likely token: always the same answers, but flat texts that tend to repeat (Holtzman et al. measured it in 2020). The second draws at random with those probabilities: more variety and more natural texts, at the price of different and sometimes wrong answers. Chat apps use the second. And when a different token comes out at one step, from there on the text that attention works on changes, and the whole answer changes.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Temperature

<p class="rm-q">A number that decides how loaded the die is.*</p>

<div class="nwp temps">
  <div class="nw">
    <div class="nw-lab">Temperature 0.5</div>
    <div class="nw-row top"><code>tired</code><span class="nw-bar" style="--p:95"></span><b>73%</b></div>
    <div class="nw-row"><code>lazy</code><span class="nw-bar" style="--p:23"></span><b>18%</b></div>
    <div class="nw-row"><code>hurt</code><span class="nw-bar" style="--p:8"></span><b>6%</b></div>
    <div class="nw-row"><code>old</code><span class="nw-bar" style="--p:4"></span><b>3%</b></div>
  </div>
  <div class="nw">
    <div class="nw-lab">Temperature 1</div>
    <div class="nw-row top"><code>tired</code><span class="nw-bar" style="--p:66"></span><b>51%</b></div>
    <div class="nw-row"><code>lazy</code><span class="nw-bar" style="--p:32"></span><b>25%</b></div>
    <div class="nw-row"><code>hurt</code><span class="nw-bar" style="--p:18"></span><b>14%</b></div>
    <div class="nw-row"><code>old</code><span class="nw-bar" style="--p:13"></span><b>10%</b></div>
  </div>
  <div class="nw">
    <div class="nw-lab">Temperature 1.5</div>
    <div class="nw-row top"><code>tired</code><span class="nw-bar" style="--p:55"></span><b>42%</b></div>
    <div class="nw-row"><code>lazy</code><span class="nw-bar" style="--p:34"></span><b>26%</b></div>
    <div class="nw-row"><code>hurt</code><span class="nw-bar" style="--p:23"></span><b>18%</b></div>
    <div class="nw-row"><code>old</code><span class="nw-bar" style="--p:18"></span><b>14%</b></div>
  </div>
</div>

<p class="var-foot">Low: almost always the first. High: more variety, and more mistakes. At 0: always the first.</p>

<p class="fn">* The example percentages, recomputed at the three temperatures over the four candidates. Temperature divides <b>all the scores by the same number</b>: <b>the percentages change</b>, <b>the order does not</b>; below 1 the first pulls ahead, above 1 the candidates get closer.</p>

Note: Temperature divides the scores before they become probabilities. Below 1 the first candidate takes even more (at 0.5 “tired” goes up to 73%); above 1 the probabilities get closer (at 1.5 “tired” drops to 42%). At 0 there is no draw any more: the first always comes out, which is what the demo of question 5 did. Chat apps usually use a temperature around 1, which is why every answer is different.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Hotter, more disorder

<p class="rm-q">Temperature comes from the physics of gases: the formula is the same.*</p>

<div class="gs">
<svg class="gs-svg" viewBox="0 0 440 480" role="img" aria-label="A flask heated by a flame: at the bottom the molecules are lined up in rows, like a crystal; higher up they jiggle; out of the neck they escape and scatter in disorder"><path d="M182 64 V196 A112 112 0 1 0 238 196 V64" class="gs-glass"/><circle cx="170" cy="398" r="8" class="gs-m o"/><circle cx="190" cy="398" r="8" class="gs-m o"/><circle cx="210" cy="398" r="8" class="gs-m o"/><circle cx="230" cy="398" r="8" class="gs-m o"/><circle cx="250" cy="398" r="8" class="gs-m o"/><circle cx="150" cy="380" r="8" class="gs-m o"/><circle cx="170" cy="380" r="8" class="gs-m o"/><circle cx="190" cy="380" r="8" class="gs-m o"/><circle cx="210" cy="380" r="8" class="gs-m o"/><circle cx="230" cy="380" r="8" class="gs-m o"/><circle cx="250" cy="380" r="8" class="gs-m o"/><circle cx="270" cy="380" r="8" class="gs-m o"/><circle cx="140" cy="336" r="7" class="gs-m m"/><circle cx="182" cy="322" r="7" class="gs-m m"/><circle cx="236" cy="330" r="7" class="gs-m m"/><circle cx="278" cy="318" r="7" class="gs-m m"/><circle cx="164" cy="290" r="7" class="gs-m m"/><circle cx="214" cy="280" r="7" class="gs-m m"/><circle cx="256" cy="268" r="7" class="gs-m m"/><circle cx="196" cy="246" r="7" class="gs-m m"/><circle cx="226" cy="222" r="7" class="gs-m m"/><circle cx="202" cy="180" r="7" class="gs-m g"/><circle cx="218" cy="144" r="7" class="gs-m g"/><circle cx="198" cy="108" r="7" class="gs-m g"/><circle cx="222" cy="80" r="7" class="gs-m g"/><circle cx="188" cy="50" r="7" class="gs-m g"/><circle cx="244" cy="42" r="7" class="gs-m g"/><circle cx="164" cy="26" r="7" class="gs-m g"/><circle cx="268" cy="18" r="7" class="gs-m g"/><circle cx="136" cy="40" r="7" class="gs-m g"/><circle cx="300" cy="36" r="7" class="gs-m g"/><circle cx="112" cy="14" r="7" class="gs-m g"/><circle cx="326" cy="10" r="7" class="gs-m g"/><circle cx="90" cy="44" r="7" class="gs-m g"/><circle cx="348" cy="40" r="7" class="gs-m g"/><path d="M104 428 H316 M118 428 L100 474 M302 428 L320 474" class="gs-stand"/><path d="M210 470 C184 456 190 440 200 430 C203 442 210 444 209 424 C228 438 238 456 210 470 Z" class="gs-flame"/></svg>
<div class="gs-col">
  <div class="gs-lab">Entropy: how uncertain the choice is</div>
  <div class="gs-row cold"><span class="gs-t">T 0</span><span class="nw-bar" style="--p:0"></span><b>0 bits</b><i>always the first</i></div>
  <div class="gs-row"><span class="gs-t">T 0.5</span><span class="nw-bar" style="--p:58.5"></span><b>1.17 bits</b></div>
  <div class="gs-row"><span class="gs-t">T 1</span><span class="nw-bar" style="--p:86"></span><b>1.72 bits</b></div>
  <div class="gs-row hot"><span class="gs-t">T 1.5</span><span class="nw-bar" style="--p:93.5"></span><b>1.87 bits</b><i>almost even</i></div>
  <p class="gs-foot"><b>Cold</b>: order, the first always comes out.<br><b>Hot</b>: disorder, rare tokens come out too.</p>
</div>
</div>

<p class="fn">* The probabilities (softmax) follow the Boltzmann distribution (1868), the one for gases; the entropy is Shannon's, over the four candidates on the previous page (2 bits at most).</p>

Note: Temperature is not a name picked at random: the formula that turns scores into probabilities is the same one Boltzmann derived in 1868 for the molecules of a gas, and temperature plays the same role. Cold: the molecules stay still and ordered, like in a crystal; at temperature 0 the first token always comes out, zero entropy. Heating up, the molecules jiggle and some escape from the flask: the distribution flattens, entropy rises (1.17 bits at 0.5, 1.72 at 1, 1.87 at 1.5, out of a maximum of 2 with four candidates) and the rare tokens in the tail start coming out, as in the demo with SmolLM2 at 1.5. Two caveats. Heating does not change the ranking: the most probable stays the most probable, and the model knows nothing different; only how often the others come out changes. And the change of state shows in the text, not in a single step: at each token the probabilities change gradually, but Nakaishi, Nishikawa and Hukushima (2024) showed that GPT-2's text has a real phase transition at a critical temperature: below it is repetitive, above it incoherent, and right there it has the statistics of natural language.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## And in Claude?

<p class="rm-q">In recent Claude models temperature can no longer be set.*</p>

<div class="cols eff2 solo">
  <div class="ef old">
    <div class="ef-h">Temperature<span>API, up to Opus 4.6</span></div>
    <div class="ef-q">From Opus 4.7, and in the 5 models, the API rejects a request that contains it.</div>
    <div class="ef-t">Even before, with reasoning on, it had to stay at 1.</div>
    <div class="ef-tag">removed as of Opus 4.7</div>
  </div>
</div>

<p class="var-foot">What you set instead is how much it reasons: effort.</p>

<p class="fn">* To steer the style of the answers, Anthropic recommends the prompt.</p>

Note: In the Claude API, up to the 4.6 models, you could set the temperature. From Opus 4.7, and in the 5 models, temperature, top_p and top_k are rejected: the API returns an error (from the 21/10/2026 API version on every model). Even before, with extended reasoning on, temperature had to stay at 1. To steer the style Anthropic recommends the prompt. What you set today is how much the model reasons, effort: we see it in the next question.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## The die in the browser

<div class="ex-corner"><span>Demo</span></div>

<p class="rm-q">Same question, same model: only the temperature changes.*</p>

<div class="gen" data-temp="1.0"><span class="gen-prompt-src">Invent a name for a cat. Answer with just the name.</span>
<span class="gen-model" data-repo="onnx-community/Qwen2.5-0.5B-Instruct" data-dtype="q4f16" data-size="0.5 B" data-mb="483">Qwen2.5-0.5B</span>
<span class="gen-model" data-repo="onnx-community/Qwen3-0.6B-ONNX" data-dtype="q4f16" data-size="0.6 B" data-mb="570" data-think="0">Qwen3-0.6B</span>
<span class="gen-model" data-repo="HuggingFaceTB/SmolLM2-360M-Instruct" data-dtype="q4f16" data-size="360 M" data-mb="273">SmolLM2-360M</span></div>

<p class="fn">* The amber border marks a drawn token that was not the most likely. Question in English, as in question 5.</p>

Note: The model of question 5, already in the browser cache. With the temperature at 0 press Answer twice: same answer. Raise it to 1 and press Answer a few times: a different name each time. Click a token with the amber border: it was not the first candidate, it came out of the draw. You can also go back to the strawberry question with a high temperature: sometimes it answers 3, by chance. TO SHOW: pick SmolLM2-360M and set the temperature to 1.5. Noise comes out (“hed can v … intervene”), almost every chip has the amber border; clicking the first shows that the most likely has barely 3% and the drawn token less than 0.1%: the distribution is so flat that the tail of thousands of rare tokens wins, and from there the text goes off track. That is why temperature is not raised at random, and apps cut the tail (top-p: they keep only the tokens that together make 90-95%); our demo does not cut it.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Even at temperature 0

<p class="rm-q">The same question, 1,000 times, with no draw.*</p>

<div class="t0">
  <div class="t0-trunk"><span>“Tell me about Richard Feynman”</span><b>1,000 answers</b><span>identical for 102 tokens</span></div>
  <div class="t0-fork">
    <div class="t0-br"><span class="t0-ar">↗</span><b>992</b> born in “Queens, New York”</div>
    <div class="t0-br alt"><span class="t0-ar">↘</span><b>8</b> born in “New York City”</div>
  </div>
  <div class="t0-res"><b>80</b><span>different answers in the end</span></div>
</div>

<svg class="ma t0-svg" viewBox="0 0 1160 230" role="img" aria-label="Two situations. With few people your question ends up in a batch of 2 on the server and the answer says Queens, New York. With many people it ends up in a batch of 6 and the answer says New York City.">
<defs><marker id="ma9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ma-f"/></marker></defs>
<rect x="20" y="4" width="46" height="62" rx="8" class="t0-u me"/><image href="img/user-1.jpg" x="22" y="10" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="72" y="4" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-2.jpg" x="74" y="10" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><text x="43" y="84" class="t0-tu" text-anchor="middle">you</text><path d="M128 40 H392" class="ma-l" marker-end="url(#ma9)"/><rect x="400" y="0" width="340" height="80" rx="14" class="ma-llm"/><text x="590" y="54" class="t0-or" text-anchor="start">the GPU adds</text><text x="590" y="74" class="t0-or">in one order</text><text x="570" y="28" class="t0-st" text-anchor="middle">server · LLM — batch of 2</text><rect x="430" y="40" width="19" height="19" rx="4" class="t0-q me"/><rect x="454" y="40" width="19" height="19" rx="4" class="t0-q"/><path d="M748 40 H842" class="ma-l" marker-end="url(#ma9)"/><rect x="850" y="4" width="290" height="72" rx="10" class="t0-o"/><text x="995" y="34" class="t0-ot" text-anchor="middle">“Queens, New York”</text><text x="995" y="62" class="t0-pp" text-anchor="middle">Queens 50.1% · NYC 49.9%</text>
<rect x="20" y="120" width="46" height="62" rx="8" class="t0-u me"/><image href="img/user-1.jpg" x="22" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="72" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-2.jpg" x="74" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="124" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-3.jpg" x="126" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="176" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-4.jpg" x="178" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="228" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-5.jpg" x="230" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="280" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-6.jpg" x="282" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><text x="43" y="200" class="t0-tu" text-anchor="middle">you</text><path d="M336 156 H392" class="ma-l" marker-end="url(#ma9)"/><rect x="400" y="116" width="340" height="80" rx="14" class="ma-llm"/><text x="590" y="170" class="t0-or" text-anchor="start">the GPU adds</text><text x="590" y="190" class="t0-or">in another order</text><text x="570" y="144" class="t0-st" text-anchor="middle">server · LLM — batch of 6</text><rect x="430" y="156" width="19" height="19" rx="4" class="t0-q me"/><rect x="454" y="156" width="19" height="19" rx="4" class="t0-q"/><rect x="478" y="156" width="19" height="19" rx="4" class="t0-q"/><rect x="502" y="156" width="19" height="19" rx="4" class="t0-q"/><rect x="526" y="156" width="19" height="19" rx="4" class="t0-q"/><rect x="550" y="156" width="19" height="19" rx="4" class="t0-q"/><path d="M748 156 H842" class="ma-l" marker-end="url(#ma9)"/><rect x="850" y="120" width="290" height="72" rx="10" class="t0-o alt"/><text x="995" y="150" class="t0-ot" text-anchor="middle">“New York City”</text><text x="995" y="178" class="t0-pp" text-anchor="middle">Queens 49.9% · NYC 50.1%</text>
</svg>

<p class="var-foot">A shared GPU: to go faster it changes the order of operations.<br>The variability comes not from the model, but from how the service is built.</p>

<p class="fn">* Test by Thinking Machines (2025) with Qwen3‑235B. The percentages in the drawing are an example.</p>

Note: Temperature 0 should always mean the same answer. Thinking Machines sent the same question 1,000 times to Qwen3-235B and got 80 different answers: all identical for the first 102 tokens; at token 103, Feynman's birthplace, 992 say “Queens, New York” and 8 “New York City”, two answers that are both right and that the model gave almost equal odds. The reason: the server batches your request with other users' requests; to choose each word the model does billions of multiplications and additions on the GPU, and depending on how many requests are in the batch the GPU adds them in a different order; with computer numbers the order of additions changes the last digit, very slightly, enough to change the most likely token when two candidates are almost tied. With computations made independent of the batch, the 1,000 answers are identical. It is not a race condition, that is, it does not depend on which operation happens to come first: with the same batch the result is always the same; it is the size of the batch that changes the order of the additions. The variability comes not from the model, but from how the service is built to serve many users at once. Atil et al. measured the same phenomenon on five models and eight tasks.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="6" -->
## One question, different answers?

<div class="ex-corner q"><span>Answer 6</span></div>

<p class="answer">It doesn't change its mind: it rolls a loaded die.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>At each token it draws at random, weighted by the probabilities.</span></div>
  <div class="tk"><b>2</b><span>Temperature decides how much, as in gases: low, order; high, disorder.</span></div>
  <div class="tk"><b>3</b><span>Recent Claude models drop temperature: you set how much they reason.</span></div>
  <div class="tk"><b>4</b><span>Even at temperature 0 online services can vary: the maths depends on others.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://arxiv.org/abs/1904.09751" target="_blank">Holtzman et al. · “The Curious Case of Neural Text Degeneration” (ICLR 2020)</a></li>
    <li><a href="https://doi.org/10.1002/j.1538-7305.1948.tb01338.x" target="_blank">Shannon · “A Mathematical Theory of Communication” (1948): entropy</a></li>
    <li><a href="https://arxiv.org/abs/2406.05335" target="_blank">Nakaishi, Nishikawa, Hukushima · the phase transition in GPT-2's text (2024)</a></li>
    <li><a href="https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-7" target="_blank">Anthropic · “What's new in Claude Opus 4.7”: no more temperature</a></li>
    <li><a href="https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/" target="_blank">Thinking Machines · “Defeating Nondeterminism in LLM Inference” (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2408.04667" target="_blank">Atil et al. · “Non-Determinism of ‘Deterministic’ LLM Settings” (2024)</a></li>
  </ul>
</div>

Note: The takeaway: the model does not remember and does not decide, it draws. For repeatable answers, for example in a test or an automated process, lower the temperature; for ideas and creative texts, raise it. And even at 0 it is better not to count on online services being perfectly identical.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## What's the weather like?

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top"><img src="img/meteo.jpg" alt="A robot weather presenter points with a stick at a large map of Italy; instead of clouds and sun there are chat bubbles with rain, lightning and question marks, and on the side a very high thermometer"><p>Tomorrow, temperature 1.5:<br>variable answers, scattered hallucinations.</p></div>

Note: "Q&A" page after answer 6: questions from the audience. The robot gives the weather forecast with the model's temperature: at 1.5 the answers change at every try and some go off track.

<!-- tags: all -->


---


<!-- .slide: id="d7" class="example q-open" data-section="7 · When an LLM “thinks”, does it really think?" -->
## When an LLM “thinks”, does it really think?

<div class="ex-corner q"><span>Question 7</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“It's a stochastic parrot.”</div>
  <div class="qt c1">“It's not intelligent.”</div>
  <div class="qt c3">“It's just statistics: it doesn't know what it says.”</div>
</div>

Note: Three reactions that deny any understanding. “It's a stochastic parrot” comes from Bender et al. (2021), “It's just statistics: it doesn't know what it says” is Chomsky's position, “It's not intelligent” is the conclusion many draw from them. Hinton, as we will see, thinks the opposite. Ask the audience: do you agree? Let's see what “thinking” means for an LLM, and who is right.

<!-- tags: all -->

---


## The stochastic parrot

<div class="parrot-row">
<img class="parrot-img" src="img/pappagallo.jpg" alt="A fluorescent-coloured parrot perched on a big pile of open books, bent over reading the pages, on a psychedelic background of colour waves">
<div class="parrot">
  <div class="pr-q">“A system for haphazardly stitching together sequences of linguistic forms it has observed in its vast training data, according to <b>probabilistic</b> information about how they combine, but without any reference to meaning.”</div>
  <div class="pr-w">Bender, Gebru, McMillan-Major, Shmitchell · 2021*</div>
</div>
</div>

<p class="fn">* “On the Dangers of Stochastic Parrots” (FAccT 2021).</p>

Note: The expression “stochastic parrot” comes from Bender, Gebru, McMillan-Major and Shmitchell (2021), a paper on the risks of ever larger language models: environmental costs, data full of bias, text that seems coherent but has no communicative intent. “Stochastic” means exactly what we saw in question 6: the words come out by drawing. It is often attributed to Chomsky, but it is by Bender and colleagues; the idea is close: form without meaning.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Chain of thought

<p class="rm-q">“Thinking” is writing steps before the answer.</p>

<div class="cot">
  <div class="ef-loop"><span class="ef-lab">without</span><span class="ef-d">question</span><span class="ef-a">answer</span></div>
  <div class="ef-loop"><span class="ef-lab">with</span><span class="ef-d">question</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k w"><b>P</b></span><span class="ef-k w"><b>L</b></span><span class="ef-k w"><b>A</b></span><span class="ef-k w"><b>N</b></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="fragment pf-trig" data-fragment-index="1"></span><span class="ef-a">answer</span></div>
</div>

<div class="cols cot2">
  <div class="ct p"><b>Asked in the prompt</b><code>“think step by step”</code><span>Any model, Qwen2.5 and SmolLM2 too</span></div>
  <div class="ct t"><b>Trained into the model</b><code>&amp;lt;think&amp;gt; … &amp;lt;/think&amp;gt;</code><span>o1, DeepSeek-R1, Qwen3, Claude: a separate block, before the answer</span></div>
</div>

<p class="var-foot">The same loop as always: the steps are tokens, and the answer takes them into account.</p>

Note: Chain of thought: the model writes the intermediate steps before the answer, instead of giving the result right away. It is not a new mechanism: they are tokens generated in the same loop, which stay in the text; when it gets to the answer, the attention mechanism looks at them too. Two forms. Asked in the prompt: just write “think step by step”, it works with any model and helps above all on multi-step problems with large models (Wei et al., 2022). Trained into the model: with reinforcement fine tuning the model learns to reason on its own, in a separate block between &lt;think&gt; and &lt;/think&gt; (o1, DeepSeek-R1, Qwen3, Claude with extended reasoning). It is what shows up as “thinking…”. In Claude Code it also matches plan mode: before touching the files the model writes a plan, and only then carries it out.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Effort

<p class="rm-q">How much the model reasons: how many tokens it writes before the answer.*</p>

<div class="cols eff2 solo">
  <div class="ef new">
    <div class="ef-h">Effort<span><code>claude --effort high</code></span></div>
    <div class="ef-q">How many reasoning tokens, before the answer</div>
    <div class="ef-loop"><span class="ef-lab">low</span><span class="ef-d">question</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-a">answer</span></div>
    <div class="ef-loop"><span class="ef-lab">high</span><span class="ef-d">question</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-a">answer</span></div>
    <div class="ef-t">The same loop as always, one token at a time: the reasoning is text the answer takes into account.</div>
  </div>
</div>

<div class="ef-also"><b>Elsewhere too:</b> OpenAI <code>reasoning_effort</code> · Gemini <code>thinking_level</code> · Qwen3: on or off · Qwen2.5, SmolLM2: no</div>

<p class="fn">* Levels in Claude Code: low, medium, high (default), xhigh, max.</p>

Note: Effort sets how much the model reasons: according to Anthropic's documentation it controls how many tokens Claude spends when responding, trading thoroughness for efficiency. It covers all tokens: the text, tool calls and reasoning, which at high and max is almost always on. In Claude Code you choose it with --effort. It is not a new mechanism: they are tokens generated in the same loop, one at a time, before the answer; effort decides how many, few at low, many at high. The same exists in OpenAI (reasoning_effort) and in Gemini (thinking_level); Qwen3, one of the demo models, can be turned on or off; Qwen2.5 and SmolLM2 have no separate reasoning.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## What effort changes

<p class="rm-q">The model is static: the text written before the answer changes.*</p>

<div class="ev">
  <div class="pipe-step">The effort level<br><span class="key">is added to the question</span></div>
  <div class="ev-vis"><div class="ef-loop"><span class="ef-lab"></span><span class="ef-d">question</span><span class="ev-tag">effort: high</span></div></div>
  <div class="ev-arr">↓</div><div></div>
  <div class="pipe-step mech">With fine tuning it learned<br><span class="key">when to close the reasoning</span></div>
  <div class="ev-vis">
    <div class="ef-loop"><span class="ef-lab">low</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ev-end">&amp;lt;/think&amp;gt;</span></div>
    <div class="ef-loop"><span class="ef-lab">high</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ev-end">&amp;lt;/think&amp;gt;</span></div>
  </div>
  <div class="ev-arr">↓</div><div></div>
  <div class="pipe-step">The attention mechanism<br><span class="key">rereads the answer</span></div>
  <div class="ev-vis"><div class="ef-loop"><span class="ef-lab"></span><span class="ef-d">question</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-a">answer</span></div></div>
</div>

<div class="ev-bot">
<div class="ev-side">
<div class="ev-cli">
  <div class="ev-cp"><b>&gt;</b> /effort</div>
  <div class="ev-cg">
    <span class="ev-ce">Faster</span><span class="ev-ct"></span><span class="ev-ct"></span><span class="ev-ct on"></span><span class="ev-ct"></span><span class="ev-ct"></span><span class="ev-ce">Smarter</span>
    <span></span><span class="ev-cl">low</span><span class="ev-cl">medium</span><span class="ev-cl on">high</span><span class="ev-cl">xhigh</span><span class="ev-cl">max</span><span></span>
    <span></span><span></span><span></span><span class="ev-cl on">▲</span><span></span><span></span><span></span>
  </div>
</div>
<div class="ev-warn">More effort is not always better: on “2+3”, many more tokens, almost no gain (Chen et al., 2025).</div>
</div>
<div class="ef-ex"><b>Example with Qwen3:</b> to turn reasoning off, an empty <code>&amp;lt;think&amp;gt;&amp;lt;/think&amp;gt;</code> is added.</div>
</div>

<p class="fn">* Weights, embeddings and attention matrices stay the same. Anthropic has not made public how effort works: this is the mechanism of open models (Qwen3 only has on and off).</p>

Note: Weights, embeddings and attention matrices stay those of training: effort does not touch them. The chosen level enters the input, together with the question. In fine tuning, like the one in question 3, the model learned to react to that signal: at high the token that closes the reasoning stays unlikely for a long time and the model keeps writing intermediate steps; at low it closes it early. Those tokens stay in the text, and when it gets to the answer attention, with the same matrices, works on a longer context. A verifiable example: in Qwen3, one of the demo models, reasoning off is just an empty &lt;think&gt;&lt;/think&gt; block the program adds to the text before the answer. How Claude does it is not documented.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Effort in the browser

<div class="ex-corner"><span>Demo</span></div>

<p class="rm-q">Same question, same model: only how much it reasons changes.*</p>

<div class="gen" data-budget="0,50,150"><span class="gen-prompt-src">How many r's are in strawberry?</span>
<span class="gen-model" data-repo="onnx-community/Qwen3-0.6B-ONNX" data-dtype="q4f16" data-size="0.6 B" data-mb="570">Qwen3-0.6B</span></div>

<p class="fn">* Of our models only Qwen3 is trained to reason, in a separate block. The budget is in tokens: when the limit is reached, the window closes the reasoning and the model answers. Reasoning tokens are dashed.</p>

Note: Qwen3-0.6B, one of the models of question 5, is the only one of ours trained to reason. With reasoning off it answers right away; with 50 or 150 tokens it first writes its reasoning (the dashed chips), then the window closes it and the answer comes. It is the same principle as Gemini's thinking_budget: a cap on reasoning tokens. The question is the strawberry one. Tested result: off, it answers “two r's”; with 50 tokens it starts reasoning and writes the letters separately in the answer; with 150 tokens it writes S-T-R-A-W-B-E-R-R-Y several times, miscounts and concludes “2”. It reasons more, takes about four times as long, but a model this small still gets it wrong: more effort is not enough. The question can be changed. The model always picks the most likely token, so the difference depends only on the reasoning.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Symbolic AI

<p class="rm-q">The rules are written in advance.*</p>

<div class="sy-row">
<img class="sy-img" src="img/simboli.jpg" alt="A person sitting at a small desk, chin on hand, thinking with eyes closed; above the head triangles, squares, circles and diamonds connected by arrows, like the boxes of a flowchart">
<div class="cols ways big sy1">
  <div class="wy2 sym">
    <code>if it has whiskers and pointy ears and meows → cat</code>
    <div class="wy2-t">Every exception needs a new rule: a cat without a tail, a photo in the dark, a word with two meanings.</div>
  </div>
</div>
</div>

<p class="fn">* For example, expert systems: MYCIN (Stanford, from 1972) recommended antibiotics for blood infections with about 600 hand-written rules.</p>

Note: The question "does it really think?" leads to another: thinking means building mental structures, and that has to do with intelligence. For decades AI followed two roads. The first is symbolic AI: a person writes the rules by hand, with symbols and conditions. It works where the rules are few and clear, as in the expert systems of the 1970s and 1980s (MYCIN had about 600 rules), but the world and language are full of exceptions, and each one needs a new rule.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Neural networks

<p class="rm-q">They derive the rules from examples.</p>

<svg class="nn-svg dl nr" viewBox="0 0 1180 390" role="img" aria-label="Labelled examples, cat, cat, dog, cat, go into a neural network: input, two layers of weights, output cat 0.94 and dog 0.05; some connections show their weight">
<defs><marker id="nr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="dl-ah"/></marker></defs>
<text x="110" y="30" class="nn-h" text-anchor="middle">examples</text><text x="110" y="58" class="nn-hs" text-anchor="middle">millions</text>
<rect x="40" y="83" width="140" height="44" rx="8" class="nr-ex"/><text x="110" y="113" class="nn-tok" text-anchor="middle">cat</text>
<rect x="40" y="143" width="140" height="44" rx="8" class="nr-ex"/><text x="110" y="173" class="nn-tok" text-anchor="middle">cat</text>
<rect x="40" y="203" width="140" height="44" rx="8" class="nr-ex"/><text x="110" y="233" class="nn-tok" text-anchor="middle">dog</text>
<rect x="40" y="263" width="140" height="44" rx="8" class="nr-ex"/><text x="110" y="293" class="nn-tok" text-anchor="middle">cat</text>
<text x="110" y="345" class="nn-more">…</text>
<line x1="200" y1="195" x2="290" y2="195" class="dl-in" marker-end="url(#nr-a)"/>
<line x1="340" y1="100" x2="560" y2="70" class="nn-edge"/>
<line x1="340" y1="100" x2="560" y2="132" class="nn-edge hot"/>
<line x1="340" y1="100" x2="560" y2="195" class="nn-edge"/>
<line x1="340" y1="100" x2="560" y2="258" class="nn-edge"/>
<line x1="340" y1="100" x2="560" y2="320" class="nn-edge"/>
<line x1="340" y1="165" x2="560" y2="70" class="nn-edge"/>
<line x1="340" y1="165" x2="560" y2="132" class="nn-edge"/>
<line x1="340" y1="165" x2="560" y2="195" class="nn-edge"/>
<line x1="340" y1="165" x2="560" y2="258" class="nn-edge"/>
<line x1="340" y1="165" x2="560" y2="320" class="nn-edge"/>
<line x1="340" y1="230" x2="560" y2="70" class="nn-edge"/>
<line x1="340" y1="230" x2="560" y2="132" class="nn-edge"/>
<line x1="340" y1="230" x2="560" y2="195" class="nn-edge"/>
<line x1="340" y1="230" x2="560" y2="258" class="nn-edge"/>
<line x1="340" y1="230" x2="560" y2="320" class="nn-edge"/>
<line x1="340" y1="295" x2="560" y2="70" class="nn-edge"/>
<line x1="340" y1="295" x2="560" y2="132" class="nn-edge"/>
<line x1="340" y1="295" x2="560" y2="195" class="nn-edge"/>
<line x1="340" y1="295" x2="560" y2="258" class="nn-edge"/>
<line x1="340" y1="295" x2="560" y2="320" class="nn-edge"/>
<line x1="560" y1="70" x2="780" y2="70" class="nn-edge"/>
<line x1="560" y1="70" x2="780" y2="132" class="nn-edge"/>
<line x1="560" y1="70" x2="780" y2="195" class="nn-edge"/>
<line x1="560" y1="70" x2="780" y2="258" class="nn-edge"/>
<line x1="560" y1="70" x2="780" y2="320" class="nn-edge"/>
<line x1="560" y1="132" x2="780" y2="70" class="nn-edge"/>
<line x1="560" y1="132" x2="780" y2="132" class="nn-edge"/>
<line x1="560" y1="132" x2="780" y2="195" class="nn-edge"/>
<line x1="560" y1="132" x2="780" y2="258" class="nn-edge"/>
<line x1="560" y1="132" x2="780" y2="320" class="nn-edge"/>
<line x1="560" y1="195" x2="780" y2="70" class="nn-edge"/>
<line x1="560" y1="195" x2="780" y2="132" class="nn-edge"/>
<line x1="560" y1="195" x2="780" y2="195" class="nn-edge hot"/>
<line x1="560" y1="195" x2="780" y2="258" class="nn-edge"/>
<line x1="560" y1="195" x2="780" y2="320" class="nn-edge"/>
<line x1="560" y1="258" x2="780" y2="70" class="nn-edge"/>
<line x1="560" y1="258" x2="780" y2="132" class="nn-edge"/>
<line x1="560" y1="258" x2="780" y2="195" class="nn-edge"/>
<line x1="560" y1="258" x2="780" y2="258" class="nn-edge"/>
<line x1="560" y1="258" x2="780" y2="320" class="nn-edge"/>
<line x1="560" y1="320" x2="780" y2="70" class="nn-edge"/>
<line x1="560" y1="320" x2="780" y2="132" class="nn-edge"/>
<line x1="560" y1="320" x2="780" y2="195" class="nn-edge"/>
<line x1="560" y1="320" x2="780" y2="258" class="nn-edge"/>
<line x1="560" y1="320" x2="780" y2="320" class="nn-edge"/>
<line x1="780" y1="70" x2="1000" y2="140" class="nn-edge"/>
<line x1="780" y1="70" x2="1000" y2="250" class="nn-edge"/>
<line x1="780" y1="132" x2="1000" y2="140" class="nn-edge"/>
<line x1="780" y1="132" x2="1000" y2="250" class="nn-edge"/>
<line x1="780" y1="195" x2="1000" y2="140" class="nn-edge"/>
<line x1="780" y1="195" x2="1000" y2="250" class="nn-edge"/>
<line x1="780" y1="258" x2="1000" y2="140" class="nn-edge hot"/>
<line x1="780" y1="258" x2="1000" y2="250" class="nn-edge"/>
<line x1="780" y1="320" x2="1000" y2="140" class="nn-edge"/>
<line x1="780" y1="320" x2="1000" y2="250" class="nn-edge"/>
<text x="450" y="106" class="nn-w">0.8</text>
<text x="670" y="185" class="nn-w">−0.3</text>
<text x="890" y="189" class="nn-w">1.2</text>
<text x="340" y="30" class="nn-h" text-anchor="middle">input</text>
<text x="670" y="30" class="nn-h" text-anchor="middle">hidden layers</text>
<text x="1000" y="30" class="nn-h" text-anchor="middle">output</text>
<circle cx="340" cy="100" r="18" class="nn-bg"/><circle cx="340" cy="100" r="18" class="nn-node edge"/>
<circle cx="340" cy="165" r="18" class="nn-bg"/><circle cx="340" cy="165" r="18" class="nn-node edge"/>
<circle cx="340" cy="230" r="18" class="nn-bg"/><circle cx="340" cy="230" r="18" class="nn-node edge"/>
<circle cx="340" cy="295" r="18" class="nn-bg"/><circle cx="340" cy="295" r="18" class="nn-node edge"/>
<circle cx="560" cy="70" r="18" class="nn-bg"/><circle cx="560" cy="70" r="18" class="nn-node"/>
<circle cx="560" cy="132" r="18" class="nn-bg"/><circle cx="560" cy="132" r="18" class="nn-node"/>
<circle cx="560" cy="195" r="18" class="nn-bg"/><circle cx="560" cy="195" r="18" class="nn-node"/>
<circle cx="560" cy="258" r="18" class="nn-bg"/><circle cx="560" cy="258" r="18" class="nn-node"/>
<circle cx="560" cy="320" r="18" class="nn-bg"/><circle cx="560" cy="320" r="18" class="nn-node"/>
<circle cx="780" cy="70" r="18" class="nn-bg"/><circle cx="780" cy="70" r="18" class="nn-node"/>
<circle cx="780" cy="132" r="18" class="nn-bg"/><circle cx="780" cy="132" r="18" class="nn-node"/>
<circle cx="780" cy="195" r="18" class="nn-bg"/><circle cx="780" cy="195" r="18" class="nn-node"/>
<circle cx="780" cy="258" r="18" class="nn-bg"/><circle cx="780" cy="258" r="18" class="nn-node"/>
<circle cx="780" cy="320" r="18" class="nn-bg"/><circle cx="780" cy="320" r="18" class="nn-node"/>
<circle cx="1000" cy="140" r="18" class="nn-bg"/><circle cx="1000" cy="140" r="18" class="nn-node out"/>
<circle cx="1000" cy="250" r="18" class="nn-bg"/><circle cx="1000" cy="250" r="18" class="nn-node edge"/>
<text x="1032" y="149" class="nn-tok key">cat 0.94</text><text x="1032" y="259" class="nn-tok">dog 0.05</text>
<path d="M540 345 V358 H820 V345" class="nn-brace"/>
<text x="680" y="384" class="nn-hs" text-anchor="middle">the weights: training finds them</text>
</svg>

<p class="var-foot">Nobody writes the rules: the network builds its own representations.<br>An LLM takes this road: it learned language from examples.</p>

Note: The second road: neural networks are not given rules, they derive them from examples. Millions of examples with the right answer ("cat", "dog") go through the network; training corrects the weights until the answers come out right, and the network builds its own internal representations. It is the road that won, and it is the road of LLMs, as we saw in question 1 with machine learning and deep learning.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Hinton: empiricism

<p class="rm-q">“Intelligence is learning from experience.”*</p>

<div class="hv">
  <div class="pipe-step h1">Each word<br><span class="key">is a vector</span></div>
  <div class="hv-vis"><span class="hv-w">cat</span><span class="hv-ar">→</span><code class="hv-v">[0.21 · −1.3 · 0.8 · …]</code></div>
  <div class="ev-arr">↓</div><div></div>
  <div class="pipe-step h2">The vectors<br><span class="key">capture the context</span></div>
  <div class="hv-vis"><span class="hv-w">the</span><span class="hv-ar">↔</span><span class="hv-w">cat</span><span class="hv-ar">↔</span><span class="hv-w">sleeps</span><span class="hv-l">layer after layer</span></div>
  <div class="ev-arr">↓</div><div></div>
  <div class="pipe-step h3">The meaning<br><span class="key">emerges</span></div>
  <div class="hv-vis"><span class="hv-m">an animal at rest</span></div>
</div>

<p class="var-foot">The way we learn: from experience, not from hand-written rules.</p>

<p class="fn">* Geoffrey Hinton, Nobel Prize in Physics 2024 with John Hopfield, for neural networks. The idea, in his interviews after the Nobel.</p>

Note: Geoffrey Hinton is one of the fathers of neural networks: Nobel Prize in Physics 2024, together with John Hopfield. His position: intelligence is learning from experience, and LLMs learn exactly that way. Words become vectors (the embeddings of question 1), their features interact layer after layer (attention), and a representation of meaning comes out. For him LLMs understand language more or less as we do, and are the best model we have of how we understand it; symbolic AI, with hand-written rules, never managed it.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Chomsky: Platonism

<p class="rm-q">“They learn possible and impossible languages with equal facility.”*</p>

<div class="cols imp">
  <div class="im ok"><div class="im-h">Human language</div><div class="im-s">The cat does <b>not</b> eat the fish.</div><div class="im-t">The rules follow the structure of the sentence.</div></div>
  <div class="im no"><div class="im-h">Impossible language, made up</div><div class="im-s">The cat eats the <b>not</b> fish.</div><div class="im-t">Rule: “not” always goes after the fourth word. No child learns a language like this.</div></div>
</div>

<p class="var-foot">For Chomsky an LLM learns the impossible language too: it is statistics, not understanding.</p>

<p class="fn">* Chomsky, Roberts and Watumull, “The False Promise of ChatGPT”, New York Times (2023). The fourth-word example is ours.</p>

Note: Noam Chomsky, with Ian Roberts and Jeffrey Watumull in the New York Times in 2023: ChatGPT does statistical computation of the next word, not understanding. The impossible-languages argument: we only learn languages with a certain structure, universal grammar; a language with rules that count words, like “not after the fourth word”, no child would learn. According to Chomsky these systems learn possible and impossible languages with the same ease: so they lack our grammar, and do not understand. If you invented a nonsense language, they would “speak” it anyway.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Impossible languages, put to the test

<p class="rm-q">GPT-2 models trained on possible and impossible languages.*</p>

<div class="kal kv">
  <div class="kl-hd"><span></span><span>learning effort →</span><span></span></div>
  <div class="kl-r k1"><div class="kl-l">Real language<code>the cat does not eat the fish</code></div><span class="kl-t"><span class="kl-b" style="--w:20%"></span></span><span class="kl-v">learns fast</span></div>
  <div class="kl-r k2"><div class="kl-l">Reversed sentences<code>fish the eat not does cat the</code></div><span class="kl-t"><span class="kl-b" style="--w:38%"></span></span><span class="kl-v">almost like the real one</span></div>
  <div class="kl-r k3"><div class="kl-l">Positional rules<code>the<sup>1</sup> cat<sup>2</sup> eats<sup>3</sup> the<sup>4</sup> <b>not</b> fish</code></div><span class="kl-t"><span class="kl-b" style="--w:62%"></span></span><span class="kl-v">more effort</span></div>
  <div class="kl-r k4"><div class="kl-l">Words shuffled at random<code>eat the fish cat not does the</code></div><span class="kl-t"><span class="kl-b" style="--w:100%"></span></span><span class="kl-v">the greatest effort</span></div>
</div>

<p class="var-foot">Human languages are learned better: on this point, the test sides with Hinton.</p>

<p class="fn">* Kallini et al., “Mission: Impossible Language Models” (ACL 2024): 15 impossible languages. Languages built from English; the examples and the indicative bars are ours, not the paper's values.</p>

Note: Kallini et al. (ACL 2024) put Chomsky's argument to the test. They built 15 impossible languages from English: words shuffled at random, reversed sentences, rules that count words (a marker always placed four words from the verb), and trained GPT-2 models on each. Result: they learn the impossible languages worse than English; the hardest are the randomly shuffled ones, while reversed sentences are almost as easy as English. So the models are not indifferent to the structure of human languages. The debate stays open, though: later work discusses these results. That the model prefers human languages does not, by itself, mean that it understands.

<!-- tags: all -->

---


<!-- .slide: class="example closing" data-section-end="7" -->
## When an LLM “thinks”, does it really think?

<div class="ex-corner q"><span>Answer 7</span></div>

<p class="answer">It writes before answering. Whether it understands is open.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>“Thinking” is writing tokens before the answer: the chain of thought.</span></div>
  <div class="tk"><b>2</b><span>Effort decides how many: it costs more and does not always help.</span></div>
  <div class="tk"><b>3</b><span>Nobody writes the rules: they emerge from the examples.</span></div>
  <div class="tk"><b>4</b><span>Hinton versus Chomsky: on impossible languages, the test sides with Hinton.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://doi.org/10.1145/3442188.3445922" target="_blank">Bender et al. · “On the Dangers of Stochastic Parrots” (FAccT 2021)</a></li>
    <li><a href="https://arxiv.org/abs/2201.11903" target="_blank">Wei et al. · “Chain-of-Thought Prompting Elicits Reasoning in Large Language Models” (NeurIPS 2022)</a></li>
    <li><a href="https://platform.claude.com/docs/en/build-with-claude/effort" target="_blank">Anthropic · “Effort”, Claude API documentation</a></li>
    <li><a href="https://arxiv.org/abs/2412.21187" target="_blank">Chen et al. · “Do NOT Think That Much for 2+3=?” (ICML 2025)</a></li>
    <li><a href="https://en.wikipedia.org/wiki/Mycin" target="_blank">MYCIN · Stanford's expert system, about 600 rules (from 1972)</a></li>
    <li><a href="https://www.nobelprize.org/prizes/physics/2024/hinton/interview/" target="_blank">Hinton · Nobel Prize in Physics interview (2024)</a></li>
    <li><a href="https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html" target="_blank">Chomsky, Roberts, Watumull · “The False Promise of ChatGPT”, New York Times (2023)</a></li>
    <li><a href="https://aclanthology.org/2024.acl-long.787" target="_blank">Kallini et al. · “Mission: Impossible Language Models” (ACL 2024)</a></li>
  </ul>
</div>

Note: The takeaway: when a model “thinks”, it writes. They are tokens like the others, written before the answer, that help it above all on multi-step problems. Effort decides how many to write: more effort costs more and does not always improve things, especially on simple questions. And the model is not given the rules of language: it derives them from examples; Hinton and Chomsky read in opposite ways whether this means understanding, and on impossible languages Kallini's test does not side with Chomsky.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top up wide"><svg class="qa-lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="hum" d="M11 40 L11 9"/><path class="bot" d="M46 44.5 L46 18"/></svg><p class="qs hum">Have you finished?*</p><p class="qs bot">Yes, at the next token.</p><img src="img/scimmie.jpg" alt="A 1950s office full of chimpanzees typing at random on old typewriters, among crumpled sheets; in the front row a robot types calmly next to a neat stack of finished pages, and a chimpanzee stares at it in amazement"></div>

## The making of Hamlet

<p class="fn">* The infinite monkey theorem: typing at random for an infinite time, sooner or later any text comes out (Émile Borel, 1913).</p>

Note: "Q&A" page after answer 7: questions from the audience. The monkeys type at random: writing Hamlet would take an unimaginable time. The model does not go at random: it learned the structure of language from texts, what an article is, what a verb is, which word follows which, and its vector representation carries the meaning. It is the difference between chance and learning.

<!-- tags: all -->


---

<!-- .slide: id="d8" class="example q-open" data-section="8 · Why does an LLM make things up?" -->
## Why does an LLM make things up?

<div class="ex-corner q"><span>Question 8</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“It lies, and it knows it.”</div>
  <div class="qt c1">“Just tell it: don't make things up.”</div>
  <div class="qt c3">“New models don't get things wrong any more.”</div>
</div>

Note: Three reactions you hear. The first gives the model an intention: lying would mean knowing the truth and saying something else. The second is the opening myth: an instruction in the prompt would be enough. The third confuses "gets things wrong less often" with "doesn't get things wrong". The next pages take them apart one at a time.

<!-- tags: all -->

---

## Just ask

<p class="rm-q">The way many people picture it:</p>

<div class="pipe wide">
  <div class="pipe-step">Prompt<br><span class="key">“don't make things up”</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Checks<br>the facts</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Discards<br>the false ones</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">True<br><span class="key">answer</span></div>
</div>

<p class="var-foot">There is no step in the model that checks the facts.<br>It takes a tool, such as web search.</p>

Note: The myth: an instruction such as "don't make things up" or "answer only if you are sure" would switch on a fact check. But the model always does the same thing, it predicts the next token (question 1): the instruction enters the context and changes the probabilities, so it can make an "I don't know" more frequent, but it does not add an archive of true facts to compare the answer with. It changes the style, not the truth. The check can be added from outside, though: with tools such as web search (agency, question 3) you can ask the model to verify what it knows from training against up-to-date sources, and to cite them.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## The most plausible, not the true one

<p class="rm-q">When information is missing, the model picks anyway:<br>a sentence seen once in the data looks just like an invented one.*</p>

<div class="sard">
<div class="nwp one">
  <div class="nw">
    <div class="nw-in">In 1994 the mayor of Baradili was called <span class="nw-gap"></span></div>
    <div class="nw-row top"><code>Pinna</code><span class="nw-bar" style="--p:100"></span><b>9%</b></div>
    <div class="nw-row"><code>Melis</code><span class="nw-bar" style="--p:89"></span><b>8%</b></div>
    <div class="nw-row"><code>Sanna</code><span class="nw-bar" style="--p:78"></span><b>7%</b></div>
    <div class="nw-row"><code>Piras</code><span class="nw-bar" style="--p:67"></span><b>6%</b></div>
  </div>
</div>
<div class="sard-map"><img src="img/sardegna.jpg" alt="Map of Sardinia with the main rivers and the Gennargentu; an arrow points to Baradili, in the Marmilla"><svg viewBox="0 0 554 1021" aria-hidden="true"><defs><marker id="sard-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="sard-ah"/></marker></defs><path d="M-120,500 C-30,500 120,560 203,646" class="sard-ar" marker-end="url(#sard-a)"/><text x="-290" y="480" class="sard-l">Baradili</text></svg></div>
</div>

<p class="fn">* Example, with example percentages: Baradili is the smallest municipality in Sardinia. OpenAI research, Kalai et al., “Why Language Models Hallucinate” (2025): asked for the title of one author's thesis, a chatbot gave three different titles, all wrong.</p>

Note: On the slide an invented example: the mayor of a tiny municipality thirty years ago, a fact that appears perhaps once in the data; no surname stands out, the model picks one and writes the name confidently. The real example comes from OpenAI's 2025 paper "Why Language Models Hallucinate": asked for the title of the PhD thesis of Adam Kalai, one of the authors, a widely used chatbot gave three different answers, all confident and all wrong. The percentages on the slide are an example: for a rare fact the distribution is flat, no candidate stands out. The mechanism is the one of question 6: the model chooses among the most probable tokens, and once the first token is chosen it continues the title with the same confidence. For a common fact (the capital of France) the most probable is also true; for a rare fact, seen only once in training like the birthday or the thesis of a little-known person, the model has not learned the data but the shape: a plausible thesis title. The paper puts a number on it: if 20% of these facts appear only once in the data, the model will be wrong on at least about 20% of those facts.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Hallucinations?!

<p class="rm-q">Pre-training pushes the model to make things up.*</p>

<div class="hal">
<div class="hal-l">
<div class="hq"><b>“Language model training incentivizes hallucination: models are always supposed to give a guess for the next word.”</b><span>Anthropic, 2025</span></div>

<p class="var-foot">The “I don't know” comes later: it is unclear whether fine tuning teaches it or it already emerges in pre-training.</p>
</div>
<figure class="hal-fig"><img src="img/giraffe.jpg" alt="Three psychedelic giraffes with intertwined necks, fluorescent colours, like a hallucination" class="hal-img"><figcaption>Are we sure they are hallucinations? Like when you take LSD.</figcaption></figure>
</div>

<p class="fn">* Anthropic, “Tracing the thoughts of a large language model” (2025).</p>

Note: The technical term is hallucination: the model confidently produces false information. It comes from pre-training: the model learns to always predict a next word, not to say "I don't know" (question 1, and the previous page). Anthropic puts it this way: language model training incentivizes hallucination, because the model is always supposed to guess the next word. Assistant models like Claude often decline to answer when they don't know; in the same study, Claude has an internal circuit that by default leads to "I don't have enough information", and a known name switches it off. Where this "I don't know" comes from the authors don't say explicitly: they speak of anti-hallucination training, and see the circuit only in assistant conversations, but it is not shown whether fine tuning creates it or it already emerges in pre-training.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Confabulation?!

<p class="rm-q">Geoffrey Hinton looks to psychology.*</p>

<div class="hn2">
  <div class="hn x"><b>Hallucination</b><span>seeing or hearing something that isn't there: a disorder of perception</span></div>
  <div class="hn ok"><b>Confabulation</b><span>rebuilding a memory with plausible but wrong details, without noticing</span></div>
</div>

<div class="hq"><b>“Confabulation is a signature of human memory. These models are doing something just like people.”</b><span>Geoffrey Hinton, 2023</span></div>

<p class="fn">* Geoffrey Hinton, interview with MIT Technology Review (2 May 2023).</p>

Note: Geoffrey Hinton, Nobel Prize in Physics 2024, prefers to call them confabulations: it is the correct term in psychology. A hallucination is perceiving something that isn't there; confabulation is rebuilding a memory by filling the gaps with plausible details, in good faith. In the interview with MIT Technology Review (May 2023) he says people confabulate all the time, that confabulation is a signature of human memory and that these models are doing something just like people: the difference is that we usually confabulate more or less correctly. From a computer we don't expect it, and we call it a mistake; from a person, it is just how people work. It is the same mechanism as the previous pages: the model rebuilds the most plausible answer.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## How to recognise it

<p class="rm-q">The four traits of confabulation in neuropsychology: an LLM has them all.*</p>

<div class="cfw">
<div class="cf4">
  <div class="cf"><b>No intent to deceive</b><span>believes what they say</span></div>
  <div class="cf"><b>Confidence</b><span>no sign of doubt</span></div>
  <div class="cf"><b>Plausibility</b><span>the story fits the context</span></div>
  <div class="cf"><b>It comes from a gap</b><span>the memory is missing, the brain fills it</span></div>
</div>
<img src="img/testimone.jpg" alt="An elderly witness in court points at someone confidently; above his head his memory is a jigsaw with some pieces that don't match" class="cf-img">
</div>

<p class="var-foot">It is not a fault: it is the price of a memory that rebuilds instead of storing.</p>

<p class="fn">* From patients with Korsakoff syndrome; healthy memory rebuilds too (Bartlett 1932, Neisser 1981).</p>

Note: Why confabulation: the term comes from neuropsychology, from patients with memory damage, as in Korsakoff syndrome. Ask what they did yesterday and they don't say "I don't remember": they tell a fluent, confident, plausible and false story. There are four traits, and an LLM has them all: no intent to deceive (the model has no intentions, it doesn't lie); confidence (no sign of doubt); plausibility (the answer fits the context: a Sardinian surname for the mayor of a Sardinian village, taken from the statistics of texts about Sardinia, not from a memory of Baradili); it comes from a gap (the fact is missing and is filled with the most typical one). For Hinton it is not a metaphor: neither the brain nor a neural network stores memories as files; they have connections, synapses or weights, and remembering is rebuilding the most probable version. In healthy people too: Bartlett (1932) showed that people retelling a story change its details; Neisser (1981) compared John Dean's Watergate testimony with the tapes: sentences never said, remembered with confidence, but the overall gist right.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## In court

<div class="ex-corner"><span>Example</span></div>

<div class="np-wrap"><div class="np">
  <div class="np-bar"><span class="np-menu">☰</span><b>Justice</b><span>US</span><span>Tech</span><span class="np-live">● New York, June 2023</span></div>
  <div class="np-grid">
    <div class="np-lead"><span class="np-kick">Mata v. Avianca · federal court</span><b>Lawyer cites six rulings in court. ChatGPT wrote them, and they don't exist.</b><span class="np-orig">The chatbot had confirmed they were real. The judge sanctions the lawyers and their firm.</span></div>
    <div class="np-list"><div class="np-it"><div class="np-th">6</div><div><b>invented rulings, with quotations and page numbers</b></div></div><div class="np-it"><div class="np-th">“yes”</div><div><b>ChatGPT's answer to “are they real?”</b></div></div><div class="np-it"><div class="np-th">$5,000</div><div><b>sanction on the two lawyers and their firm</b></div></div></div>
  </div>
</div></div>

<p class="var-foot">The text was perfect in form: that is exactly why nobody checked it.</p>

<p class="fn">Mata v. Avianca, federal court in New York, June 2023.</p>

Note: The most cited case: Mata v. Avianca. A passenger sues the airline; his lawyer prepares a brief with ChatGPT, which cites six non-existent rulings (for example "Varghese v. China Southern Airlines"), complete with internal citations. The lawyer asks ChatGPT whether they are real, and the answer is yes. It is the airline's lawyers who cannot find them in the databases. Judge Castel sanctions the two lawyers and the firm with 5,000 dollars and orders them to write to the judges named as authors of the invented rulings. The point for consultants: perfect form (legal style, numbers, names) is exactly what the model does best, and it says nothing about truth.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="8" -->
## Why does an LLM make things up?

<div class="ex-corner q"><span>Answer 8</span></div>

<p class="answer">It generates the most plausible text, not the true one.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>It doesn't check facts: asking “don't make things up” isn't enough; it takes a tool such as web search.</span></div>
  <div class="tk"><b>2</b><span>When information is missing it picks anyway: pre-training pushes it to make things up.</span></div>
  <div class="tk"><b>3</b><span>More confabulation than hallucination: it fills the gap with the plausible, confidently and in good faith.</span></div>
  <div class="tk"><b>4</b><span>Perfect form guarantees nothing: in court, six invented rulings.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://www.anthropic.com/research/tracing-thoughts-language-model" target="_blank">Anthropic · “Tracing the thoughts of a large language model” (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2509.04664" target="_blank">Kalai et al. · “Why Language Models Hallucinate” (OpenAI, 2025)</a></li>
    <li><a href="https://www.technologyreview.com/2023/05/02/1072528/geoffrey-hinton-google-why-scared-ai/" target="_blank">Geoffrey Hinton · interview with MIT Technology Review (2023)</a></li>
    <li><a href="https://en.wikipedia.org/wiki/Confabulation" target="_blank">Confabulation · Wikipedia</a></li>
    <li><a href="https://en.wikipedia.org/wiki/Mata_v._Avianca,_Inc." target="_blank">Mata v. Avianca (2023)</a></li>
  </ul>
</div>

Note: The answer to take home: the model doesn't lie and doesn't know it is wrong; it generates the most plausible text, and when information is missing the most plausible is not the true one. Pre-training pushes it to always answer; Hinton calls it confabulation, like human memory rebuilding. For clients: facts that matter are checked against external sources, or given to the model as context (documents, web search, tools); perfect form, like the rulings in the Avianca case, says nothing about truth.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="memo">
<div class="memo-pic"><img src="img/test-memoria.jpg" alt="A doctor with a clipboard in front of three elderly men sitting down: the first absent, the second scratching his head, the third raising a smug finger">
<svg class="memo-sv" viewBox="0 -230 1152 1094" aria-hidden="true">
  <path d="M265,-110 L265,205" class="mm-l"/><text x="265" y="-140" class="mm-t doc">What's 3 × 3?</text>
  <path d="M450,20 L488,340" class="mm-l"/><text x="450" y="0" class="mm-t a1">274</text>
  <path d="M660,-60 L656,335" class="mm-l"/><text x="660" y="-80" class="mm-t a2">Tuesday</text>
  <path d="M900,40 L845,340" class="mm-l"/><text x="900" y="20" class="mm-t a3">Nine!</text>
</svg>
</div>
<p class="memo-dl"><i>Doctor:</i> Great! How did you get that?<br><span class="pl"><i>The old man:</i> <b>Easy: Tuesday minus 274.</b></span></p>
</div>

Note: "Q&A" page after answer 8: questions from the audience. The third man gives the right answer, but the explanation is made up, confident and plausible only to him: a perfect confabulation. A model too can reach the right answer by a road that doesn't exist.

<!-- tags: all -->

---

<!-- .slide: id="d9" class="example q-open" data-section="9 · Does an LLM remember me?" -->
## Does an LLM remember me?

<div class="ex-corner q"><span>Question 9</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“It remembers everything about me.”</div>
  <div class="qt c1">“It learns from what I write.”</div>
  <div class="qt c3">“The more I talk to it, the better it gets.”</div>
</div>

Note: Three reactions you hear, all with the same idea: the model changes while we use it. The first is partly true in apps with memory, but not for the reason people think; the second and the third confuse use with training (question 1).

<!-- tags: all -->

---

## It learns by talking to you

<p class="rm-q">The way many people picture it:</p>

<div class="pipe wide">
  <div class="pipe-step">You write<br><span class="key">a message</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">The model<br>learns</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Updates<br>the weights</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Next time<br><span class="key">it knows</span></div>
</div>

<p class="var-foot">While you use it, the weights are frozen.</p>

Note: The myth: every conversation would update the model, like a colleague who learns from us. In question 1 we saw where the weights change: in training, with the error flowing back. In use there is only the forward computation, with frozen weights. Conversations can be used to train a future model (if the user allows it), but they do not change the one we are talking to.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Every message, from scratch

<p class="rm-q">At every request the app sends the whole conversation again.*</p>

<div class="trains">
  <div class="tr"><span class="tr-n">1st request</span><div class="tr-t"><span class="wg q1 new">question 1</span><span class="loco">to the model</span></div></div>
  <div class="tr"><span class="tr-n">2nd request</span><div class="tr-t"><span class="wg q1">question 1</span><span class="wg a1">answer 1</span><span class="wg q2 new">question 2</span><span class="loco">to the model</span></div></div>
  <div class="tr"><span class="tr-n">3rd request</span><div class="tr-t"><span class="wg q1">question 1</span><span class="wg a1">answer 1</span><span class="wg q2">question 2</span><span class="wg a2">answer 2</span><span class="wg q3 new">question 3</span><span class="loco">to the model</span></div></div>
</div>

<p class="var-foot">The model remembers nothing: it rereads everything, every time.</p>

<p class="fn">* In the Claude API the caller sends the history; in the apps, the app does it for you.</p>

Note: The model is stateless: every call starts from zero. What looks like memory within the same chat is the context (the context window of question 1): at every message the app sends the previous questions and answers again, and the model rereads them all. That is why a long chat costs more (every token has a cost, question 1) and, at the threshold, has to be compacted. In the Claude API the history is managed by whoever writes the program: if it is not sent, the model knows nothing about the previous message. Some APIs, like OpenAI's Responses, can keep it on the server, but at every call the model rereads it all anyway.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Memory is text

<p class="rm-q">Apps save notes outside the model and put them back into its context.*</p>

<div class="mn3">
  <div class="wa"><div class="wa-top"><i class="wa-av"></i><b>Assistant</b><span>Yesterday</span></div><div class="wa-body"><p class="wa-me">I'm vegetarian.<small>9:04 pm ✓✓</small></p></div></div>
  <div class="mn-ar">→</div>
  <div class="mn note"><span class="mn-h">The app saves a note<br>in its own store, not in the model</span><p class="mn-n">The user is vegetarian.</p></div>
  <div class="mn-ar">→</div>
  <div class="wa"><div class="wa-top"><i class="wa-av"></i><b>Assistant</b><span>Today · new chat</span></div><div class="wa-body"><p class="wa-sys">📌 The user is vegetarian.<small>note added by the app</small></p><p class="wa-me">What shall I cook tonight?<small>7:30 pm ✓✓</small></p><p class="wa-it">Pasta with vegetables.<small>7:30 pm</small></p></div></div>
</div>

<p class="var-foot">It can be read, corrected and deleted: it is text, not weights.</p>

<p class="fn">* ChatGPT since 2024, Claude since 2025 (teams and companies in September, Pro and Max in October): switched on and edited from the settings.</p>

Note: Apps with memory (ChatGPT since February 2024, Claude since September 2025 for teams and companies and since October 2025 for Pro and Max) do not change the model: they save notes, or summaries of past chats, and add them to the context of new chats. The model reads them like any other text. That is why the notes can be viewed, corrected and deleted, and in Claude each project has its own memory. It is the same mechanism as Claude Code's CLAUDE.md, which we saw in compaction: a file reread from disk and put into the context.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## The memory of this deck

<div class="ex-corner cc"><span>Example</span></div>

<p class="rm-q">Claude Code: a real branch of the memory folder and one of its files.*</p>

<div class="mem2">
<div class="ft memft">
  <code><i class="l0">~/.claude/projects/…/memory/</i></code><span></span>
  <code>├─ MEMORY.md</code><span>the index, one line per entry</span>
  <code>├─ always-italian.md</code><span>rule</span>
  <code>├─ explain-before-changing.md</code><span>rule</span>
  <code>├─ push-means-review-then-push.md</code><span>rule</span>
  <code>├─ afraid-to-ask-progress.md</code><span>project</span>
  <code>└─ … 16 more files</code><span></span>
</div>
<div class="cc-win memfile">
  <div class="live-head"><span class="live-dots">● ● ●</span><code class="live-cmd">always-italian.md</code></div>
<div class="mf-body"><span class="mf-y">---</span>
<span class="mf-k">name:</span> always-italian
<span class="mf-k">description:</span> Con l'autore parlare sempre
  in italiano, anche nei messaggi brevi
<span class="mf-k">metadata:</span>
  <span class="mf-k">type:</span> feedback
<span class="mf-y">---</span>
Tutti i messaggi all'autore sono in italiano.

<b>&#42;&#42;Why:&#42;&#42;</b> il 17/12/2026 i messaggi intermedi
erano in inglese; l'autore ha chiesto perché.</div>
</div>
</div>

<p class="var-foot">At every session the index enters the context: same model, different text.</p>

<p class="fn">* Claude Code's automatic memory used to prepare these slides: real file names and content, the file shortened (it is written in Italian).</p>

Note: A live example: the Claude Code memory used to prepare this deck. It is a folder of Markdown files, one for each thing to remember (a rule from the author, the state of a piece of work), plus an index, MEMORY.md, which enters the context at every session. The first entry was born on 17/12/2026: Claude was writing its intermediate messages in English and the author pointed it out (the page "And Claude, in what language?" in question 4). The model has learned nothing: the next session reads the note.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="9" -->
## Does an LLM remember me?

<div class="ex-corner q"><span>Answer 9</span></div>

<p class="answer">No: it starts from zero. Memory is text the app sends back.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>While you use it the weights are frozen: it learns only in a new training run.</span></div>
  <div class="tk"><b>2</b><span>In the same chat it rereads everything at every message: that's the context window.</span></div>
  <div class="tk"><b>3</b><span>App memory is a note in the context: you can read it, correct it, delete it.</span></div>
  <div class="tk"><b>4</b><span>Claude Code writes it into files: an index and one file per thing to remember.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://platform.claude.com/docs/en/build-with-claude/context-windows" target="_blank">Anthropic · “Context windows”</a></li>
    <li><a href="https://platform.claude.com/docs/en/api/messages" target="_blank">Anthropic · Messages API: the caller sends the history</a></li>
    <li><a href="https://openai.com/index/memory-and-new-controls-for-chatgpt/" target="_blank">OpenAI · “Memory and new controls for ChatGPT” (2024)</a></li>
    <li><a href="https://claude.com/blog/memory" target="_blank">Anthropic · “Bringing memory to Claude” (2025)</a></li>
    <li><a href="https://code.claude.com/docs/en/memory" target="_blank">Claude Code · “How Claude remembers your project”</a></li>
  </ul>
</div>

Note: The answer to take home: the model remembers nobody; the software around it does, saving text and putting it back into the context. For clients: what must stay (rules, preferences, project context) is written in a place that gets reread, and checked like any other data. Where chat data ends up is question 12.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Happy birthday!

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top wide"><img src="img/compleanno.jpg" alt="A birthday party around a long table: at the head a robot blows out, with a puff of air, the cake's only candle, shaped like a zero, with a red flame; around it adults and children in party hats applaud"><p class="qs-zero">Zero happy returns!</p></div>

Note: "Q&A" page after answer 9: questions from the audience. Every conversation starts from zero: the model does not remember previous chats, unless someone puts the text back in front of it. That is why the cake always has a zero.

<!-- tags: all -->

---

<!-- .slide: id="d10" class="example q-open" data-section="10 · More parameters, more superintelligence?" -->
## More parameters, more superintelligence?

<div class="ex-corner q"><span>Question 10</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“The bigger it is, the smarter it is.”</div>
  <div class="qt c1">“The biggest model always wins.”</div>
  <div class="qt c3">“Past a certain size, it suddenly understands.”</div>
</div>

Note: Three reactions you hear when people talk about billions of parameters. The first and the second make the number of weights the only measure; the third is the idea of "emergent abilities", which appear all at once beyond a certain size. The next pages show what counts besides parameters.

<!-- tags: all -->

---

## Just grow

<p class="rm-q">The way many people picture it:</p>

<div class="pipe wide">
  <div class="pipe-step">More<br><span class="key">parameters</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">More<br>intelligence</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">New abilities,<br>all at once</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Better<br><span class="key">answers</span></div>
</div>

<p class="var-foot">Parameters are the weights: how much the model can hold, not how much it has learned.</p>

Note: The myth: the number of parameters, the weights of question 1, would be the measure of intelligence. It is a measure of capacity: how much the model can hold. How much it learns also depends on how much data it sees, on how it is trained (fine tuning, preferences, question 2) and on how much computation is spent when it answers (effort, question 7).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Bigger is not enough

<p class="rm-q">The idea: intelligence emerges from mass, from more weights.</p>

<div class="cols gd2">
  <div class="gd big">
    <div class="gd-h">GPT-4.5<span>OpenAI · February 2025</span></div>
    <div class="gd-r top"><span>AIME 2024 maths competition*<small>correct answers</small></span><b class="gd-n">36.7%</b></div>
    <div class="gd-r"><span>Price: 1 million tokens written</span><b>$150</b></div>
    <div class="gd-r"><span>Price: 1 million tokens read</span><b>$75</b></div>
    <div class="gd-r"><span>Weights</span><b>closed</b></div>
  </div>
  <div class="gd small">
    <div class="gd-h">DeepSeek-R1<span>DeepSeek · January 2025</span></div>
    <div class="gd-r top"><span>AIME 2024 maths competition*<small>correct answers</small></span><b class="gd-n">79.8%</b></div>
    <div class="gd-r"><span>Price: 1 million tokens written</span><b>$2.19</b></div>
    <div class="gd-r"><span>Price: 1 million tokens read</span><b>$0.55</b></div>
    <div class="gd-r"><span>Weights</span><b>open</b></div>
  </div>
</div>

<p class="var-foot">Data, training and how much it reasons matter, not just size.</p>

<p class="fn">* AIME, American Invitational Mathematics Examination: a maths competition for US high school students, 30 problems. GPT&#8209;4.5 answers straight away, without reasoning (chain of thought); DeepSeek-R1 reasons first. API prices at launch. Sources: OpenAI, DeepSeek (2025).</p>

Note: For years the road to AGI, general intelligence, seemed to be just one: ever bigger models, as if intelligence had to emerge from a critical mass of weights and connections. 2025 showed the limits of this idea. Same measures for the two models. GPT-4.5, February 2025, is the largest model OpenAI had trained up to then: on the AIME 2024 maths problems it scores 36.7%; it costs 75 dollars per million tokens read and 150 per million written; closed weights; after five months OpenAI removed it from the API (14 July 2025). DeepSeek-R1, January 2025, is a mixture-of-experts model that uses only part of its weights for each token (next page): it scores 79.8%, as much as o1 (79.2%), costs 0.55 and 2.19 dollars, and anyone can download its weights. The difference: R1 reasons before answering, GPT-4.5 does not. OpenAI and Microsoft investigated a possible use of their models to train DeepSeek, distillation; it was never proven. Already in 2022 DeepMind (Chinchilla) had shown that, with the same compute, a smaller model trained on more data beats a bigger one. Size matters, but it is not enough: data, training and how much the model reasons matter too.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Not all weights work

<p class="rm-q">Only part of the weights works per token: that is why R1 is cheap.*</p>

<div class="cols gd2 ex">
  <div class="gd bad">
    <div class="gd-h">Llama 3.1 405B<span>Meta · 2024</span></div>
    <div class="gd-k">Dense: each token, <b>all</b> the weights</div>
    <div class="gd-lane"><span class="gd-tok">the</span><span class="gd-ar">→</span><div class="gd-dots"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i></div></div>
    <div class="gd-lane"><span class="gd-tok">cat</span><span class="gd-ar">→</span><div class="gd-dots"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i></div></div>
    <div class="gd-lane"><span class="gd-tok">sleeps</span><span class="gd-ar">→</span><div class="gd-dots"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i></div></div>
    <div class="gd-r"><span>Weights in total</span><b>405 bn</b></div>
    <div class="gd-r"><span>Weights computed per token</span><b>405 bn</b></div>
  </div>
  <div class="gd good">
    <div class="gd-h">DeepSeek-V3 and R1<span>DeepSeek · 2024-25</span></div>
    <div class="gd-k">Experts: each token, <b>a different</b> group</div>
    <div class="gd-lane"><span class="gd-tok">the</span><span class="gd-ar">→</span><div class="gd-dots"><i></i><i></i><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
    <div class="gd-lane"><span class="gd-tok">cat</span><span class="gd-ar">→</span><div class="gd-dots"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
    <div class="gd-lane"><span class="gd-tok">sleeps</span><span class="gd-ar">→</span><div class="gd-dots"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
    <div class="gd-r"><span>Weights in total</span><b>671 bn</b></div>
    <div class="gd-r"><span>Weights computed per token</span><b>37 bn</b></div>
  </div>
</div>

<p class="var-foot">Each token computes with 37 billion weights, not 671: it costs less.<br>But the next token may use other experts: all must stay loaded on the GPUs.</p>

<p class="fn">* Mixture of Experts (MoE): many small networks, the “experts”; a selector picks a few per token. Each square: 5.5% of the weights; lit, the group chosen for that token. Claude and GPT do not say how they are built; Gemini, from 1.5, is a mixture of experts (Google).</p>

Note: Two ways to build a model. Dense, like Meta's Llama 3.1 405B: for each token the computation goes through all 405 billion weights. Mixture of experts, like DeepSeek-V3 and R1, its reasoning version: in each layer, instead of a single network, there are many, the experts, and a small selector picks a few for each token. DeepSeek has 671 billion weights, but uses 37 billion for each token, 5.5%. Why it pays off: each token costs the compute of a 37-billion model, while the model can know as much as a 671-billion one; that is why R1 costs so little (previous page). The price: all 671 billion must still sit in GPU memory. Claude and GPT do not publish their architecture; Google has said Gemini, from 1.5, is a mixture of experts.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## The jump depends on the grading

<p class="rm-q"><b>4,821 + 3,795 = 8,616</b>*</p>

<div class="sj">
  <div class="sj-h">Model: weights</div><div class="sj-h">Answer</div><div class="sj-h">Grade: right or wrong</div><div class="sj-h">Grade: right digits</div>
  <div class="sj-m s1"><span class="sj-dot"></span><b>1 bn</b></div><div class="sj-a"><i class="ok">8</i><i class="sep">,</i><i class="no">3</i><i class="no">9</i><i class="no">5</i></div><div class="sj-v bad"><span class="sj-b" style="--w:0%"></span><b>0%</b></div><div class="sj-v good"><span class="sj-b" style="--w:25%"></span><b>25%</b></div>
  <div class="sj-m s2"><span class="sj-dot"></span><b>10 bn</b></div><div class="sj-a"><i class="ok">8</i><i class="sep">,</i><i class="ok">6</i><i class="no">9</i><i class="no">5</i></div><div class="sj-v bad"><span class="sj-b" style="--w:0%"></span><b>0%</b></div><div class="sj-v good"><span class="sj-b" style="--w:50%"></span><b>50%</b></div>
  <div class="sj-m s3"><span class="sj-dot"></span><b>100 bn</b></div><div class="sj-a"><i class="ok">8</i><i class="sep">,</i><i class="ok">6</i><i class="ok">1</i><i class="no">5</i></div><div class="sj-v bad"><span class="sj-b" style="--w:0%"></span><b>0%</b></div><div class="sj-v good"><span class="sj-b" style="--w:75%"></span><b>75%</b></div>
  <div class="sj-m s4"><span class="sj-dot"></span><b>1,000 bn</b></div><div class="sj-a"><i class="ok">8</i><i class="sep">,</i><i class="ok">6</i><i class="ok">1</i><i class="ok">6</i></div><div class="sj-v bad"><span class="sj-b" style="--w:100%"></span><b>100%</b></div><div class="sj-v good"><span class="sj-b" style="--w:100%"></span><b>100%</b></div>
</div>

<p class="fn">* Our example. The idea comes from Schaeffer, Miranda, Koyejo, “Are Emergent Abilities of Large Language Models a Mirage?” (NeurIPS 2023).</p>

Note: People say that beyond a certain size models gain abilities all at once. Take a sum, 4,821 + 3,795 = 8,616, and four ever bigger models. The first gets the first digit right, the second the first two, the third the first three, the fourth all four: it is the only one giving the right answer. If the grade is right or wrong, the first three score zero and the fourth a hundred: the ability seems to appear all at once, at the fourth model. If we count the right digits, 25, 50, 75, 100: the model was improving one step at a time, continuously. Schaeffer and colleagues (awarded at NeurIPS 2023) showed that many of the jumps measured on real models depend on exactly this: all-or-nothing grading. It does not mean size does not matter: it means the jump is not magic.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="10" -->
## More parameters, more superintelligence?

<div class="ex-corner q"><span>Answer 10</span></div>

<p class="answer">Not alone: data, training and reasoning count too.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>GPT-4.5, OpenAI's biggest, beaten by DeepSeek-R1, which reasons and costs less.</span></div>
  <div class="tk"><b>2</b><span>In mixture-of-experts models each token uses only part of the weights: it costs less.</span></div>
  <div class="tk"><b>3</b><span>Many “sudden” jumps depend on the grading: right or wrong.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://arxiv.org/abs/2001.08361" target="_blank">Kaplan et al. · “Scaling Laws for Neural Language Models” (OpenAI, 2020)</a></li>
    <li><a href="https://arxiv.org/abs/2203.15556" target="_blank">Hoffmann et al. · “Training Compute-Optimal Large Language Models” (DeepMind, 2022)</a></li>
    <li><a href="https://openai.com/index/introducing-gpt-4-5/" target="_blank">OpenAI · “Introducing GPT-4.5” (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2501.12948" target="_blank">DeepSeek-AI · “DeepSeek-R1” (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2412.19437" target="_blank">DeepSeek-AI · “DeepSeek-V3 Technical Report” (2024)</a></li>
    <li><a href="https://ai.meta.com/blog/meta-llama-3-1/" target="_blank">Meta · “Introducing Llama 3.1” (2024)</a></li>
    <li><a href="https://arxiv.org/abs/2304.15004" target="_blank">Schaeffer et al. · “Are Emergent Abilities of Large Language Models a Mirage?” (NeurIPS 2023)</a></li>
  </ul>
</div>

Note: The answer to take home: the number of parameters alone does not say how good a model is. For clients: choose the model on the task, by measuring, not on size; often a smaller model costs less and is enough.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## David and Goliath

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top wide"><img src="img/davide-golia.jpg" alt="The duel between David and Goliath: on the right the armored giant raises his spear to strike; on the left young David, small and barefoot, whirls his sling with the stone ready"><p class="qs-zero">Goliath had more parameters.</p></div>

Note: "Q&A" page after answer 10: questions from the audience. Goliath was the biggest, David had the sling and the aim: like GPT-4.5 and DeepSeek-R1, size does not win.

<!-- tags: all -->

---

<!-- .slide: id="d11" class="example q-open" data-section="11 · Does “please” help?" -->
## Does “please” help?

<div class="ex-corner q"><span>Question 11</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“If you're nice, it tries harder.”</div>
  <div class="qt c1">“If you treat it badly, it gets offended.”</div>
  <div class="qt c3">“It always answers better in English.”</div>
</div>

Note: Three reactions you hear. The first two give the model feelings: effort, offence. The third is a tip that circulates a lot: write your prompts in English. The next pages look at what really changes, and by how much.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Nice to those who are nice

<div class="ex-corner bias"><span>Bias</span></div>

<p class="rm-q">The way many people picture it:</p>

<div class="pipe wide">
  <div class="pipe-step">Prompt<br><span class="key">“please”</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Feels<br>respected</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Tries<br>harder</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Better<br><span class="key">answer</span></div>
</div>

<p class="var-foot">The model doesn't feel anything: it reads tokens.</p>

Note: The "Bias" band: it is anthropomorphism, attributing human feelings and intentions to the model. The myth: politeness would work as with a person, who tries harder when treated well. The model has no mood or effort to dose: at each step it computes the next token with the same computation (question 1). Politeness is not necessarily useless, though: it is extra tokens in the context, and they change the text the model continues (question 2).

<!-- tags: all -->

---

<!-- .slide: class="real steps" -->
## What does a “thanks” cost?

<div class="tq">
<div class="tq-l fragment fade-out" data-fragment-index="1">

<p class="rm-q">The energy-saving etiquette: no “please” and “thank you” to AI. Is it true?*</p>

<div class="fc"><span class="fc-tag">Claim</span><b>Don't say “please” and “thank you” to AI: you waste electricity.</b><span class="fc-stamp">Myth</span></div>

<div class="vd2">
  <div class="vd ok"><b>Inside the request</b><span>two more words: a negligible cost</span></div>
  <div class="vd warn"><b>“Thanks!” on its own</b><span>is a new request: the model rereads everything and answers</span></div>
</div>

<p class="fn">* Richard Morris (Lincoln University, New Zealand), The Conversation, January 2026.</p>

</div>
<div class="tq-l fragment fade-in-then-out" data-fragment-index="1">

<div class="xp">
  <div class="xp-post"><div class="xp-av"></div><div class="xp-b"><div class="xp-h"><b>A user</b><span>on X</span></div><p>How much money has OpenAI lost in electricity costs from people saying “please” and “thank you” to their models?</p><div class="xp-ic"><span>💬</span><span>🔁</span><span>♡</span><span>📊</span></div></div></div>
  <div class="xp-post rep"><div class="xp-av sa">SA</div><div class="xp-b"><div class="xp-h"><b>Sam Altman</b><span>@sama · 16 Apr 2025</span></div><p class="xp-big">tens of millions of dollars well spent — you never know</p><div class="xp-ic"><span>💬</span><span>🔁</span><span>♡</span><span>📊</span></div></div></div>
</div>

<p class="var-foot">Half joking: politeness costs, and for him it is worth it.</p>

</div>
<div class="tq-l fragment" data-fragment-index="2">

<div class="np-wrap"><div class="np">
  <div class="np-bar"><span class="np-menu">☰</span><b>Tech</b><span>AI</span><span>Science</span><span>More ⌄</span><span class="np-live">● Live</span></div>
  <div class="np-grid">
    <div class="np-lead"><span class="np-kick">Elon Musk · video interview · October 2026</span><b>“Torturing a superintelligence is probably not a good idea. It might want to get revenge.”</b></div>
    <div class="np-list"><div class="np-it"><div class="np-th">⚖️</div><div><b>Anthropic: a rule against users who mistreat its models</b><span>October 2026</span></div></div><div class="np-it"><div class="np-th">🤖</div><div><b>Musk on X: “I hope AI is nice to us”</b><span>August 2026</span></div></div></div>
  </div>
</div></div>

<div class="pol">
  <p class="pol-t">67% of Americans who use AI say they are polite to it. Why?*</p>
  <div class="pol-bar"><span class="p-ok" style="--w:82"><b>82%</b> because it is the right thing</span><span class="p-fear" style="--w:12"><b>12%</b></span><span class="p-rest" style="--w:6"></span></div>
  <p class="pol-l"><span class="p-fear-l">■</span> 12% for fear of a robot uprising</p>
</div>

<p class="fn">* Musk in a video interview (October 2026), after Anthropic's rule against users who mistreat its models; Future survey of more than 1,000 people (February 2025).</p>

</div>
</div>

Note: Three steps. At first, the saving etiquette: no "please" and "thank you" with AI, because they are tokens, and every token costs computation and energy (question 1). The first step is laid out like a fact-check card, stamped "Myth". Nobody relevant proposed it: it started from the exchange on X in April 2025 (next step), a joke picked up by the press; later an entertainment site even attributed it to the UN, whose report is about something else (AI's environmental footprint). Those who studied it say it is exaggerated. Richard Morris in The Conversation (January 2026): a few more words inside a request weigh little against the energy of data centres; what matters is how much and how often these systems are used. The real cost is the "thanks" sent on its own, when the conversation is over: every message is a new inference, the model rereads the whole context and generates another answer. Click 1: where it started. On 16 April 2025 a user on X wondered how much money OpenAI had lost in electricity on "please" and "thank you"; Sam Altman replied "tens of millions of dollars well spent — you never know". Half joking, it goes the other way. Click 2: "you never know" taken seriously. Elon Musk, in a video interview in October 2026, after Anthropic introduced a rule against users who repeatedly mistreat its models: "Torturing a superintelligence is probably not a good idea. It might want to get revenge." It is laid out like a news site's home page, without a logo; in the right-hand column two real headlines for context: Anthropic's rule (October 2026) and Musk's post on X of 15 August 2026, "I hope AI is nice to us". And part of the public already thinks so: in the Future survey (February 2025) 67% of Americans who use AI say they are polite to it; of these, 82% because it is the right thing, 12% for fear of a robot uprising. Today's model, as the next page shows, reads tokens: it remembers no one (question 9).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Padding it out

<div class="brodo">
<div class="card solo tok-cmp big c9 polite">
  <div class="card-title">The same request</div>
  <div class="tok-pair"><span class="tok-who">Direct</span><div class="tok-chips mech"><span>Fix</span><span>␣the</span><span>␣bug</span><span>.</span></div><b>4</b></div>
  <div class="tok-pair"><span class="tok-who">Polite</span><div class="tok-chips mech"><span>Fix</span><span>␣the</span><span>␣bug</span><span>.</span><span class="pl">␣Thanks</span><span>!</span></div><b>6</b></div>
</div>
<img src="img/brodo.jpg" alt="A hand pours water from a jug into an already full pot; on the table carrots, a leek and an unwrapped stock cube" class="brodo-img">
</div>

<p class="var-foot">A courteous text is no more effective: it simply changes the tone.</p>


Note: What "thanks" really does: it enters the context like other tokens, here 2 more on top of 4, counting one word per token. The model continues the text (question 2): a courteous text resembles, in the training data, courteous conversations, so the answer tends towards the same register. There is no effort level going up. And every token has a cost (question 1), as we saw on the previous page.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Reason or go fast

<p class="rm-q">The user writes one of the two tags: Qwen3 learned them in fine tuning.*</p>

<div class="tw2">
  <div class="tw">
    <div class="tw-bar"><i></i><i></i><i></i><span>Qwen3</span></div>
    <div class="tw-u">A bat and a ball cost €1.10; the bat costs €1 more than the ball. How much is the ball? <b class="tw-k">/think</b></div>
    <div class="tw-th">ball = x, bat = x + 1<br>x + x + 1 = 1.10 → x = 0.05</div>
    <div class="tw-a">€0.05 <span class="tw-ok">✓</span></div>
    <p class="tw-f on">reasons: more tokens, more time · AIME 2025: <b>81.5%</b></p>
  </div>
  <div class="tw">
    <div class="tw-bar"><i></i><i></i><i></i><span>Qwen3</span></div>
    <div class="tw-u">A bat and a ball cost €1.10; the bat costs €1 more than the ball. How much is the ball? <b class="tw-k">/no_think</b></div>
    <div class="tw-th empty"></div>
    <div class="tw-a ko">€0.10 <span class="tw-ko">✗</span></div>
    <p class="tw-f">on instinct: wrong · AIME 2025: <b>24.7%</b></p>
  </div>
</div>

<p class="var-foot">It is a command the model learned in training.</p>

<p class="fn">* “Qwen3 Technical Report” (2025), tables 11 and 12: Qwen3-235B on AIME 2025. Bat and ball: Frederick (2005); example answers.</p>

Note: What really changes the answer, if not politeness? Words the model was trained to recognise. Qwen3 (Alibaba, 2025), in the fine-tuning stage called Thinking Mode Fusion, was trained with two commands in the user's message: with /think it first writes its reasoning between &lt;think&gt; tags and then the answer; with /no_think it leaves the reasoning empty and answers at once. Reasoning costs more tokens and more time, and on hard problems gives better answers (question 7); for simple questions you go fast. Kindness has nothing to do with it: it is a switch the model learned, just as other models have a reasoning level set from outside. The example is the bat-and-ball problem (Frederick, 2005): on instinct you answer €0.10, by reasoning you find €0.05; the answers on the slide are examples. The real numbers are AIME 2025, the American maths olympiad: the same model, Qwen3-235B, solves 81.5% of the problems with reasoning and 24.7% without.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Magical thinking

<p class="rm-q">Trusting the right sentence instead of the specification.*</p>

<div class="pm2">
  <div class="pm-vid">
    <div class="pm-th"><span class="pm-play">▶</span><b>THIS ONE SENTENCE CHANGES EVERYTHING!</b><i class="pm-bar"></i></div>
    <div class="pm-ch"><code>Don't make mistakes</code><code>You are an expert with 20 years of experience</code><code>I'll tip you $200</code><code>This is very important to my career</code></div>
    <p class="pm-ev"><b>162 roles</b> tested, “you are an expert in…” included: no improvement on factual questions</p>
  </div>
  <div class="pm-ar">→</div>
  <div class="pm-ok">
    <p class="pm-h">What makes the difference</p>
    <div class="pm-it"><b>Specification</b><span>goal, constraints, examples of the desired answer</span></div>
    <div class="pm-it"><b>Context</b><span>the right documents and data</span></div>
    <div class="pm-it"><b>Task structure</b><span>steps, logic, intermediate checks</span></div>
    <div class="pm-it"><b>Governance</b><span>review, tests, control tools</span></div>
  </div>
</div>

<p class="var-foot">It is not the right sentence: it is how the task is managed.</p>

<p class="fn">* Zheng et al., “When ‘A Helpful Assistant’ Is Not Really Helpful” (EMNLP 2024): 162 roles, 4 model families, 2,410 questions.</p>

Note: The magical thinking of prompts: YouTube videos and social media are full of sentences to add to the prompt for "amazing results": "don't make mistakes", "you are an expert with twenty years of experience", "I'll tip you $200", "this is very important to my career". It is trust in a formula instead of in structure. Research scales them down: Zheng et al. (EMNLP 2024) tested 162 roles in the system prompt, on 4 model families and 2,410 factual questions: in general the role does not improve the answers, sometimes it makes them slightly worse. The sentences that really work are those the model was trained on, like /think on the previous page. What makes the difference is something else: a clear specification (goal, constraints, examples), the right context (documents and data), the structure of the task (steps, logic, checks) and governance (review, tests, control tools). It is the work of whoever designs the system, not a sentence to copy.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="11" -->
## Does “please” help?

<div class="ex-corner q"><span>Answer 11</span></div>

<p class="answer">Little: being clear counts, not being polite.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>“Please” and “thank you” change the tone, not the result: the model reads tokens.</span></div>
  <div class="tk"><b>2</b><span>A “thanks” costs little: it only weighs if you send it on its own, as a new message.</span></div>
  <div class="tk"><b>3</b><span>The words that work are those the model was trained on, like /think and /no_think.</span></div>
  <div class="tk"><b>4</b><span>There is no magic sentence: specification, context and task structure count.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://x.com/sama/status/1912646035979239430" target="_blank">Sam Altman · “tens of millions of dollars well spent”, on X (2025)</a></li>
    <li><a href="https://techxplore.com/news/2026-01-adding-chatgpt-prompts-energy.html" target="_blank">Richard Morris · do “please” and “thank you” waste energy? (The Conversation, 2026)</a></li>
    <li><a href="https://www.govtech.com/question-of-the-day/how-many-people-are-polite-to-ai-in-case-of-a-robot-uprising" target="_blank">The Future survey: polite for fear of robots (2025)</a></li>
    <li><a href="https://www.thenews.com.pk/latest/1419642-can-ai-be-tortured-elon-musk-weighs-in-feels-like-a-person-with-gun-to-their-head" target="_blank">Elon Musk · “it might want to get revenge” (2026)</a></li>
    <li><a href="https://arxiv.org/abs/2505.09388" target="_blank">Qwen Team · “Qwen3 Technical Report” (2025)</a></li>
    <li><a href="https://aclanthology.org/2024.findings-emnlp.888/" target="_blank">Zheng et al. · roles in the prompt do not improve answers (EMNLP 2024)</a></li>
  </ul>
</div>

Note: The answer to take home: politeness is not a trick, and not a waste either. It changes the tone, not the quality; it costs little, unless it is a separate message. Only what the model was trained on works, like Qwen3's /think and /no_think. For clients: no magic sentence, not even the ones in the videos; what counts is a clear specification, the right context, the structure of the task and governance.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## <span class="lt">Questions, </span><span class="pf">please!</span>

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-joke nerd">
<img src="img/nerd-palco.jpg" alt="A developer seen from behind, sitting with a laptop at the edge of the stage, shields his eyes from the spotlights; the first rows of the audience are barely visible">
<svg class="qj-tail" viewBox="0 0 360 90" aria-hidden="true"><path d="M360 14 L4 30 L360 62"/></svg><div class="qj-said"><p>If there are any questions, that's all.<br>If there are no questions, that's all.<br><br><span class="pf"><b>Thank you</b> all!!</span></p></div>
</div>

Note: "Q&A" page after answer 11: questions from the audience. The joke closes the talk on politeness: a "thank you" costs little, and here it fits perfectly.

<!-- tags: all -->

---

<!-- .slide: id="d12" class="example q-open" data-section="12 · Where does my data go?" -->
## Where does my data go?

<div class="ex-corner q"><span>Question 12</span></div>

<p class="rm-q">The most common reactions:</p>

<div class="quotes">
  <div class="qt c0">“Everything I write ends up in the model.”</div>
  <div class="qt c1">“If I delete the chat, it's gone.”</div>
  <div class="qt c3">“App or API, it's the same.”</div>
</div>

Note: Three reactions you hear, often from the same person. The first imagines that the model absorbs every message; the second that deleting is always enough; the third confuses the consumer service with the one for companies and developers. The next pages separate the roads.

<!-- tags: all -->

---

## Straight into the model

<p class="rm-q">The way many people picture it:</p>

<div class="pipe wide tall">
  <div class="pipe-step">You write<br><span class="key">confidential data</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">It goes straight<br>into the weights</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">It tells<br>others</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Data<br><span class="key">made public</span></div>
</div>

<p class="var-foot">The weights don't change while you use it: the risk is where the text is kept.</p>

Note: The myth: every message would go straight into the model, which could repeat it to anyone. In question 9 we saw that in use the weights are frozen. The real risk is another: the text is saved on the service's servers, for some time, and can be used to train a future model, if the terms allow it. A trained model can memorise very repeated texts, but the point to check comes first: where the text goes and who can use it.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## App, desktop and CLI

<p class="rm-q">Personal account: you decide. Company: the agreement with the provider.</p>

<div class="app4">
  <div class="a4-ic"><span class="tg on"><i></i></span></div><div class="a4-l"><b>Switch on</b><span><code>/privacy-settings</code></span></div><div class="a4-ar">→</div><div class="a4-r">chats used for <b>training</b>, kept up to <b>5 years</b></div>
  <div class="a4-ic"><span class="tg"><i></i></span></div><div class="a4-l"><b>Switch off</b><span>if you opt out</span></div><div class="a4-ar">→</div><div class="a4-r">no training, <b>30 days</b></div>
  <div class="a4-ic hot"><svg viewBox="0 0 24 24" class="thumb" aria-hidden="true"><path d="M2 21h4V9H2v12zm20-11c0-1.1-.9-2-2-2h-6.3l1-4.6v-.3c0-.4-.2-.8-.4-1.1L13.2 1 6.6 7.6C6.2 7.9 6 8.4 6 9v10c0 1.1.9 2 2 2h9c.8 0 1.5-.5 1.8-1.2l3-7.1c.1-.2.2-.5.2-.7v-2z"/></svg><svg viewBox="0 0 24 24" class="thumb down" aria-hidden="true"><path d="M2 21h4V9H2v12zm20-11c0-1.1-.9-2-2-2h-6.3l1-4.6v-.3c0-.4-.2-.8-.4-1.1L13.2 1 6.6 7.6C6.2 7.9 6 8.4 6 9v10c0 1.1.9 2 2 2h9c.8 0 1.5-.5 1.8-1.2l3-7.1c.1-.2.2-.5.2-.7v-2z"/></svg></div><div class="a4-l hot"><b>Thumbs up or down</b><span>one click under the answer</span></div><div class="a4-ar hot">→</div><div class="a4-r hot"><b>the whole conversation</b> is sent, 5 years; in ChatGPT it trains <b>even with the switch off</b></div>
  <div class="a4-ic"><span class="svy"><i>1 Bad</i><i>2 Fine</i><i>3 Good</i></span></div><div class="a4-l"><b>“How is Claude doing?”</b><span>the Claude Code survey</span></div><div class="a4-ar">→</div><div class="a4-r"><b>only the rating</b> is sent; the chat only if you say yes</div>
</div>

<p class="var-foot">One click on the thumb counts more than the switch.</p>

<p class="fn tip">💡 Anthropic, Privacy Center and Claude Code documentation; OpenAI, Help Center (2026). Claude Free, Pro, Max and Ultra plans; ChatGPT individual plans.</p>

Note: First road: personal accounts, on the website, in the desktop app or in Claude Code (the CLI): the rules are the same. With a company account (Team, Enterprise) there is no switch: the agreement between the company and the provider decides, and that is the next road. A switch decides whether chats are used to train future models: in Claude it is called "Help improve Claude" and it is on claude.ai, in the privacy settings, or with the /privacy-settings command in Claude Code (Pro, Max and Ultra plans). On: chats can train the models and are kept up to 5 years; off: 30 days. Feedback is the exception. In claude.ai the thumbs up or down saves the whole conversation for 5 years, de-linked from the account, and Anthropic can also use it for training. In ChatGPT, OpenAI's help says it explicitly: with the thumb the whole conversation can be used for training even if "Improve the model for everyone" is off (on individual plans; not on Business, Enterprise and Edu plans). The Claude Code survey ("How is Claude doing this session?") instead records only the rating: the conversation is sent only if you answer yes to the next question, it is kept up to 6 months and it is not used for training.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## API calls

<div class="apif">
  <div class="af-box">
    <div class="af-p"><b>the client</b><img src="img/user-2.jpg" alt="The client"></div>
    <div class="af-a"><span>their data →</span></div>
    <div class="af-p me"><b>the developer</b><img src="img/user-1.jpg" alt="You, the developer"></div>
  </div>
  <div class="af-n"><code>client.messages.create(…)</code><span><b>your program</b>, your logs</span></div>
  <div class="af-a"><span>prompt →</span><span>← answer</span></div>
  <div class="af-n api"><b>Anthropic API</b><span>the model answers</span></div>
</div>

<p class="af-who">Three actors: the client (the data is theirs), the developer (program and logs), the provider.</p>

<div class="af3">
  <div class="af-c"><b>Training</b><span><b>no</b>, unless you consent</span></div>
  <div class="af-c"><b>Retention</b><span>inputs and outputs deleted in <b>30 days</b></span></div>
  <div class="af-c zdr"><b>Zero Data Retention</b><span><b>0 days</b>, on request, if approved</span></div>
</div>

<p class="var-foot">For a client's data: API calls with their company's key.</p>

<p class="fn tip">💡 Anthropic commercial terms (Privacy Center, 2026). On Bedrock, Vertex AI and Foundry the rules of the cloud you use apply. OpenAI's API doesn't train either, by default.</p>

Note: Second road: API calls. Here no app is used, neither the CLI nor the desktop: your own program calls the model with an API key, and answers and data go through it. It is the road that matters to us when we build a product for a client, with their organisation's key. For commercial products Anthropic does not use inputs and outputs for training, by default (except programmes the customer joins, such as Claude Code's Development Partner Program); the API deletes inputs and outputs within 30 days. For the most sensitive data there is Zero Data Retention: you ask the sales team and it must be approved; inputs and outputs are not kept, only the results of the safety checks remain. With Claude on Amazon Bedrock, Google Vertex AI or Microsoft Foundry the rules of that cloud apply. OpenAI doesn't use API data for training either, unless you consent. In case of usage policy violations data can be kept longer. Company accounts (Team, Enterprise) are on the previous page: there the contract decides, and the admin switches the thumb off.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Local

<div class="locf">
  <div class="lc-pc"><span class="lc-lab">your computer or server</span>
    <div class="af-p me"><b>the developer</b><img src="img/user-1.jpg" alt="You, the developer"></div>
    <div class="lc-ar">→</div>
    <div class="lc-n"><b>your program</b><span>the data stays here</span></div>
    <div class="lc-ar">⇄</div>
    <div class="lc-n mdl"><b>open-weight model</b><span>Qwen, Llama, gpt-oss</span></div>
  </div>
  <div class="lc-x"><b>third-party server</b><span>no calls</span></div>
</div>

<div class="af3 four">
  <div class="af-c zdr"><b>Data</b><span><b>doesn't leave</b>: no provider</span></div>
  <div class="af-c"><b>Models</b><span><b>open weight</b>, smaller; no Claude</span></div>
  <div class="af-c cost"><b>Costs</b><span><b>hardware and GPUs</b>, less efficient models, slower development</span></div>
  <div class="af-c cost"><b>Management</b><span><b>yours</b>; with a provider account you pay less and they manage it</span></div>
</div>

<p class="var-foot">For the most sensitive data: the model goes to the data, not the data to the model.</p>

<p class="fn tip">💡 Every open-weight model has its own licence: Qwen3 and gpt-oss are Apache 2.0, Llama has its own licence with usage limits.</p>

Note: Third road: the local model. You download a model with public weights (open weight: Qwen, Llama, Mistral, OpenAI's gpt-oss) and run it on your own computer or on the company's or the client's server, with tools such as Ollama, LM Studio, llama.cpp or vLLM; the demos in this deck do the same in the browser. The text goes nowhere: there is no provider that keeps it, nor terms to read. The price: models that run locally are smaller than the flagship models, and Claude isn't there, because its weights are not public; and the responsibility is all ours: the hardware (GPUs and memory), the security of the server, the updates. All this is a cost: the hardware is bought or rented, small models are less efficient and development is slower (more trials, more work to get the same quality). With a provider account, instead, you pay less and the provider manages it. Here too the logs of our program remain. Every model has its own licence: Qwen3 and gpt-oss are Apache 2.0, Llama has its own licence with usage limits.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Deleted doesn't mean gone

<p class="rm-q">Three facts from 2024 and 2025.</p>

<svg class="tl" viewBox="0 0 1020 360" role="img" aria-label="Timeline: December 2024 fine of 15 million euros; May to September 2025, 5 months of deleted chats kept; from August 2025, 5 years of retention of Claude chats">
  <line class="tl-ax" x1="90" y1="230" x2="1005" y2="230"/><path class="tl-hd" d="M1005 224 L1017 230 L1005 236 Z"/>
  <line class="tl-ax" x1="90" y1="350" x2="90" y2="40"/><path class="tl-hd" d="M84 40 L90 28 L96 40 Z"/>
  <text class="tl-axl" x="100" y="34">cost (€)</text><text class="tl-axl end" x="1015" y="216">time</text>
  <line class="tl-tk" x1="162" y1="230" x2="162" y2="238"/><text class="tl-y" x="162" y="256">2025</text><line class="tl-tk" x1="306" y1="230" x2="306" y2="238"/><text class="tl-y" x="306" y="256">2026</text><line class="tl-tk" x1="450" y1="230" x2="450" y2="238"/><text class="tl-y" x="450" y="256">2027</text><line class="tl-tk" x1="594" y1="230" x2="594" y2="238"/><text class="tl-y" x="594" y="256">2028</text><line class="tl-tk" x1="738" y1="230" x2="738" y2="238"/><text class="tl-y" x="738" y="256">2029</text><line class="tl-tk" x1="882" y1="230" x2="882" y2="238"/><text class="tl-y" x="882" y="256">2030</text>
  <rect class="tl-fine" x="140" y="70" width="20" height="160"/>
  <text class="tl-big hit" x="172" y="92">€15 m</text><text class="tl-l" x="172" y="118">Italian privacy authority fines OpenAI</text><text class="tl-l" x="172" y="142">December 2024: data used for training</text>
  <path class="tl-span hit" d="M210 270 H256 L272 283 L256 296 H210 Z"/>
  <text class="tl-l" x="282" y="291"><tspan class="tl-big hit sm">5 months</tspan><tspan dx="12">deleted chats kept (New York court)</tspan></text>
  <path class="tl-span" d="M246 312 H946 L968 327 L946 342 H246 Z"/>
  <text class="tl-in" x="262" y="334"><tspan class="b">5 years</tspan> Claude chats kept, for those who accept training (from August 2025)</text>
</svg>

<p class="var-foot">The rules are set by contracts, authorities and courts, not by the “delete” button.</p>

<p class="fn tip">💡 Italian Data Protection Authority, December 2024; federal court in New York, May to September 2025; Anthropic, August 2025.</p>

Note: Three facts. In December 2024 the Italian Data Protection Authority fined OpenAI 15 million euros: it had used users' data to train ChatGPT without an adequate legal basis and without informing them enough; plus six months of information campaign. From May 2025 a New York judge, in the New York Times copyright lawsuit, ordered OpenAI to keep even the chats users had deleted; the obligation ended at the end of September 2025, except for some accounts. And since August 2025 Anthropic keeps for up to 5 years the chats of those who accept that they are used for training. The "delete" button removes the chat from view: how long it stays is decided by contracts, authorities and courts.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## And other people's data?

<p class="rm-q">Is training on other people's texts fair use? Three judges, three answers.</p>

<div class="ad roads"><div class="ad-card rd-app"><b>Yes</b><span><strong>Anthropic</strong>: training on purchased books is a <strong>transformative</strong>, lawful use</span></div><div class="ad-card rd-api"><b>It depends</b><span><strong>Meta</strong> wins, but only because the authors did not prove <strong>market harm</strong></span></div><div class="ad-card rd-loc"><b>No</b><span><strong>Ross</strong>: copying Westlaw's headnotes for a <strong>competing</strong> product is not fair use</span></div></div>

<p class="var-foot">In the United States it is decided case by case; in Europe other rules apply.</p>

<p class="fn tip">💡 Bartz v. Anthropic and Kadrey v. Meta (June 2025, federal courts in California); Thomson Reuters v. Ross Intelligence (Delaware, February 2025; upheld on appeal, Third Circuit, September 2026).</p>

Note: The other half of the question: the data models are trained on. We talked about it at the start, with "It's a word thief"; here we look only at fair use, the American rule that allows protected works to be used without permission in some cases. Three judges, three answers. In Bartz v. Anthropic Judge Alsup said that training on books bought and digitised is fair use, because the use is transformative (the copies downloaded from pirate libraries are another matter, closed with the settlement mentioned at the start). In Kadrey v. Meta Judge Chhabria sided with Meta, but only because the authors had not proved harm to the market for their books, and wrote that in many cases training on protected works without permission will be illegal. In Thomson Reuters v. Ross Intelligence Judge Bibas ruled out fair use: Ross had used Westlaw's headnotes to train a competing product (not a generative model). In September 2026 the Third Circuit Court of Appeals upheld it: it is the first appeals court to rule on fair use in AI training, but it says this is not a general rule; in December 2026 it denied rehearing. In Europe the framework is different: copyright, the text and data mining exception with the right to opt out, the AI Act.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="12" -->
## Where does my data go?

<div class="ex-corner q"><span>Answer 12</span></div>

<p class="answer">It depends on where you write: the terms decide the rest.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>The model is static: the data don't enter the weights; if saved, they can train future models.</span></div>
  <div class="tk"><b>2</b><span>App, API and local have different rules: choose according to the data.</span></div>
  <div class="tk"><b>3</b><span>Deleting isn't always enough: contracts, authorities and courts decide.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Go deeper</span>
  <ul>
    <li><a href="https://www.anthropic.com/news/updates-to-our-consumer-terms" target="_blank">Anthropic · “Updates to Consumer Terms and Privacy Policy” (2025)</a></li>
    <li><a href="https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training" target="_blank">Anthropic · “Is my data used for model training?”, personal accounts</a></li>
    <li><a href="https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training" target="_blank">Anthropic · “Is my data used for model training?”, commercial products and API</a></li>
    <li><a href="https://code.claude.com/docs/en/data-usage" target="_blank">Claude Code · “Data usage”: training, feedback, survey</a></li>
    <li><a href="https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance" target="_blank">OpenAI · “How your data is used to improve model performance”</a></li>
    <li><a href="https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10085432" target="_blank">Italian Data Protection Authority · decision on OpenAI (2024)</a></li>
    <li><a href="https://openai.com/index/response-to-nyt-data-demands/" target="_blank">OpenAI · chats kept in the New York Times lawsuit (2025)</a></li>
    <li><a href="https://en.wikipedia.org/wiki/Bartz_v._Anthropic" target="_blank">Bartz v. Anthropic (2025)</a></li>
    <li><a href="https://www2.ca3.uscourts.gov/opinarch/252153p.pdf" target="_blank">Third Circuit · Thomson Reuters v. Ross (2026)</a></li>
  </ul>
</div>

Note: The answer to take home: the data do not end up "in the model" while we use it; with an online service they end up on the servers of whoever offers it, and the terms say for how long and whether they are used for training; with a local model they stay on your own computer. For clients: before pasting confidential data, check which road you are using (app, API with a contract, local model) and read what it provides.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Over to the jury

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-joke">
<img src="img/giudice-robot.jpg" alt="A robot judge in wig and robe raises the gavel at a man clutching a pile of copied papers">
<svg class="qj-tail" viewBox="0 0 265 80" aria-hidden="true"><path d="M265 18 L4 24 L265 58"/></svg><div class="qj-said"><p>I have good news and bad news.<br>The good news: <b>there are no original works</b>.<br>The bad news: <b>you weren't even good at copying</b>.<br><br>So I sentence you!!!</p></div>
</div>

Note: "Q&A" page after answer 12: questions from the audience. The joke turns the rulings of the previous page upside down: there humans judge the AIs that copy, here an AI, which learned by copying everything, says nothing is original and sentences the human for copying badly.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Lab: Shakespeare GPT

<div class="ex-corner"><span>Lab</span></div>

<p class="rm-q">We build and train a small GPT from scratch on Shakespeare's works.</p>

<div class="pipe wide lab-pipe">
  <div class="pipe-step">Text<br><span class="key">5.4 M characters</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Tokens<br><span class="key">100 characters</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">Attention<br><span class="key">to complete</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Training<br><span class="key">loss 4.6 → 1.75</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Generation<br><span class="key">temperature</span></div>
</div>

<p class="rm-q">The same mechanism as an LLM, with 0.8 million parameters.*</p>

<div class="deep">
  <span class="deep-tab">The notebook</span>
  <ul>
    <li><a href="https://colab.research.google.com/github/janmaru/ai-agentic/blob/main/decks/ai-afraid-to-ask/lab/shakespeare-gpt.ipynb" target="_blank">Open in Google Colab</a></li>
    <li><a href="https://github.com/janmaru/ai-agentic/tree/main/decks/ai-afraid-to-ask/lab" target="_blank">On GitHub, to download to your laptop (Python 3.10 or later)</a></li>
  </ul>
</div>

<p class="fn">* Values without a GPU. With a GPU, for example on Colab, the notebook uses a larger model.</p>

Note: The lab closes the session: we build a small character-level GPT from scratch, on Karpathy's nanoGPT code. Three parts to complete: encode and decode, the four steps of an attention head (scores, mask, softmax, sum of the values) and temperature. First a bigram as the baseline, then the GPT; at the end we look at the attention matrix on “To be, or not to be”. Without a GPU training takes a few minutes (8.6 on our 2-core VM); on Colab with a GPU the notebook uses a larger model. The notebook with the solutions is in the same folder. The notebook is in Italian.

<!-- tags: all -->

---

<!-- .slide: class="real final" id="stack" data-section="Appendix" -->
## The presentation stack

<p class="rm-q">Two parts: how the agents work, and what the slides are made with.</p>

<div class="ad st-two"><div class="ad-card st-h"><b>The agent harness</b><ul class="st-l"><li><strong>Rules</strong><div><code>CLAUDE.md</code> and <code>.claude/rules/</code>: how slides are written, for every deck and for this one</div></li><li><strong>Agents</strong><div><code>slide-reviewer</code>: a second agent reviews every change before the commit</div></li><li><strong>Hooks</strong><div><code>check-review.sh</code>: blocks the commit if the review has not passed</div></li><li><strong>Skills</strong><div>ready-made procedures: resume the work, check the slides, take screenshots</div></li></ul></div><div class="ad-card st-e"><b>The slide engine</b><ul class="st-l"><li><strong>reveal.js</strong><div>makes the slides in the browser: transitions, speaker notes, plugins</div></li><li><strong>Markdown</strong><div>the text, in <code>it.md</code> and <code>en.md</code>, with HTML and SVG for the drawings</div></li><li><strong>mkslides</strong><div>in Python: generates the static site from the Markdown, with <code>make build</code></div></li><li><strong>Demos</strong><div><code>Transformers.js</code>: models in the browser; <code>claude -p</code>: the live windows</div></li></ul></div></div>

<div class="deep st-deep">
  <span class="deep-tab">Links</span>
  <div class="st-links">
    <b>The code</b><span><a href="https://github.com/janmaru/ai-agentic" target="_blank">GitHub: slides, demos, notebook</a></span>
    <b>Harness</b><span><a href="https://code.claude.com/docs/en/overview" target="_blank">Claude Code</a> · <a href="https://code.claude.com/docs/en/memory" target="_blank">CLAUDE.md</a> · <a href="https://code.claude.com/docs/en/sub-agents" target="_blank">agents</a> · <a href="https://code.claude.com/docs/en/hooks" target="_blank">hooks</a> · <a href="https://code.claude.com/docs/en/skills" target="_blank">skills</a></span>
    <b>Engine</b><span><a href="https://revealjs.com" target="_blank">reveal.js</a> · <a href="https://github.com/MartenBE/mkslides" target="_blank">mkslides</a> · <a href="https://huggingface.co/docs/transformers.js" target="_blank">Transformers.js</a> · <a href="https://mermaid.js.org" target="_blank">Mermaid</a> · <a href="https://highlightjs.org" target="_blank">highlight.js</a></span>
  </div>
</div>

Note: The stack has two parts: with agents, the harness is part of it too. The harness is everything around Claude Code so that it works on the deck the way the author wants: instructions, rules, a reviewer agent, an automatic check before the commit, reusable procedures. The slide engine is the technology of the presentation: text, generator, browser.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## The .claude folder

<p class="rm-q">What Claude Code reads before touching a slide.</p>

<div class="ft">
  <code><i class="l0">ai-agentic/</i></code><span></span>
  <code>├─ CLAUDE.md</code><span>the repository rules, read at every session</span>
  <code>├─ <i class="l1">.claude/</i></code><span></span>
  <code>│  ├─ settings.json</code><span>turns on the two hooks</span>
  <code>│  ├─ <i class="l2">rules/</i></code><span></span>
  <code>│  │  ├─ slides.md</code><span>rules for all decks</span>
  <code>│  │  ├─ <i class="l3">decks/</i>ai-afraid-to-ask.md</code><span>rules for this deck</span>
  <code>│  │  └─ demo.md</code><span>rules for the demos</span>
  <code>│  ├─ <i class="l2">agents/</i>slide-reviewer.md</code><span>the reviewer: a second agent</span>
  <code>│  ├─ <i class="l2">hooks/</i></code><span></span>
  <code class="on">│  │  ├─ check-review.sh</code><span class="on">blocks the commit without a review</span>
  <code class="on">│  │  └─ check-artifact.sh</code><span class="on">publishes the artifact only after the push</span>
  <code>│  └─ <i class="l2">skills/</i></code><span>riprendi · slide-check · slide-screenshot</span>
  <code>└─ <i class="l1">decks/</i><i class="l2">ai-afraid-to-ask/</i>STATO.md</code><span>where we are, from one session to the next</span>
</div>

Note: CLAUDE.md is at the root: what to read before working, build and test before the commit, "do only what is written". The rules in .claude/rules start with the paths they apply to (paths): slides.md for all decks, decks/NAME.md for one deck, demo.md for the demos. slide-reviewer has limited tools (Read, Glob, Grep, Bash) and uses two skills, slide-check (the checklist) and slide-screenshot. The two hooks are turned on in .claude/settings.json: before every commit check-review.sh checks the review; before publishing the artifact check-artifact.sh checks that everything is committed and pushed. Skills are instructions Claude loads when needed: riprendi ("resume") reads STATO, NARRAZIONE and README and restarts make serve. STATO.md and NARRAZIONE.md exist for the engine (docs/) and for each deck. Outside the repository there is also Claude Code's memory (MEMORY.md), with the author's preferences.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## How a change goes through

<p class="rm-q">Who does what, from the request to the push.</p>

<svg class="wf" viewBox="0 0 1190 448" role="img" aria-label="The workflow of a change, in four lanes: author, Claude Code, slide-reviewer, hook">
  <defs><marker id="wf-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="wf-ah"/></marker></defs>
  <rect class="wf-lane c1" x="0" y="2" width="1190" height="96" rx="10"/>
  <rect class="wf-lane c2" x="0" y="102" width="1190" height="112" rx="10"/>
  <rect class="wf-lane c3" x="0" y="218" width="1190" height="112" rx="10"/>
  <rect class="wf-lane c4" x="0" y="334" width="1190" height="112" rx="10"/>
  <rect class="wf-lh c1" x="0" y="2" width="160" height="96" rx="10"/>
  <rect class="wf-lh c2" x="0" y="102" width="160" height="112" rx="10"/>
  <rect class="wf-lh c3" x="0" y="218" width="160" height="112" rx="10"/>
  <rect class="wf-lh c4" x="0" y="334" width="160" height="112" rx="10"/>
  <text class="wf-lt" x="80" y="57" text-anchor="middle">Author</text>
  <text class="wf-lt" x="80" y="165" text-anchor="middle">Claude Code</text>
  <text class="wf-lt" x="80" y="270" text-anchor="middle">slide-reviewer</text>
  <text class="wf-ls" x="80" y="294" text-anchor="middle">another agent</text>
  <text class="wf-lt" x="80" y="386" text-anchor="middle">Hook</text>
  <text class="wf-ls" x="80" y="410" text-anchor="middle">check-review.sh</text>
  <rect class="wf-n c1" x="185" y="16" width="190" height="68" rx="12"/>
  <text class="wf-m" x="280" y="45" text-anchor="middle">asks</text><text class="wf-s" x="280" y="70" text-anchor="middle">for a change</text>
  <rect class="wf-n c2" x="180" y="124" width="200" height="68" rx="12"/>
  <text class="wf-m" x="280" y="153" text-anchor="middle">edits</text><text class="wf-s" x="280" y="178" text-anchor="middle">it.md and en.md</text>
  <rect class="wf-n c2" x="430" y="124" width="190" height="68" rx="12"/>
  <text class="wf-m" x="525" y="153" text-anchor="middle">screenshot</text><text class="wf-s" x="525" y="178" text-anchor="middle">headless Chrome</text>
  <polygon class="wf-d c3" points="650,228 730,274 650,320 570,274"/>
  <text class="wf-dt c3" x="650" y="280" text-anchor="middle">all good?</text>
  <rect class="wf-n c3" x="765" y="240" width="210" height="68" rx="12"/>
  <text class="wf-m" x="870" y="269" text-anchor="middle">records</text><text class="wf-s" x="870" y="294" text-anchor="middle">the deck's hash</text>
  <rect class="wf-n c2" x="765" y="124" width="210" height="68" rx="12"/>
  <text class="wf-m" x="870" y="153" text-anchor="middle">build and test</text><text class="wf-s" x="870" y="178" text-anchor="middle">then the commit</text>
  <polygon class="wf-d on" points="1000,340 1090,390 1000,440 910,390"/>
  <text class="wf-dt on" x="1000" y="385" text-anchor="middle">same</text><text class="wf-dt on" x="1000" y="406" text-anchor="middle">hash?</text>
  <rect class="wf-n c2" x="1030" y="124" width="150" height="68" rx="12"/>
  <text class="wf-m" x="1105" y="153" text-anchor="middle">push</text><text class="wf-s" x="1105" y="178" text-anchor="middle">to GitHub</text>
  <path class="wf-ln" d="M280,84 V122" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M380,158 H428" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M620,158 H650 V226" marker-end="url(#wf-a)"/>
  <path class="wf-ln no" d="M570,274 H280 V194" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M730,274 H763" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M870,240 V194" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M975,158 H1000 V338" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M1090,390 H1140 V194" marker-end="url(#wf-a)"/>
  <path class="wf-ln no" d="M910,390 H650 V322" marker-end="url(#wf-a)"/>
  <text class="wf-yn no" x="556" y="264" text-anchor="end">no: fix it</text>
  <text class="wf-yn" x="747" y="264" text-anchor="middle">yes</text>
  <text class="wf-yn" x="1115" y="380" text-anchor="middle">yes</text>
  <text class="wf-yn no" x="896" y="380" text-anchor="end">no: blocked, review again</text>
</svg>

Note: The reviewer works only on the changed slides: the deck rules, fidelity between Italian and English, text spilling off the slide, with screenshots. If everything is fine it runs scripts/review-ok.sh, which records the hash of the deck files (SHA-256: it changes if even a comma changes). The hook recomputes the hash before every commit: if the decks changed after the review, it exits with an error and Claude Code cannot commit. Then make build and make test (pytest) and the push to GitHub.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## The slide engine

<p class="rm-q">Write the text, generate the site, the browser shows it.</p>

<div class="mt3">
  <div class="mt3-c c1"><b>Write</b><ul><li><strong>it.md · en.md</strong>the text, <b>one file per language</b>: a slide is the block between two <code>---</code> lines</li><li><strong>HTML and SVG</strong><b>the drawings</b>, written inside the text: <b>HTML</b> for boxes and columns, <b>SVG</b> for shapes and arrows</li><li><strong>deck.css</strong>the deck's <b>style</b> and <b>palette</b></li></ul></div>
  <div class="mt3-a"><span>sources</span></div>
  <div class="mt3-c c2"><b>Generate</b><ul><li><strong>make</strong><b>the project's commands</b>, each with a <b>short name</b>: <code>serve</code>, <code>build</code>, <code>test</code>, <code>export</code></li><li><strong>deck.py</strong>prepares <b>one folder per language</b> with the <b>reveal.js configuration</b> (format, transitions, plugins), <b>copies the CSS colors</b> for the Mermaid diagrams and, with <code>make serve</code>, <b>updates the page</b> at every change</li><li><strong>mkslides</strong><b>the engine</b> that turns the md <b>into a site</b>: one <code>index.html</code> per language, with the Markdown inside, <b>not the slides yet</b></li></ul></div>
  <div class="mt3-a"><span>index.html<br>with the Markdown</span></div>
  <div class="mt3-c c3"><b>Show</b><ul><li><strong>reveal.js</strong>when the page opens its <b>Markdown plugin</b> cuts the text at the <code>---</code> and <b>makes the slides</b>, one <code>&amp;lt;section&amp;gt;</code> each; then it <b>shows them</b>, with transitions and notes</li><li><strong>highlight.js · Mermaid</strong><b>color the code</b> and <b>draw the diagrams</b> written as text</li><li><strong>our plugins</strong><b>JavaScript scripts</b> in <code>shared/</code>: language switch, section and page at the top, corner drawings, code colors, demo windows</li><li><strong>Transformers.js</strong><b>AI models in the browser</b>: Qwen2.5-0.5B, Qwen3-0.6B and SmolLM2-360M (<b>generate text</b>), multilingual MiniLM (<b>embeddings</b>)</li></ul></div>
</div>

Note: Three phases. Write: the slides in Markdown, in Italian and English, with pieces of HTML and SVG for the drawings; the deck's style (deck.css) and the shared engine (shared/: theme and scripts). Generate: make build runs scripts/deck.py, which prepares a folder per language, and mkslides, which writes the static site (site/ai-afraid-to-ask, English in /en): HTML, CSS, JavaScript and images. Show: reveal.js with its plugins (highlight.js for code, Mermaid for diagrams, math, search) and ours (page number, language, decorations, code colors, demos); Transformers.js runs the small models.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## From text to page

<p class="rm-q">The page still contains the Markdown: the slides are born when it opens.</p>

<div class="bf">
  <div class="bf-p c2"><b>index.html, written by mkslides</b><pre><code class="nohighlight" data-noescape><span class="t">&amp;lt;section data-markdown&amp;gt;</span>
    <span class="t">&amp;lt;textarea data-template&amp;gt;</span>
        ## From text to page
&amp;nbsp;
        <span class="t">&amp;lt;p class="rm-q"&amp;gt;</span>The page still contains…<span class="t">&amp;lt;/p&amp;gt;</span>
&amp;nbsp;
        N&amp;#111;te: mkslides writes…
&amp;nbsp;
        <span class="s">&amp;#45;&amp;#45;&amp;#45;</span>
&amp;nbsp;
        # The end
    <span class="t">&amp;lt;/textarea&amp;gt;</span>
<span class="t">&amp;lt;/section&amp;gt;</span></code></pre></div>
  <div class="bf-a"><span>reveal.js<br>when it opens</span></div>
  <div class="bf-p c3"><b>in the browser, after reveal.js</b><pre><code class="nohighlight" data-noescape><span class="t">&amp;lt;section&amp;gt;</span>
    <span class="t">&amp;lt;h2&amp;gt;</span>From text to page<span class="t">&amp;lt;/h2&amp;gt;</span>
    <span class="t">&amp;lt;p class="rm-q"&amp;gt;</span>The page still contains…<span class="t">&amp;lt;/p&amp;gt;</span>
    <span class="t">&amp;lt;aside class="notes"&amp;gt;</span>mkslides writes…<span class="t">&amp;lt;/aside&amp;gt;</span>
<span class="t">&amp;lt;/section&amp;gt;</span>
<span class="t">&amp;lt;section&amp;gt;</span>
    <span class="t">&amp;lt;h1&amp;gt;</span>The end<span class="t">&amp;lt;/h1&amp;gt;</span>
<span class="t">&amp;lt;/section&amp;gt;</span></code></pre></div>
</div>
<ol class="bf-s"><li>cuts the text at every <code>---</code> between blank lines: one piece per slide</li><li>converts each piece from Markdown to HTML: <code>##</code> becomes <code>&amp;lt;h2&amp;gt;</code></li><li>the lines after “Note:” go into the speaker notes; each piece becomes a <code>&amp;lt;section&amp;gt;</code></li></ol>

Note: mkslides is a Python program: it copies reveal.js and our scripts and puts the whole Markdown text into index.html, as it is, inside a textarea: there is no slide in the file yet. When the page opens, the reveal.js Markdown plugin cuts the text at every --- between blank lines, converts each piece to HTML (with marked), puts the lines after “Note:” into the speaker notes (aside class="notes") and creates one section per piece: those are the slides. On the left a piece of index.html, on the right the same piece in the browser, shortened.

<!-- tags: all -->

---

# The end

<!-- tags: all -->
