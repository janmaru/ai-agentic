# Tutto quello che avreste voluto sapere sull'AI*

### <span class="cover-sub">*ma non avete mai osato chiedere</span>

<!-- tags: all -->

---

<!-- .slide: class="toc" -->
## Di che cosa parleremo

<div class="path agenda two">
  <div><b>01</b><a href="#/d1">Che cos'è un LLM?</a></div>
  <div><b>02</b><a href="#/d2">Un LLM risponde alle domande?</a></div>
  <div><b>03</b><a href="#/d3">Un LLM sa fare una moltiplicazione?</a></div>
  <div><b>04</b><a href="#/d4">In che lingua pensa un LLM?</a></div>
  <div><b>05</b><a href="#/d5">Quante «r» in strawberry?</a></div>
  <div><b>06</b><a href="#/d6">Una domanda, risposte diverse?</a></div>
  <div><b>07</b><a href="#/d7">Quando un LLM «pensa», pensa davvero?</a></div>
  <div><b>08</b><a href="#/d8">Perché un LLM inventa?</a></div>
  <div><b>09</b><a href="#/d9">Un LLM si ricorda di me?</a></div>
  <div><b>10</b><a href="#/d10">Più parametri, più superintelligenza?</a></div>
  <div><b>11</b><a href="#/d11">«Per favore» serve?</a></div>
  <div><b>12</b><a href="#/d12">Dove finiscono i miei dati?</a></div>
  <div class="ap"><b>13</b><a href="#/stack"><span>Appendice:</span> lo stack della presentazione</a></div>
</div>

<!-- tags: all -->

---

<!-- .slide: id="d1" class="example q-open" data-section="1 · Che cos'è un LLM?" -->
## Che cos'è un LLM?

<div class="ex-corner q"><span>Domanda 1</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0"><span>«È un ladro di parole.»<small class="qt-c">Copyright: Anthropic paga 1,5&nbsp;miliardi per i libri pirata; Meta vince sul fair use.</small></span></div>
  <div class="qt c2">«È l'Algoritmo che decide tutto.»</div>
  <div class="qt c3"><span>«È un motore di ricerca.»<small class="qt-c">Google AI Mode: nella ricerca risponde un LLM, Gemini.</small></span></div>
</div>

<p class="fn tip">💡 E l'output? È protetto dal diritto d'autore solo se è frutto del tuo lavoro intellettuale (legge italiana 132/2025).</p>

Note: Tre frasi che circolano su LinkedIn e nei commenti, tre equivoci che le pagine seguenti smontano. «È un ladro di parole»: le cause sul copyright (Bartz contro Anthropic, accordo da 1,5 miliardi per i libri scaricati da biblioteche pirata; Kadrey contro Meta, fair use) riguardano da dove vengono i dati; il testo dell'addestramento corregge i pesi, e di norma non ne resta una copia (domanda 1), ma i testi molto ripetuti si possono memorizzare (GEMA contro OpenAI, Monaco 2025: testi di canzoni). «È l'Algoritmo che decide tutto»: come se qualcuno avesse scritto le regole; le trova la macchina negli esempi (pagina «Machine learning»). «È un motore di ricerca»: diversi utenti si aspettano accesso al web e memoria (WildChat, 11.429 conversazioni); un LLM fa una cosa sola, prevede il token successivo (pagina «LLM (in azione)»). Chiedere al pubblico: quale delle tre avete sentito, o detto, a un cliente?

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Magic Black Box

<p class="rm-q">Una scatola magica che risponde a tutto.</p>

<div class="cli-frame bb plain">
  <div class="agent">
    <div class="agent-io wide"><span class="io-l"><span>domanda (prompt)</span></span><b>«Perché il gatto non salta?»</b></div>
    <div class="agent-arrow">→</div>
    <div class="agent-core black"><div class="black-q">LLM</div><svg class="bb-cone fragment" data-fragment-index="1" viewBox="0 0 760 540" aria-hidden="true"><defs><linearGradient id="bc-g" gradientUnits="userSpaceOnUse" x1="247" y1="481" x2="428" y2="300"><stop offset="0" class="bc-s0"/><stop offset="0.42" class="bc-s1"/><stop offset="1" class="bc-s2"/></linearGradient></defs><path d="M150,203 L246.9,480.9 A43.5,128 45.0 0 0 427.9,299.9 Z" fill="url(#bc-g)" class="bc-shape"/><ellipse cx="337.4" cy="390.4" rx="43.5" ry="128" transform="rotate(45.0 337.4 390.4)" class="bc-mouth"/><text x="267" y="304" transform="rotate(7 267 298)" font-size="16" class="bc-q">2370</text><text x="236" y="352" transform="rotate(-2 236 346)" font-size="16" class="bc-q">935</text><text x="278" y="282" transform="rotate(4 278 277)" font-size="16" class="bc-q">30</text><text x="317" y="298" transform="rotate(-9 317 292)" font-size="17" class="bc-a">420</text><text x="315" y="405" transform="rotate(0 315 398)" font-size="19" class="bc-a">344</text><text x="208" y="282" transform="rotate(1 208 278)" font-size="15" class="bc-q">4407</text><text x="364" y="371" transform="rotate(-2 364 365)" font-size="19" class="bc-q">27299</text><text x="251" y="376" transform="rotate(7 251 370)" font-size="17" class="bc-a">14319</text><text x="288" y="329" transform="rotate(7 288 323)" font-size="17" class="bc-a">6272</text><text x="231" y="328" transform="rotate(7 231 323)" font-size="16" class="bc-q">31975</text><text x="296" y="445" transform="rotate(-5 296 438)" font-size="19" class="bc-a">13</text><text x="225" y="262" transform="rotate(9 225 257)" font-size="14" class="bc-a">2653</text><text x="214" y="305" transform="rotate(-7 214 300)" font-size="15" class="bc-q">2893</text><text x="278" y="351" transform="rotate(-0 278 346)" font-size="17" class="bc-q">1524</text><text x="386" y="346" transform="rotate(1 386 339)" font-size="19" class="bc-q">1793</text></svg><div class="llm-logos"><span class="ll-ar">↓</span><svg viewBox="0 0 24 24" role="img" aria-label="ChatGPT (OpenAI)"><path d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z"/></svg><svg viewBox="0 0 24 24" role="img" aria-label="Claude (Anthropic)"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></svg><svg viewBox="0 0 24 24" role="img" aria-label="Gemini (Google)"><path d="M11.04 19.32Q12 21.51 12 24q0-2.49.93-4.68.96-2.19 2.58-3.81t3.81-2.55Q21.51 12 24 12q-2.49 0-4.68-.93a12.3 12.3 0 0 1-3.81-2.58 12.3 12.3 0 0 1-2.58-3.81Q12 2.49 12 0q0 2.49-.96 4.68-.93 2.19-2.55 3.81a12.3 12.3 0 0 1-3.81 2.58Q2.49 12 0 12q2.49 0 4.68.96 2.19.93 3.81 2.55t2.55 3.81"/></svg><svg viewBox="0 0 24 24" role="img" aria-label="Llama (Meta)"><path d="M6.915 4.03c-1.968 0-3.683 1.28-4.871 3.113C.704 9.208 0 11.883 0 14.449c0 .706.07 1.369.21 1.973a6.624 6.624 0 0 0 .265.86 5.297 5.297 0 0 0 .371.761c.696 1.159 1.818 1.927 3.593 1.927 1.497 0 2.633-.671 3.965-2.444.76-1.012 1.144-1.626 2.663-4.32l.756-1.339.186-.325c.061.1.121.196.183.3l2.152 3.595c.724 1.21 1.665 2.556 2.47 3.314 1.046.987 1.992 1.22 3.06 1.22 1.075 0 1.876-.355 2.455-.843a3.743 3.743 0 0 0 .81-.973c.542-.939.861-2.127.861-3.745 0-2.72-.681-5.357-2.084-7.45-1.282-1.912-2.957-2.93-4.716-2.93-1.047 0-2.088.467-3.053 1.308-.652.57-1.257 1.29-1.82 2.05-.69-.875-1.335-1.547-1.958-2.056-1.182-.966-2.315-1.303-3.454-1.303zm10.16 2.053c1.147 0 2.188.758 2.992 1.999 1.132 1.748 1.647 4.195 1.647 6.4 0 1.548-.368 2.9-1.839 2.9-.58 0-1.027-.23-1.664-1.004-.496-.601-1.343-1.878-2.832-4.358l-.617-1.028a44.908 44.908 0 0 0-1.255-1.98c.07-.109.141-.224.211-.327 1.12-1.667 2.118-2.602 3.358-2.602zm-10.201.553c1.265 0 2.058.791 2.675 1.446.307.327.737.871 1.234 1.579l-1.02 1.566c-.757 1.163-1.882 3.017-2.837 4.338-1.191 1.649-1.81 1.817-2.486 1.817-.524 0-1.038-.237-1.383-.794-.263-.426-.464-1.13-.464-2.046 0-2.221.63-4.535 1.66-6.088.454-.687.964-1.226 1.533-1.533a2.264 2.264 0 0 1 1.088-.285z"/></svg></div></div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out wide"><span class="io-l"><span>risposta (output)</span></span><b>«Forse è stanco.»</b></div>
  </div>
</div>

<p class="var-foot fragment" data-fragment-index="1">I modelli non comprendono il <span class="bb-tx">testo</span>:<br>comprendono solo <span class="bb-nu">numeri</span>.*</p>

<p class="fn fragment" data-fragment-index="1">* Sono i numeri veri che GPT-4o usa per queste due frasi.</p>

Note: Da fuori l'LLM è una scatola nera: entra una domanda, il prompt, ed esce una risposta, l'output. Lo usiamo così tutti i giorni, in chat o con le API. Il problema è che dentro la scatola non c'è testo: un LLM lavora solo su numeri. Prima di tutto, quindi, il testo va diviso in pezzi piccoli, che poi diventano numeri.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Token

<p class="rm-q">Il modello non vede il testo: vede numeri, uno per token.</p>

<div class="lkp" style="--n:6"><span class="lkp-l">testo</span><span class="t">Il</span><span class="t">␣gat</span><span class="t">to</span><span class="t">␣dorm</span><span class="t">e</span><span class="t">.</span><span class="lkp-l v">vocabolario*</span><span class="a">↓</span><span class="a">↓</span><span class="a">↓</span><span class="a">↓</span><span class="a">↓</span><span class="a">↓</span><span class="lkp-l">il modello riceve</span><span class="n">8438</span><span class="n">31975</span><span class="n">935</span><span class="n">22870</span><span class="n">68</span><span class="n">13</span></div>

<div class="tube-row"><svg class="tube2" viewBox="0 0 540 270" role="img" aria-label="Un tubetto di dentifricio con «token» sulla fascia in fondo; accanto la definizione"><defs><linearGradient id="tb2-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="tb2-s0"/><stop offset="0.32" class="tb2-s1"/><stop offset="0.55" class="tb2-s1"/><stop offset="1" class="tb2-s2"/></linearGradient><linearGradient id="tb2-o" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="tb2-o0"/><stop offset="0.35" class="tb2-o1"/><stop offset="1" class="tb2-o2"/></linearGradient></defs><g transform="translate(28 196) rotate(-15)"><path d="M70,-24 C88,-24 92,-34 105,-34 L470,-62 L470,62 L105,34 C92,34 88,24 70,24 Z" fill="url(#tb2-g)" class="tb2-body"/><polygon points="340,-52 470,-62 470,62 340,52" class="tb2-band"/><polygon points="340,-52 470,-62 470,62 340,52" fill="url(#tb2-o)"/><rect x="469" y="-65" width="16" height="130" rx="3" class="tb2-seal"/><line x1="472" y1="-58" x2="484" y2="-58" class="tb2-sr"/><line x1="472" y1="-50" x2="484" y2="-50" class="tb2-sr"/><line x1="472" y1="-42" x2="484" y2="-42" class="tb2-sr"/><line x1="472" y1="-34" x2="484" y2="-34" class="tb2-sr"/><line x1="472" y1="-26" x2="484" y2="-26" class="tb2-sr"/><line x1="472" y1="-18" x2="484" y2="-18" class="tb2-sr"/><line x1="472" y1="-10" x2="484" y2="-10" class="tb2-sr"/><line x1="472" y1="-2" x2="484" y2="-2" class="tb2-sr"/><line x1="472" y1="6" x2="484" y2="6" class="tb2-sr"/><line x1="472" y1="14" x2="484" y2="14" class="tb2-sr"/><line x1="472" y1="22" x2="484" y2="22" class="tb2-sr"/><line x1="472" y1="30" x2="484" y2="30" class="tb2-sr"/><line x1="472" y1="38" x2="484" y2="38" class="tb2-sr"/><line x1="472" y1="46" x2="484" y2="46" class="tb2-sr"/><line x1="472" y1="54" x2="484" y2="54" class="tb2-sr"/><rect x="0" y="-28" width="72" height="56" rx="7" fill="url(#tb2-g)" class="tb2-cap"/><line x1="8" y1="-27" x2="8" y2="27" class="tb2-rib"/><line x1="14" y1="-27" x2="14" y2="27" class="tb2-rib"/><line x1="20" y1="-27" x2="20" y2="27" class="tb2-rib"/><line x1="26" y1="-27" x2="26" y2="27" class="tb2-rib"/><line x1="32" y1="-27" x2="32" y2="27" class="tb2-rib"/><line x1="38" y1="-27" x2="38" y2="27" class="tb2-rib"/><line x1="44" y1="-27" x2="44" y2="27" class="tb2-rib"/><line x1="50" y1="-27" x2="50" y2="27" class="tb2-rib"/><line x1="56" y1="-27" x2="56" y2="27" class="tb2-rib"/><line x1="62" y1="-27" x2="62" y2="27" class="tb2-rib"/><text x="405" y="12" text-anchor="middle" class="tb2-w">token</text></g></svg><p class="tube-def">L'unità minima in cui si divide il testo. Per il modello è un <b>atomo indivisibile</b> associato a un solo numero.</p></div>

<p class="fn">* Vocabolario o200k_base (OpenAI): 200.019 pezzi, ognuno con il suo numero; misurato con tiktoken.</p>

Note: Il vocabolario è una lista fissa di pezzi di testo, ognuno con il suo numero: o200k_base ne ha 200.019, compresi i token speciali in fondo (come &lt;|endofprompt|&gt;, che vediamo nella domanda 2). Il testo si taglia in pezzi, ogni pezzo si cerca nella lista, e al modello arriva solo la sequenza dei numeri: 8438, 31975, 935, 22870, 68, 13.

<!-- tags: all -->

---

<!-- .slide: class="real steps example" -->
## Token

<div class="ex-corner lab fragment current-visible" data-fragment-index="1"><span>Lab</span></div>

<div class="spl">
  <div class="sp-l fragment fade-out" data-fragment-index="1"><div class="sp-row"><div class="tok-chips sp-chips"><span>Il</span><span class="on">gatto</span><span>dorme</span><span>.</span></div><div class="sp-n w"><span class="sp-ar">↙</span><b>4</b> token</div></div><div class="sp-h w">Parola</div><div class="sp-pc"><span class="ok">✓ semplice, leggibile</span><span class="ko">✗ vocabolario enorme: ogni forma flessa è un token a sé*</span><span class="ko ex">✗ <span class="sp-ex"><span class="lab">parola nuova:</span><span class="w">smartworkando</span><span class="arr">→</span><span class="unk">[UNK]</span></span></span></div><p class="fn sp-fn">* Qui il <b>vocabolario</b> è l'elenco dei token, non un dizionario: dove il dizionario ha solo «dormire», qui servono <b>dorme, dormono, dormiva…</b></p></div>
  <div class="sp-l fragment current-visible" data-fragment-index="1"><div class="sp-row"><div class="tok-chips sp-chips sm"><span>I</span><span>l</span><span>␣</span><span class="on">g</span><span class="on">a</span><span class="on">t</span><span class="on">t</span><span class="on">o</span><span>␣</span><span>d</span><span>o</span><span>r</span><span>m</span><span>e</span><span>.</span></div><div class="sp-n c"><span class="sp-ar">↙</span><b>15</b> token</div></div><div class="sp-h c">Carattere</div><div class="sp-pc"><span class="ok">✓ vocabolario piccolo: 100 simboli*</span><span class="ko">✗ sequenze lunghe: una lettera da sola non dice niente</span><span class="ok ex">✓ <span class="sp-ex"><span class="lab">parola nuova:</span><span class="w">smartworkando</span><span class="arr">→</span><span class="ch">s</span><span class="ch">m</span><span class="ch">a</span><span class="ch">r</span><span class="ch">t</span><span class="ch">w</span><span class="ch">o</span><span class="ch">r</span><span class="ch">k</span><span class="ch">a</span><span class="ch">n</span><span class="ch">d</span><span class="ch">o</span></span></span></div><p class="fn sp-fn">* Il vocabolario del <b>lab Shakespeare GPT</b>, che taglia per carattere.</p></div>
  <div class="sp-l fragment" data-fragment-index="2"><div class="sp-row"><div class="tok-chips sp-chips"><span>Il</span><span class="on">␣gat</span><span class="on">to</span><span>␣dorm</span><span>e</span><span>.</span></div><div class="sp-n f"><span class="sp-ar">↙</span><b>6</b> token</div></div><div class="sp-h f">Frammento</div><div class="sp-pc"><span class="ok">✓ vocabolario: circa 200.000 frammenti*</span><span class="ko">✗ i pezzi dipendono dai testi di addestramento</span><span class="ok ex">✓ <span class="sp-ex"><span class="lab">parola nuova:</span><span class="w">smartworkando</span><span class="arr">→</span><span class="fr">smart</span><span class="fr">work</span><span class="fr">ando</span></span></span></div><p class="fn sp-fn">* <b>o200k_base</b> di OpenAI (GPT-4o): <b>GPT, Claude e Llama</b> usano tutti i frammenti. Il simbolo <b>␣</b> è lo spazio, che fa parte del token.</p></div>
</div>

Note: La stessa frase tagliata in tre modi. Per parola: 4 pezzi, ma il vocabolario deve contenere ogni parola di ogni lingua, con tutte le sue forme (dorme, dormono, dormiva…), e una parola che non c'è diventa [UNK], «sconosciuta». Per carattere: 15 pezzi, il vocabolario è piccolissimo (nel lab Shakespeare GPT sono 100 simboli), ma le sequenze sono lunghe e il modello deve imparare da zero che g-a-t-t-o è un gatto. Per frammento: 6 pezzi, le parole frequenti restano intere, le altre si compongono da pezzi più piccoli che si ripetono (radici, desinenze); il vocabolario si impara dai testi di addestramento, quindi quanto è efficiente dipende da quei testi (lo vediamo nella domanda 4). È la scelta di tutti gli LLM di oggi. Frammenti misurati con tiktoken (o200k_base).

<!-- tags: all -->

---

<!-- .slide: class="real steps" -->
## LLM

<p class="ld-def">Un modello che <b>prevede il token successivo</b>.</p>

<p class="ld-sub">Legge tutto il testo, scrive un token alla volta.</p>

<div class="ld-row"><div class="ld-q">«Perché il gatto non salta?»</div><div class="ld-ar">→</div><div class="ld-box">LLM</div><div class="ld-ar">→</div><div class="tok-chips sp-chips ld-out"><span class="fragment" data-fragment-index="1">Forse</span><span class="fragment" data-fragment-index="2">␣è</span><span class="fragment" data-fragment-index="4">␣stanco</span><span class="fragment" data-fragment-index="5">.</span></div></div>

<div class="ld-wrap fragment fade-out" data-fragment-index="5"><div class="ld-dist fragment" data-fragment-index="3"><svg class="ld-link fragment current-visible" data-fragment-index="4" viewBox="0 0 530 120" aria-hidden="true"><defs><marker id="ld-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="ld-ah"/></marker></defs><path d="M70,70 C70,40 410,66 410,24" class="ld-lp" marker-end="url(#ld-a)"/></svg><div class="ld-c on"><b>stanco</b><i style="--p:62"></i><span>62%*</span></div><div class="ld-c"><b>malato</b><i style="--p:18"></i><span>18%</span></div><div class="ld-c"><b>pigro</b><i style="--p:9"></i><span>9%</span></div><div class="ld-c"><b>offeso</b><i style="--p:5"></i><span>5%</span></div></div><p class="fn ld-pfn fragment" data-fragment-index="3">* Percentuali di esempio, per mostrare l'idea.</p></div>

<p class="fn ld-fn">Il token può essere una parola, un frammento o un carattere: dipende dal tokenizzatore (qui, per semplicità, parole intere).</p>

Note: La definizione, senza ancora il come: un LLM calcola il token successivo. La risposta non esce tutta insieme ma un token alla volta (qui, per semplicità, a parole intere: «Forse», « è», « stanco», «.»; i token veri di GPT-4o sono sei, For·se·␣è·␣st·anco·.), uno per clic. Come lo calcola (addestramento, attenzione) lo vediamo nelle pagine seguenti. Dopo «Forse è» compare la distribuzione del token successivo: il modello dà una probabilità a ogni candidato (qui percentuali di esempio: stanco 62%, malato 18%, pigro 9%, offeso 5%) e ne viene scelto uno; perché non sempre il primo è la domanda 6.

<!-- tags: all -->


---

<!-- .slide: class="real" -->
## Non solo LLM

<p class="rm-q">Gli altri nomi con cui se ne parla.</p>

<svg class="bubs" viewBox="0 -170 1180 800" role="img" aria-label="AI, Assistente, Chatbot, LLM, GPT, Copilot, Agente AI, Modello"><g class="bub c3"><path d="M80,514 L590,615" class="bs"/></g><g class="bub c1"><path d="M215,350 L590,615" class="bs"/></g><g class="bub c2"><path d="M400,460 L590,615" class="bs"/></g><g class="bub llm"><path d="M590,356 L590,615" class="bs"/></g><g class="bub c6"><path d="M750,447 L590,615" class="bs"/></g><g class="bub c7"><path d="M940,288 L590,615" class="bs"/></g><g class="bub c4"><path d="M1080,406 L590,615" class="bs"/></g><g class="bub c5"><path d="M1105,592 L590,615" class="bs"/></g><g class="bub c3"><ellipse cx="80" cy="430" rx="66" ry="72"/><path d="M71,514 L80,500 L89,514 Z" class="bk"/><ellipse cx="54" cy="398" rx="11" ry="17" class="bh"/><text x="80" y="440" text-anchor="middle">AI</text></g><g class="bub c1"><ellipse cx="215" cy="240" rx="92" ry="98"/><path d="M206,350 L215,336 L224,350 Z" class="bk"/><ellipse cx="178" cy="196" rx="15" ry="24" class="bh"/><text x="215" y="250" text-anchor="middle">Assistente</text></g><g class="bub c2"><ellipse cx="400" cy="370" rx="72" ry="78"/><path d="M391,460 L400,446 L409,460 Z" class="bk"/><ellipse cx="371" cy="335" rx="12" ry="19" class="bh"/><text x="400" y="380" text-anchor="middle">Chatbot</text></g><g class="bub llm"><image href="img/palloncino-llm.jpg" x="331" y="-211" width="518" height="691" class="fl-img"/></g><g class="bub c6"><ellipse cx="750" cy="375" rx="56" ry="60"/><path d="M741,447 L750,433 L759,447 Z" class="bk"/><ellipse cx="728" cy="348" rx="9" ry="14" class="bh"/><text x="750" y="385" text-anchor="middle">GPT</text></g><g class="bub c7"><ellipse cx="940" cy="200" rx="70" ry="76"/><path d="M931,288 L940,274 L949,288 Z" class="bk"/><ellipse cx="912" cy="166" rx="11" ry="18" class="bh"/><text x="940" y="210" text-anchor="middle">Copilot</text></g><g class="bub c4"><ellipse cx="1080" cy="300" rx="88" ry="94"/><path d="M1071,406 L1080,392 L1089,406 Z" class="bk"/><ellipse cx="1045" cy="258" rx="14" ry="23" class="bh"/><text x="1080" y="310" text-anchor="middle">Agente AI</text></g><g class="bub c5"><ellipse cx="1105" cy="505" rx="70" ry="75"/><path d="M1096,592 L1105,578 L1114,592 Z" class="bk"/><ellipse cx="1077" cy="471" rx="11" ry="18" class="bh"/><text x="1105" y="515" text-anchor="middle">Modello</text></g><circle cx="590" cy="615" r="7" class="bkn"/></svg>

Note: Nei giornali, sui social e nelle riunioni queste parole si scambiano di continuo: «l'AI», «ChatGPT», «il chatbot», «l'agente» indicano la stessa cosa. Non sono sinonimi: l'LLM è il modello; l'AI generativa è la famiglia più ampia (anche immagini e audio); modello fondazionale è il termine di Stanford per un modello generale da adattare, oggi quasi sempre un LLM; il chatbot è l'interfaccia che conversa; l'assistente fa azioni semplici su richiesta; l'agente ha un ciclo di controllo e degli strumenti e porta a termine un compito. Il lavoro del consulente: parlare la lingua del cliente, ma quando si progetta con gli specialisti usare i termini giusti.

<!-- tags: all -->


---

<!-- .slide: class="real" -->
## Le parole sono importanti!*

<svg class="nest" viewBox="0 0 1120 480" role="img" aria-label="Insiemi uno dentro l'altro: AI, machine learning, deep learning, transformer, LLM; un'ellisse tratteggiata inclinata, NLP, attraversa i livelli dall'alto a destra e contiene l'LLM; una freccia: i token nascono qui">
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
<defs><pattern id="nlp-h" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="12" class="nest-hatch"/></pattern></defs>
<ellipse cx="885" cy="293" rx="211" ry="62" transform="rotate(-51.1 885 293)" class="nest-nlpf"/>
<text x="560" y="312" text-anchor="middle" class="nest-n">Transformer</text>
<text x="560" y="338" text-anchor="middle" class="nest-d">architetture in cui ogni token pesa tutti gli altri</text>
<ellipse cx="560" cy="418" rx="240" ry="56" class="nest-hot"/>
<text x="560" y="400" text-anchor="middle" class="nest-n hot">LLM</text>
<text x="560" y="425" text-anchor="middle" class="nest-d hot">modelli che prevedono</text><text x="560" y="449" text-anchor="middle" class="nest-d hot">il token successivo</text>
<ellipse cx="885" cy="293" rx="211" ry="62" transform="rotate(-51.1 885 293)" class="nest-nlp"/>
<g transform="rotate(-51.1 898 277)"><rect x="708" y="260" width="380" height="32" rx="10" class="nest-nlpbg"/><text x="898" y="283" text-anchor="middle" class="nest-n nlp nlp-in">Natural Language Processing – NLP</text></g>
<defs><marker id="nlp-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nest-nlpm"/></marker></defs>
<text x="1112" y="30" text-anchor="end" class="nest-tok">i token nascono qui</text>
<path d="M1062 42 Q1064 92 1016 118" class="nest-arr" marker-end="url(#nlp-m)"/>
</svg>

<div class="pn"><img src="img/pallanuoto.jpg" alt="Un giocatore di pallanuoto in piscina allunga il braccio verso la palla"><p class="fn">* Nanni Moretti,<br>«Palombella rossa» (1989).</p></div>

Note: Le parole sono importanti (Nanni Moretti, «Palombella rossa», 1989): non sono sinonimi, ogni termine sta dentro il precedente. L'NLP, l'elaborazione del linguaggio naturale, è un campo dell'AI che attraversa i livelli: a regole (grammatiche, espressioni regolari), statistico (n-grammi, filtri antispam), con le reti neurali (word2vec), con i transformer (BERT); l'LLM ci sta tutto dentro, e la tokenizzazione delle pagine prima viene da lì. AI è il campo intero, compresi i sistemi a regole scritte a mano (i sistemi esperti, i motori degli scacchi classici). Machine learning: il programma ricava le regole dagli esempi invece di riceverle. Deep learning: machine learning con reti neurali di molti layer. Transformer: l'architettura proposta da Google nel 2017 («Attention Is All You Need»), alla base di GPT, Claude, Gemini, Llama; il suo cuore è il meccanismo di attenzione: per ogni token il modello calcola quanto pesa ciascuno degli altri token del contesto (la matrice di attenzione), così «sul» in «Il gatto è salito sul» guarda soprattutto «gatto» e «salito». LLM: un transformer molto grande, addestrato su moltissimo testo con un solo compito, prevedere il token successivo. Un modello di computer vision è deep learning ma non è un LLM; un filtro antispam classico è machine learning ma non deep learning.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## AI

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: AI, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Due modi di giocare a scacchi.</p>

<div class="coin-row chess">
<figure><span class="vlab">Deep Blue, 1997</span><img src="img/deep-blue.jpg" alt="Un grande maestro con la testa tra le mani davanti alla scacchiera; di fronte un operatore muove i pezzi per il computer, con un monitor e due armadi di calcolo"><figcaption><b class="emp">Cerca</b><b>200 milioni di posizioni al secondo</b>,<br>con parametri tarati su migliaia di partite di maestri</figcaption></figure>
<figure><span class="vlab">AlphaZero, 2017</span><img src="img/alphazero.jpg" alt="Centinaia di piccole scacchiere entrano in una rete neurale a strati, che indica una mossa su una scacchiera grande"><figcaption><b class="emp">Impara</b>Milioni di partite contro sé stesso,<br><b>60.000 posizioni al secondo</b></figcaption></figure>
</div>

<p class="var-foot">Uno calcola, l'altro ha imparato: tutti e due sono AI.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Programmazione classica

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: fuori dalle ellissi di «Le parole sono importanti!», prima del machine learning">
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

<p class="rm-q">Il dev scrive il programma, il computer lo esegue.</p>

<div class="mlg one">
  <div class="mlg-in"><div class="ml-box focus det">Programma – Regole</div><div class="ml-box">Dati</div></div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Computer</div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Risposte calcolate</div>
</div>

<p class="fn tip">💡 AI Act europeo, <b>art. 3.1</b> (definizione di «sistema di IA») e <b>considerando 12</b>: un sistema con <b>sole regole scritte da persone</b> non è un «sistema di IA».</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Machine learning

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: machine learning, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Il modello apprende dai dati, partendo dagli esempi.</p>

<div class="mlg one">
  <div class="mlg-in"><div class="ml-box">Dati<span class="mlg-ex">«Il gatto non salta perché è …»</span></div><div class="ml-box">Risposte attese<span class="mlg-ex">«stanco»</span></div></div>
  <div class="agent-arrow">→</div>
  <div class="mlg-train"><svg class="mlt" viewBox="0 0 450 250" role="img" aria-label="L'addestramento è un ciclo di trial and error: il modello prevede «felice», sbagliato; il costo misura l'errore e scende giro dopo giro; l'ottimizzatore corregge i pesi, e si ricomincia">
<defs><marker id="mlt-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="mlt-ah"/></marker></defs>
<text x="225" y="26" text-anchor="middle" class="mlt-h">↺ trial and error</text>
<rect x="115" y="40" width="220" height="74" rx="10" class="mlt-b"/>
<text x="225" y="70" text-anchor="middle" class="mlt-t">previsione</text>
<text x="225" y="100" text-anchor="middle" class="mlt-bad">felice ✗</text>
<rect x="250" y="164" width="192" height="80" rx="10" class="mlt-b"/>
<text x="346" y="194" text-anchor="middle" class="mlt-t">costo (errore)</text>
<polyline points="282,208 296,218 310,225 324,229 338,232 352,234 366,235 380,236 394,236 408,236" class="mlt-c"/>
<rect x="8" y="164" width="210" height="80" rx="10" class="mlt-b"/>
<text x="113" y="198" text-anchor="middle" class="mlt-t">ottimizzatore</text>
<text x="113" y="226" text-anchor="middle" class="mlt-s">corregge i pesi</text>
<path d="M335 98 Q384 120 366 160" class="mlt-ar" marker-end="url(#mlt-a)"/>
<path d="M246 204 H222" class="mlt-ar" marker-end="url(#mlt-a)"/>
<path d="M80 160 Q62 122 111 94" class="mlt-ar" marker-end="url(#mlt-a)"/>
</svg></div>
  <div class="agent-arrow">→</div>
  <div class="ml-box focus det">Modello – Regole</div>
</div>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Deep learning

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: deep learning, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Reti neurali multilayer: dai pixel al gatto, un layer alla volta.</p>

<svg class="nn-svg dl" viewBox="-230 0 1410 440" role="img" aria-label="Rete neurale con tre layer nascosti: i pixel in ingresso, poi bordi, forme e parti, in uscita gatto con probabilità 0,94 e cane 0,05; alcuni collegamenti mostrano il loro peso">
<defs><marker id="dl-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="dl-ah"/></marker></defs>
<image href="img/gatto-pixel.jpg" x="-225" y="125" width="190" height="200"><title>Un gatto seduto coperto da una griglia di pixel</title></image>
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
<text x="285" y="125" class="nn-w">0,8</text>
<text x="495" y="215" class="nn-w">−0,3</text>
<text x="685" y="215" class="nn-w">1,2</text>
<text x="880" y="220" class="nn-w">−0,7</text>
<rect x="110" y="4" width="120" height="432" rx="14" class="dl-io"/>
<rect x="930" y="4" width="240" height="432" rx="14" class="dl-io"/>
<text x="170" y="30" class="nn-h" text-anchor="middle">ingresso</text>
<text x="170" y="58" class="nn-hs" text-anchor="middle">pixel</text>
<circle cx="170" cy="110" r="20" class="nn-bg"/><circle cx="170" cy="110" r="20" class="nn-node edge"/>
<circle cx="170" cy="187" r="20" class="nn-bg"/><circle cx="170" cy="187" r="20" class="nn-node edge"/>
<circle cx="170" cy="263" r="20" class="nn-bg"/><circle cx="170" cy="263" r="20" class="nn-node edge"/>
<circle cx="170" cy="340" r="20" class="nn-bg"/><circle cx="170" cy="340" r="20" class="nn-node edge"/>
<text x="400" y="30" class="nn-h" text-anchor="middle">layer 1</text>
<text x="400" y="58" class="nn-hs" text-anchor="middle">bordi</text>
<circle cx="400" cy="95" r="20" class="nn-bg"/><circle cx="400" cy="95" r="20" class="nn-node"/>
<circle cx="400" cy="160" r="20" class="nn-bg"/><circle cx="400" cy="160" r="20" class="nn-node"/>
<circle cx="400" cy="225" r="20" class="nn-bg"/><circle cx="400" cy="225" r="20" class="nn-node"/>
<circle cx="400" cy="290" r="20" class="nn-bg"/><circle cx="400" cy="290" r="20" class="nn-node"/>
<circle cx="400" cy="355" r="20" class="nn-bg"/><circle cx="400" cy="355" r="20" class="nn-node"/>
<text x="590" y="30" class="nn-h" text-anchor="middle">layer 2</text>
<text x="590" y="58" class="nn-hs" text-anchor="middle">forme</text>
<circle cx="590" cy="95" r="20" class="nn-bg"/><circle cx="590" cy="95" r="20" class="nn-node"/>
<circle cx="590" cy="160" r="20" class="nn-bg"/><circle cx="590" cy="160" r="20" class="nn-node"/>
<circle cx="590" cy="225" r="20" class="nn-bg"/><circle cx="590" cy="225" r="20" class="nn-node"/>
<circle cx="590" cy="290" r="20" class="nn-bg"/><circle cx="590" cy="290" r="20" class="nn-node"/>
<circle cx="590" cy="355" r="20" class="nn-bg"/><circle cx="590" cy="355" r="20" class="nn-node"/>
<text x="780" y="30" class="nn-h" text-anchor="middle">layer 3</text>
<text x="780" y="58" class="nn-hs" text-anchor="middle">parti</text>
<circle cx="780" cy="95" r="20" class="nn-bg"/><circle cx="780" cy="95" r="20" class="nn-node"/>
<circle cx="780" cy="160" r="20" class="nn-bg"/><circle cx="780" cy="160" r="20" class="nn-node"/>
<circle cx="780" cy="225" r="20" class="nn-bg"/><circle cx="780" cy="225" r="20" class="nn-node"/>
<circle cx="780" cy="290" r="20" class="nn-bg"/><circle cx="780" cy="290" r="20" class="nn-node"/>
<circle cx="780" cy="355" r="20" class="nn-bg"/><circle cx="780" cy="355" r="20" class="nn-node"/>
<text x="980" y="30" class="nn-h" text-anchor="middle">uscita</text>
<circle cx="980" cy="170" r="20" class="nn-bg"/><circle cx="980" cy="170" r="20" class="nn-node out"/>
<circle cx="980" cy="280" r="20" class="nn-bg"/><circle cx="980" cy="280" r="20" class="nn-node edge"/>
<text x="1016" y="179" class="nn-tok key">gatto 0,94</text>
<text x="1016" y="289" class="nn-tok">cane 0,05</text>
<path d="M380 385 V398 H800 V385" class="nn-brace"/>
<text x="590" y="432" class="nn-hs" text-anchor="middle">layer nascosti: «deep» vuol dire tanti</text>
</svg>

<p class="var-foot">Ogni collegamento è un peso, un numero: imparare vuol dire trovare quelli giusti.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## <span class="ini-b">L</span>arge <span class="ini-t">L</span>anguage <span class="ini-m">M</span>odel

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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
  <div class="l3"><svg class="cube" viewBox="0 0 200 192" aria-hidden="true"><path d="M8 48 L46 12 H190 L152 48 Z" class="cb-top"/><path d="M152 48 L190 12 V150 L152 186 Z" class="cb-side"/><rect x="8" y="48" width="144" height="138" rx="4" class="cb-front"/><text x="80" y="160" text-anchor="middle" class="cb-l">L</text></svg><span class="l3-w">Large</span><span class="l3-g">grande</span><span class="l3-d">miliardi di pesi, addestrati su migliaia di miliardi di token*</span></div>
  <div class="l3"><svg class="cube" viewBox="0 0 200 192" aria-hidden="true"><path d="M8 48 L46 12 H190 L152 48 Z" class="cb-top"/><path d="M152 48 L190 12 V150 L152 186 Z" class="cb-side"/><rect x="8" y="48" width="144" height="138" rx="4" class="cb-front"/><text x="80" y="160" text-anchor="middle" class="cb-l">L</text></svg><span class="l3-w">Language</span><span class="l3-g">linguaggio</span><span class="l3-d">testo in ingresso, testo in uscita, a token, come nella scatola nera</span></div>
  <div class="l3"><svg class="cube" viewBox="0 0 200 192" aria-hidden="true"><path d="M8 48 L46 12 H190 L152 48 Z" class="cb-top"/><path d="M152 48 L190 12 V150 L152 186 Z" class="cb-side"/><rect x="8" y="48" width="144" height="138" rx="4" class="cb-front"/><text x="80" y="160" text-anchor="middle" class="cb-l">M</text></svg><span class="l3-w">Model</span><span class="l3-g">modello</span><span class="l3-d">regole imparate dai dati, non scritte dal dev</span></div>
</div>

<p class="var-foot">Come abbiamo visto: dato un testo, prevede il token successivo.</p>

<p class="fn">* Llama 3 (Meta, 2024): circa 70 miliardi di pesi nel modello 70B, addestrato su oltre 15.000 miliardi di token.</p>

Note: Prima di vedere come si addestra e come si usa, la sigla. Large: grande per numero di pesi, miliardi, e per quantità di testo con cui si addestra, migliaia di miliardi di token. Language: lavora sul linguaggio, testo dentro e testo fuori, tagliato in token come nelle pagine dei token. Model: è un modello nel senso del machine learning, regole imparate dai dati e non scritte dal dev. Tutto si riduce a una cosa: dato un testo, prevede il token successivo. L'addestramento insegna a farlo, l'inferenza lo fa.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## LLM <span class="ttl-phase">(addestramento)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Preparazione: vocabolario e transformer fissi, pesi casuali.</p>

<div class="cut3">
  <div class="c3">
    <div class="c3-h">Vocabolario</div>
    <div class="tok-chips one"><span>Il</span><span>␣gat</span><span>to</span><span>␣dorm</span><span>e</span><span>…</span></div>
    <div class="c3-n"><b>128.000</b> token*</div>
    <div class="c3-pc"><span>i frammenti delle pagine dei token</span></div>
  </div>
  <div class="c3">
    <div class="c3-h">Transformer</div>
    <div class="tok-chips stack"><span>layer 80 · 64 head</span><span>…</span><span>layer 3 · 64 head</span><span>layer 2 · 64 head</span><span>layer 1 · 64 head</span></div>
    <div class="c3-n"><b>8.192</b> numeri per vettore*</div>
    <div class="c3-pc"><span>dimensioni del transformer: scelte prima, poi fisse</span></div>
  </div>
  <div class="c3 on">
    <div class="c3-h">Pesi</div>
    <svg class="tv" viewBox="0 0 420 180" role="img" aria-label="Un token e il suo vettore in colonna: 0,02, −0,71, puntini, 0,44; in tutto 8.192 numeri">
<defs><marker id="tv-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" class="tv-ah"/></marker></defs>
<rect x="2" y="64" width="104" height="48" class="tv-box"/><text x="54" y="96" text-anchor="middle" class="tv-tok">token</text>
<path d="M114 88 H160" class="tv-ar" marker-start="url(#tv-a)" marker-end="url(#tv-a)"/>
<path d="M186 6 Q162 88 186 170" class="tv-par"/><path d="M290 6 Q314 88 290 170" class="tv-par"/>
<text x="238" y="40" text-anchor="middle" class="tv-n">0,02</text>
<text x="238" y="78" text-anchor="middle" class="tv-n">−0,71</text>
<text x="238" y="114" text-anchor="middle" class="tv-n">⋮</text>
<text x="238" y="160" text-anchor="middle" class="tv-n">0,44</text>
<path d="M318 12 H326 V164 H318" class="tv-br"/>
<text x="334" y="84" class="tv-l">8.192</text><text x="334" y="108" class="tv-l">numeri</text>
</svg>
    <div class="c3-pc"><span>all'inizio i pesi sono casuali</span></div>
    <svg class="tv-more" viewBox="0 0 200 84" role="img" aria-label="Altri pesi, ancora da scoprire: una carta con il punto interrogativo"><rect x="4" y="22" width="186" height="56" rx="8" class="tv-mbox"/><text x="104" y="57" text-anchor="middle" class="tv-mt">altri pesi</text><g transform="rotate(-12 4 50)"><rect x="-24" y="10" width="56" height="79" rx="7" class="tv-card"/><text x="4" y="67" text-anchor="middle" class="tv-q">?</text></g></svg>
  </div>
</div>

<p class="var-foot">Il modello non sa ancora niente: prevede a caso.</p>

<p class="fn">* Llama 3 (Meta, 2024): vocabolario di <b>128.256 token</b>; nel modello 70B, <b>80 layer</b>, <b>64 head</b> per layer, <b>8.192 numeri</b> per vettore, circa <b>70 miliardi di pesi</b>. <b>8.192 = 64 head × 128 numeri</b>: il vettore si divide fra le head; è una <b>potenza di 2</b>, comoda per i calcoli sulla <b>GPU</b>.</p>

Note: Primo passo dell'addestramento: la preparazione. Prima di addestrare si decidono tre cose. Il vocabolario: l'elenco dei token, i frammenti visti nelle pagine dei token; in Llama 3 sono 128.256 e non cambiano più. Le dimensioni del transformer: quanti layer (80 in Llama 3 70B), quante head in ogni layer (64) e quanti numeri ha ogni vettore (8.192); anche queste sono scelte di progetto, fisse. I pesi: tutti i numeri che il modello userà per calcolare, circa 70 miliardi; all'inizio sono casuali, tutti, non solo gli embedding. Con i pesi casuali il modello prevede il token successivo a caso: l'addestramento serve a correggerli.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## LLM <span class="ttl-phase">(addestramento)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">In ogni head, tre matrici di pesi casuali: W<sub>Q</sub>, W<sub>K</sub>, W<sub>V</sub>.</p>

<svg class="wq" viewBox="0 0 1200 420" role="img" aria-label="Il layer 1 con le sue 64 head (head 1, 2, 3, …, 64), e così per 80 layer; dentro la head 1 la matrice W_Q disegnata come rete: 8.192 numeri del vettore del token collegati ai 128 della query, ogni linea è un peso (una evidenziata, 0,8); la stessa rete in tabella è la griglia W_Q, con la stessa cella evidenziata; accanto W_K e W_V, uguali, per la key e il value; pesi casuali in grigio. Con un testo producono la matrice di attenzione, in ambra tratteggiato: non si salva, nasce dal testo">
<defs><marker id="wq-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="wq-ah"/></marker></defs>
<rect x="0" y="4" width="160" height="50" rx="10" class="wq-layer"/><text x="80" y="37" text-anchor="middle" class="wq-lt">layer 1</text>
<rect x="200" y="4" width="112" height="50" rx="10" class="eb-tok"/><text x="256" y="37" text-anchor="middle" class="eb-w">head 1</text>
<rect x="330" y="4" width="112" height="50" rx="10" class="eb-tok far"/><text x="386" y="37" text-anchor="middle" class="eb-w">head 2</text>
<rect x="460" y="4" width="112" height="50" rx="10" class="eb-tok far"/><text x="516" y="37" text-anchor="middle" class="eb-w">head 3</text>
<rect x="720" y="4" width="112" height="50" rx="10" class="eb-tok far"/><text x="776" y="37" text-anchor="middle" class="eb-w">head 64</text>
<text x="646" y="37" text-anchor="middle" class="eb-more">…</text>
<text x="850" y="37" class="wq-x">… × 80 layer</text>
<path d="M200 54 L60 96 M312 54 L860 96" class="wq-z"/>
<rect x="60" y="96" width="800" height="290" rx="14" class="wq-zone"/>
<g transform="rotate(-12 60 382)"><rect x="35" y="347" width="50" height="70" rx="6" class="tv-card"/><text x="60" y="396" text-anchor="middle" class="wq-q">?</text></g><text x="96" y="410" class="wq-more">altri pesi</text>
<text x="160" y="134" text-anchor="middle" class="wq-cl">vettore del token</text>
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
<text x="238" y="186" text-anchor="middle" class="wq-w">0,8</text>
<text x="160" y="368" text-anchor="middle" class="wq-cs">8.192</text>
<text x="330" y="368" text-anchor="middle" class="wq-cs">128</text>
<path d="M366 240 H420" class="wq-ar" marker-end="url(#wq-a)"/>
<text x="393" y="226" text-anchor="middle" class="wq-cs">in tabella</text>
<text x="502" y="134" text-anchor="middle" class="wq-n">W<tspan class="wq-sub" dy="6">Q</tspan><tspan class="wq-nm" dy="-6"> pesi per la query</tspan></text>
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
<text x="432" y="187" class="wq-w" text-anchor="end">0,8</text>
<text x="502" y="345" text-anchor="middle" class="wq-cs">ogni cella è un peso:</text>
<text x="502" y="370" text-anchor="middle" class="wq-cs">8.192 × 128, casuali*</text>
<text x="758" y="140" text-anchor="middle" class="wq-n sm">W<tspan class="wq-sub" dy="5">K</tspan><tspan class="wq-nm" dy="-5"> pesi per la key</tspan></text>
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
<text x="758" y="250" text-anchor="middle" class="wq-n sm">W<tspan class="wq-sub" dy="5">V</tspan><tspan class="wq-nm" dy="-5"> pesi per il value</tspan></text>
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
<text x="758" y="352" text-anchor="middle" class="wq-cs">come W<tspan class="wq-sub" dy="4">Q</tspan></text>
<path d="M872 240 H962" class="wq-ar" marker-end="url(#wq-a)"/>
<text x="917" y="226" text-anchor="middle" class="wq-ql">+ un testo</text>
<rect x="975" y="165" width="150" height="150" rx="8" class="wq-att"/>
<g transform="rotate(-12 978 168)"><rect x="953" y="133" width="50" height="70" rx="6" class="wq-card"/><text x="978" y="182" text-anchor="middle" class="wq-q">?</text></g>
<text x="1050" y="236" text-anchor="middle" class="wq-at">matrice di</text>
<text x="1050" y="262" text-anchor="middle" class="wq-at">attenzione</text>
<text x="1050" y="350" text-anchor="middle" class="wq-as">non si salva: nasce dal testo</text>
</svg>

<p class="var-foot">Si salvano le matrici W, uguali per ogni testo; non l'attenzione, che cambia a ogni frase.</p>

<p class="fn">* Llama 3 70B: <b>80 layer × 64 head = 5.120 head</b>; <b>8.192 / 64 = 128</b>. In Llama 3 le head <b>condividono K e V</b> a <b>gruppi di 8</b>.</p>

Note: Sempre la preparazione. Dentro ogni layer ci sono 64 head, e ogni head ha tre matrici di pesi: W_Q, W_K, W_V. Ognuna trasforma il vettore di un token (8.192 numeri) in un vettore più corto, di 128 numeri (8.192 diviso 64 head): la query, la key e il value. All'inizio i numeri delle tre matrici sono casuali, come tutti gli altri pesi. La matrice di attenzione invece qui non c'è: nasce solo quando passa un testo, dalle query e dalle key dei suoi token, e cambia con ogni frase. Per questo l'addestramento salva le matrici W, non l'attenzione. 80 layer per 64 head fanno 5.120 head, ognuna con le sue tre matrici. A voce, sulla carta con il punto interrogativo: anche noi, quando costruiamo una frase con un inciso, per continuare dobbiamo tener conto di quello che è stato detto prima, del soggetto, del predicato, del complemento. «Il gatto, visto dal vicino, non salta perché è stanco»: per dire «stanco» bisogna ricordarsi del gatto, saltando l'inciso. È il lavoro della matrice di attenzione, che si vedrà con il transformer.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Prestare attenzione

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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

<svg class="att0" viewBox="0 0 1200 370" role="img" aria-label="La frase «Il gatto, visto dal vicino, non salta perché è stanco»: un arco ambra va da «stanco» a «gatto», saltando l'inciso in grigio. In alto la carta con il punto interrogativo della pagina prima">
<defs><marker id="at-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="at-ah"/></marker></defs>
<rect x="1030" y="6" width="130" height="120" rx="8" class="wq-att"/><text x="1095" y="62" text-anchor="middle" class="at-at">matrice di</text><text x="1095" y="86" text-anchor="middle" class="at-at">attenzione</text>
<g transform="rotate(-12 1032 2)"><rect x="1007" y="-33" width="50" height="70" rx="6" class="wq-card"/><text x="1032" y="16" text-anchor="middle" class="wq-q">?</text></g>
<text x="1095" y="150" text-anchor="middle" class="wq-as">nasce dal testo</text>
<g transform="translate(0,70)"><path d="M1010 176 C 1010 60, 233 60, 233 172" class="at-arc" marker-end="url(#at-a)"/>
<text x="622" y="76" text-anchor="middle" class="at-l">«stanco» guarda «gatto»</text>
<text x="120" y="210" class="at-s" xml:space="preserve"><tspan>«Il </tspan><tspan class="at-k">gatto</tspan><tspan class="at-i">, visto dal vicino,</tspan><tspan> non salta perché è </tspan><tspan class="at-k">stanco</tspan><tspan>»</tspan></text>
<path d="M294 228 V236 H591 V228" class="at-br"/>
<text x="443" y="264" text-anchor="middle" class="at-il">l'inciso: si salta</text>
</g>
</svg>

<p class="var-foot">Analisi logica: soggetto, predicato, complemento.</p>

Note: Una parentesi prima del ciclo di addestramento: la carta con il punto interrogativo della pagina prima. Anche noi, quando costruiamo una frase con un inciso, per continuare dobbiamo tener conto di quello che è stato detto prima: il soggetto, il predicato, il complemento. Per dire «stanco» bisogna ricordarsi che si parla del gatto, saltando tutto l'inciso: il vicino non c'entra. La matrice di attenzione fa questo, per ogni token: decide quanto guardare ognuno dei token prima. Qui solo l'idea; i numeri e la matrice vera arrivano con il transformer.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## LLM <span class="ttl-phase">(addestramento)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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

<svg class="tr loop" viewBox="0 0 1200 370" role="img" aria-label="La frase «Il gatto non salta perché è …» entra nella tabella degli embedding (una riga per token); il vettore passa dal layer 1 al layer 2 fino al layer 80, ognuno con le sue W_Q, W_K, W_V, sempre di 8.192 numeri; il modello prevede «pigro», la parola vera è «stanco»: errore. Ritorno: l'errore scende dal layer 80 al layer 1, corregge le W di ogni layer e infine la riga di «gatto» nella tabella degli embedding. E si ricomincia, frase dopo frase">
<defs><marker id="trm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="tr-f"/></marker><marker id="trh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="tr-fh"/></marker></defs>
<rect x="0" y="0" width="1200" height="56" rx="10" class="tr-in"/><text x="600" y="37" class="tr-m big">«Il gatto non salta perché è …»</text>
<g transform="translate(0,50)">
<path d="M80 6 V84" class="tr-l" marker-end="url(#trm)"/>
<rect x="0" y="90" width="160" height="60" rx="10" class="tr-mod"/><text x="80" y="116" class="tr-t s">embedding</text><text x="80" y="140" class="tr-n" text-anchor="middle">una riga per token</text>
<path d="M202 68 V60 H726 V68" class="tr-br"/><text x="464" y="52" class="tr-n h fx" text-anchor="middle">il vettore passa di layer in layer: sempre 8.192 numeri</text>
<path d="M166 120 H196" class="tr-l" marker-end="url(#trm)"/>
<path d="M348 120 H378" class="tr-l" marker-end="url(#trm)"/>
<text x="555" y="128" class="tr-dots" text-anchor="middle">…</text>
<path d="M732 120 H762" class="tr-l" marker-end="url(#trm)"/>
<rect x="202" y="90" width="140" height="60" rx="10" class="tr-mod"/><text x="272" y="116" class="tr-t s">layer 1</text><text x="272" y="140" class="tr-n" text-anchor="middle">W<tspan class="tr-sub" dy="4">Q</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">K</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">V</tspan></text>
<rect x="384" y="90" width="140" height="60" rx="10" class="tr-mod"/><text x="454" y="116" class="tr-t s">layer 2</text><text x="454" y="140" class="tr-n" text-anchor="middle">W<tspan class="tr-sub" dy="4">Q</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">K</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">V</tspan></text>
<rect x="586" y="90" width="140" height="60" rx="10" class="tr-mod"/><text x="656" y="116" class="tr-t s">layer 80</text><text x="656" y="140" class="tr-n" text-anchor="middle">W<tspan class="tr-sub" dy="4">Q</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">K</tspan><tspan dy="-4"> · W</tspan><tspan class="tr-sub" dy="4">V</tspan></text>
<text x="823" y="80" class="tr-n" text-anchor="middle">prevede</text><rect x="768" y="90" width="110" height="60" rx="8" class="tr-bad"/><text x="823" y="127" class="tr-m s">pigro</text>
<text x="947" y="80" class="tr-n" text-anchor="middle">parola vera</text><rect x="892" y="90" width="110" height="60" rx="8" class="tr-ok"/><text x="947" y="127" class="tr-m s">stanco</text>
<path d="M1006 120 H1026" class="tr-l" marker-end="url(#trm)"/>
<rect x="1032" y="90" width="130" height="60" rx="10" class="tr-err"/><text x="1097" y="127" class="tr-t s in">errore</text>
<path d="M1097 156 V236 H80 V158" class="tr-l h back" marker-end="url(#trh)"/>
<path d="M656 236 V158" class="tr-l h back" marker-end="url(#trh)"/>
<path d="M454 236 V158" class="tr-l h back" marker-end="url(#trh)"/>
<path d="M272 236 V158" class="tr-l h back" marker-end="url(#trh)"/>
<text x="1085" y="224" class="tr-n h fx" text-anchor="end">← ritorno: dal layer 80 al layer 1</text>
<text x="0" y="262" class="tr-n h fx">corregge la riga di «gatto»</text>
<text x="464" y="262" class="tr-n h fx" text-anchor="middle">corregge le W di ogni layer</text>
<text x="0" y="306" class="tr-rep">↺ e si ricomincia, frase dopo frase: oltre 15.000 miliardi di token*</text>
</g>
</svg>

<p class="var-foot">Ogni frase corregge un po' tutti i pesi: vettori e matrici W.</p>

<p class="fn">* Llama 3 (Meta, 2024): oltre <b>15.000 miliardi di token</b> di addestramento.</p>

Note: Secondo passo dell'addestramento: il ciclo. Andata: il testo entra, ogni token prende la sua riga dalla tabella degli embedding, che sta all'ingresso, prima del layer 1 (all'inizio casuale); il vettore passa di layer in layer, dal layer 1 all'80, sempre di 8.192 numeri, e ogni layer ha le sue matrici W_Q, W_K, W_V; e il modello prevede il token successivo, qui «pigro». La parola vera era «stanco»: c'è un errore. Ritorno: l'errore torna indietro dal layer 80 al layer 1 e l'ottimizzatore corregge un poco tutti i pesi che hanno contribuito, le matrici W e i vettori dei token di quella frase. Ogni correzione dipende dalla frase: per questo gatto e micio, che compaiono in frasi simili, finiscono vicini. Poi si ricomincia con la frase dopo, per migliaia di miliardi di token. Le matrici di attenzione e query, key, value non si correggono: si ricalcolano ogni volta dalle W aggiornate.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Embedding <span class="ttl-phase">(fine addestramento)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Ogni token ha il suo vettore, salvato nel modello.</p>

<svg class="eb" viewBox="0 0 1200 340" role="img" aria-label="A sinistra il vettore di gatto all'inizio dell'addestramento, numeri casuali in grigio; dopo l'addestramento i vettori di gatto, micio e fattura come strisce di quadratini colorati: ogni numero è un peso; gatto e micio hanno strisce quasi uguali, fattura diversa. A destra lo spazio dei significati in due dimensioni: un'ellisse intorno a gatto, micio e cane, vicini; una più leggera intorno a stanco e pigro; fattura e bolletta lontane">
<path d="M160 26 V18 H518 V26" class="eb-br dim"/><text x="339" y="11" text-anchor="middle" class="eb-wl dim">all'inizio: numeri casuali</text>
<rect x="0" y="41" width="110" height="40" rx="10" class="eb-tok dim"/><text x="55" y="68" text-anchor="middle" class="eb-w dim">gatto</text><text x="124" y="69" class="eb-ar">→</text>
<rect x="160" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.41"/>
<text x="183.0" y="39" text-anchor="middle" class="eb-cn dim">0,02</text>
<rect x="212" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.30"/>
<text x="235.0" y="39" text-anchor="middle" class="eb-cn dim">−0,71</text>
<rect x="264" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.47"/>
<text x="287.0" y="39" text-anchor="middle" class="eb-cn dim">0,44</text>
<rect x="316" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.36"/>
<rect x="368" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.50"/>
<rect x="420" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.40"/>
<rect x="472" y="46" width="46" height="30" rx="5" class="eb-c dim" fill-opacity="0.44"/>
<text x="524" y="68" class="eb-more">…</text>
<text x="160" y="99" class="eb-h">↓ addestramento</text>
<path d="M160 140 V132 H518 V140" class="eb-br"/><text x="339" y="125" text-anchor="middle" class="eb-wl">ogni numero è un peso, salvato nel modello</text>
<rect x="0" y="163" width="110" height="40" rx="10" class="eb-tok near"/><text x="55" y="190" text-anchor="middle" class="eb-w">gatto</text><text x="124" y="191" class="eb-ar">→</text>
<rect x="160" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.76"/>
<text x="183.0" y="161" text-anchor="middle" class="eb-cn">0,37</text>
<rect x="212" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.14"/>
<text x="235.0" y="161" text-anchor="middle" class="eb-cn">−1,24</text>
<rect x="264" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.93"/>
<text x="287.0" y="161" text-anchor="middle" class="eb-cn">0,82</text>
<rect x="316" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.67"/>
<rect x="368" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.39"/>
<rect x="420" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.96"/>
<rect x="472" y="168" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.54"/>
<text x="524" y="190" class="eb-more">…</text>
<rect x="0" y="221" width="110" height="40" rx="10" class="eb-tok near"/><text x="55" y="248" text-anchor="middle" class="eb-w">micio</text><text x="124" y="249" class="eb-ar">→</text>
<rect x="160" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.75"/>
<text x="183.0" y="219" text-anchor="middle" class="eb-cn">0,35</text>
<rect x="212" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.20"/>
<text x="235.0" y="219" text-anchor="middle" class="eb-cn">−1,10</text>
<rect x="264" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.92"/>
<text x="287.0" y="219" text-anchor="middle" class="eb-cn">0,79</text>
<rect x="316" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.69"/>
<rect x="368" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.41"/>
<rect x="420" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.94"/>
<rect x="472" y="226" width="46" height="30" rx="5" class="eb-c near" fill-opacity="0.52"/>
<text x="524" y="248" class="eb-more">…</text>
<rect x="0" y="279" width="110" height="40" rx="10" class="eb-tok far"/><text x="55" y="306" text-anchor="middle" class="eb-w">fattura</text><text x="124" y="307" class="eb-ar">→</text>
<rect x="160" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.27"/>
<text x="183.0" y="277" text-anchor="middle" class="eb-cn">−0,91</text>
<rect x="212" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.79"/>
<text x="235.0" y="277" text-anchor="middle" class="eb-cn">0,44</text>
<rect x="264" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.57"/>
<text x="287.0" y="277" text-anchor="middle" class="eb-cn">−0,12</text>
<rect x="316" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.92"/>
<rect x="368" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.89"/>
<rect x="420" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.27"/>
<rect x="472" y="284" width="46" height="30" rx="5" class="eb-c" fill-opacity="0.85"/>
<text x="524" y="306" class="eb-more">…</text>
<rect x="560" y="30" width="640" height="300" rx="14" class="eb-sp"/><text x="580" y="60" class="eb-h">lo spazio dei significati (2 dimensioni delle 8.192*)</text>
<ellipse cx="706" cy="188" rx="136" ry="86" class="eb-cl"/><ellipse cx="918" cy="280" rx="92" ry="40" class="eb-cl lt"/>
<path d="M645 165 L705 215 L768 160 Z" class="eb-near"/><line x1="880" y1="265" x2="935" y2="290" class="eb-near"/>
<text x="852" y="196" text-anchor="start" class="eb-nl">vicini</text>
<circle cx="645" cy="165" r="8" class="eb-p near"/><text x="645" y="149" text-anchor="middle" class="eb-pl">gatto</text>
<circle cx="705" cy="215" r="8" class="eb-p near"/><text x="705" y="245" text-anchor="middle" class="eb-pl">micio</text>
<circle cx="768" cy="160" r="8" class="eb-p"/><text x="768" y="144" text-anchor="middle" class="eb-pl">cane</text>
<circle cx="880" cy="265" r="8" class="eb-p"/><text x="894" y="255" text-anchor="start" class="eb-pl">stanco</text>
<circle cx="935" cy="290" r="8" class="eb-p"/><text x="949" y="280" text-anchor="start" class="eb-pl">pigro</text>
<circle cx="1060" cy="120" r="8" class="eb-p far"/><text x="1074" y="110" text-anchor="start" class="eb-pl far">fattura</text>
<circle cx="1095" cy="165" r="8" class="eb-p far"/><text x="1109" y="155" text-anchor="start" class="eb-pl far">bolletta</text>
</svg>

<p class="var-foot sm">Vicini = usati negli stessi contesti. I numeri li impara l'addestramento.</p>

<p class="fn">* La dimensione è una scelta di progetto: 768 numeri in GPT-2, 4.096 in Llama 3 8B, 8.192 in Llama 3 70B. Numeri e posizioni di esempio.</p>

Note: Il modello ha una tabella: una riga per ogni token del vocabolario, e in ogni riga un vettore (in Llama 3 70B 8.192 numeri). Il token prende la sua riga: è sempre la stessa, qualunque sia la frase. Un numero da solo non significa niente: contano tutti insieme, come coordinate di un punto in uno spazio con migliaia di dimensioni. Nessuno calcola le distanze: l'unico obiettivo dell'addestramento resta prevedere il token successivo, e per farlo bene i token usati negli stessi contesti finiscono vicini (gatto, micio, cane), gli altri lontani (fattura). All'inizio dell'addestramento i numeri sono casuali, poi si correggono insieme a tutti gli altri pesi. Il disegno mostra 2 dimensioni delle 8.192, con posizioni di esempio. Il punteggio di attenzione, più avanti, è proprio un prodotto tra vettori: più puntano nella stessa direzione, più alto il peso.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Cercare per significato

<div class="ex-corner"><span>Demo</span></div>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Testi vicini, non lettere uguali: una parola, una frase, un paragrafo.</p>

<div class="q-ovw"><svg class="q-ov" viewBox="0 0 400 260" aria-hidden="true"><defs><marker id="qov" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="qov-ah"/></marker></defs><path d="M170 106 C 70 130, 40 200, 108 232" class="qov-ar" marker-end="url(#qov)"/><rect x="166" y="66" width="146" height="38" rx="8" class="qov-box"/><text x="204" y="92" class="qov-t">che cos'è?</text><g transform="rotate(-12 166 66)"><rect x="142" y="33" width="48" height="67" rx="6" class="qov-card"/><text x="166" y="80" text-anchor="middle" class="qov-q">?</text></g></svg></div>

<div class="sem" data-repo="Xenova/paraphrase-multilingual-MiniLM-L12-v2" data-dtype="q8" data-mb="118" data-name="MiniLM multilingue*">
  <span class="sem-q">macchina</span>
  <span class="sem-doc">Le polveri sottili superano i limiti in molte città del nord.</span>
  <span class="sem-doc">Il traffico dei veicoli diesel è la prima fonte di biossido di azoto.</span>
  <span class="sem-doc">I riscaldamenti a legna pesano sull'inquinamento invernale.</span>
  <span class="sem-doc">Le zone a basse emissioni vietano l'ingresso ai mezzi più vecchi.</span>
  <span class="sem-doc">Gli alberi in città assorbono una parte dello smog.</span>
  <span class="sem-doc">Le fabbriche devono filtrare i fumi dei camini.</span>
  <span class="sem-doc">Chi va al lavoro in bicicletta respira meno inquinanti di quanto si pensi.</span>
  <span class="sem-doc">La pioggia pulisce l'aria, ma solo per poche ore.</span>
</div>

<p class="fn">* Modello di embedding già addestrato: paraphrase-multilingual-MiniLM-L12-v2, circa <b>118 MB</b>.</p>

Note: Un esempio pratico dell'embedding appena visto. Il testo è un articolo sull'inquinamento in otto frasi, e non contiene mai «macchina» né «auto». La ricerca per parola (in SQL, WHERE frase LIKE '%macchina%') non trova niente: cerca solo quelle lettere. La ricerca per significato trasforma ogni frase e la query in un vettore, con un modello di embedding già addestrato che gira nel browser, e ordina le frasi per vicinanza: in cima il traffico dei veicoli diesel e i mezzi più vecchi. È così che funzionano i database vettoriali (pgvector, il tipo VECTOR di SQL Server 2025 e Azure SQL, Qdrant…) e il RAG. Qui il modello dà un vettore per frase, non per token. Premere «Scarica modello» prima della presentazione (circa 118 MB, poi resta nella cache del browser). Da provare anche: «aria pulita», «industria», «pedalare». Attenzione: la ricerca semantica dà sempre una classifica, anche quando nessuna frase è pertinente.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Un altro transformer

<div class="ex-corner"><span>Demo</span></div>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: transformer, nelle ellissi di «Le parole sono importanti!»">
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

<div class="q-ovw"><svg class="q-ov" viewBox="0 0 400 260" aria-hidden="true"><defs><marker id="qov" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="qov-ah"/></marker><marker id="mna" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="mn-ah"/></marker></defs><path d="M250 100 C 254 110, 254 116, 252 126" class="qov-ar" marker-end="url(#qov)"/><rect x="166" y="60" width="146" height="38" rx="8" class="qov-box"/><text x="204" y="86" class="qov-t">che cos'è?</text><g transform="rotate(-12 166 60)"><rect x="142" y="27" width="48" height="67" rx="6" class="qov-card"/><text x="166" y="74" text-anchor="middle" class="qov-q">?</text></g></svg></div>

<p class="rm-q">MiniLM*, il modello della demo: tipo BERT, non tipo GPT.</p>

<svg class="tr mini" viewBox="0 0 1200 400" role="img" aria-label="A sinistra l'addestramento, già fatto: uno, parole nascoste, «Il gatto ? sul tetto», il modello guarda le parole prima e dopo, senza maschera: la sua matrice di attenzione è piena, quella di un LLM è triangolare; due, frasi vicine, «Il traffico inquina» e «Traffic pollutes» hanno vettori vicini. A destra cosa succede con il testo della demo: una frase, i token, gli embedding di 384 numeri, 12 layer in cui ogni token guarda tutti, la media che dà un vettore per frase, il coseno con il vettore della query">
<defs><marker id="mnm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="tr-f"/></marker><marker id="mnh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="tr-fh"/></marker></defs>
<rect x="0" y="0" width="585" height="400" rx="16" class="mn-box"/>
<text x="20" y="34" class="mn-h">addestramento (già fatto)</text>
<text x="20" y="72" class="mn-s">① parole nascoste</text>
<rect x="20" y="84" width="56" height="40" rx="8" class="mn-chip"/><text x="48" y="111" class="tr-m s">Il</text>
<rect x="84" y="84" width="100" height="40" rx="8" class="mn-chip"/><text x="134" y="111" class="tr-m s">gatto</text>
<rect x="192" y="84" width="76" height="40" rx="8" class="mn-chip q"/><text x="230" y="111" class="tr-m s">?</text>
<rect x="276" y="84" width="62" height="40" rx="8" class="mn-chip"/><text x="307" y="111" class="tr-m s">sul</text>
<rect x="346" y="84" width="80" height="40" rx="8" class="mn-chip"/><text x="386" y="111" class="tr-m s">tetto</text>
<path d="M134 126 C 150 154, 210 154, 226 128" class="tr-l mn-arc" marker-end="url(#mna)"/>
<path d="M307 126 C 290 154, 246 154, 234 128" class="tr-l mn-arc" marker-end="url(#mna)"/>
<text x="438" y="111" class="mn-a">→ «dorme»</text>
<text x="20" y="180" class="mn-n">guarda le parole prima e dopo: niente maschera</text>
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
<text x="115" y="290" class="mn-n h" text-anchor="middle">MiniLM: tutti vedono tutti</text>
<text x="345" y="290" class="mn-n" text-anchor="middle">LLM: solo le parole prima</text>
<text x="20" y="320" class="mn-s">② frasi vicine</text>
<rect x="20" y="330" width="230" height="40" rx="8" class="mn-chip"/><text x="135" y="356" class="tr-m xs2">«Il traffico inquina»</text>
<text x="272" y="358" class="mn-a" text-anchor="middle">≈</text>
<rect x="296" y="330" width="230" height="40" rx="8" class="mn-chip"/><text x="411" y="356" class="tr-m xs2">«Traffic pollutes»</text>
<rect x="615" y="0" width="585" height="400" rx="16" class="mn-box"/>
<text x="635" y="34" class="mn-h">con il tuo testo (la demo)</text>
<rect x="635" y="52" width="300" height="40" rx="8" class="tr-in"/><text x="785" y="78" class="mn-b">una frase</text>
<text x="950" y="78" class="mn-n">«Le fabbriche devono…»</text>
<path d="M785 93 V104" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="108" width="300" height="40" rx="8" class="tr-in"/><text x="785" y="134" class="mn-b">token</text>
<text x="950" y="134" class="mn-n">fino a 128 token</text>
<path d="M785 149 V160" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="164" width="300" height="40" rx="8" class="tr-in"/><text x="785" y="190" class="mn-b">embedding: 384 numeri a token</text>
<text x="950" y="190" class="mn-n">come nell'LLM</text>
<path d="M785 205 V216" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="220" width="300" height="40" rx="8" class="tr-mod"/><text x="785" y="246" class="mn-b">12 layer: ogni token guarda tutti</text>
<text x="950" y="246" class="mn-n h">come nell'LLM, senza maschera</text>
<path d="M785 261 V272" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="276" width="300" height="40" rx="8" class="tr-mod"/><text x="785" y="302" class="mn-b">media → 1 vettore per frase</text>
<text x="950" y="302" class="mn-n h">solo qui</text>
<path d="M785 317 V328" class="tr-l" marker-end="url(#mnm)"/>
<rect x="635" y="332" width="300" height="40" rx="8" class="tr-in"/><text x="785" y="358" class="mn-b">coseno con il vettore della query</text>
<text x="950" y="358" class="mn-n h">il numero della demo</text>
</svg>

<p class="var-foot">Stesso transformer, compito diverso: l'LLM prevede il token dopo, MiniLM fa un vettore.</p>

<p class="fn">* paraphrase-multilingual-MiniLM-L12-v2 (Reimers e Gurevych, 2019-2020): <b>12 layer</b>, <b>384 numeri</b> per vettore, circa <b>250.000 token</b>, fino a 128 per frase.</p>

Note: Il modello della demo è anche lui un transformer, ma di un altro tipo. Gli LLM come GPT, Llama, Claude sono decoder: ogni token vede solo quelli prima (la maschera) e il compito è prevedere il token dopo. MiniLM è un encoder, come BERT: ogni token vede tutti gli altri, prima e dopo, e il risultato non è un token ma un vettore. È stato addestrato in due fasi, già fatte da altri: prima a indovinare parole nascoste in mezzo alla frase, poi su coppie di frasi con lo stesso significato, anche tradotte, perché abbiano vettori vicini. Nella demo ogni frase passa da token, embedding, 12 layer, e poi si fa la media dei vettori dei token: un vettore per frase. Il numero che vedete è il coseno tra quel vettore e quello della query. Legge al massimo 128 token: i testi lunghi si spezzano in pezzi, come nei database vettoriali.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Dove resta il modello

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
      <div class="sel">transformers-cache - http://localhost:8000</div>
      <div>Storage buckets</div>
    </div>
    <div class="devt-main">
      <div class="devt-origin">http://localhost:8000</div>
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

<p class="below">Scaricato una volta, resta nel browser: lo ritrovano tutte le slide dello stesso indirizzo.*</p>

<p class="fn">* F12 apre gli strumenti per sviluppatori (Chrome, Edge). Ogni indirizzo ha la sua cache: il deck inglese, su un'altra porta, lo riscarica.</p>

Note: Aprire gli strumenti per sviluppatori con F12 (non F11: è lo schermo intero), scheda Application, a sinistra Cache storage, voce transformers-cache. Dentro ci sono i file del modello della demo scaricati da Hugging Face: quattro voci; il file grande, 118 MB, è il modello (onnx/model_quantized.onnx), tokenizer.json (17 MB) è il suo vocabolario. Resta lì anche chiudendo il browser, finché non si cancellano i dati del sito. La cache è per indirizzo: tutte le slide del deck servite da localhost:8000 la condividono, e ci finiscono anche i modelli delle demo che arrivano dopo; il deck inglese su localhost:8001 ha la sua. Se il pannello dice «No cache storage detected», clic destro su Cache storage → Refresh Caches.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## LLM <span class="ttl-phase">(in azione)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Un solo compito: prevedere il token successivo. Poi ripetere.</p>

<svg class="lc2" viewBox="-50 0 1154 590" role="img" aria-label="In alto il prompt «Il gatto non salta perché è …»; scende nel modello, che dall'alto in basso ha il layer di ingresso (vettori: da token a vettori, verde), i layer nascosti (transformer, 80 layer, scatola chiusa) e il layer di uscita (punteggi: da vettori a punteggi, verde); a destra le probabilità: stanco 42%, pigro 21%, ferito 12%, vecchio 8%; una freccia torna al prompt: «stanco» si aggiunge, e si ricomincia">
<defs><marker id="lc2-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ch6-ah"/></marker></defs>
<rect x="0" y="0" width="1100" height="76" rx="14" class="ch6-b"/><text x="22" y="45" class="ch6-t" text-anchor="start">prompt</text>
<rect x="320" y="18" width="56" height="40" rx="8" class="lc2-chip"/><text x="348" y="45" text-anchor="middle" class="lc2-w">Il</text>
<rect x="384" y="18" width="101" height="40" rx="8" class="lc2-chip"/><text x="434" y="45" text-anchor="middle" class="lc2-w">gatto</text>
<rect x="492" y="18" width="71" height="40" rx="8" class="lc2-chip"/><text x="528" y="45" text-anchor="middle" class="lc2-w">non</text>
<rect x="572" y="18" width="101" height="40" rx="8" class="lc2-chip"/><text x="622" y="45" text-anchor="middle" class="lc2-w">salta</text>
<rect x="680" y="18" width="116" height="40" rx="8" class="lc2-chip"/><text x="738" y="45" text-anchor="middle" class="lc2-w">perché</text>
<rect x="804" y="18" width="44" height="40" rx="8" class="lc2-chip"/><text x="826" y="45" text-anchor="middle" class="lc2-w">è</text>
<rect x="856" y="18" width="44" height="40" rx="8" class="lc2-chip more"/><text x="878" y="45" text-anchor="middle" class="lc2-w">…</text>
<line x1="515" y1="78" x2="515" y2="104" class="ch6-ar" marker-end="url(#lc2-a)"/>
<g transform="translate(0,110)">
<rect x="350" y="0" width="330" height="372" rx="16" class="lc2-m"/><text x="515" y="28" text-anchor="middle" class="ch6-bl">il modello</text>
<rect x="376" y="44" width="278" height="92" rx="12" class="ch6-b io"/>
<text x="390" y="64" class="lc2-cap io">ingresso</text>
<text x="515" y="94" text-anchor="middle" class="ch6-t io">vettori</text><text x="515" y="121" text-anchor="middle" class="ch6-s io">da token a vettori</text>
<line x1="515" y1="138" x2="515" y2="152" class="ch6-ar" marker-end="url(#lc2-a)"/>
<rect x="376" y="154" width="278" height="74" rx="12" class="ch6-b tr"/>
<text x="390" y="172" class="lc2-cap tr">layer nascosti</text>
<text x="515" y="196" text-anchor="middle" class="ch6-t tr">transformer</text><text x="515" y="219" text-anchor="middle" class="ch6-s tr">80 layer*</text>
<rect x="376" y="233" width="278" height="13" rx="4" class="lc2-slice"/>
<line x1="515" y1="248" x2="515" y2="262" class="ch6-ar" marker-end="url(#lc2-a)"/>
<rect x="376" y="264" width="278" height="92" rx="12" class="ch6-b io"/>
<text x="390" y="284" class="lc2-cap io">uscita</text>
<text x="515" y="314" text-anchor="middle" class="ch6-t io">punteggi</text><text x="515" y="341" text-anchor="middle" class="ch6-s io">da vettori a punteggi*</text>
<path d="M656 310 H736" class="ch6-ar" marker-end="url(#lc2-a)"/>
<rect x="740" y="190" width="360" height="190" rx="14" class="ch6-b"/><text x="920" y="226" text-anchor="middle" class="ch6-t">probabilità</text><line x1="760" y1="242" x2="1080" y2="242" class="ch6-sep"/>
<text x="760" y="275" class="lc2-bw top">stanco</text><rect x="868" y="261" width="151" height="18" rx="5" class="lc2-bar top"/><text x="1027" y="276" class="lc2-bp top">42%</text>
<text x="760" y="305" class="lc2-bw">pigro</text><rect x="868" y="291" width="76" height="18" rx="5" class="lc2-bar"/><text x="952" y="306" class="lc2-bp">21%</text>
<text x="760" y="335" class="lc2-bw">ferito</text><rect x="868" y="321" width="43" height="18" rx="5" class="lc2-bar"/><text x="919" y="336" class="lc2-bp">12%</text>
<text x="760" y="365" class="lc2-bw">vecchio</text><rect x="868" y="351" width="29" height="18" rx="5" class="lc2-bar"/><text x="905" y="366" class="lc2-bp">8%</text>
<polygon points="376,233 376,246 280,452 280,266" class="lc2-cone"/>
<rect x="40" y="266" width="240" height="186" rx="12" class="lc2-zb"/><g transform="rotate(-12 40 266)"><rect x="10" y="224" width="60" height="84" rx="7" class="wq-card"/><text x="40" y="285" text-anchor="middle" class="lc2-q">?</text></g><text x="78" y="290" class="lc2-zt">un layer: l'attenzione</text>
<text x="128" y="317" text-anchor="end" class="lc2-mw">Il</text>
<rect x="136" y="302" width="20" height="20" class="lyr-c" fill-opacity="1.00"/>
<text x="128" y="339" text-anchor="end" class="lc2-mw">gatto</text>
<rect x="136" y="324" width="20" height="20" class="lyr-c" fill-opacity="0.18"/>
<rect x="158" y="324" width="20" height="20" class="lyr-c" fill-opacity="0.94"/>
<text x="128" y="361" text-anchor="end" class="lc2-mw">non</text>
<rect x="136" y="346" width="20" height="20" class="lyr-c" fill-opacity="0.15"/>
<rect x="158" y="346" width="20" height="20" class="lyr-c" fill-opacity="0.84"/>
<rect x="180" y="346" width="20" height="20" class="lyr-c" fill-opacity="0.26"/>
<text x="128" y="383" text-anchor="end" class="lc2-mw">salta</text>
<rect x="136" y="368" width="20" height="20" class="lyr-c" fill-opacity="0.14"/>
<rect x="158" y="368" width="20" height="20" class="lyr-c" fill-opacity="0.81"/>
<rect x="180" y="368" width="20" height="20" class="lyr-c" fill-opacity="0.13"/>
<rect x="202" y="368" width="20" height="20" class="lyr-c" fill-opacity="0.28"/>
<text x="128" y="405" text-anchor="end" class="lc2-mw">perché</text>
<rect x="136" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.14"/>
<rect x="158" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.57"/>
<rect x="180" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.25"/>
<rect x="202" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.37"/>
<rect x="224" y="390" width="20" height="20" class="lyr-c" fill-opacity="0.16"/>
<text x="128" y="427" text-anchor="end" class="lc2-mw on">è</text>
<rect x="136" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.15"/>
<rect x="158" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.54"/>
<rect x="180" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.21"/>
<rect x="202" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.24"/>
<rect x="224" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.25"/>
<rect x="246" y="412" width="20" height="20" class="lyr-c" fill-opacity="0.21"/>
<rect x="133" y="409" width="136" height="26" rx="3" class="lc2-row"/>

</g>
<path d="M920 492 V576 H-34 V38 H-4" class="ch6-ar" marker-end="url(#lc2-a)"/><text x="610" y="572" text-anchor="middle" class="ch6-loop">↺ scelta: «stanco» si aggiunge al testo, e si ricomincia</text></svg>

<p class="fn">* Llama 3 70B: 80 layer; un punteggio per ogni token del vocabolario (Llama 3: circa 128.000). Percentuali di esempio.</p>

Note: Tutto il percorso di un LLM, con il transformer ancora chiuso. Il testo diventa token (le pagine dei token); ogni token diventa un vettore, il suo embedding; i vettori attraversano il blocco centrale, che nei modelli di oggi è un transformer (in Mamba o RWKV è un'altra architettura, ma entra un vettore ed escono vettori); il vettore dell'ultimo token si confronta con tutti i token del vocabolario e dà un punteggio per ognuno; il softmax trasforma i punteggi in probabilità; il programma intorno al modello sceglie un token, lo aggiunge al testo e ricomincia. Il modello sono i passi dal secondo al quinto: i pesi dell'addestramento. Una risposta di 500 token sono 500 giri. Dire «prevede la parola successiva» non vuol dire «è banale»: per prevederla bene il modello ha dovuto imparare grammatica, fatti, stili, ragionamenti. In termini di rete neurale, come in «Deep learning»: i vettori sono il layer di ingresso (da token a vettori), il transformer sono i layer nascosti, i punteggi il layer di uscita (da vettori a punteggi). Se qualcuno pensa all'autoencoder o al VAE: lì l'encoder comprime l'ingresso in un collo stretto e il decoder genera partendo da un punto estratto in quel collo (un 3 nuovo); qui non c'è imbuto, il vettore resta di 8.192 numeri in tutti gli 80 layer, e GPT, Llama e Claude usano solo la parte decoder del transformer: la generazione viene dal ripetere il token successivo, estratto a sorte.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Matrice di attenzione <span class="ttl-phase">(in azione)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: transformer, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Attention: ogni parola pesa tutte quelle prima di lei.</p>

<svg class="att" viewBox="0 0 1420 500" role="img" aria-label="Matrice di attenzione di «Il gatto non salta perché è stanco»: dalla query «stanco» partono linee verso ogni parola, più spesse dove il peso è alto (52% verso «gatto»); sotto, la matrice con i pesi in percentuale di ogni parola verso quelle prima di lei; a destra la riga di «gatto»: punteggi 1,15, 2,0, −∞, −∞ diventano con il softmax 30%, 70%, 0, 0">
<g transform="rotate(-12 95 105)"><rect x="67" y="66" width="56" height="78" rx="7" class="wq-card"/><text x="95" y="123" text-anchor="middle" class="att-qc">?</text></g>
<text x="917.0" y="18" class="att-ax" text-anchor="middle">query</text>
<line x1="917.0" y1="66" x2="209.0" y2="150" class="att-q" stroke-width="1.4" stroke-opacity="0.40"/>
<line x1="917.0" y1="66" x2="327.0" y2="150" class="att-q" stroke-width="7.2" stroke-opacity="1.00"/>
<line x1="917.0" y1="66" x2="445.0" y2="150" class="att-q" stroke-width="1.6" stroke-opacity="0.43"/>
<line x1="917.0" y1="66" x2="563.0" y2="150" class="att-q" stroke-width="2.4" stroke-opacity="0.55"/>
<line x1="917.0" y1="66" x2="681.0" y2="150" class="att-q" stroke-width="1.7" stroke-opacity="0.45"/>
<line x1="917.0" y1="66" x2="799.0" y2="150" class="att-q" stroke-width="2.7" stroke-opacity="0.58"/>
<line x1="917.0" y1="66" x2="917.0" y2="150" class="att-q" stroke-width="2.0" stroke-opacity="0.48"/>
<rect x="859.0" y="26" width="116" height="40" rx="10" class="att-qbox"/><text x="917.0" y="54" class="att-qt" text-anchor="middle">stanco</text>
<text x="150" y="88" class="att-side">spessore = peso dell'attenzione</text>
<rect x="156" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="209.0" y="178" class="att-c" text-anchor="middle">Il</text>
<rect x="274" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="327.0" y="178" class="att-c key" text-anchor="middle">gatto</text>
<rect x="392" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="445.0" y="178" class="att-c" text-anchor="middle">non</text>
<rect x="510" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="563.0" y="178" class="att-c" text-anchor="middle">salta</text>
<rect x="628" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="681.0" y="178" class="att-c" text-anchor="middle">perché</text>
<rect x="746" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="799.0" y="178" class="att-c" text-anchor="middle">è</text>
<rect x="864" y="150" width="106" height="40" rx="10" class="att-tok"/><text x="917.0" y="178" class="att-c" text-anchor="middle">stanco</text>
<text x="138" y="176" class="att-ax" text-anchor="end">key</text><text x="138" y="224" class="att-ax" text-anchor="end">query</text>
<text x="138" y="254.5" class="att-r" text-anchor="end">Il</text>
<rect x="152" y="234" width="114" height="27" rx="4" class="att-cell" fill-opacity="1.00"/>
<text x="209.0" y="253.5" class="att-v in" text-anchor="middle">100</text>
<text x="327.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="445.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="563.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="681.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="799.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="917.0" y="253.5" class="att-dot" text-anchor="middle">–</text>
<text x="138" y="285.5" class="att-r" text-anchor="end">gatto</text>
<rect x="152" y="265" width="114" height="27" rx="4" class="att-cell" fill-opacity="0.48"/>
<text x="209.0" y="284.5" class="att-v" text-anchor="middle">30</text>
<rect x="270" y="265" width="114" height="27" rx="4" class="att-cell" fill-opacity="1.00"/>
<text x="327.0" y="284.5" class="att-v in" text-anchor="middle">70</text>
<text x="445.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="563.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="681.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="799.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="917.0" y="284.5" class="att-dot" text-anchor="middle">–</text>
<text x="138" y="316.5" class="att-r" text-anchor="end">non</text>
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
<text x="138" y="347.5" class="att-r" text-anchor="end">salta</text>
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
<text x="138" y="378.5" class="att-r" text-anchor="end">perché</text>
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
<text x="138" y="409.5" class="att-r" text-anchor="end">è</text>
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
<text x="138" y="440.5" class="att-r key" text-anchor="end">stanco</text>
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
<text x="150" y="479" class="att-side">ogni riga somma 100 · sopra la diagonale –: la maschera nasconde le parole dopo</text>
<rect x="146" y="262" width="842" height="33" rx="5" class="sm-rowmark"/>
<polygon points="988,264 988,293 1072,170 1072,440" class="sm-cone"/>
<g transform="translate(1072,170) scale(0.9) translate(-1030,-150)">
<rect x="1030" y="150" width="380" height="300" rx="14" class="sm-box"/>
<text x="1050" y="180" class="att-ax">una riga: «gatto»</text>
<text x="1080" y="214" text-anchor="middle" class="sm-col">Il</text>
<text x="1150" y="214" text-anchor="middle" class="sm-col">gatto</text>
<text x="1220" y="214" text-anchor="middle" class="sm-col">non</text>
<text x="1290" y="214" text-anchor="middle" class="sm-col">salta</text>
<text x="1050" y="236" class="sm-lab">punteggi</text>
<rect x="1050" y="244" width="60" height="34" rx="6" class="sm-c"/><text x="1080" y="267" text-anchor="middle" class="sm-v">1,15</text>
<rect x="1120" y="244" width="60" height="34" rx="6" class="sm-c"/><text x="1150" y="267" text-anchor="middle" class="sm-v">2,0</text>
<rect x="1190" y="244" width="60" height="34" rx="6" class="sm-c off"/><text x="1220" y="267" text-anchor="middle" class="sm-v off">−∞</text>
<rect x="1260" y="244" width="60" height="34" rx="6" class="sm-c off"/><text x="1290" y="267" text-anchor="middle" class="sm-v off">−∞</text>
<rect x="1330" y="244" width="60" height="34" rx="6" class="sm-c gap"/><text x="1360" y="267" text-anchor="middle" class="sm-v gap">…</text>
<text x="1050" y="310" class="sm-arr">↓ softmax</text>
<text x="1050" y="338" class="sm-lab">percentuali</text>
<rect x="1050" y="346" width="60" height="34" rx="6" class="att-cell" fill-opacity="0.45"/><text x="1080" y="369" text-anchor="middle" class="att-v">30%</text>
<rect x="1120" y="346" width="60" height="34" rx="6" class="att-cell" fill-opacity="1.0"/><text x="1150" y="369" text-anchor="middle" class="att-v in">70%</text>
<rect x="1190" y="346" width="60" height="34" rx="6" class="sm-c z"/><text x="1220" y="369" text-anchor="middle" class="sm-v z">0</text>
<rect x="1260" y="346" width="60" height="34" rx="6" class="sm-c z"/><text x="1290" y="369" text-anchor="middle" class="sm-v z">0</text>
<rect x="1330" y="346" width="60" height="34" rx="6" class="sm-c gap"/><text x="1360" y="369" text-anchor="middle" class="sm-v gap">…</text>
<text x="1050" y="412" class="att-side">percentuali che sommano 100;</text><text x="1050" y="436" class="att-side">−∞ diventa 0</text>
</g>
</svg>

<p class="var-foot">La matrice di attenzione si ricalcola per ogni testo, in ogni layer.*</p>

<p class="fn">* Valori di esempio; nei modelli veri le righe sono token e le matrici sono molte, una per «head» di attenzione.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Layer e head <span class="ttl-phase">(in azione)</span>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: transformer, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Ogni layer ha le sue matrici di attenzione.</p>

<svg class="lyr" viewBox="-24 0 1124 430" role="img" aria-label="In alto il testo in ingresso «Il gatto non salta perché è …»; a sinistra la pila dei layer: scende per il layer 1, il layer 2 e così via fino al layer 80, ed escono in basso le probabilità, stanco 42%. A destra lo zoom su un layer: l'attenzione con 64 head, una matrice per head, una evidenziata (la matrice della pagina prima), poi la rete feed-forward">
<defs><marker id="lyr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lyr-ah"/></marker></defs>
<rect x="-10" y="0" width="1090" height="50" rx="10" class="lyr-io"/><text x="4" y="18" class="lyr-cap">ingresso</text><text x="535" y="33" text-anchor="middle" class="lyr-t lyr-in">«Il gatto non salta perché è …»</text>
<rect x="40" y="372" width="400" height="44" rx="10" class="lyr-io"/><text x="52" y="388" class="lyr-cap">uscita</text><text x="262" y="401" text-anchor="middle" class="lyr-t">probabilità: <tspan class="lyr-win">stanco</tspan> 42% …</text>
<rect x="40" y="72" width="400" height="48" rx="10" class="lyr-l"/><text x="240" y="103" text-anchor="middle" class="lyr-t in">layer 1</text>
<rect x="40" y="138" width="400" height="48" rx="10" class="lyr-l z"/><text x="240" y="169" text-anchor="middle" class="lyr-t in">layer 2</text>
<text x="240" y="238" text-anchor="middle" class="lyr-dots">⋮</text>
<rect x="40" y="270" width="400" height="48" rx="10" class="lyr-l"/><text x="240" y="301" text-anchor="middle" class="lyr-t in">layer 80</text>
<path d="M30 72 H20 V318 H30" class="lyr-br"/><text x="12" y="195" text-anchor="middle" transform="rotate(-90 12 195)" class="lyr-cap">layer nascosti</text>
<line x1="240" y1="52" x2="240" y2="70" class="lyr-ar" marker-end="url(#lyr-a)"/>
<line x1="240" y1="122" x2="240" y2="136" class="lyr-ar" marker-end="url(#lyr-a)"/>
<line x1="240" y1="320" x2="240" y2="370" class="lyr-ar" marker-end="url(#lyr-a)"/>
<line x1="240" y1="188" x2="240" y2="206" class="lyr-ar" marker-end="url(#lyr-a)"/>
<line x1="240" y1="250" x2="240" y2="268" class="lyr-ar" marker-end="url(#lyr-a)"/>
<path d="M440 138 L520 76" class="lyr-zl"/><path d="M440 186 L520 410" class="lyr-zl"/>
<rect x="520" y="76" width="560" height="334" rx="14" class="lyr-zb"/><text x="540" y="98" class="lyr-zt">dentro un layer</text>
<text x="800" y="132" text-anchor="middle" class="lyr-h">matrice di attenzione · 64 head</text>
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
<text x="688" y="262" text-anchor="middle" class="lyr-mine">↑ la matrice della pagina prima</text>
<line x1="800" y1="282" x2="800" y2="312" class="lyr-ar" marker-end="url(#lyr-a)"/>
<rect x="620" y="314" width="360" height="70" rx="10" class="lyr-ff"/><text x="800" y="344" text-anchor="middle" class="lyr-t">rete feed-forward</text><text x="800" y="370" text-anchor="middle" class="lyr-s">elabora ogni token</text>
</svg>

<p class="var-foot sm">La matrice della pagina prima è una di 5.120: 64 head in ognuno degli 80 layer.*</p>

<p class="fn">* Llama 3 70B (Meta, 2024).</p>

Note: Un passo indietro, per collegare le due pagine prima: il transformer è una rete neurale fatta di tanti blocchi uguali in fila, i layer (come i layer nascosti di «Deep learning»). Il testo entra in basso, il vettore di ogni token attraversa tutti i layer e si arricchisce a ogni passaggio; dall'ultimo escono le probabilità del token successivo. Dentro ogni layer ci sono due parti: l'attenzione, con più head in parallelo, ognuna con la sua matrice (una può seguire la grammatica, un'altra a chi si riferisce un pronome), e una rete feed-forward che elabora ogni token. In Llama 3 70B sono 80 layer con 64 head ciascuno: 5.120 matrici di attenzione, e a ogni nuovo token se ne aggiunge una riga in ognuna.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Context window

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: transformer, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Ogni token del contesto è una riga e una colonna della matrice.</p>

<svg class="cw2" viewBox="0 0 1200 400" role="img" aria-label="Un terminale mostra il contesto del modello: una barra piena al 62%, 620k token su 1M, divisa in system prompt e strumenti (18k), istruzioni e memoria (6k), conversazione (410k), file letti e risultati (186k), libero (380k). A destra le risorse: la memoria della GPU per la KV cache e il calcolo per ogni token nuovo, tutte e due al 62%, crescono con il contesto">
<rect x="0" y="0" width="740" height="400" rx="16" class="cw2-term"/>
<circle cx="26" cy="24" r="7" class="cw2-dot"/><circle cx="48" cy="24" r="7" class="cw2-dot"/><circle cx="70" cy="24" r="7" class="cw2-dot"/>
<text x="370" y="30" text-anchor="middle" class="cw2-tt">contesto del modello</text><line x1="0" y1="46" x2="740" y2="46" class="cw2-sep"/>
<text x="30" y="92" class="cw2-l">context window</text><text x="710" y="92" text-anchor="end" class="cw2-pct">62%</text>
<rect x="30.0" y="108" width="12.2" height="38" class="cw2-s1"/>
<rect x="42.2" y="108" width="4.1" height="38" class="cw2-s2"/>
<rect x="46.3" y="108" width="278.8" height="38" class="cw2-s3"/>
<rect x="325.1" y="108" width="126.5" height="38" class="cw2-s4"/>
<rect x="451.6" y="108" width="258.4" height="38" class="cw2-free"/>
<rect x="30" y="108" width="680" height="38" rx="4" class="cw2-bar"/>
<text x="30" y="176" class="cw2-u">620k / 1M token</text>
<rect x="30" y="198" width="18" height="18" rx="3" class="cw2-s1"/><text x="60" y="214" class="cw2-r">system prompt e strumenti</text><text x="710" y="214" text-anchor="end" class="cw2-n">18k</text>
<rect x="30" y="234" width="18" height="18" rx="3" class="cw2-s2"/><text x="60" y="250" class="cw2-r">istruzioni e memoria</text><text x="710" y="250" text-anchor="end" class="cw2-n">6k</text>
<rect x="30" y="270" width="18" height="18" rx="3" class="cw2-s3"/><text x="60" y="286" class="cw2-r">conversazione</text><text x="710" y="286" text-anchor="end" class="cw2-n">410k</text>
<rect x="30" y="306" width="18" height="18" rx="3" class="cw2-s4"/><text x="60" y="322" class="cw2-r">file letti e risultati</text><text x="710" y="322" text-anchor="end" class="cw2-n">186k</text>
<rect x="30" y="342" width="18" height="18" rx="3" class="cw2-free"/><text x="60" y="358" class="cw2-r">libero</text><text x="710" y="358" text-anchor="end" class="cw2-n">380k</text>
<rect x="780" y="40" width="420" height="320" rx="16" class="cw2-card"/><text x="804" y="78" class="cw2-h">risorse</text>
<text x="804" y="124" class="cw2-rl">memoria della GPU · KV cache</text>
<rect x="804" y="138" width="372" height="26" rx="6" class="cw2-gt"/><rect x="804" y="138" width="231" height="26" rx="6" class="cw2-gf"/><text x="1176" y="190" text-anchor="end" class="cw2-gp">62%</text>
<text x="804" y="190" class="cw2-rs">cresce a ogni token*</text>
<text x="804" y="244" class="cw2-rl">calcolo per ogni token nuovo</text>
<rect x="804" y="258" width="372" height="26" rx="6" class="cw2-gt"/><rect x="804" y="258" width="231" height="26" rx="6" class="cw2-gf"/><text x="1176" y="310" text-anchor="end" class="cw2-gp">62%</text>
<text x="804" y="310" class="cw2-rs">la riga nuova è lunga quanto il contesto</text>
</svg>

<p class="var-foot">Più contesto: righe più lunghe, più memoria, più calcolo, e un'attenzione più diluita.</p>

<p class="fn">* Numeri di esempio. Nei modelli recenti il contesto arriva a 1M di token. La KV cache tiene key e value dei token già letti: in Llama 3 70B circa 0,33 MB per token, 42 GB a 128.000 token.</p>

Note: La context window è tutto il testo che il modello rilegge a ogni token: istruzioni, strumenti, memoria, la conversazione, i file letti. Ogni token è una riga e una colonna della matrice di attenzione: a ogni token nuovo si calcola una riga lunga quanto tutto il contesto. Per non rifare il resto, il modello tiene in memoria key e value dei token già letti, la KV cache, che cresce con il contesto: in Llama 3 70B circa 0,33 MB per token (80 layer × 8 head per key e value × 128 numeri × 2 × 2 byte), 42 GB a 128.000 token, oltre al modello. Per questo il contesto ha un limite e costa: più memoria della GPU, più calcolo per token, e un'attenzione più diluita. Numeri della barra di esempio; nei modelli recenti il limite arriva a 1M di token.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Compattazione

<div class="ex-corner"><span>Esempio</span></div>

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: transformer, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">In Claude Code: alla soglia, il contesto si riassume e si continua.</p>

<svg class="lx cw cmp" viewBox="0 -16 1192 372" role="img" aria-label="Prima: la barra del contesto usato si riempie fino al 93%, vicino alla soglia: system prompt e strumenti, CLAUDE.md e memoria, una conversazione lunga, file letti e risultati dei tool. Al primo clic parte la compattazione: una richiesta a parte, il modello scrive il riassunto. Al secondo clic, dopo: la barra con system prompt e strumenti, CLAUDE.md e memoria riletti da disco, il riassunto, gli ultimi file e lo spazio libero.">
<defs><marker id="cw1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker><marker id="cw2r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="cmp-ah"/></marker></defs>
<text x="20" y="14" class="lx-h prog">prima: quasi piena</text><text x="1172" y="16" class="cw-pct">93%</text><path d="M12 34 V26 H1180 V34" class="cmp-br"/><text x="596" y="16" text-anchor="middle" class="cmp-max">1M token</text>
<rect x="12" y="38" width="1168" height="92" rx="14" class="cw-frame"/>
<rect x="20" y="46" width="178.3" height="76" rx="8" class="ft-st"/><text x="109.2" y="79.0" class="ft-d">system prompt</text><text x="109.2" y="105.0" class="ft-s">e strumenti</text>
<rect x="204.3" y="46" width="166.8" height="76" rx="8" class="ft-st c2"/><text x="287.7" y="79.0" class="ft-d">CLAUDE.md</text><text x="287.7" y="105.0" class="ft-s">e memoria</text>
<rect x="377.1" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="443.3" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="509.6" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="575.8" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="642.0" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="708.3" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="774.5" y="46" width="60.2" height="76" rx="8" class="cw-blk"/><rect x="840.8" y="46" width="60.2" height="76" rx="8" class="cw-blk"/>
<text x="639.0" y="152" class="cw-lab">conversazione lunga: ore di messaggi, comandi, tentativi</text>
<rect x="907.0" y="46" width="178.4" height="76" rx="8" class="ft-st c4"/><text x="996.2" y="79.0" class="ft-d">file letti</text><text x="996.2" y="105.0" class="ft-s">risultati dei tool</text>
<rect x="1091.4" y="46" width="80.6" height="76" rx="8" class="cmp-free"/><path d="M1114.4 32 V136" class="cw-thr"/><text x="1114.4" y="152" class="cw-thr-l">soglia</text>
<g class="fragment" data-fragment-index="1"><text x="368" y="190" class="lx-s">compattazione: Claude Code chiede al modello</text><text x="368" y="214" class="lx-s">un riassunto, con una richiesta a parte</text><path d="M1114.4 158 V172" class="cmp-ar" marker-end="url(#cw2r)"/><text x="1188" y="194" text-anchor="end" class="cmp-n">Claude Code se ne accorge</text></g>
<g class="fragment fade-in-then-out" data-fragment-index="1"><g class="cw-spin"><circle cx="330" cy="190" r="20" class="cw-spin-bg"/><path d="M330 170 A20 20 0 0 1 350 190" class="cw-spin-arc"/></g></g>
<g class="fragment" data-fragment-index="2"><path d="M330 166 V214" class="lx-arc" marker-end="url(#cw1)"/></g>
<g class="fragment" data-fragment-index="2"><text x="20" y="242" class="lx-h">dopo</text><rect x="12" y="254" width="1168" height="92" rx="14" class="cw-frame"/><rect x="20" y="262" width="178.3" height="76" rx="8" class="ft-st"/><text x="109.2" y="295.0" class="ft-d">system prompt</text><text x="109.2" y="321.0" class="ft-s">e strumenti</text><rect x="204.3" y="262" width="235.9" height="76" rx="8" class="ft-st soft c2"/><text x="322.2" y="295.0" class="ft-d">CLAUDE.md, memoria</text><text x="322.2" y="321.0" class="ft-s">riletti da disco</text><rect x="446.2" y="262" width="201.4" height="76" rx="8" class="ft-st hot"/><text x="546.9" y="295.0" class="ft-d in">riassunto</text><text x="546.9" y="321.0" class="ft-s in">chiesto da Claude Code</text><rect x="653.6" y="262" width="132.2" height="76" rx="8" class="cw-blk c4"/><text x="719.7" y="295.0" class="ft-d">ultimi file</text><text x="719.7" y="321.0" class="ft-s">fino a 5</text><rect x="791.8" y="262" width="380.2" height="76" rx="8" class="lx-chip base"/><text x="981.9" y="307.0" class="cw-free">spazio libero</text><path d="M1114.4 248 V352" class="cw-thr"/></g>
</svg>

<p class="cw-cmd"><code>/compact focus on …</code> riassume ora · <code>/autocompact</code> sposta la soglia · <code>/clear</code> riparte da zero</p>

<p class="var-foot">Un riassunto sceglie cosa tenere: ciò che deve restare sempre va in CLAUDE.md.*</p>

<p class="fn">* Si rileggono da disco il CLAUDE.md della radice, la memoria e le regole senza <code>paths:</code>; dei file letti o modificati tornano i 5 più recenti (documentazione di Claude Code). Percentuale indicativa. 1M di token nei modelli recenti (Opus 4.7 e successivi, Sonnet 5 e successivi), 200.000 nei precedenti.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Ogni token costa

<svg class="where pin-bg" viewBox="0 0 400 256" role="img" aria-label="Dove siamo: LLM, nelle ellissi di «Le parole sono importanti!»">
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

<p class="rm-q">Una risposta di 500 token: 500 giri di tutto il modello, su GPU.</p>

<svg class="gg" viewBox="0 0 1200 400" role="img" aria-label="Tre manometri. Primo: una richiesta di testo a Gemini, mediana, 0,24 wattora su una scala da 0 a 1, più 0,26 ml d'acqua. Secondo: una richiesta a ChatGPT, in media, 0,34 wattora. Terzo: i data center nel mondo nel 2025, 485 terawattora su una scala da 0 a 1.000, con il segno del 2030 a circa 950">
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
<text x="200" y="228" class="gg-big gg-c1" text-anchor="middle">0,24<tspan class="gg-u"> Wh</tspan></text>
<text x="200" y="258" class="gg-cap" text-anchor="middle">una richiesta di testo</text>
<text x="200" y="282" class="gg-cap" text-anchor="middle">a Gemini, mediana*</text>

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
<text x="600" y="228" class="gg-big gg-c2" text-anchor="middle">0,34<tspan class="gg-u"> Wh</tspan></text>
<text x="600" y="258" class="gg-cap" text-anchor="middle">una richiesta a ChatGPT,</text>
<text x="600" y="282" class="gg-cap" text-anchor="middle">in media*</text>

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
<text x="880" y="194" class="gg-lim" text-anchor="middle">0</text><text x="1120" y="194" class="gg-lim" text-anchor="middle">1.000 TWh</text>
<text x="1000" y="228" class="gg-big gg-c3" text-anchor="middle">485<tspan class="gg-u"> TWh</tspan></text>
<text x="1000" y="258" class="gg-cap" text-anchor="middle">i data center nel mondo,</text>
<text x="1000" y="282" class="gg-cap" text-anchor="middle">2025 (+17% in un anno)*</text>


</g>
<g transform="translate(0,-20)"><path d="M0 372 Q 25 362, 50 372 Q 75 382, 100 372 Q 125 362, 150 372 Q 175 382, 200 372 Q 225 362, 250 372 Q 275 382, 300 372 Q 325 362, 350 372 Q 375 382, 400 372 Q 425 362, 450 372 Q 475 382, 500 372 Q 525 362, 550 372 Q 575 382, 600 372 Q 625 362, 650 372 Q 675 382, 700 372 Q 725 362, 750 372 Q 775 382, 800 372 Q 825 362, 850 372 Q 875 382, 900 372 Q 925 362, 950 372 Q 975 382, 1000 372 Q 1025 362, 1050 372 Q 1075 382, 1100 372 Q 1125 362, 1150 372 Q 1175 382, 1200 372 V420 H0 Z" class="gg-sea"/><path d="M84 368 C 70 386, 70 398, 84 398 C 98 398, 98 386, 84 368 Z" class="gg-drop"/><text x="108" y="404" class="gg-dl">+ 0,26 ml d'acqua a richiesta (Gemini): raffredda i data center*</text></g>
</svg>

<p class="var-foot">Poco per una risposta, tanto per miliardi di richieste al giorno.</p>

<p class="fn">* Google (agosto 2025, dati di maggio, solo testo); OpenAI, Sam Altman (giugno 2025); IEA (aprile 2026): circa 3% dell'elettricità mondiale nel 2030.</p>

Note: La conseguenza di quello che abbiamo visto con la matrice e i layer: a ogni token aggiunto il modello rifà tutto il calcolo, tutti i layer e le loro matrici di attenzione (80 in Llama 3 70B; per Gemini e ChatGPT non è pubblico), su GPU (la KV cache evita di ricalcolare le righe vecchie, ma ogni token nuovo passa comunque per tutto il modello). Il modello addestrato non basta: per usarlo servono GPU accese, quindi elettricità, e acqua per raffreddare i data center. Una risposta costa poco: Google dichiara 0,24 Wh e 0,26 ml d'acqua per la richiesta di testo mediana a Gemini (circa nove secondi di televisione, cinque gocce); OpenAI 0,34 Wh per una richiesta media a ChatGPT. Ma moltiplicato per miliardi di richieste al giorno fa i 485 TWh dei data center nel 2025 secondo l'IEA (+17% in un anno; quelli per l'AI +50%), verso circa 950 TWh nel 2030, circa il 3% dell'elettricità mondiale. I token misurano anche questo. Più contesto vuol dire più calcolo (Context window). Sono dati dichiarati dalle aziende, con metodi loro.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="1" -->
## Che cos'è un LLM?

<div class="ex-corner q"><span>Risposta 1</span></div>

<p class="answer">Un modello addestrato su enormi quantità di testi che prevede il token successivo.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>È una rete neurale: un transformer.</span></div>
  <div class="tk"><b>2</b><span>Impara da enormi quantità di testo, partendo da pesi casuali: sbaglia, l'errore torna indietro e corregge vettori e matrici.*</span></div>
  <div class="tk"><b>3</b><span>Fa una cosa sola: prevede il token successivo, un giro alla volta.</span></div>
  <div class="tk"><b>4</b><span>Per sceglierlo presta attenzione a tutto il testo precedente.</span></div>
</div>

<p class="fn">* Llama 3: oltre 15.000 miliardi di token da fonti pubbliche (Meta, 2024).</p>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://arxiv.org/abs/1706.03762" target="_blank">Vaswani et al. · «Attention Is All You Need» (2017)</a></li>
    <li><a href="https://ai.meta.com/blog/meta-llama-3/" target="_blank">Meta · «Introducing Meta Llama 3» (2024)</a></li>
    <li><a href="https://www.youtube.com/watch?v=zjkBMFhNj_g" target="_blank">Karpathy · «Intro to Large Language Models» (video, 2023)</a></li>
    <li><a href="https://www.youtube.com/watch?v=wjZofJX0v4M" target="_blank">3Blue1Brown · «But what is a GPT?» (video, 2024)</a></li>
    <li><a href="https://arxiv.org/abs/1908.10084" target="_blank">Reimers, Gurevych · «Sentence-BERT» (2019)</a></li>
    <li><a href="https://arxiv.org/abs/2510.25662" target="_blank">O'Brien et al. · i fraintendimenti degli utenti, da WildChat (2025)</a></li>
    <li><a href="https://doi.org/10.1016/S0004-3702(01)00129-1" target="_blank">Campbell, Hoane, Hsu · «Deep Blue» (2002)</a></li>
    <li><a href="https://doi.org/10.1126/science.aar6404" target="_blank">Silver et al. · AlphaZero, «Science» (2018)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa, anche per un cliente: un LLM è un caso particolare di deep learning, quindi di machine learning, quindi di AI; è una rete neurale, un transformer. Impara da enormi quantità di testo partendo da pesi casuali: sbaglia la parola, l'errore torna indietro dal layer 80 al layer 1 e corregge le matrici W e i vettori dei token; alla fine i pesi si salvano. In uso fa una cosa sola, prevedere il token successivo, e la ripete fino alla fine della risposta; per sceglierlo, a ogni token l'attenzione rilegge tutto il testo prima. Quello che sa sta nei pesi, compresso con perdita, e si ferma al cutoff: per i fatti recenti o precisi serve dargli i documenti nel contesto. Nel box: l'articolo del transformer, i numeri di Llama 3, due video che lo spiegano bene a chi sviluppa, Sentence-BERT (il modello della ricerca semantica), lo studio WildChat sui fraintendimenti degli utenti (le reazioni dell'apertura) e i due articoli su Deep Blue e AlphaZero (la pagina «AI»).

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Come vi sentite?

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="mood-scene">
<img src="img/pubblico.jpg" alt="Sei sviluppatori seduti in fila alla fine di una lunga presentazione: chi si strofina gli occhi, chi sbadiglia, chi si regge la testa; uno solo, al centro, sorride sveglio" class="mood-img">
<div class="nwp one mood mood-bubble">
  <div class="nw">
    <div class="nw-in">Il pubblico, dopo tante slide, è <span class="nw-gap"></span></div>
    <div class="nw-row top"><code>stanco</code><span class="nw-bar" style="--p:100"></span><b>87%</b></div>
    <div class="nw-row"><code>confuso</code><span class="nw-bar" style="--p:10"></span><b>9%</b></div>
    <div class="nw-row"><code>illuminato</code><span class="nw-bar" style="--p:5"></span><b>4%</b></div>
  </div>
</div>
</div>

Note: Una pausa per sdrammatizzare, dopo circa 24 pagine dense. Lo stesso riquadro delle probabilità di «LLM (in azione)» e «Un dado truccato», ma sul pubblico: «stanco» è la parola che il gatto ha usato per tutta la domanda. Dopo la risposta 1: chiedere davvero come si sentono e aprire alle domande (fascia «Q&A»), poi la domanda 2. Immagine generata con Gemini sul prompt dell'assistente, il riquadro con le probabilità è HTML.

<!-- tags: all -->

---

<!-- .slide: id="d2" class="example q-open" data-section="2 · Un LLM risponde alle domande?" -->
## Un LLM risponde alle domande?

<div class="ex-corner q"><span>Domanda 2</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«Ha capito la mia domanda.»</div>
  <div class="qt c3">«Legge la domanda, poi pensa alla risposta.»</div>
</div>

Note: Due frasi che circolano, tutte e due sullo stesso mito: il modello riceve una domanda, la capisce e ci pensa, poi risponde. Le pagine che seguono aprono la scatola: per il modello non c'è nessuna domanda, c'è un testo, e ci aggiunge il token successivo come farebbe con una frase qualsiasi; non ci sono due fasi, è sempre lo stesso giro.

<!-- tags: all -->

---

## Black box

<p class="rm-q">Una domanda entra, una risposta esce.</p>

<div class="cli-frame bb">
  <div class="agent">
    <div class="agent-io wide">prompt<br><b>«Perché il gatto non salta?»</b></div>
    <div class="agent-arrow">→</div>
    <div class="agent-core black iface">
      <div class="black-q">LLM</div>
      <div class="seg-row">
        <div class="seg"><span class="seg-dot"></span>chat</div>
        <div class="seg"><span class="seg-dot"></span>app</div>
        <div class="seg"><span class="seg-dot"></span><code>API</code></div>
      </div>
      <div class="seg-caption">l'interfaccia: definisce come viene gestita la domanda</div>
    </div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out wide"><b>«Forse è stanco.»</b></div>
  </div>
</div>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Continua il testo

<p class="rm-q">Un LLM non risponde realmente: <b>riparte</b> dal prompt e aggiunge semplicemente il token successivo.</p>

<svg class="lx cx" viewBox="0 0 814 250" role="img" aria-label="Il prompt «Perché il gatto non salta?» e la risposta scritta fin lì, «Forse è», token per token; un arco parte dal primo token e arriva al token nuovo, «stanco»">
<defs><marker id="lx1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker><marker id="lx1h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<rect x="20" y="80" width="101" height="56" rx="8" class="lx-chip p"/><text x="70.5" y="115.0" class="lx-tok p">Perché</text>
<rect x="127" y="80" width="48" height="56" rx="8" class="lx-chip p"/><text x="151.0" y="115.0" class="lx-tok p">il</text>
<rect x="181" y="80" width="88" height="56" rx="8" class="lx-chip p"/><text x="225.0" y="115.0" class="lx-tok p">gatto</text>
<rect x="275" y="80" width="62" height="56" rx="8" class="lx-chip p"/><text x="306.0" y="115.0" class="lx-tok p">non</text>
<rect x="343" y="80" width="88" height="56" rx="8" class="lx-chip p"/><text x="387.0" y="115.0" class="lx-tok p">salta</text>
<rect x="437" y="80" width="35" height="56" rx="8" class="lx-chip p"/><text x="454.5" y="115.0" class="lx-tok p">?</text>
<rect x="492" y="80" width="88" height="56" rx="8" class="lx-chip r"/><text x="536.0" y="115.0" class="lx-tok r">Forse</text>
<rect x="586" y="80" width="35" height="56" rx="8" class="lx-chip r"/><text x="603.5" y="115.0" class="lx-tok r">è</text>
<path d="M20 66 V58 H472 V66" class="lx-br"/><text x="246.0" y="46" class="lx-bl">il tuo prompt</text>
<path d="M492 66 V58 H621 V66" class="lx-br r"/><text x="556.5" y="46" class="lx-bl r">la risposta fin qui</text>
<path d="M635 108 H681" class="lx-arr" marker-end="url(#lx1)"/>
<rect x="693" y="80" width="101" height="56" rx="8" class="lx-chip out"/><text x="743.5" y="115.0" class="lx-tok out">stanco</text>
<path d="M50 140 V176 Q50 190 64 190 H729.5 Q743.5 190 743.5 176 V146" class="lx-arc" marker-end="url(#lx1h)"/><text x="70" y="216" class="lx-s">da capo, dal primo token</text>
</svg>

<p class="lx-loop">↺ «stanco» si aggiunge alla risposta, e si ricomincia</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Pre-addestramento

<p class="rm-q">Il modello appena addestrato continua il testo, all'infinito.</p>

<svg class="lx tall" viewBox="0 0 1000 455" role="img" aria-label="Il modello dopo il pre-addestramento, dopo «Perché il gatto non salta?», continua con altre domande, «Perché il cane non abbaia? …», senza fermarsi mai">
<defs><marker id="lx2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker></defs>
<rect x="246" y="0" width="114" height="56" rx="8" class="lx-chip p"/><text x="303.0" y="37" class="lx-tok p">Perché</text>
<rect x="366" y="0" width="55" height="56" rx="8" class="lx-chip p"/><text x="393.5" y="37" class="lx-tok p">il</text>
<rect x="427" y="0" width="99" height="56" rx="8" class="lx-chip p"/><text x="476.5" y="37" class="lx-tok p">gatto</text>
<rect x="532" y="0" width="70" height="56" rx="8" class="lx-chip p"/><text x="567.0" y="37" class="lx-tok p">non</text>
<rect x="608" y="0" width="99" height="56" rx="8" class="lx-chip p"/><text x="657.5" y="37" class="lx-tok p">salta</text>
<rect x="713" y="0" width="41" height="56" rx="8" class="lx-chip p"/><text x="733.5" y="37" class="lx-tok p">?</text>
<path d="M500 62 V92" class="lx-arr" marker-end="url(#lx2)"/>
<rect x="246" y="100" width="114" height="56" rx="8" class="lx-chip r"/><text x="303.0" y="137" class="lx-tok r">Perché</text>
<rect x="366" y="100" width="55" height="56" rx="8" class="lx-chip r"/><text x="393.5" y="137" class="lx-tok r">il</text>
<rect x="427" y="100" width="84" height="56" rx="8" class="lx-chip r"/><text x="469.0" y="137" class="lx-tok r">cane</text>
<rect x="517" y="100" width="70" height="56" rx="8" class="lx-chip r"/><text x="552.0" y="137" class="lx-tok r">non</text>
<rect x="593" y="100" width="114" height="56" rx="8" class="lx-chip r"/><text x="650.0" y="137" class="lx-tok r">abbaia</text>
<rect x="713" y="100" width="41" height="56" rx="8" class="lx-chip r"/><text x="733.5" y="137" class="lx-tok r">?</text>
<path d="M500 162 V192" class="lx-arr" marker-end="url(#lx2)"/>
<rect x="217" y="200" width="114" height="56" rx="8" class="lx-chip r fade"/><text x="274.0" y="237" class="lx-tok r fade">Perché</text>
<rect x="337" y="200" width="55" height="56" rx="8" class="lx-chip r fade"/><text x="364.5" y="237" class="lx-tok r fade">il</text>
<rect x="398" y="200" width="84" height="56" rx="8" class="lx-chip r fade"/><text x="440.0" y="237" class="lx-tok r fade">topo</text>
<rect x="488" y="200" width="70" height="56" rx="8" class="lx-chip r fade"/><text x="523.0" y="237" class="lx-tok r fade">non</text>
<rect x="564" y="200" width="172" height="56" rx="8" class="lx-chip r fade"/><text x="650.0" y="237" class="lx-tok r fade">squittisce</text>
<rect x="742" y="200" width="41" height="56" rx="8" class="lx-chip r fade"/><text x="762.5" y="237" class="lx-tok r fade">?</text>
<text x="500" y="300" text-anchor="middle" class="lx-dots">⋮</text>
<text x="500" y="412" text-anchor="middle" class="lx-inf">∞</text>
<text x="500" y="450" text-anchor="middle" class="lx-n bad">non sa dove finisce la domanda: non si ferma mai</text>
</svg>

Note: Il modello del ciclo della domanda 1, appena finito il pre-addestramento: ha imparato a continuare il testo, non a rispondere. Dopo «Perché il gatto non salta?» la cosa più probabile, nei testi che ha visto, è un'altra domanda, poi un'altra ancora: non sa dove finisce la domanda e non si ferma mai.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Fine tuning

<p class="rm-q">Dopo il pre-addestramento: il modello impara dove fermarsi.</p>

<svg class="lx big" viewBox="0 0 1390 150" role="img" aria-label="Dopo il fine tuning il prompt finisce con il token speciale &lt;|endofprompt|&gt;, qui finisce la domanda; il modello risponde «Forse è stanco.» e si ferma con &lt;|endoftext|&gt;">
<defs><marker id="lx2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker></defs>
<rect x="20" y="20" width="114" height="62" rx="8" class="lx-chip p"/><text x="77.0" y="61.0" class="lx-tok p">Perché</text>
<rect x="140" y="20" width="55" height="62" rx="8" class="lx-chip p"/><text x="167.5" y="61.0" class="lx-tok p">il</text>
<rect x="201" y="20" width="99" height="62" rx="8" class="lx-chip p"/><text x="250.5" y="61.0" class="lx-tok p">gatto</text>
<rect x="306" y="20" width="70" height="62" rx="8" class="lx-chip p"/><text x="341.0" y="61.0" class="lx-tok p">non</text>
<rect x="382" y="20" width="99" height="62" rx="8" class="lx-chip p"/><text x="431.5" y="61.0" class="lx-tok p">salta</text>
<rect x="487" y="20" width="41" height="62" rx="8" class="lx-chip p"/><text x="507.5" y="61.0" class="lx-tok p">?</text>
<rect x="534" y="20" width="245" height="62" rx="8" class="lx-chip sp"/><text x="656.5" y="61.0" class="lx-tok sp">&lt;|endofprompt|&gt;</text>
<text x="656.5" y="112" class="lx-lab">qui finisce la domanda</text><text x="656.5" y="136" class="lx-id">200018</text>
<path d="M787 51 H823" class="lx-arr" marker-end="url(#lx2)"/>
<rect x="835" y="20" width="99" height="62" rx="8" class="lx-chip r"/><text x="884.5" y="61.0" class="lx-tok r">Forse</text>
<rect x="940" y="20" width="41" height="62" rx="8" class="lx-chip r"/><text x="960.5" y="61.0" class="lx-tok r">è</text>
<rect x="987" y="20" width="114" height="62" rx="8" class="lx-chip r"/><text x="1044.0" y="61.0" class="lx-tok r">stanco</text>
<rect x="1107" y="20" width="41" height="62" rx="8" class="lx-chip r"/><text x="1127.5" y="61.0" class="lx-tok r">.</text>
<rect x="1154" y="20" width="216" height="62" rx="8" class="lx-chip sp"/><text x="1262.0" y="61.0" class="lx-tok sp">&lt;|endoftext|&gt;</text>
<text x="1262.0" y="112" class="lx-lab">qui si ferma</text><text x="1262.0" y="136" class="lx-id">199999</text>

</svg>

<p class="lx-loop">Il fine tuning gli insegna due token*: dove finisce la domanda e dove finisce la risposta.</p>

<p class="fn">* Token di o200k_base (OpenAI). Ogni famiglia di modelli ha i suoi nomi e numeri (formato ChatML, Llama…).</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Come si fa il fine tuning

<p class="rm-q">Stesso addestramento, altri dati: pochi, scelti, scritti da persone.</p>

<svg class="lx ft" viewBox="0 0 1200 430" role="img" aria-label="Tre fasi: pre-addestramento su migliaia di miliardi di token, il modello base continua il testo; esempi, decine di migliaia di dialoghi scritti da persone, il modello risponde e si ferma; preferenze, decine di migliaia di confronti tra due risposte. Sotto, un esempio della fase 2: il prompt con il token speciale di fine prompt e la risposta «Forse è stanco.» con il token di fine testo; l'errore si conta solo sulla risposta">
<defs><marker id="ftm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker><marker id="ftl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<rect x="0" y="0" width="360" height="172" rx="14" class="ft-st"/><path d="M14 0 H346 Q360 0 360 14 V56 H0 V14 Q0 0 14 0 Z" class="ft-band b1"/><rect x="0" y="186" width="360" height="42" rx="10" class="ft-res"/>
<text x="180.0" y="38" class="ft-h hd">1 · Pre-addestramento</text>
<text x="180.0" y="94" class="ft-d big">migliaia di miliardi</text><text x="180.0" y="124" class="ft-d big">di token</text>
<text x="180.0" y="154" class="ft-s it">web, libri, codice</text>
<text x="180.0" y="214" class="ft-r ftb">→ modello base: continua il testo</text>
<path d="M368 100 H412" class="lx-arr" marker-end="url(#ftm)"/>
<rect x="420" y="0" width="360" height="172" rx="14" class="ft-st hot"/><path d="M434 0 H766 Q780 0 780 14 V56 H420 V14 Q420 0 434 0 Z" class="ft-band b2"/><rect x="420" y="186" width="360" height="42" rx="10" class="ft-res"/>
<text x="600.0" y="38" class="ft-h hd">2 · Esempi</text>
<text x="600.0" y="94" class="ft-d big in">decine di migliaia</text><text x="600.0" y="124" class="ft-d big in">di dialoghi</text>
<text x="600.0" y="154" class="ft-s it in">scritti da persone</text>
<text x="600.0" y="214" class="ft-r ftb">→ risponde e si ferma</text>
<path d="M788 100 H832" class="lx-arr" marker-end="url(#ftm)"/>
<rect x="840" y="0" width="360" height="172" rx="14" class="ft-st soft"/><path d="M854 0 H1186 Q1200 0 1200 14 V56 H840 V14 Q840 0 854 0 Z" class="ft-band b3"/><rect x="840" y="186" width="360" height="42" rx="10" class="ft-res"/>
<text x="1020.0" y="38" class="ft-h hd">3 · Preferenze</text>
<text x="1020.0" y="94" class="ft-d big">decine di migliaia</text><text x="1020.0" y="124" class="ft-d big">di confronti</text>
<text x="1020.0" y="154" class="ft-s it">«meglio A o B?»</text>
<text x="1020.0" y="214" class="ft-r ftb">→ risposte più utili</text>
<g class="fragment">
<path d="M560 230 L544 288" class="ft-link" marker-end="url(#ftl)"/><path d="M640 230 L1040 288" class="ft-link" marker-end="url(#ftl)"/>
<g transform="translate(63 30)">
<text x="0" y="246" class="lx-n">un esempio del punto 2</text>
<rect x="0" y="262" width="365" height="46" rx="8" class="lx-chip p"/><text x="182.5" y="292" class="lx-tok p">Perché il gatto non salta?</text>
<rect x="371" y="262" width="220" height="46" rx="8" class="lx-chip sp"/><text x="481.0" y="292" class="lx-tok sp">&lt;|endofprompt|&gt;</text>
<rect x="597" y="262" width="88" height="46" rx="8" class="lx-chip r"/><text x="641.0" y="292" class="lx-tok r">Forse</text>
<rect x="691" y="262" width="35" height="46" rx="8" class="lx-chip r"/><text x="708.5" y="292" class="lx-tok r">è</text>
<rect x="732" y="262" width="101" height="46" rx="8" class="lx-chip r"/><text x="782.5" y="292" class="lx-tok r">stanco</text>
<rect x="839" y="262" width="35" height="46" rx="8" class="lx-chip r"/><text x="856.5" y="292" class="lx-tok r">.</text>
<rect x="880" y="262" width="194" height="46" rx="8" class="lx-chip sp"/><text x="977.0" y="292" class="lx-tok sp">&lt;|endoftext|&gt;</text>
<path d="M597 322 V332 H1074 V322" class="lx-br r"/><text x="835.5" y="358" class="lx-bl r">l'errore si conta solo qui</text>
</g>
</g>
</svg>

<div class="ftw">
<p class="var-foot sm">Il modello impara ancora a prevedere il token successivo: cambia il testo che vede.*</p>
<p class="fn">* InstructGPT (OpenAI, 2022): circa 13.000 esempi scritti e 33.000 prompt con risposte messe in ordine dalle persone. RLHF (con un modello di ricompensa) e DPO (direttamente sulle preferenze) sono due modi di usare i confronti.</p>
</div>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Chi pulisce i dati?

<svg class="ke" viewBox="-340 150 1492 560" role="img" aria-label="Dal Kenya sulla mappa si apre un cono verso tre dati: 1,32 dollari l'ora, 9 ore al giorno, 150-250 testi violenti a turno; accanto un giovane keniota davanti al computer, stanco e turbato">
<image href="img/kenya.jpg" x="0" y="0" width="1152" height="864"><title>La sagoma dell'Africa con il Kenya in evidenza e, accanto, un giovane keniota stanco e turbato davanti a un computer, in un ufficio affollato</title></image>
<polygon points="400,412 446,440 -20,500 -20,180" class="ke-cone"/>
<rect x="-330" y="180" width="310" height="320" rx="14" class="ke-box"/>
<text x="-305" y="216" class="ke-pl">Nairobi, Kenya</text>
<text x="-305" y="272" class="ke-n">1,32 $</text><text x="-305" y="298" class="ke-l">l'ora</text>
<text x="-305" y="352" class="ke-n">9 ore</text><text x="-305" y="378" class="ke-l">al giorno</text>
<text x="-305" y="432" class="ke-n">150–250</text><text x="-305" y="458" class="ke-l">testi violenti a turno</text>
</svg>

<p class="var-foot">Per rendere ChatGPT «gentile».*</p>

<p class="fn">* TIME (Billy Perrigo, gennaio 2023): circa 36 lavoratori di Sama per OpenAI, nel 2021-2022, per il filtro che riconosce i testi tossici; 1,32‑1,44&nbsp;$ l'ora netti. Sama dice che i testi erano 70 al giorno.</p>

Note: Il fine tuning e i filtri non nascono da soli: dietro ci sono persone. Nel 2021-2022 OpenAI ha lavorato con Sama, un'azienda di San Francisco con uffici a Nairobi: circa 36 persone leggevano ed etichettavano testi con descrizioni di violenze e abusi, per costruire il filtro che fa riconoscere a ChatGPT i contenuti tossici. Secondo l'inchiesta di TIME (Billy Perrigo, gennaio 2023, buste paga e documenti interni) dovevano leggere fra 150 e 250 testi in un turno di nove ore, per 1,32-1,44 dollari l'ora netti; alcuni hanno detto di esserne rimasti segnati. Sama dice che i testi erano 70 al giorno. OpenAI ha confermato la collaborazione. Per InstructGPT, invece, gli esempi di dialogo li hanno scritti 40 persone a contratto, tramite Upwork e Scale AI. Lo stesso lavoro oggi si estende ai robot: in India migliaia di persone si filmano con videocamere in testa mentre fanno le faccende di casa, per circa 3 dollari l'ora (Al Jazeera, NPR, 2026).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Come si fa il fine tuning, in pratica

<p class="rm-q">Lo stesso ciclo della domanda 1, con tre differenze.</p>

<svg class="tr ftp" viewBox="0 0 1200 365" role="img" aria-label="Lo stesso ciclo della domanda 1, con tre differenze.">
<defs><marker id="ftq" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<rect x="60" y="20" width="240" height="56" rx="10" class="tr-mod"/><text x="180" y="56" class="tr-t s">esempio</text>
<path d="M304 48 H326" class="tr-l h" marker-end="url(#ftq)"/>
<rect x="330" y="20" width="240" height="56" rx="10" class="tr-mod"/><text x="450" y="56" class="tr-t s">previsione</text>
<path d="M574 48 H596" class="tr-l h" marker-end="url(#ftq)"/>
<rect x="600" y="20" width="240" height="56" rx="10" class="tr-err"/><text x="720" y="56" class="tr-t s in">errore</text>
<path d="M844 48 H866" class="tr-l h" marker-end="url(#ftq)"/>
<rect x="870" y="20" width="240" height="56" rx="10" class="tr-mod"/><text x="990" y="56" class="tr-t s">corregge i pesi</text>
<path d="M990 80 V104 H180 V82" class="tr-l h back" marker-end="url(#ftq)"/>
<text x="585" y="126" class="tr-n h fx" text-anchor="middle">↺ lo stesso ciclo</text>
<rect x="0" y="160" width="380" height="200" rx="14" class="ft-st"/><path d="M14 160 H366 Q380 160 380 174 V206 H0 V174 Q0 160 14 160 Z" class="ft-band b2"/><text x="190" y="192" class="ft-h hd sm">1 · L'errore solo sulla risposta</text>
<rect x="410" y="160" width="380" height="200" rx="14" class="ft-st"/><path d="M424 160 H776 Q790 160 790 174 V206 H410 V174 Q410 160 424 160 Z" class="ft-band b2"/><text x="600" y="192" class="ft-h hd sm">2 · Correzioni piccole*</text>
<rect x="820" y="160" width="380" height="200" rx="14" class="ft-st"/><path d="M834 160 H1186 Q1200 160 1200 174 V206 H820 V174 Q820 160 834 160 Z" class="ft-band b2"/><text x="1010" y="192" class="ft-h hd sm">3 · Poche passate</text>
<rect x="20" y="240" width="160" height="50" rx="8" class="lx-chip p"/><text x="100" y="273" class="lx-tok p">prompt</text>
<rect x="190" y="240" width="170" height="50" rx="8" class="lx-chip r"/><text x="275" y="273" class="lx-tok r">risposta</text>
<path d="M190 302 V312 H360 V302" class="lx-br r"/><text x="275" y="338" class="lx-bl r">errore</text>
<text x="430" y="252" class="ft-cl">pre-addestramento</text><path d="M430 270 H740" class="ft-step"/><path d="M740 258 L770 270 L740 282 Z" class="ft-head"/>
<text x="430" y="312" class="ft-cl">fine tuning</text><path d="M430 330 H452" class="ft-step"/><path d="M452 318 L482 330 L452 342 Z" class="ft-head"/>
<text x="1010" y="262" class="ft-cl c">1 volta su migliaia di miliardi di token</text><text x="1010" y="318" class="ft-cl c on">1-3 volte su 13.000 esempi</text>
</svg>

<p class="var-foot">Non cancella quello che sa: cambia come lo dice.</p>

<p class="fn">* Nei modelli aperti il passo di correzione (learning rate) del fine tuning è di solito molto più piccolo di quello del pre-addestramento; i valori dipendono dal modello.</p>

Note: Il fine tuning non è un addestramento nuovo: è lo stesso ciclo della domanda 1, andata, errore, ritorno che corregge i pesi, ripreso sugli stessi pesi. Tre differenze. Uno: l'esempio è prompt più risposta, e l'errore si conta solo sui token della risposta, compreso il token di fine; il prompt si legge ma non si corregge. Due: le correzioni sono piccole, il passo (learning rate) è molto più basso, così il modello non dimentica quello che sa. Tre: pochi dati, passati una, due, tre volte. Per questo 13.000 esempi non cancellano migliaia di miliardi di token: spostano di pochissimo i pesi, abbastanza da cambiare la forma della risposta, non le conoscenze. Come un corso di galateo per chi ha letto una biblioteca: impara a rispondere educatamente e a fermarsi, i libri restano.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Preferenze

<p class="rm-q">Fra più risposte, una persona sceglie la migliore.*</p>

<svg class="pf" viewBox="0 0 1210 300" role="img" aria-label="Due prompt. Il primo, «Spiega la ricorsione», ha tre risposte A, B, C: un esempio semplice, una formula, una battuta; una persona sceglie A. Il secondo, «Il mio gatto non mangia», ha tre risposte: consigli e il veterinario, una diagnosi sicura, «non so»; una persona sceglie B">
<rect x="90" y="0" width="420" height="50" rx="10" class="pf-p"/><text x="300" y="33" class="pf-pt">«Spiega la ricorsione.»</text>
<path d="M300 50 C 300 80, 100 80, 100 108" class="pf-e on"/>
<path d="M300 50 C 300 80, 300 80, 300 108" class="pf-e"/>
<path d="M300 50 C 300 80, 500 80, 500 108" class="pf-e"/>
<g class="pf-sheet">
<path d="M205 110 H369 L395 136 V260 H205 Z" class="pf-pg"/>
<path d="M369 110 V136 H395" class="pf-fold"/>
<circle cx="229" cy="134" r="15" class="pf-dot"/><text x="229" y="141" class="pf-lt">B</text>
<text x="300" y="180" class="pf-tx">una formula</text>
<line x1="227" y1="228" x2="373" y2="228" class="pf-rl"/>
<line x1="227" y1="242" x2="333" y2="242" class="pf-rl"/>
<path d="M235 150 L365 240 M365 150 L235 240" class="pf-x"/>
</g>
<g class="pf-sheet">
<path d="M405 110 H569 L595 136 V260 H405 Z" class="pf-pg"/>
<path d="M569 110 V136 H595" class="pf-fold"/>
<circle cx="429" cy="134" r="15" class="pf-dot"/><text x="429" y="141" class="pf-lt">C</text>
<text x="500" y="180" class="pf-tx">una battuta</text>
<line x1="427" y1="228" x2="573" y2="228" class="pf-rl"/>
<line x1="427" y1="242" x2="533" y2="242" class="pf-rl"/>
<path d="M435 150 L565 240 M565 150 L435 240" class="pf-x"/>
</g>
<g class="pf-sheet on" transform="rotate(-4 100 185.0)">
<path d="M5 110 H169 L195 136 V260 H5 Z" class="pf-pg"/>
<path d="M169 110 V136 H195" class="pf-fold"/>
<circle cx="29" cy="134" r="15" class="pf-dot"/><text x="29" y="141" class="pf-lt">A</text>
<text x="100" y="180" class="pf-tx">un esempio</text>
<text x="100" y="208" class="pf-tx">semplice</text>
<line x1="27" y1="228" x2="173" y2="228" class="pf-rl"/>
<line x1="27" y1="242" x2="133" y2="242" class="pf-rl"/>
</g>
<g transform="rotate(-12 140 254)"><rect x="80" y="234" width="120" height="40" rx="6" class="pf-st"/><text x="140" y="262" class="pf-stt">✓ scelta</text></g>
<rect x="700" y="0" width="420" height="50" rx="10" class="pf-p"/><text x="910" y="33" class="pf-pt">«Il mio gatto non mangia.»</text>
<path d="M910 50 C 910 80, 710 80, 710 108" class="pf-e"/>
<path d="M910 50 C 910 80, 910 80, 910 108" class="pf-e on"/>
<path d="M910 50 C 910 80, 1110 80, 1110 108" class="pf-e"/>
<g class="pf-sheet">
<path d="M615 110 H779 L805 136 V260 H615 Z" class="pf-pg"/>
<path d="M779 110 V136 H805" class="pf-fold"/>
<circle cx="639" cy="134" r="15" class="pf-dot"/><text x="639" y="141" class="pf-lt">A</text>
<text x="710" y="180" class="pf-tx">una diagnosi</text>
<text x="710" y="208" class="pf-tx">sicura</text>
<line x1="637" y1="228" x2="783" y2="228" class="pf-rl"/>
<line x1="637" y1="242" x2="743" y2="242" class="pf-rl"/>
<path d="M645 150 L775 240 M775 150 L645 240" class="pf-x"/>
</g>
<g class="pf-sheet">
<path d="M1015 110 H1179 L1205 136 V260 H1015 Z" class="pf-pg"/>
<path d="M1179 110 V136 H1205" class="pf-fold"/>
<circle cx="1039" cy="134" r="15" class="pf-dot"/><text x="1039" y="141" class="pf-lt">C</text>
<text x="1110" y="180" class="pf-tx">«non so»</text>
<line x1="1037" y1="228" x2="1183" y2="228" class="pf-rl"/>
<line x1="1037" y1="242" x2="1143" y2="242" class="pf-rl"/>
<path d="M1045 150 L1175 240 M1175 150 L1045 240" class="pf-x"/>
</g>
<g class="pf-sheet on" transform="rotate(-4 910 185.0)">
<path d="M815 110 H979 L1005 136 V260 H815 Z" class="pf-pg"/>
<path d="M979 110 V136 H1005" class="pf-fold"/>
<circle cx="839" cy="134" r="15" class="pf-dot"/><text x="839" y="141" class="pf-lt">B</text>
<text x="910" y="180" class="pf-tx">consigli e il</text>
<text x="910" y="208" class="pf-tx">veterinario</text>
<line x1="837" y1="228" x2="983" y2="228" class="pf-rl"/>
<line x1="837" y1="242" x2="943" y2="242" class="pf-rl"/>
</g>
<g transform="rotate(-12 950 254)"><rect x="890" y="234" width="120" height="40" rx="6" class="pf-st"/><text x="950" y="262" class="pf-stt">✓ scelta</text></g>
</svg>

<p class="var-foot">Il modello impara a dare più spesso le risposte scelte: stesso formato, gusto diverso.</p>

<p class="fn">* Esempio inventato. In InstructGPT le persone ordinavano da 4 a 9 risposte per prompt; RLHF (con un modello di ricompensa) e DPO (direttamente sulle preferenze) sono due modi di usare le scelte.</p>

Note: La terza fase non insegna token nuovi: il formato è già quello degli esempi. Per lo stesso prompt il modello genera più risposte, e una persona sceglie la migliore, o le mette in ordine. Il modello impara a dare più spesso il tipo di risposta scelto: più chiaro, più utile, più prudente. Qui due prompt inventati, tre risposte ciascuno: per la ricorsione vince l'esempio semplice, per il gatto vince la risposta B, il consiglio di andare dal veterinario, non la diagnosi sicura.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Preferenze: come si usano

<p class="rm-q">Due strade per rendere più probabili le risposte scelte.</p>

<svg class="tr pfm" viewBox="0 0 1200 345" role="img" aria-label="Due strade per rendere più probabili le risposte scelte.">
<defs><marker id="pfq" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<rect x="0" y="0" width="580" height="270" rx="14" class="ft-st rlhf"/><path d="M14 0 H566 Q580 0 580 14 V50 H0 V14 Q0 0 14 0 Z" class="ft-band rlhf"/><text x="290" y="35" class="ft-h hd">RLHF</text>
<rect x="620" y="0" width="580" height="270" rx="14" class="ft-st dpo"/><path d="M634 0 H1186 Q1200 0 1200 14 V50 H620 V14 Q620 0 634 0 Z" class="ft-band dpo"/><text x="910" y="35" class="ft-h hd">DPO</text>
<rect x="30" y="100" width="140" height="56" rx="10" class="tr-mod"/><text x="100" y="135" class="tr-t s">risposta</text>
<path d="M174 128 H214" class="tr-l h" marker-end="url(#pfq)"/>
<rect x="220" y="86" width="150" height="84" rx="10" class="pf-judge"/><text x="295" y="135" class="tr-t s">⚖ giudice</text>
<text x="295" y="196" class="pf-sm">un modello addestrato sui voti delle persone</text>
<path d="M374 128 H414" class="tr-l h" marker-end="url(#pfq)"/>
<text x="490" y="122" class="pf-vote" text-anchor="middle">★★★★☆</text><text x="480" y="152" class="pf-sm sm2">voto alto → più probabile</text>
<rect x="650" y="90" width="190" height="56" rx="10" class="pf-good dpo"/><text x="745" y="125" class="tr-t s in">✓ scelta</text><text x="870" y="125" class="pf-up">▲ più probabile</text>
<rect x="650" y="166" width="190" height="56" rx="10" class="pf-bad"/><text x="745" y="201" class="tr-t s">✗ scartata</text><text x="870" y="201" class="pf-down">▼ meno probabile</text>
<text x="910" y="252" class="pf-sm">senza giudice</text>
<rect x="200" y="290" width="800" height="50" rx="25" class="pf-brake"/><text x="600" y="322" class="pf-bt">🛑 per tutte e due, un freno: non allontanarsi troppo dal modello di partenza</text>
</svg>

<p class="var-foot">Stesso scopo: le risposte che le persone preferiscono diventano più probabili.*</p>

<p class="fn">* RLHF: InstructGPT (OpenAI, 2022). DPO: Rafailov et al. (2023), oggi molto usato anche nei modelli aperti.</p>

Note: Le preferenze si usano in due modi. RLHF, il metodo di InstructGPT: prima si addestra un secondo modello, il giudice (modello di ricompensa), sui confronti fatti dalle persone, perché dia un voto più alto alle risposte scelte; poi il modello principale genera risposte, il giudice le vota, e i pesi si correggono per rendere più probabili quelle con voto alto. DPO, dal 2023: niente giudice; per ogni coppia, scelta e scartata, i pesi si correggono direttamente, la scelta un po' più probabile, la scartata un po' meno. In tutte e due c'è un freno: il modello non deve allontanarsi troppo da come era dopo gli esempi, altrimenti impara a compiacere il giudice invece di rispondere bene.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="2" -->
## Un LLM risponde alle domande?

<div class="ex-corner q"><span>Risposta 2</span></div>

<p class="answer">Non risponde: continua il testo, e il fine tuning gli insegna a fermarsi.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>Non c'è una domanda: c'è un testo, e il modello aggiunge il token successivo.</span></div>
  <div class="tk"><b>2</b><span>Dopo il pre-addestramento continuerebbe all'infinito.</span></div>
  <div class="tk"><b>3</b><span>Il fine tuning, con esempi scritti da persone, gli insegna dove finisce la domanda e quando fermarsi.</span></div>
  <div class="tk"><b>4</b><span>Le preferenze, scelte da persone, rendono più probabili le risposte migliori.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://arxiv.org/abs/2203.02155" target="_blank">Ouyang et al. · InstructGPT, «Training language models to follow instructions with human feedback» (2022)</a></li>
    <li><a href="https://arxiv.org/abs/2305.18290" target="_blank">Rafailov et al. · «Direct Preference Optimization» (DPO, 2023)</a></li>
    <li><a href="https://huggingface.co/blog/rlhf" target="_blank">Hugging Face · «Illustrating Reinforcement Learning from Human Feedback» (RLHF, 2022)</a></li>
    <li><a href="https://github.com/openai/openai-python/blob/release-v0.28.0/chatml.md" target="_blank">OpenAI · ChatML, i token speciali del formato chat</a></li>
    <li><a href="https://time.com/6247678/openai-chatgpt-kenya-workers/" target="_blank">TIME · i lavoratori in Kenya dietro il filtro di ChatGPT (2023)</a></li>
    <li><a href="https://www.aljazeera.com/gallery/2026/6/11/photos-indias-workers-are-training-ai-robots-to-take-their-jobs" target="_blank">Al Jazeera · i lavoratori indiani che addestrano i robot (2026)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: il modello non riceve una domanda, riceve un testo e aggiunge il token successivo, come in qualsiasi frase. Appena pre-addestrato continuerebbe all'infinito, una domanda dopo l'altra. Il fine tuning, lo stesso ciclo di correzione dei pesi con pochi esempi scritti da persone e passi piccoli, gli insegna i token che segnano dove finisce la domanda e dove fermarsi; non cancella quello che sa, cambia come lo dice. Le preferenze, scelte da persone (RLHF con un giudice, DPO direttamente sulle coppie), rendono più probabili le risposte che preferiamo. Dietro tutto questo c'è lavoro umano, spesso pagato poco. Nel box: InstructGPT, DPO, una guida illustrata a RLHF, il formato ChatML e le due inchieste sul lavoro.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Pensieri dal divano

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-joke divano">
<img src="img/divano.jpg" alt="Un uomo calvo siede sprofondato su un divano, le mani sulle ginocchia, e guarda davanti a sé assorto">
<svg class="qj-tail" viewBox="0 0 425 80" aria-hidden="true"><path d="M425 18 L4 24 L425 58"/></svg><div class="qj-said"><p>Mi vengono in mente <b>opinioni</b><br>che non condivido.*</p><p class="fn">* Altan.</p></div>
</div>

Note: Pagina «Q&A» dopo la risposta 2: domande del pubblico. La battuta è di Altan: anche a noi vengono in mente cose che non condividiamo, e non per questo le diciamo; prima di rispondere si pensa.

<!-- tags: all -->

---

<!-- .slide: id="d3" class="example q-open" data-section="3 · Un LLM sa fare una moltiplicazione?" -->
## Un LLM sa fare una moltiplicazione?

<div class="ex-corner q"><span>Domanda 3</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«È un computer: i conti li sa&nbsp;fare.»</div>
  <div class="qt c3">«Ha una calcolatrice dentro.»</div>
</div>

Note: Due risposte che si sentono spesso: un LLM gira su un computer, quindi sa contare; o ha una calcolatrice integrata. Chiedere al pubblico di provare 48731 × 9267 a mente: il modello fa più o meno lo stesso.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Senza strumenti

<p class="rm-q">Da solo, il modello genera testo: i conti li stima.</p>

<svg class="ma" viewBox="0 0 1200 310" role="img" aria-label="Due righe. «2 + 2 = ?» entra nell'LLM, che risponde 4: giusto, l'ha visto infinite volte nell'addestramento. «48731 × 9267 = ?» entra nell'LLM, che risponde 451.583.977: sbagliato, non l'ha mai visto e lo stima">
<defs><marker id="ma1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ma-f"/></marker></defs>
<rect x="0" y="0" width="1200" height="120" rx="16" class="ma-row good"/>
<rect x="20" y="20" width="290" height="80" rx="14" class="ma-in"/><text x="165" y="68" class="ma-m">2 + 2 = ?</text>
<path d="M318 60 H372" class="ma-l" marker-end="url(#ma1)"/>
<rect x="380" y="20" width="150" height="80" rx="14" class="ma-llm"/><text x="455" y="69" class="ma-t">LLM</text>
<path d="M538 60 H592" class="ma-l" marker-end="url(#ma1)"/>
<rect x="600" y="20" width="210" height="80" rx="14" class="ma-out good"/><text x="705" y="68" class="ma-m">4</text>
<text x="835" y="54" class="ma-v ok">✓ giusto</text><text x="835" y="82" class="ma-n">visto infinite volte nell'addestramento</text>
<rect x="0" y="180" width="1200" height="120" rx="16" class="ma-row bad"/>
<rect x="20" y="200" width="290" height="80" rx="14" class="ma-in"/><text x="165" y="248" class="ma-m">48731 × 9267 = ?</text>
<path d="M318 240 H372" class="ma-l" marker-end="url(#ma1)"/>
<rect x="380" y="200" width="150" height="80" rx="14" class="ma-llm"/><text x="455" y="249" class="ma-t">LLM</text>
<path d="M538 240 H592" class="ma-l" marker-end="url(#ma1)"/>
<rect x="600" y="200" width="210" height="80" rx="14" class="ma-out bad"/><text x="705" y="248" class="ma-m">451.583.977*</text>
<text x="835" y="234" class="ma-v ko">✗ sbagliato</text><text x="835" y="262" class="ma-n">mai visto: inizio e fine giusti,</text><text x="835" y="284" class="ma-n">il mezzo inventato</text>
</svg>

<p class="fn">* Risposta sbagliata di esempio. Quella giusta è <b>451.590.177</b>. Con il <b>ragionamento</b> acceso spesso ci arriva, scrivendo i passaggi. Inizio e fine giusti <b>non è una regola</b>: <b>Anthropic (2025)</b> ha visto in Claude 3.5 Haiku, <b>su un'addizione</b>, una strada che stima l'<b>ordine di grandezza</b> e una che calcola l'<b>ultima cifra</b>; <b>dipende da come il modello è stato addestrato</b>.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Fine tuning

<p class="rm-q">Fermarsi per uno strumento*</p>

<svg class="lx" viewBox="0 0 1240 440" role="img" aria-label="Tre righe. Il modello, dopo «48731 × 9267 = ?», genera il token speciale &lt;|python_tag|&gt;, la chiamata calc(48731*9267) e il token &lt;|eom_id|&gt;: si ferma e aspetta lo strumento. Il programma esegue calc(48731*9267) e restituisce 451590177, che torna al modello come messaggio dello strumento. Il modello risponde 451.590.177 e chiude con &lt;|eot_id|&gt;: ha finito">
<defs><marker id="lx3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill"/></marker><marker id="lx3h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="lx-fill-h"/></marker></defs>
<text x="168" y="34" class="lx-h">il modello</text>
<rect x="168" y="48" width="233" height="52" rx="8" class="lx-chip p"/><text x="285.0" y="81.0" class="lx-tok p">48731 × 9267 = ?</text>
<path d="M412 74 H448" class="lx-arr" marker-end="url(#lx3)"/>
<rect x="460" y="48" width="207" height="52" rx="8" class="lx-chip sp"/><text x="563.0" y="81.0" class="lx-tok sp">&lt;|python_tag|&gt;</text>
<rect x="672" y="48" width="233" height="52" rx="8" class="lx-chip r"/><text x="789.0" y="81.0" class="lx-tok r">calc(48731*9267)</text>
<rect x="912" y="48" width="154" height="52" rx="8" class="lx-chip sp"/><text x="988.5" y="81.0" class="lx-tok sp">&lt;|eom_id|&gt;</text>
<text x="988" y="124" class="lx-lab">si ferma e aspetta lo strumento</text>
<path d="M789 102 V166" class="lx-arr" marker-end="url(#lx3)"/>
<text x="672" y="188" class="lx-h prog">il programma</text>
<rect x="672" y="200" width="233" height="52" rx="8" class="lx-chip prog"/><text x="789.0" y="233.0" class="lx-tok prog">calc(48731*9267)</text>
<path d="M916 226 H952" class="lx-arr" marker-end="url(#lx3)"/>
<rect x="964" y="200" width="141" height="52" rx="8" class="lx-chip prog"/><text x="1034.0" y="233.0" class="lx-tok prog">451590177</text>
<text x="1034" y="190" class="lx-n" text-anchor="middle">esegue e restituisce il risultato</text>
<rect x="336" y="366" width="35" height="52" rx="8" class="lx-chip p"/><text x="354.0" y="399.0" class="lx-tok p">…</text>
<rect x="378" y="366" width="141" height="52" rx="8" class="lx-chip prog"/><text x="448.0" y="399.0" class="lx-tok prog">451590177</text>
<path d="M1034 254 V306 H448 V360" class="lx-back" marker-end="url(#lx3h)"/><text x="1020" y="296" class="lx-back-l" text-anchor="end">torna al modello come messaggio dello strumento</text>
<path d="M528 392 H564" class="lx-arr" marker-end="url(#lx3)"/>
<rect x="576" y="366" width="167" height="52" rx="8" class="lx-chip out"/><text x="660.0" y="399.0" class="lx-tok out">451.590.177</text>
<text x="576" y="352" class="lx-h">il modello, con il risultato nel contesto</text>
<rect x="750" y="366" width="154" height="52" rx="8" class="lx-chip sp"/><text x="826.5" y="399.0" class="lx-tok sp">&lt;|eot_id|&gt;</text>
<text x="826" y="438" class="lx-lab">ha finito</text>
</svg>

<p class="fn">* Token di Llama 3.1 (Meta): <code>&lt;|python_tag|&gt;</code> apre la chiamata, <code>&lt;|eom_id|&gt;</code> «mi fermo, aspetto il risultato», <code>&lt;|eot_id|&gt;</code> «ho finito». Altri modelli usano tag diversi per la stessa cosa.</p>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Agency

<p class="rm-q">Il modello chiede, un programma calcola, il modello scrive la risposta.</p>

<svg class="ma" viewBox="0 0 1160 300" role="img" aria-label="Un ciclo. L'utente chiede «48731 × 9267 = ?». L'LLM capisce che è un calcolo e chiede lo strumento: calc(48731*9267). Il programma, deterministico, calcola 451590177, che torna al modello. Il modello scrive la risposta all'utente: 451.590.177">
<defs><marker id="ma2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ma-f"/></marker><marker id="ma2h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ma-fh"/></marker></defs>
<rect x="20" y="70" width="160" height="210" rx="16" class="ma-in"/><image href="img/user-1.jpg" x="28" y="80" width="144" height="160" preserveAspectRatio="xMidYMid meet" class="ma-img"/><text x="100" y="268" class="ma-t u sm">utente</text>
<rect x="380" y="70" width="400" height="210" rx="18" class="ma-llm"/><text x="580" y="118" class="ma-t">LLM</text>
<circle cx="420" cy="172" r="16" class="ma-n1"/><text x="420" y="179" class="ma-nt">1</text><text x="448" y="179" class="ma-s">capisce che è un calcolo</text>
<circle cx="420" cy="228" r="16" class="ma-n1"/><text x="420" y="235" class="ma-nt">2</text><text x="448" y="235" class="ma-s">chiede lo strumento</text>
<rect x="980" y="70" width="160" height="210" rx="16" class="ma-prog"/><text x="1060" y="128" class="ma-t u">programma</text><text x="1060" y="175" class="ma-m">calc()</text><text x="1060" y="222" class="ma-n c">deterministico</text>
<path d="M188 130 H372" class="ma-l" marker-end="url(#ma2)"/><text x="280" y="108" class="ma-m s">48731 × 9267 = ?</text><text x="280" y="152" class="ma-n c">prompt</text>
<path d="M788 130 H972" class="ma-l h" marker-end="url(#ma2h)"/><text x="880" y="108" class="ma-m s">calc(48731*9267)</text><text x="880" y="152" class="ma-n c">la richiesta</text>
<path d="M972 222 H788" class="ma-l" marker-end="url(#ma2)"/><text x="880" y="208" class="ma-m s">451590177</text><text x="880" y="250" class="ma-n c">torna al modello</text>
<path d="M372 222 H188" class="ma-l h" marker-end="url(#ma2h)"/><text x="280" y="208" class="ma-m s hot">451.590.177</text><text x="280" y="250" class="ma-n c">risposta</text>
</svg>

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Da LLM ad Agente

<p class="rm-q">Un agente è un sistema software, non un modello più intelligente.</p>

<div class="ad"><div class="ad-card hot"><b>LLM</b><span>genera <strong>un token alla volta</strong> e, grazie al <strong>fine tuning</strong>, sa <strong>chiedere uno strumento</strong></span></div><div class="ad-plus">+</div><div class="ad-card loop"><b>Ciclo di controllo</b><span><strong>esegue</strong> le richieste del modello e gli <strong>rimanda il risultato</strong> nel contesto, <strong>finché non risponde</strong></span></div><div class="ad-plus">+</div><div class="ad-card tools"><b>Strumenti</b><span>programmi normali: <strong>calcolatrice</strong>, <strong>ricerca web</strong>, <strong>codice</strong></span></div></div>

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="3" -->
## Un LLM sa fare una moltiplicazione?

<div class="ex-corner q"><span>Risposta 3</span></div>

<p class="answer">Da solo no: stima. Con uno strumento sì: lo chiede, e un programma calcola.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>Da solo genera il numero come testo: per un conto mai visto, inizio e fine giusti, il mezzo inventato.</span></div>
  <div class="tk"><b>2</b><span>Il fine tuning gli insegna a fermarsi e a chiedere uno strumento, con token speciali.</span></div>
  <div class="tk"><b>3</b><span>Un programma esegue il calcolo e gli rimanda il risultato.</span></div>
  <div class="tk"><b>4</b><span>LLM + ciclo di controllo + strumenti = un agente: un sistema software, non un modello più intelligente.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://www.anthropic.com/research/building-effective-agents" target="_blank">Anthropic · «Building effective agents» (2024)</a></li>
    <li><a href="https://arxiv.org/abs/2302.04761" target="_blank">Schick et al. · «Toolformer» (2023)</a></li>
    <li><a href="https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview" target="_blank">Anthropic · documentazione «Tool use»</a></li>
    <li><a href="https://www.anthropic.com/research/tracing-thoughts-language-model" target="_blank">Anthropic · «Tracing the thoughts of a large language model»: come fa i conti (2025)</a></li>
    <li><a href="https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_1/" target="_blank">Meta · Llama 3.1, i token speciali per gli strumenti</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: da solo un LLM non calcola, genera il numero come qualsiasi testo; per un conto mai visto azzecca di solito l'inizio e la fine e inventa il mezzo (le ricerche di Anthropic mostrano due strade interne, una approssimativa e una precisa sulle ultime cifre). Il fine tuning gli insegna a fermarsi e chiedere uno strumento con token speciali (in Llama 3.1 <|python_tag|> e <|eom_id|>); un programma fa il conto e il risultato torna nel contesto. LLM, ciclo di controllo e strumenti insieme sono un agente: un sistema software, non un modello più intelligente. Con il ragionamento acceso, i modelli recenti spesso arrivano al risultato anche da soli, scrivendo i passaggi. Nel box: Anthropic sugli agenti, Toolformer, la documentazione sugli strumenti, la ricerca sui conti e il formato di Llama 3.1.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Facciamo due conti?

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-joke lavagna">
<img src="img/robot-lavagna.jpg" alt="Un robot davanti a una lavagna vuota, con il gessetto in mano, si gratta la testa; accanto una maestra con le braccia conserte lo guarda in attesa">
<div class="qj-said"><p><span class="qj-who">Maestra:</span> Quanto fa 347 × 829?</p><p><span class="qj-who">Robot:</span> Posso usare la calcolatrice?</p><p><span class="qj-who">Maestra:</span> No.</p><p><span class="qj-who">Robot:</span> Allora è <b>42</b>.*</p></div>
</div>

<p class="fn">* Douglas Adams, «Guida galattica per gli autostoppisti» (1979).</p>

Note: Pagina «Q&A» dopo la risposta 3: domande del pubblico. Il modello genera il token successivo: senza uno strumento dà la risposta che gli sembra più plausibile, e può sbagliare; per un risultato esatto serve uno strumento deterministico, come la calcolatrice. 42 è la risposta alla «domanda fondamentale sulla vita, l'universo e tutto quanto» di Douglas Adams. Il conto vero: 347 × 829 = 287.663.

<!-- tags: all -->

---

<!-- .slide: id="d4" class="example q-open" data-section="4 · In che lingua pensa un LLM?" -->
## In che lingua pensa un LLM?

<div class="ex-corner q"><span>Domanda 4</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«Pensa in inglese, poi traduce.»</div>
  <div class="qt c3">«Pensa in italiano, la lingua del dolce stil novo.»</div>
</div>

Note: Due risposte opposte: il modello pensa in inglese e poi traduce (in cosa lo dice il relatore), oppure pensa in italiano, la lingua del dolce stil novo. Chiedere al pubblico: chi pensa la prima, chi la seconda? Nelle pagine che seguono le smontiamo tutte e due.

<!-- tags: all -->

---

## Il mito della traduzione

<p class="rm-q">Come lo immaginano in molti:</p>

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

<div class="pin-bg pin-badge human"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/><path d="M17.599 6.5a3 3 0 0 0 .399-1.375"/><path d="M6.003 5.125A3 3 0 0 0 6.401 6.5"/><path d="M3.477 10.896a4 4 0 0 1 .585-.396"/><path d="M19.938 10.5a4 4 0 0 1 .585.396"/><path d="M6 18a4 4 0 0 1-1.967-.516"/><path d="M19.967 17.484A4 4 0 0 1 18 18"/></svg><span>Cervello umano</span></div>

<p class="rm-q">Chi impara una lingua nuova parte dalla propria e traduce.</p>

<div class="pipe">
  <div class="pipe-step">Idea<br><span class="key">in italiano</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Traduce<br><span class="key">parola per parola</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Frase<br><span class="key">poco fluida</span></div>
</div>

<div class="fl-wrap">
  <div class="fl-it">«Ho una fame da lupi.»</div>
  <svg class="fl-ar" viewBox="0 0 920 58" aria-hidden="true"><defs><marker id="fl-ab" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="fl-hb"/></marker><marker id="fl-af" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="fl-hf"/></marker></defs><path class="fl-b" d="M410,0 C410,36 235,22 235,58" marker-end="url(#fl-ab)"/><path class="fl-f" d="M510,0 C510,36 685,22 685,58" marker-end="url(#fl-af)"/></svg>
  <div class="ad fl"><div class="ad-card fl-b"><b>Chi inizia</b><span><strong>I have a hunger of wolves.</strong><br><small>traduce parola per parola</small></span></div><div class="ad-card fl-f"><b>Chi è fluente</b><span><strong>I'm starving.</strong><br><small>pensa direttamente in inglese</small></span></div></div>
</div>

<p class="below">Pensiamo che il modello faccia lo stesso.</p>

Note: Il mito nasce da un'esperienza vera, la nostra. Quando impariamo una lingua e non abbiamo ancora esperienza in quella lingua, abbiamo l'idea chiara in italiano e la traduciamo: il risultato è una lingua poco fluida. Chi è fluente non traduce, pensa e parla direttamente nella lingua. Il mito attribuisce al modello lo schema di chi inizia.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Il ponte inglese

<div class="pin-bg pin-badge machine"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M15 2v2M15 20v2M2 15h2M2 9h2M20 15h2M20 9h2M9 2v2M9 20v2"/></svg><span>Macchina</span></div>

<p class="rm-q">Nei vecchi traduttori il mito era vero: si passava dall'inglese.</p>

<img class="bridge-img" src="img/ponte-inglese.jpg" alt="Un grande ponte con due torri sopra un fiume: le persone lo attraversano in fila, con i cartellini delle frasi in mano">

<p class="mt-lab">Google Translate, fino al 2016 · a frasi*</p>
<div class="pipe wide lab-pipe">
  <div class="pipe-step txt">Testo<br><span class="key">in portoghese</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step trs">Traduce<br><span class="key">a pezzi</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Ponte<br><span class="key">in inglese</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step trs">Traduce<br><span class="key">a pezzi</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step txt">Testo<br><span class="key">in spagnolo</span></div>
</div>

<p class="fn">* Traduzione statistica a frasi (phrase-based): tra due lingue con pochi testi in comune si passava dall'inglese (<b>pivot</b>).</p>

Note: BOZZA. Il mito della pagina «Il mito della traduzione» descrive bene i traduttori di prima: Google Translate è nato nel 2006 a frasi (statistico, phrase-based): spezzava la frase in pezzi e li traduceva quasi uno per uno, e tra due lingue senza abbastanza testi in comune passava dall'inglese (pivot), per esempio russo→inglese→spagnolo. Fonte: Wu et al. 2016 (arXiv 1609.08144), blog di Google Research sul passaggio alla rete neurale.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Un'esperienza per ogni lingua

<div class="pin-bg pin-badge human"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/><path d="M17.599 6.5a3 3 0 0 0 .399-1.375"/><path d="M6.003 5.125A3 3 0 0 0 6.401 6.5"/><path d="M3.477 10.896a4 4 0 0 1 .585-.396"/><path d="M19.938 10.5a4 4 0 0 1 .585.396"/><path d="M6 18a4 4 0 0 1-1.967-.516"/><path d="M19.967 17.484A4 4 0 0 1 18 18"/></svg><span>Cervello umano</span></div>

<p class="rm-q">Lo stesso concetto, vissuto in più lingue.*</p>

<svg class="xp" viewBox="0 0 1190 330" role="img" aria-label="Più esperienze in lingue diverse portano allo stesso concetto, per la persona fluente e per l'LLM">
<defs><marker id="xp-a-it" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah it"/></marker><marker id="xp-a-en" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah en"/></marker><marker id="xp-a-zh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah zh"/></marker><marker id="xp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah"/></marker></defs>
<text x="0" y="26" class="xp-tag">persona fluente</text>
<rect x="0" y="101" width="300" height="64" rx="12" class="xp-chip it"/>
<text x="20" y="129" class="xp-main">«Ho una fame da lupi»</text>
<text x="20" y="153" class="xp-sub">a cena, in Italia</text>
<line x1="300" y1="133" x2="392" y2="165" class="xp-ln it" marker-end="url(#xp-a-it)"/>
<rect x="0" y="215" width="300" height="64" rx="12" class="xp-chip en"/>
<text x="20" y="243" class="xp-main">«I'm starving»</text>
<text x="20" y="267" class="xp-sub">dopo il lavoro, a Londra</text>
<line x1="300" y1="247" x2="392" y2="165" class="xp-ln en" marker-end="url(#xp-a-en)"/>
<rect x="398" y="125" width="180" height="80" rx="14" class="xp-c"/>
<text x="488" y="174" class="xp-ct" text-anchor="middle">il concetto</text>
<text x="600" y="26" class="xp-tag">LLM</text>
<rect x="600" y="50" width="300" height="64" rx="12" class="xp-chip it"/>
<text x="620" y="78" class="xp-main">«Ho fame»</text>
<text x="620" y="102" class="xp-sub">testi in italiano</text>
<line x1="900" y1="82" x2="992" y2="160" class="xp-ln it" marker-end="url(#xp-a-it)"/>
<rect x="600" y="128" width="300" height="64" rx="12" class="xp-chip en"/>
<text x="620" y="156" class="xp-main">«I'm hungry»</text>
<text x="620" y="180" class="xp-sub">testi in inglese</text>
<line x1="900" y1="160" x2="992" y2="160" class="xp-ln en" marker-end="url(#xp-a-en)"/>
<rect x="600" y="206" width="300" height="64" rx="12" class="xp-chip zh"/>
<text x="620" y="234" class="xp-main">«我饿了»</text>
<text x="620" y="258" class="xp-sub">testi in cinese</text>
<line x1="900" y1="238" x2="992" y2="160" class="xp-ln zh" marker-end="url(#xp-a-zh)"/>
<rect x="998" y="120" width="180" height="80" rx="14" class="xp-c"/>
<text x="1088" y="169" class="xp-ct" text-anchor="middle">il concetto</text>
</svg>

<p class="var-foot">Sembra ridondante. È ciò che rende fluenti.</p>

<p class="fn">* Kroll e Stewart (1994): chi è fluente va dalla parola al concetto, senza passare dalla lingua madre.</p>

Note: L'idea di fondo: si arriva sempre al concetto, ma con una duplicazione dell'esperienza. Chi parla bene una seconda lingua ci ha vissuto (all'estero, con amici, con un partner): ha esperienze sensoriali e relazionali in quella lingua, che non ha nella lingua madre, e dalla parola va dritto al concetto senza tradurre (modello gerarchico rivisto, Kroll e Stewart, 1994). L'LLM è uguale: è addestrato sugli stessi concetti scritti in italiano, in inglese, in cinese. Sembra uno spreco, basterebbe tradurre; invece è proprio questa ridondanza che rende fluenti, le persone e il modello.

<!-- tags: all -->


---

<!-- .slide: class="real" -->
## Dal 2016: la rete neurale

<div class="pin-bg pin-badge machine"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M15 2v2M15 20v2M2 15h2M2 9h2M20 15h2M20 9h2M9 2v2M9 20v2"/></svg><span>Macchina</span></div>

<p class="rm-q">Cambia tutto: un solo modello, con un nucleo indipendente dalla lingua.*</p>

<svg class="xp" viewBox="0 0 1200 330" role="img" aria-label="Addestrato su portoghese-inglese e inglese-spagnolo, il modello passa da un nucleo comune e traduce anche portoghese-spagnolo, mai visto">
<defs><marker id="zs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="xp-ah"/></marker></defs>
<text x="0" y="40" class="xp-tag">addestrato su</text>
<rect x="0" y="60" width="330" height="64" rx="12" class="xp-chip"/>
<text x="20" y="88" class="xp-main">portoghese → inglese</text>
<text x="20" y="112" class="xp-sub">esempi tradotti</text>
<line x1="330" y1="92" x2="440" y2="150" class="xp-ln" marker-end="url(#zs-a)"/>
<rect x="0" y="190" width="330" height="64" rx="12" class="xp-chip"/>
<text x="20" y="218" class="xp-main">inglese → spagnolo</text>
<text x="20" y="242" class="xp-sub">esempi tradotti</text>
<line x1="330" y1="222" x2="440" y2="166" class="xp-ln" marker-end="url(#zs-a)"/>
<rect x="446" y="103" width="300" height="110" rx="14" class="xp-c"/>
<text x="596" y="152" class="xp-ct" text-anchor="middle">un nucleo comune</text>
<text x="596" y="184" class="xp-ct sm" text-anchor="middle">indipendente dalla lingua</text>
<defs><pattern id="bm-dots" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.2" class="bm-dot"/></pattern></defs><g transform="translate(0 -10)"><g class="bm"><g transform="translate(988 168) scale(0.8) translate(-988 -168)"><line x1="1078" y1="168" x2="1193" y2="168" class="bm-ray"/><line x1="1075" y1="185" x2="1186" y2="209" class="bm-ray"/><line x1="1066" y1="201" x2="1166" y2="247" class="bm-ray"/><line x1="1052" y1="215" x2="1133" y2="280" class="bm-ray"/><line x1="1033" y1="225" x2="1090" y2="305" class="bm-ray"/><line x1="1011" y1="232" x2="1041" y2="321" class="bm-ray"/><line x1="988" y1="234" x2="988" y2="326" class="bm-ray"/><line x1="965" y1="232" x2="935" y2="321" class="bm-ray"/><line x1="943" y1="225" x2="886" y2="305" class="bm-ray"/><line x1="924" y1="215" x2="843" y2="280" class="bm-ray"/><line x1="910" y1="201" x2="810" y2="247" class="bm-ray"/><line x1="901" y1="185" x2="790" y2="209" class="bm-ray"/><line x1="898" y1="168" x2="783" y2="168" class="bm-ray"/><line x1="901" y1="151" x2="790" y2="127" class="bm-ray"/><line x1="910" y1="135" x2="810" y2="89" class="bm-ray"/><line x1="924" y1="121" x2="843" y2="56" class="bm-ray"/><line x1="943" y1="111" x2="885" y2="31" class="bm-ray"/><line x1="965" y1="104" x2="935" y2="15" class="bm-ray"/><line x1="988" y1="102" x2="988" y2="10" class="bm-ray"/><line x1="1011" y1="104" x2="1041" y2="15" class="bm-ray"/><line x1="1033" y1="111" x2="1090" y2="31" class="bm-ray"/><line x1="1052" y1="121" x2="1133" y2="56" class="bm-ray"/><line x1="1066" y1="135" x2="1166" y2="89" class="bm-ray"/><line x1="1075" y1="151" x2="1186" y2="127" class="bm-ray"/><ellipse cx="988" cy="168" rx="190" ry="140" fill="url(#bm-dots)"/><polygon points="984,36 1015,80 1064,43 1056,90 1120,69 1090,119 1178,121 1109,154 1191,186 1106,197 1133,239 1076,232 1097,271 1043,255 1035,307 986,260 951,295 944,253 875,279 896,233 831,236 865,194 798,187 859,158 817,123 886,118 840,70 910,95 899,39 966,75" class="bm-burst"/><circle cx="888" cy="176" r="42" class="bm-ce"/><circle cx="930" cy="134" r="46" class="bm-ce"/><circle cx="988" cy="122" r="50" class="bm-ce"/><circle cx="1046" cy="136" r="46" class="bm-ce"/><circle cx="1090" cy="174" r="42" class="bm-ce"/><circle cx="1054" cy="212" r="42" class="bm-ce"/><circle cx="988" cy="220" r="46" class="bm-ce"/><circle cx="924" cy="212" r="42" class="bm-ce"/><circle cx="988" cy="170" r="80" class="bm-ce"/><circle cx="888" cy="176" r="42" class="bm-cf"/><circle cx="930" cy="134" r="46" class="bm-cf"/><circle cx="988" cy="122" r="50" class="bm-cf"/><circle cx="1046" cy="136" r="46" class="bm-cf"/><circle cx="1090" cy="174" r="42" class="bm-cf"/><circle cx="1054" cy="212" r="42" class="bm-cf"/><circle cx="988" cy="220" r="46" class="bm-cf"/><circle cx="924" cy="212" r="42" class="bm-cf"/><circle cx="988" cy="170" r="80" class="bm-cf"/></g><text x="988" y="164" text-anchor="middle" class="bm-main">portoghese</text><text x="988" y="196" text-anchor="middle" class="bm-main">→ spagnolo</text></g><text x="988" y="28" text-anchor="middle" class="xp-tag bm-out">traduce anche</text><text x="988" y="326" text-anchor="middle" class="bm-below">mai visto in addestramento</text></g>
<line x1="752" y1="158" x2="812" y2="158" class="xp-ln" marker-end="url(#zs-a)"/>
</svg>

<p class="var-foot">Traduce coppie di lingue mai viste insieme: il significato sta nella rete, non in una lingua.</p>

<p class="fn">* Johnson et al. (Google, 2016): addestrato su portoghese→inglese e inglese→spagnolo, traduce portoghese→spagnolo; dentro, una rappresentazione comune alle lingue (<b>interlingua</b>).</p>

Note: BOZZA. Nel 2016 Google Translate passa alla rete neurale (GNMT, settembre 2016: errori ridotti in media del 60% sulle frasi semplici). A novembre 2016 Google mostra un modello unico per molte lingue: addestrato con esempi portoghese→inglese e inglese→spagnolo, traduce anche portoghese→spagnolo, una coppia che non ha mai visto (zero-shot). Il segno, per gli autori, è che dentro la rete c'è una rappresentazione del significato comune alle lingue, un nucleo indipendente dalla lingua (gli autori la chiamano interlingua). È la stessa idea di «Un'esperienza per ogni lingua»: si arriva al concetto, non a un'altra lingua. Fonti: Wu et al. 2016 (arXiv 1609.08144), Johnson et al. 2016 (arXiv 1611.04558).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Dentro il modello

<div class="pin-bg pin-badge machine"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M15 2v2M15 20v2M2 15h2M2 9h2M20 15h2M20 9h2M9 2v2M9 20v2"/></svg><span>Macchina</span></div>

<p class="rm-q">L'esperimento di Anthropic (2025): «il contrario di piccolo» in tre lingue.</p>

<svg class="nn2 lens" viewBox="0 0 1120 560" role="img" aria-label="Rete neurale: tre parole in tre lingue entrano, al centro si accendono gli stessi nodi per il concetto, escono tre parole nella lingua della domanda">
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
<text x="560" y="200" text-anchor="middle" class="nn2-ct">piccolo</text><text x="560" y="230" text-anchor="middle" class="nn2-ct">+ contrario</text>
<rect x="60" y="69" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="104" text-anchor="middle" class="nn2-t">small</text>
<rect x="60" y="164" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="199" text-anchor="middle" class="nn2-t">piccolo</text>
<rect x="60" y="259" width="180" height="52" rx="12" class="nn2-w"/><text x="150" y="294" text-anchor="middle" class="nn2-t">小</text>
<rect x="880" y="69" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="104" text-anchor="middle" class="nn2-t">large</text>
<rect x="880" y="164" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="199" text-anchor="middle" class="nn2-t">grande</text>
<rect x="880" y="259" width="180" height="52" rx="12" class="nn2-w"/><text x="970" y="294" text-anchor="middle" class="nn2-t">大</text>
<polygon points="532,296 588,296 990,398 130,398" class="ln-cone"/><rect x="130" y="398" width="860" height="156" rx="16" class="ln-box"/><text x="560" y="436" text-anchor="middle" class="ln-t">Rappresentazione condivisa · come si osserva</text><text x="560" y="472" text-anchor="middle" class="ln-l">Si registrano le attivazioni mentre il modello risponde: i pesi restano fissi.</text><text x="560" y="502" text-anchor="middle" class="ln-l">Si scompongono in caratteristiche; se se ne spegne una, la risposta cambia.</text><text x="560" y="532" text-anchor="middle" class="ln-l">Più il modello è grande, più è condivisa: Claude 3.5 Haiku più dei modelli piccoli.</text><line x1="582" y1="314" x2="606" y2="338" class="ln-h"/><circle cx="560" cy="292" r="30" class="ln-g"/>
</svg>

<p class="var-foot">La lingua conta all'ingresso e all'uscita; dentro, la rappresentazione è in gran parte condivisa.</p>

Note: L'esperimento è della ricerca di Anthropic «Tracing the thoughts of a large language model» (2025): si chiede a Claude il contrario di «piccolo» in inglese, francese e cinese (qui l'italiano al posto del francese) e si guarda che cosa si accende dentro. Nei layer di ingresso le parole sono ancora legate alla loro lingua; nei layer interni si accendono le stesse caratteristiche per «piccolo» e per «contrario», qualunque sia la lingua; nei layer di uscita il concetto «grande» diventa una parola nella lingua della domanda. Più il modello è grande, più concetti condivide tra le lingue. Il centro però non è neutro: in Llama 2 gli strati intermedi sono più vicini all'inglese (Wendler et al., 2024). Come si guarda dentro: i pesi dopo l'addestramento sono fissi; si registrano le attivazioni (i numeri che ogni layer produce mentre il modello risponde), un secondo modello più piccolo (cross-layer transcoder) le scompone in caratteristiche leggibili, un grafo (attribution graph) mostra quali ne attivano altre; infine si interviene: spegnendo o sostituendo una caratteristica (francese con cinese) la risposta cambia come previsto. La parte condivisa cresce con le dimensioni del modello (Claude 3.5 Haiku condivide più concetti dei modelli più piccoli).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Encoder e decoder

<p class="rm-q">Il transformer è nato per tradurre: legge tutta la frase, poi scrive.*</p>

<div class="pipe wide lab-pipe">
  <div class="pipe-step">«Ho una fame<br>da lupi.»</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">Encoder<br><span class="key">legge<br>tutta la frase</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">vettori<br><span class="key">il significato</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">Decoder<br><span class="key">scrive un token<br>alla volta</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">«I'm<br>starving.»</div>
</div>

<p class="below">Addestrato su coppie di frasi già tradotte: sa fare solo questo.</p>

<p class="below">Un LLM tiene solo il decoder: continua il testo, come nella domanda 2.</p>

<p class="fn">* Vaswani et al. (2017): il primo transformer traduceva inglese→tedesco e inglese→francese. Oggi così: <b>NLLB-200</b> di Meta (2022, 200 lingue in un modello), OPUS-MT.</p>

Note: BOZZA. I traduttori dedicati sono transformer con due parti: l'encoder legge tutta la frase di partenza (guarda prima e dopo, senza maschera, come MiniLM della domanda 1), il decoder scrive la traduzione un token alla volta guardando ciò che ha letto l'encoder. Si addestrano su corpora paralleli, frase e traduzione. Sono più piccoli di un LLM, non conversano e non seguono istruzioni. Un LLM come GPT o Claude ha solo il decoder: traduce perché ha letto testi in molte lingue, anche tradotti, non perché è addestrato a farlo. Dal 12/12/2025 Google Translate usa anche Gemini per la traduzione di testi (prima in USA e India, verso circa 20 lingue). Fonti: Vaswani et al. 2017; Meta, «No Language Left Behind» (2022, Nature 2024); blog di Google, dicembre 2025.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Gli agenti che traducono

<p class="rm-q">Un LLM in più passi: traduce, si rilegge, corregge.*</p>

<div class="pipe wide lab-pipe">
  <div class="pipe-step">Testo<br><span class="key">da tradurre</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">LLM<br><span class="key">traduce</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">LLM<br><span class="key">rilegge e critica</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">LLM<br><span class="key">corregge</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Traduzione</div>
</div>

<p class="below">Il modello è lo stesso: cambia il programma intorno, come nella domanda 3.</p>

<p class="fn">* translation-agent, Andrew Ng (2024, open source). Esistono anche LLM rifiniti per tradurre: <b>DeepL</b> (2024), <b>Tower</b> di Unbabel (2024, da Llama 2), <b>TranslateGemma</b> di Google (2026, da Gemma 3).</p>

Note: BOZZA. Un «agente che traduce» di solito non è un modello nuovo: è un LLM chiamato più volte da un programma, come l'agente della domanda 3. Nel progetto di Andrew Ng (giugno 2024) i passi sono tre, in sequenza: traduci, critica la tua traduzione e suggerisci miglioramenti, riscrivi; il tono, la variante regionale e un glossario si passano nel prompt. Ng stesso dice che a volte è al livello dei servizi commerciali, a volte peggio. In parallelo, i traduttori passano agli LLM: DeepL ha annunciato a luglio 2024 un LLM suo, fatto solo per tradurre; Unbabel ha rifinito Llama 2 sulla traduzione (Tower); Google a gennaio 2026 ha pubblicato TranslateGemma (4B, 12B, 27B, 55 lingue). Fonti: github.com/andrewyng/translation-agent; comunicato DeepL del 17/07/2024; Alves et al. 2024 (arXiv 2402.17733); blog di Google, gennaio 2026.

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

Note: Riconcilia con «Un'esperienza per ogni lingua»: lo stesso concetto, raggiunto da ogni lingua con le sue esperienze. Per le persone sono i ricordi: tornano meglio nella lingua in cui sono stati vissuti (Marian e Neisser, 2000), le parolacce colpiscono di più nella lingua madre (Harris, Ayçiçeği e Gleason, 2003), certe parole vissute non si traducono (Pavlenko, 2005). Ma la rete è una sola: ad alta competenza le lingue usano in gran parte la stessa rete (Perani e Abutalebi, 2005). Per l'LLM è il training: un solo modello, addestrato su testi di ogni lingua, con concetti in gran parte condivisi (Anthropic, 2025).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Un solo vocabolario

<div class="card solo tok-cmp big">
  <div class="card-title">La stessa risposta, token per token <span class="muted">· o200k_base, esempio</span></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-it.svg" alt="">Italiano</span><div class="tok-chips tok-ids"><span><b>E</b><i>36</i></span><span><b>cco</b><i>48819</i></span><span><b>␣la</b><i>557</i></span><span><b>␣funzione</b><i>164999</i></span><span class="same"><b>␣in</b><i>306</i></span><span class="same"><b>␣Python</b><i>26534</i></span><span class="same"><b>.</b><i>13</i></span></div><b>7</b></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-gb.svg" alt="">Inglese</span><div class="tok-chips tok-ids"><span><b>Here</b><i>12253</i></span><span><b>␣is</b><i>382</i></span><span><b>␣the</b><i>290</i></span><span><b>␣function</b><i>1114</i></span><span class="same"><b>␣in</b><i>306</i></span><span class="same"><b>␣Python</b><i>26534</i></span><span class="same"><b>.</b><i>13</i></span></div><b>7</b></div>
</div>

<p class="below">Circa 200.000 token per tutte le lingue: stesso pezzo, stesso numero.</p>

<p class="fn">␣ = spazio: fa parte del token.</p>

Note: Non c'è un modello per lingua né un traduttore in fondo: un solo addestramento su testi misti, un solo vocabolario di token. A ogni passo il modello sceglie il token successivo tra tutti, di qualunque lingua: se il contesto è italiano, i più probabili sono italiani. Tokenizer o200k_base di OpenAI, aperto, come esempio: quello di Claude non è pubblico. Per Llama 2 il 90% circa dei dati di addestramento era in inglese.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Dal carattere ai byte

<p class="rm-q">Un byte va da 0 a 255 (00-FF).</p>

<div class="utf8">

| Carattere | Numero Unicode | Byte UTF-8 (esadecimali e bit) |
|:---:|:---:|:---|
| <span class="lo">a</span> | 97 | <span class="bt bits">61<small><u>0</u>1100001</small></span> |
| è | 232 | <span class="bt bits">C3<small><u>110</u>00011</small></span> <span class="bt bits">A8<small><u>10</u>101000</small></span> |
| 我 | 25105 | <span class="bt bits">E6<small><u>1110</u>0110</small></span> <span class="bt bits">88<small><u>10</u>001000</small></span> <span class="bt bits">91<small><u>10</u>010001</small></span> |
| 饿 | 39295 | <span class="bt bits">E9<small><u>1110</u>1001</small></span> <span class="bt bits">A5<small><u>10</u>100101</small></span> <span class="bt bits">BF<small><u>10</u>111111</small></span> |

</div>

<p class="below utf8-rule">I primi bit fanno da segnale: <b>0</b> = byte solo, restano 7 bit, quindi fino a 127 (<span class="lo">in rosso</span>).<br>Il tokenizer parte dai byte UTF-8, non dai caratteri, e li raggruppa nei token più frequenti.</p>

Note: Prima di parlare di token: come si scrive un testo nel computer. Unicode dà un numero a ogni carattere di ogni lingua (a = 97, è = 232, 我 = 25105, 饿 = 39295). Il file però è fatto di byte, e un byte va da 0 a 255. UTF-8, la codifica usata quasi ovunque, usa un byte solo per i numeri da 0 a 127 (le lettere inglesi, i numeri, la punteggiatura); per gli altri usa 2, 3 o 4 byte, perché una parte di ogni byte serve a dire quanti byte compongono il carattere: 2 per le lettere accentate (è = 232 → C3 A8), 3 per i caratteri cinesi. Il tokenizer lavora su questi byte, non sui caratteri.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Un dizionario per tutte le lingue

<div class="card solo tok-cmp langs">
  <div class="card-title">o200k_base: pezzo e numero</div>
  <div class="tok-pair"><span class="tok-who">Italiano</span><div class="tok-chips tok-ids"><span><b>per</b><i>543</i></span><span><b>ché</b><i>27299</i></span><span><b>␣è</b><i>6272</i></span><span><b>␣già</b><i>56554</i></span><span><b>␣così</b><i>59440</i></span></div></div>
  <div class="tok-pair"><span class="tok-who">Hindi</span><div class="tok-chips tok-ids"><span><b>म</b><i>1637</i></span><span><b>ुझे</b><i>45001</i></span><span><b>␣भू</b><i>124274</i></span><span><b>ख</b><i>6087</i></span><span><b>␣लगी</b><i>101063</i></span><span><b>␣है</b><i>2487</i></span></div></div>
  <div class="tok-pair"><span class="tok-who">Urdu</span><div class="tok-chips tok-ids"><span><b>مج</b><i>95524</i></span><span><b>ھے</b><i>68133</i></span><span><b>␣بھ</b><i>42082</i></span><span><b>وک</b><i>78831</i></span><span><b>␣ل</b><i>1358</i></span><span><b>گی</b><i>15685</i></span><span><b>␣ہے</b><i>6825</i></span></div></div>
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
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-it.svg" alt=""><span>Italiano<br><small class="yr">2024</small></span></span><div class="tok-chips mech"><span>Cont</span><span>roll</span><span>a</span><span>␣che</span><span>␣l</span><span>'aut</span><span>entic</span><span>azione</span><span>␣fun</span><span>zioni</span><span>␣corre</span><span>tt</span><span>amente</span><span>.</span></div><b>14</b></div>
  <div class="tok-pair"><span class="tok-who"><img class="flag" src="img/flag-gb.svg" alt=""><span>Inglese<br><small class="yr">2024</small></span></span><div class="tok-chips mech"><span>Check</span><span>␣that</span><span>␣authentication</span><span>␣works</span><span>␣correctly</span><span>.</span></div><b>6</b></div>
  <div class="card-title sep">Esempio estremo: in media, su 4 frasi, l'italiano costa <b>il 15% in più</b></div>
</div>

<p class="below muted">Tokenizer aperto (o200k_base), come esempio: quello di Claude non è pubblico.</p>

Note: Stessa frase, stesso tokenizer del 2024 (o200k_base): 14 token in italiano, 6 in inglese. Le parole lunghe e flesse dell'italiano si spezzano (autenticazione, correttamente), quelle inglesi sono un token ciascuna. È un esempio scelto per mostrarlo: in media, su 4 frasi d'esempio misurate con tiktoken, l'italiano costa il 15% in più (38 token contro 33); con i tokenizer più vecchi la differenza era maggiore (+30% con cl100k nel 2023, +47% con GPT-2 nel 2019). Più token vuol dire più costo e più finestra di contesto occupata.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## E Claude, in che lingua ragiona?

<div class="ex-corner cc"><span>Esempio</span></div>

<div class="cc-win">
  <div class="live-head"><span class="live-dots">● ● ●</span><code class="live-cmd">Claude Code · una sessione su questo deck*</code></div>
  <div class="cc-row"><span class="cc-who">autore</span><span>Non si potrebbe mettere una sorta di loader?</span></div>
  <div class="cc-row en"><span class="cc-who">tra i comandi</span><span>I'll check with Playwright: I slow down the Mermaid download…</span></div>
  <div class="cc-row"><span class="cc-who">risposta</span><span>Fatto: al refresh ora compare un loader…</span></div>
</div>

<div class="cmp">
  <div><span class="tag det">il testo che scrive</span></div><div></div><div><span class="tag det">il calcolo</span></div>
  <div>token,<br>nella lingua del contesto</div><div class="cmp-eq">·</div><div>vettori,<br>non legati a una lingua</div>
</div>

<p class="fn">* Claude Code, 17/12/2026, mentre si preparava questo deck: istruzioni di sistema e strumenti in inglese, quelle del progetto in italiano.</p>

Note: Bozza, da discutere. Un caso vero: durante una sessione di Claude Code sul deck, l'autore scriveva in italiano e le risposte erano in italiano, ma i messaggi brevi tra un comando e l'altro uscivano in inglese. Alla domanda «perché?» Claude ha dato una sua spiegazione: il ragionamento scritto, prima di agire, era in inglese, e i messaggi intermedi ne prendevano la lingua. È il resoconto del modello su sé stesso, non una misura: plausibile, ma da prendere come tale. Due livelli: il testo che il modello scrive (ragionamento visibile, messaggi, risposta) è fatto di token, ed esce nella lingua che domina il contesto: il contesto era misto (le istruzioni del progetto in italiano, le istruzioni di sistema di Claude Code, gli strumenti e i messaggi di errore in inglese), e l'addestramento è soprattutto in inglese. Il calcolo sotto è fatto di vettori, con concetti in parte comuni a tutte le lingue, come in «Dentro il modello»: non sono legati a una lingua, anche se in alcuni modelli gli strati intermedi sono vicini all'inglese. «Ragionare in inglese» vuol dire che gli appunti scritti escono in inglese, non che dentro ci sia una voce che parla inglese.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="4" -->
## In che lingua pensa un LLM?

<div class="ex-corner q"><span>Risposta 4</span></div>

<p class="answer">Per concetti. Ma ha imparato soprattutto in inglese.*</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>Non traduce: un modello, un vocabolario.</span></div>
  <div class="tk"><b>2</b><span>Concetti condivisi, la lingua ai bordi.</span></div>
  <div class="tk"><b>3</b><span>L'inglese domina i dati ed è più sintetico: l'italiano costa il 15% in più.</span></div>
</div>

<p class="fn">* Misurato su modelli addestrati in inglese (Llama 2). Nei modelli giapponesi e cinesi compare anche la loro lingua.</p>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://www.anthropic.com/research/tracing-thoughts-language-model" target="_blank">Anthropic · «Tracing the thoughts of a large language model» (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2402.10588" target="_blank">Wendler et al. · «Do Llamas Work in English?» (ACL 2024)</a></li>
    <li><a href="https://aclanthology.org/2025.findings-acl.1350" target="_blank">Zhong et al. · la lingua interna dei modelli non inglesi (2025)</a></li>
    <li><a href="https://arxiv.org/abs/1611.04558" target="_blank">Johnson et al. · i traduttori neurali multilingue di Google (2016)</a></li>
    <li><a href="https://doi.org/10.1006/jmla.1994.1008" target="_blank">Kroll e Stewart · modello gerarchico rivisto (1994)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa, anche per un cliente: il modello non traduce, lavora su concetti in gran parte condivisi tra le lingue; ma è addestrato soprattutto in inglese, quindi ha visto più esempi in inglese, e l'inglese è anche più sintetico (l'italiano costa circa il 15% di token in più). L'asterisco: la «lingua interna» inglese è misurata su modelli addestrati soprattutto in inglese, come Llama 2; nei modelli giapponesi (Swallow, LLM-jp) dentro compaiono sia il giapponese sia l'inglese (Zhong et al., ACL 2025), e in Qwen1.5 negli strati intermedi l'inglese non compare (Getting More from Less, EMNLP 2024). Conta la lingua su cui il modello ha imparato di più. Se la qualità in italiano conta, va misurata sul caso d'uso. Nel box le fonti da cui partire: la ricerca di Anthropic sui concetti condivisi, lo studio sugli strati intermedi di Llama 2, il modello gerarchico rivisto di Kroll e Stewart sui bilingui.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## In che lingua sogna un LLM?

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top"><img src="img/lettino.jpg" alt="In uno studio di psicanalisi d'altri tempi un robot è sdraiato sul lettino; accanto, sulla poltrona, uno psicanalista anziano con il taccuino lo guarda; sulla parete un attestato «Certificate of Advanced AI Therapy»"><p>Da quando ti sei accorto di amare qualcuno?</p></div>

Note: Pagina «Q&A» dopo la risposta 4: domande del pubblico. Lo psicanalista fa al robot una domanda che non ha a che fare con la lingua: come per ogni concetto, il modello ne sa parlare in tutte le lingue, ma non l'ha vissuto.

<!-- tags: all -->

---

<!-- .slide: id="d5" class="example q-open" data-section="5 · Quante «r» in strawberry?" -->
## Quante «<span class="r-hl">r</span>» in st<span class="r-hl">r</span>awbe<span class="r-hl">rr</span>y?

<div class="ex-corner q"><span>Domanda 5</span></div>

<p class="rm-q">Le reazioni più comuni:*</p>

<div class="quotes">
  <div class="qt c0">«Non sa nemmeno contare.»</div>
  <div class="qt c3">«È un bug: lo correggeranno.»</div>
</div>

<p class="fn">* «Sono 2.» è la risposta di molti chatbot nel 2024, diventata virale. Le «r» sono tre.</p>

Note: Il test di «strawberry» è diventato virale nel 2024: molti chatbot rispondevano che le «r» sono due. Chiedere al pubblico: chi l'ha provato? Perché sbaglia?

<!-- tags: all -->

---

## Il test di strawberry

<p class="rm-q">Come lo immaginano in molti:</p>

<div class="pipe wide">
  <div class="pipe-step">Prompt<br><span class="key">«st<span class="r-hl">r</span>awbe<span class="r-hl">r</span><span class="r-hl">r</span>y»</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Legge<br><span class="key">s·t·<span class="r-hl">r</span>·a·w·b·e·<span class="r-hl">r</span>·<span class="r-hl">r</span>·y</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Conta male</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Risposta<br><span class="key">«2»</span></div>
</div>

Note: Il mito: il modello legge la parola lettera per lettera, come noi, e poi conta male. Se fosse così, sarebbe davvero un difetto di conteggio. Nella pagina dopo vediamo cosa legge davvero.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Un modello nel browser

<div class="ex-corner"><span>Demo</span></div>

<p class="rm-q">La stessa domanda, a un modello piccolo.*</p>

<div class="gen"><span class="gen-prompt-src">How many r's are in strawberry?</span>
<span class="gen-model" data-repo="onnx-community/Qwen2.5-0.5B-Instruct" data-dtype="q4f16" data-size="0,5 B" data-mb="483">Qwen2.5-0.5B</span>
<span class="gen-model" data-repo="onnx-community/Qwen3-0.6B-ONNX" data-dtype="q4f16" data-size="0,6 B" data-mb="570" data-think="0">Qwen3-0.6B</span>
<span class="gen-model" data-repo="HuggingFaceTB/SmolLM2-360M-Instruct" data-dtype="q4f16" data-size="360 M" data-mb="273">SmolLM2-360M</span></div>

<p class="fn">* Modelli da 360 milioni a 0,6 miliardi di parametri, scelti dal menu: prendono sempre il token più probabile. Domanda in inglese: in italiano modelli così piccoli divagano.</p>

Note: Il modello gira nel browser, senza server: si sceglie dal menu in alto (Qwen2.5-0.5B risponde 2, Qwen3-0.6B «two», SmolLM2-360M 4). Premere «Scarica modello» prima della presentazione (480 MB per Qwen2.5), poi resta nella cache. Premere «Rispondi»: i token compaiono uno alla volta; Qwen2.5 risponde 2. Cliccare il token «2»: il 3 era il secondo candidato, con poco più del 20%. Non ha contato: ha scelto il numero più probabile.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Cosa vede il modello

<div class="card solo tok-cmp vocab-q">
  <div class="card-title">La domanda per Qwen2.5, token per token</div>
  <div class="tok-chips tok-ids"><span><b>How</b><i>4340</i></span><span><b>␣many</b><i>1657</i></span><span><b>␣r</b><i>435</i></span><span><b>'s</b><i>594</i></span><span><b>␣are</b><i>525</i></span><span><b>␣in</b><i>304</i></span><span class="same"><b>␣strawberry</b><i>72600</i></span><span><b>?</b><i>30</i></span></div>
</div>

<div class="utf8 vocab">

| Tokenizer* | Vocabolario | «␣strawberry» | «strawberry» | «Strawberry» |
|:---|---:|:---:|:---|:---|
| o200k_base (GPT-4o) | 200.019 | <span class="bt one">101830</span> | <span class="bt pc">st</span> <span class="bt pc">raw</span> <span class="bt pc">berry</span> | <span class="bt pc">Str</span> <span class="bt pc">aw</span> <span class="bt pc">berry</span> |
| <b>Qwen2.5 (demo)</b> | 151.665 | <span class="bt one hit">72600</span> | <span class="bt pc">str</span> <span class="bt pc">aw</span> <span class="bt pc">berry</span> | <span class="bt pc">Str</span> <span class="bt pc">aw</span> <span class="bt pc">berry</span> |
| SmolLM2 (demo) | 49.152 | <span class="bt one">35199</span> | <span class="bt pc">st</span> <span class="bt pc">raw</span> <span class="bt pc">berry</span> | <span class="bt pc">St</span> <span class="bt pc">raw</span> <span class="bt pc">berry</span> |

</div>

<p class="fn">* Token misurati con i tokenizer dei modelli (o200k_base con tiktoken; Qwen2.5 e SmolLM2 da Hugging Face). ␣ = spazio.</p>

Note: Il vocabolario è una lista fissa di pezzi di testo, ognuno con il suo numero: il modello vede solo i numeri. Lo spazio fa parte del pezzo: «␣strawberry» con lo spazio davanti, come a metà frase, è nella lista intero; «strawberry» senza spazio (a inizio testo, dopo le virgolette, dopo un a capo) no, e si compone con pezzi più piccoli. Una stessa parola può quindi diventare sequenze diverse, ma tutte dalla stessa lista, e la stessa stringa dà sempre gli stessi token. Succede con tutti e tre i tokenizer, che hanno vocabolari di grandezza diversa. Nella demo si vede: nella domanda strawberry è un token solo, nella risposta, tra virgolette, diventa str, aw, berry. Per contare le «r» Qwen dovrebbe sapere, dall'addestramento, come si scrive il token 72600: non lo sa fare bene e sceglie il numero più probabile.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Lettera per lettera

<div class="card solo tok-cmp big letters">
  <div class="card-title">La stessa parola, scritta in due modi <span class="muted">· Qwen2.5</span></div>
  <div class="tok-pair"><span class="tok-who">Parola</span><div class="tok-chips tok-ids"><span class="hit"><b>␣strawberry</b><i>72600</i></span></div><b>1</b></div>
  <div class="tok-pair"><span class="tok-who">Lettere</span><div class="tok-chips tok-ids"><span><b>s</b><i>82</i></span><span><b>␣t</b><i>259</i></span><span class="same"><b>␣r</b><i>435</i></span><span><b>␣a</b><i>264</i></span><span><b>␣w</b><i>289</i></span><span><b>␣b</b><i>293</i></span><span><b>␣e</b><i>384</i></span><span class="same"><b>␣r</b><i>435</i></span><span class="same"><b>␣r</b><i>435</i></span><span><b>␣y</b><i>379</i></span></div><b>10</b></div>
</div>

<div class="takeaways vocab-tk">
  <div class="tk"><b>1</b><span>Lo spazio fa parte del pezzo: <span class="key">stessa lista, sequenze diverse.</span></span></div>
  <div class="tk"><b>2</b><span>Qwen riceve <span class="key hit">72600</span>, non dieci lettere: sceglie 2 (39,1%), il 3 è secondo (22,5%).</span></div>
  <div class="tk"><b>3</b><span>Con le lettere separate ogni «r» è <span class="key same">435</span>: si possono contare.</span></div>
</div>

Note: Lo spazio fa parte del pezzo: per questo la stessa parola può diventare un token o più pezzi, sempre dalla stessa lista. Nella domanda Qwen riceve un solo numero, 72600: per contare le «r» dovrebbe sapere, dall'addestramento, come si scrive quel token, e non lo sa fare bene; sceglie il numero più probabile, 2, con il 3 al secondo posto. Se la parola è scritta con le lettere separate, ogni lettera è un token, e le tre «r» sono tre volte lo stesso numero, 435. Per questo funziona chiedere al modello di scrivere prima la parola lettera per lettera, e poi contare. Oppure di usare uno strumento, come nella domanda 3: un programma che conta.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## E i modelli di oggi?

<p class="rm-q">Gemini non conta i token: scrive un programma e lo esegue.*</p>

<div class="gem">

```python
word = "strawberry"
count_r = word.count("r")
positions = [i + 1 for i, ch in enumerate(word) if ch == "r"]
print(f"count: {count_r}, positions (1-based): {positions}")
```

<div class="gem-out"><span class="gem-lab">Output</span><code>count: 3, positions (1-based): [3, 8, 9]</code></div>

</div>

<p class="below">«In strawberry ci sono <b>3</b> lettere “r” (3ª, 8ª e 9ª posizione).»</p>

<p class="fn">* Gemini dall'app web, prova dell'autore: codice, output e risposta come li mostra l'app.</p>

Note: Gemini non deduce il conteggio dai token: scrive quattro righe di Python che contano le «r» e ne trovano le posizioni, le esegue e riporta il risultato. È l'agency della domanda 3 applicata alle lettere, e il rimedio «uno strumento» della chiusura: il conteggio lo fa il programma, che darà sempre 3.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="5" -->
## Quante «<span class="r-hl">r</span>» in st<span class="r-hl">r</span>awbe<span class="r-hl">rr</span>y?

<div class="ex-corner q"><span>Risposta 5</span></div>

<p class="answer">Non vede le lettere: vede token.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>La parola arriva come un numero solo, <span class="key hit">72600</span>: lo spazio fa parte del pezzo.</span></div>
  <div class="tk"><b>2</b><span>Non conta: sceglie il numero più probabile, 2 (39,1%); il 3 era secondo (22,5%).</span></div>
  <div class="tk"><b>3</b><span>Con le lettere separate ogni «r» è lo stesso token, <span class="key same">435</span>: si può contare. Oppure si usa uno strumento.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://arxiv.org/abs/2412.18626" target="_blank">Fu et al. · «Why Do Large Language Models (LLMs) Struggle to Count Letters?» (2024)</a></li>
    <li><a href="https://aclanthology.org/2024.emnlp-main.177" target="_blank">Edman et al. · «CUTE: Measuring LLMs' Understanding of Their Tokens» (EMNLP 2024)</a></li>
    <li><a href="https://www.youtube.com/watch?v=zduSFxRajkE" target="_blank">Karpathy · «Let's build the GPT Tokenizer» (video, 2024)</a></li>
    <li><a href="https://pro.byhand.ai/workflow/generate" target="_blank">AI by Hand · «Generate Text»: un modello piccolo nel browser e i token che ha pesato (2026)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: non è un difetto di conteggio, è il modo in cui il testo entra nel modello. Qwen, nella demo, riceve « strawberry» come un numero solo, 72600, perché lo spazio fa parte del pezzo; non vede le tre «r» e non le conta: sceglie il numero più probabile, 2, con il 3 al secondo posto. Scritta con le lettere separate, ogni «r» è lo stesso token, 435, e si può contare. Nel lavoro di tutti i giorni: per compiti sulle lettere (contare, invertire, controllare la grafia) far scrivere la parola lettera per lettera o usare codice.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Strawberry Jam

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top dlg"><svg class="qa-lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="bot" d="M5.2 81.7 L-3 81.7 L-3 96.3 L-1.1 96.3"/><path class="hum" d="M69.7 80.9 L101.9 80.9 L101.9 88.6 L100.7 88.6"/></svg><img src="img/quiz-vocale.jpg" alt="In uno studio televisivo un robot dietro il leggio da concorrente rifiuta con la mano la proposta del conduttore; sul tabellone si legge FR_SH STR_WB_RR J_M, con le vocali coperte"><p><span class="qj-who hum">Conduttore:</span> Vuole comprare una vocale?</p><p><span class="qj-who bot">Robot:</span> No, grazie. Ho l'abbonamento.</p></div>

Note: Pagina «Q&A» dopo la risposta 5: domande del pubblico. Sul tabellone c'è la parola della domanda, STRAWBERRY, con le vocali coperte. Il robot non compra le lettere una alla volta: lavora a token, pezzi interi, e i token li paga già con l'abbonamento.

<!-- tags: all -->

---

<!-- .slide: id="d6" class="example q-open" data-section="6 · Una domanda, risposte diverse?" -->
## Una domanda, risposte diverse?

<div class="ex-corner q"><span>Domanda 6</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«È un bug.»</div>
  <div class="qt c1">«Ha cambiato idea.»</div>
  <div class="qt c3">«Mi prende in giro.»</div>
</div>

Note: Tutti l'hanno visto: si rigenera la risposta e ne esce un'altra, a volte con una conclusione opposta. Chiedere al pubblico: secondo voi perché? Le tre risposte immaginano un modello che decide, ricorda o vuole qualcosa.

<!-- tags: all -->

---

## Ci ripensa

<p class="rm-q">Come lo immaginano in molti:</p>

<div class="pipe wide">
  <div class="pipe-step">Ripete<br><span class="key">la stessa domanda</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Ricorda la<br>risposta di prima</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Cambia idea</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Risposta<br><span class="key">diversa</span></div>
</div>

Note: Il mito: il modello ricorda cosa ha risposto, ci ripensa e decide di cambiare. Come una persona. Nella pagina dopo vediamo cosa succede davvero a ogni token.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Un dado truccato

<p class="rm-q">Non prende sempre il primo: estrae a sorte, pesando le probabilità.*</p>

<div class="nwp one dice">
  <div class="nw">
    <div class="nw-in">Il gatto non salta perché è <span class="nw-gap"></span></div>
    <div class="nw-row top"><code>stanco</code><span class="nw-bar" style="--p:100"></span><b>42%</b></div>
    <div class="nw-row"><code>pigro</code><span class="nw-bar" style="--p:50"></span><b>21%</b></div>
    <div class="nw-row"><code>ferito</code><span class="nw-bar" style="--p:28"></span><b>12%</b></div>
    <div class="nw-row"><code>vecchio</code><span class="nw-bar" style="--p:19"></span><b>8%</b></div>
    <div class="nw-draws">
      <div class="nw-lab">La stessa domanda, tre volte:</div>
      <div class="dr-row"><span class="dr-n">1</span>Il gatto non salta perché è <span class="dr">stanco</span></div>
      <div class="dr-row"><span class="dr-n">2</span>Il gatto non salta perché è <span class="dr alt">pigro</span><span class="dr-why">← non era la più probabile</span></div>
      <div class="dr-row"><span class="dr-n">3</span>Il gatto non salta perché è <span class="dr">stanco</span></div>
    </div>
  </div>
</div>

<p class="fn">* Percentuali di esempio, le stesse della domanda 1.</p>

Note: A ogni passo il modello dà le stesse probabilità, ma la parola non è sempre la prima: viene estratta a sorte, come con un dado truccato dove «stanco» esce 42 volte su 100 e «pigro» 21. Rigenerando, a un certo punto esce un'altra parola, e da lì in poi tutta la frase prende un'altra strada. Il modello non ricorda la risposta di prima e non cambia idea: ripete lo stesso calcolo, con un'estrazione diversa.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Perché a sorte?

<p class="rm-q">Le probabilità sono sempre le stesse: come scegliere lo decide il servizio.</p>

<div class="cols why2">
  <div class="wy det">
    <div class="wy-h"><b>1</b>Sempre il primo<span>temperatura 0</span></div>
    <div class="wy-ex">«Inventa un nome per un gatto»</div>
    <div class="wy-out"><code>Xiaohua</code><code>Xiaohua</code><code>Xiaohua</code></div>
    <div class="wy-pro">✓ Stessa domanda, stessa risposta</div>
    <div class="wy-con">✗ Testi piatti, che tendono a ripetersi in circolo</div>
  </div>
  <div class="wy smp">
    <div class="wy-h"><b>2</b>A sorte<span>temperatura 1</span></div>
    <div class="wy-ex">«Inventa un nome per un gatto»</div>
    <div class="wy-out"><code>Nina Escapist</code><code>Eagle Protean</code><code>Xigan…</code>*</div>
    <div class="wy-pro">✓ Varietà, testi più naturali</div>
    <div class="wy-con">✗ Risposte diverse, a volte sbagliate</div>
  </div>
</div>

<p class="var-foot">Le app di chat scelgono la 2: il caso sta nella scelta del token (decoding), non nel modello.</p>

<p class="fn">* Nomi veri: li ha dati un modello piccolo, Qwen2.5-0.5B, in una prova a temperatura 1.</p>

Note: Il modello, con i suoi embedding e l'attenzione, è sempre lo stesso: dato lo stesso testo calcola le stesse probabilità. La scelta del token viene dopo, in un pezzo di codice fuori dal modello, e ci sono due strade. La prima prende sempre il token più probabile: risposte sempre uguali, ma testi piatti che tendono a ripetersi (Holtzman et al. lo hanno misurato nel 2020). La seconda estrae a sorte con quelle probabilità: più varietà e testi più naturali, al prezzo di risposte diverse e a volte sbagliate. Le app di chat usano la seconda. E quando a un passo esce un token diverso, da lì in poi cambia il testo su cui lavora l'attenzione, e cambia tutta la risposta.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## La temperatura

<p class="rm-q">Un numero che decide quanto è truccato il dado.*</p>

<div class="nwp temps">
  <div class="nw">
    <div class="nw-lab">Temperatura 0,5</div>
    <div class="nw-row top"><code>stanco</code><span class="nw-bar" style="--p:95"></span><b>73%</b></div>
    <div class="nw-row"><code>pigro</code><span class="nw-bar" style="--p:23"></span><b>18%</b></div>
    <div class="nw-row"><code>ferito</code><span class="nw-bar" style="--p:8"></span><b>6%</b></div>
    <div class="nw-row"><code>vecchio</code><span class="nw-bar" style="--p:4"></span><b>3%</b></div>
  </div>
  <div class="nw">
    <div class="nw-lab">Temperatura 1</div>
    <div class="nw-row top"><code>stanco</code><span class="nw-bar" style="--p:66"></span><b>51%</b></div>
    <div class="nw-row"><code>pigro</code><span class="nw-bar" style="--p:32"></span><b>25%</b></div>
    <div class="nw-row"><code>ferito</code><span class="nw-bar" style="--p:18"></span><b>14%</b></div>
    <div class="nw-row"><code>vecchio</code><span class="nw-bar" style="--p:13"></span><b>10%</b></div>
  </div>
  <div class="nw">
    <div class="nw-lab">Temperatura 1,5</div>
    <div class="nw-row top"><code>stanco</code><span class="nw-bar" style="--p:55"></span><b>42%</b></div>
    <div class="nw-row"><code>pigro</code><span class="nw-bar" style="--p:34"></span><b>26%</b></div>
    <div class="nw-row"><code>ferito</code><span class="nw-bar" style="--p:23"></span><b>18%</b></div>
    <div class="nw-row"><code>vecchio</code><span class="nw-bar" style="--p:18"></span><b>14%</b></div>
  </div>
</div>

<p class="var-foot">Bassa: quasi sempre il primo. Alta: più varietà, e più errori. A 0: sempre il primo.</p>

<p class="fn">* Le percentuali dell'esempio, ricalcolate con le tre temperature sui quattro candidati. La temperatura divide <b>tutti i punteggi per lo stesso numero</b>: <b>cambiano le percentuali</b>, <b>non l'ordine</b>; sotto 1 il primo si stacca, sopra 1 i candidati si avvicinano.</p>

Note: La temperatura divide i punteggi prima di trasformarli in probabilità. Sotto 1 il primo candidato prende ancora di più (a 0,5 «stanco» passa al 73%); sopra 1 le probabilità si avvicinano (a 1,5 «stanco» scende al 42%). A 0 non si estrae più: esce sempre il primo, ed è quello che faceva la demo della domanda 5. Le app di chat usano di solito una temperatura intorno a 1, per questo ogni risposta è diversa.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Più caldo, più disordine

<p class="rm-q">La temperatura viene dalla fisica dei gas: la formula è la stessa.*</p>

<div class="gs">
<svg class="gs-svg" viewBox="0 0 440 480" role="img" aria-label="Un'ampolla scaldata da una fiamma: sul fondo le molecole sono ordinate in file, come un cristallo; più in alto si agitano; dal collo escono e si disperdono in disordine"><path d="M182 64 V196 A112 112 0 1 0 238 196 V64" class="gs-glass"/><circle cx="170" cy="398" r="8" class="gs-m o"/><circle cx="190" cy="398" r="8" class="gs-m o"/><circle cx="210" cy="398" r="8" class="gs-m o"/><circle cx="230" cy="398" r="8" class="gs-m o"/><circle cx="250" cy="398" r="8" class="gs-m o"/><circle cx="150" cy="380" r="8" class="gs-m o"/><circle cx="170" cy="380" r="8" class="gs-m o"/><circle cx="190" cy="380" r="8" class="gs-m o"/><circle cx="210" cy="380" r="8" class="gs-m o"/><circle cx="230" cy="380" r="8" class="gs-m o"/><circle cx="250" cy="380" r="8" class="gs-m o"/><circle cx="270" cy="380" r="8" class="gs-m o"/><circle cx="140" cy="336" r="7" class="gs-m m"/><circle cx="182" cy="322" r="7" class="gs-m m"/><circle cx="236" cy="330" r="7" class="gs-m m"/><circle cx="278" cy="318" r="7" class="gs-m m"/><circle cx="164" cy="290" r="7" class="gs-m m"/><circle cx="214" cy="280" r="7" class="gs-m m"/><circle cx="256" cy="268" r="7" class="gs-m m"/><circle cx="196" cy="246" r="7" class="gs-m m"/><circle cx="226" cy="222" r="7" class="gs-m m"/><circle cx="202" cy="180" r="7" class="gs-m g"/><circle cx="218" cy="144" r="7" class="gs-m g"/><circle cx="198" cy="108" r="7" class="gs-m g"/><circle cx="222" cy="80" r="7" class="gs-m g"/><circle cx="188" cy="50" r="7" class="gs-m g"/><circle cx="244" cy="42" r="7" class="gs-m g"/><circle cx="164" cy="26" r="7" class="gs-m g"/><circle cx="268" cy="18" r="7" class="gs-m g"/><circle cx="136" cy="40" r="7" class="gs-m g"/><circle cx="300" cy="36" r="7" class="gs-m g"/><circle cx="112" cy="14" r="7" class="gs-m g"/><circle cx="326" cy="10" r="7" class="gs-m g"/><circle cx="90" cy="44" r="7" class="gs-m g"/><circle cx="348" cy="40" r="7" class="gs-m g"/><path d="M104 428 H316 M118 428 L100 474 M302 428 L320 474" class="gs-stand"/><path d="M210 470 C184 456 190 440 200 430 C203 442 210 444 209 424 C228 438 238 456 210 470 Z" class="gs-flame"/></svg>
<div class="gs-col">
  <div class="gs-lab">Entropia: quanto è incerta la scelta</div>
  <div class="gs-row cold"><span class="gs-t">T 0</span><span class="nw-bar" style="--p:0"></span><b>0 bit</b><i>sempre il primo</i></div>
  <div class="gs-row"><span class="gs-t">T 0,5</span><span class="nw-bar" style="--p:58.5"></span><b>1,17 bit</b></div>
  <div class="gs-row"><span class="gs-t">T 1</span><span class="nw-bar" style="--p:86"></span><b>1,72 bit</b></div>
  <div class="gs-row hot"><span class="gs-t">T 1,5</span><span class="nw-bar" style="--p:93.5"></span><b>1,87 bit</b><i>quasi alla pari</i></div>
  <p class="gs-foot"><b>Freddo</b>: ordine, esce sempre il primo.<br><b>Caldo</b>: disordine, escono anche i token rari.</p>
</div>
</div>

<p class="fn">* Le probabilità (softmax) seguono la distribuzione di Boltzmann (1868), quella dei gas; l'entropia è quella di Shannon, sui quattro candidati della pagina prima (massimo 2 bit).</p>

Note: La temperatura non è un nome scelto a caso: la formula che trasforma i punteggi in probabilità è la stessa che Boltzmann ricavò nel 1868 per le molecole di un gas, e la temperatura ha lo stesso ruolo. Freddo: le molecole stanno ferme e ordinate, come in un cristallo; a temperatura 0 esce sempre il primo token, entropia zero. Scaldando, le molecole si agitano e qualcuna esce dall'ampolla: la distribuzione si appiattisce, l'entropia sale (1,17 bit a 0,5, 1,72 a 1, 1,87 a 1,5, su un massimo di 2 con quattro candidati) e cominciano a uscire i token rari della coda, come nella demo con SmolLM2 a 1,5. Due precisazioni. Scaldare non cambia la classifica: il più probabile resta il più probabile, e il modello non sa niente di diverso; cambia solo quanto spesso escono gli altri. E il cambio di stato si vede nel testo, non nel singolo passo: a ogni token le probabilità cambiano in modo graduale, ma Nakaishi, Nishikawa e Hukushima (2024) hanno mostrato che il testo di GPT-2 ha una vera transizione di fase a una temperatura critica: sotto è ripetitivo, sopra incoerente, e proprio lì ha le statistiche della lingua naturale.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## E in Claude?

<p class="rm-q">Nei modelli Claude recenti la temperatura non si regola più.*</p>

<div class="cols eff2 solo">
  <div class="ef old">
    <div class="ef-h">Temperatura<span>API, fino a Opus 4.6</span></div>
    <div class="ef-q">Da Opus 4.7, e nei modelli 5, l'API rifiuta la richiesta che la contiene.</div>
    <div class="ef-t">Già prima, con il ragionamento attivo, doveva restare a 1.</div>
    <div class="ef-tag">tolta da Opus 4.7</div>
  </div>
</div>

<p class="var-foot">Si regola invece quanto ragiona: l'effort.</p>

<p class="fn">* Per guidare lo stile delle risposte, Anthropic consiglia il prompt.</p>

Note: Nell'API di Claude, fino ai modelli 4.6, si poteva impostare la temperatura. Da Opus 4.7, e nei modelli 5, temperatura, top_p e top_k sono rifiutati: l'API risponde con un errore (dalla versione dell'API del 21/10/2026 su tutti i modelli). Già prima, con il ragionamento esteso attivo, la temperatura doveva restare a 1. Per guidare lo stile Anthropic consiglia il prompt. Quello che oggi si regola è quanto il modello ragiona, l'effort: lo vediamo nella prossima domanda.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Il dado nel browser

<div class="ex-corner"><span>Demo</span></div>

<p class="rm-q">Stessa domanda, stesso modello: cambia solo la temperatura.*</p>

<div class="gen" data-temp="1.0"><span class="gen-prompt-src">Invent a name for a cat. Answer with just the name.</span>
<span class="gen-model" data-repo="onnx-community/Qwen2.5-0.5B-Instruct" data-dtype="q4f16" data-size="0,5 B" data-mb="483">Qwen2.5-0.5B</span>
<span class="gen-model" data-repo="onnx-community/Qwen3-0.6B-ONNX" data-dtype="q4f16" data-size="0,6 B" data-mb="570" data-think="0">Qwen3-0.6B</span>
<span class="gen-model" data-repo="HuggingFaceTB/SmolLM2-360M-Instruct" data-dtype="q4f16" data-size="360 M" data-mb="273">SmolLM2-360M</span></div>

<p class="fn">* Il bordo ambra segna un token estratto che non era il più probabile. Domanda in inglese, come nella domanda 5.</p>

Note: Il modello della domanda 5, già nella cache del browser. Con la temperatura a 0 premere Rispondi due volte: stessa risposta. Portarla a 1 e premere Rispondi qualche volta: a ogni prova un nome diverso. Cliccare un token con il bordo ambra: non era il primo dei candidati, è uscito dall'estrazione. Si può anche tornare alla domanda di strawberry con la temperatura alta: a volte risponde 3, per caso. DA FAR VEDERE: scegliere SmolLM2-360M e portare la temperatura a 1,5. Esce rumore («hed can v … intervene»), quasi tutti i chip hanno il bordo ambra; cliccando il primo si vede che il più probabile ha appena il 3% e il token estratto meno dello 0,1%: la distribuzione è così piatta che vince la coda di migliaia di token rari, e da lì il testo va fuori strada. Per questo la temperatura non si alza a caso, e le app tagliano la coda (top-p: tengono solo i token che insieme fanno il 90-95%); la nostra demo non la taglia.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Anche a temperatura 0

<p class="rm-q">La stessa domanda, 1.000 volte, senza estrazione.*</p>

<div class="t0">
  <div class="t0-trunk"><span>«Tell me about Richard Feynman»</span><b>1.000 risposte</b><span>identiche per 102 token</span></div>
  <div class="t0-fork">
    <div class="t0-br"><span class="t0-ar">↗</span><b>992</b> nato a «Queens, New York»</div>
    <div class="t0-br alt"><span class="t0-ar">↘</span><b>8</b> nato a «New York City»</div>
  </div>
  <div class="t0-res"><b>80</b><span>risposte diverse alla fine</span></div>
</div>

<svg class="ma t0-svg" viewBox="0 0 1160 230" role="img" aria-label="Due situazioni. Con poca gente la tua domanda finisce in un gruppo di 2 sul server e la risposta dice Queens, New York. Con tanta gente finisce in un gruppo di 6 e la risposta dice New York City.">
<defs><marker id="ma9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ma-f"/></marker></defs>
<rect x="20" y="4" width="46" height="62" rx="8" class="t0-u me"/><image href="img/user-1.jpg" x="22" y="10" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="72" y="4" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-2.jpg" x="74" y="10" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><text x="43" y="84" class="t0-tu" text-anchor="middle">tu</text><path d="M128 40 H392" class="ma-l" marker-end="url(#ma9)"/><rect x="400" y="0" width="340" height="80" rx="14" class="ma-llm"/><text x="590" y="54" class="t0-or" text-anchor="start">la GPU somma</text><text x="590" y="74" class="t0-or">in un ordine</text><text x="570" y="28" class="t0-st" text-anchor="middle">server · LLM — gruppo di 2</text><rect x="430" y="40" width="19" height="19" rx="4" class="t0-q me"/><rect x="454" y="40" width="19" height="19" rx="4" class="t0-q"/><path d="M748 40 H842" class="ma-l" marker-end="url(#ma9)"/><rect x="850" y="4" width="290" height="72" rx="10" class="t0-o"/><text x="995" y="34" class="t0-ot" text-anchor="middle">«Queens, New York»</text><text x="995" y="62" class="t0-pp" text-anchor="middle">Queens 50,1% · NYC 49,9%</text>
<rect x="20" y="120" width="46" height="62" rx="8" class="t0-u me"/><image href="img/user-1.jpg" x="22" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="72" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-2.jpg" x="74" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="124" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-3.jpg" x="126" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="176" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-4.jpg" x="178" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="228" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-5.jpg" x="230" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><rect x="280" y="120" width="46" height="62" rx="8" class="t0-u"/><image href="img/user-6.jpg" x="282" y="126" width="42" height="54" preserveAspectRatio="xMidYMid meet" class="ma-img"/><text x="43" y="200" class="t0-tu" text-anchor="middle">tu</text><path d="M336 156 H392" class="ma-l" marker-end="url(#ma9)"/><rect x="400" y="116" width="340" height="80" rx="14" class="ma-llm"/><text x="590" y="170" class="t0-or" text-anchor="start">la GPU somma</text><text x="590" y="190" class="t0-or">in un altro ordine</text><text x="570" y="144" class="t0-st" text-anchor="middle">server · LLM — gruppo di 6</text><rect x="430" y="156" width="19" height="19" rx="4" class="t0-q me"/><rect x="454" y="156" width="19" height="19" rx="4" class="t0-q"/><rect x="478" y="156" width="19" height="19" rx="4" class="t0-q"/><rect x="502" y="156" width="19" height="19" rx="4" class="t0-q"/><rect x="526" y="156" width="19" height="19" rx="4" class="t0-q"/><rect x="550" y="156" width="19" height="19" rx="4" class="t0-q"/><path d="M748 156 H842" class="ma-l" marker-end="url(#ma9)"/><rect x="850" y="120" width="290" height="72" rx="10" class="t0-o alt"/><text x="995" y="150" class="t0-ot" text-anchor="middle">«New York City»</text><text x="995" y="178" class="t0-pp" text-anchor="middle">Queens 49,9% · NYC 50,1%</text>
</svg>

<p class="var-foot">GPU condivisa: per andare più veloce cambia l'ordine delle operazioni.<br>La variabilità non viene dal modello, ma da come è costruito il servizio.</p>

<p class="fn">* Prova di Thinking Machines (2025) con Qwen3‑235B. Le percentuali nel disegno sono un esempio.</p>

Note: Temperatura 0 dovrebbe dire sempre la stessa risposta. Thinking Machines ha mandato 1.000 volte la stessa domanda a Qwen3-235B e ha ottenuto 80 risposte diverse: tutte uguali per i primi 102 token; al token 103, il luogo di nascita di Feynman, 992 dicono «Queens, New York» e 8 «New York City», due risposte entrambe giuste che il modello dava quasi alla pari. Il motivo: il server mette insieme la tua richiesta con quelle degli altri utenti; per scegliere ogni parola il modello fa miliardi di moltiplicazioni e somme sulla GPU, e a seconda di quante richieste ci sono nel gruppo la GPU le somma in un ordine diverso; con i numeri del computer l'ordine delle somme cambia l'ultima cifra, di pochissimo, abbastanza da cambiare il token più probabile quando due candidati sono quasi pari. Con calcoli resi indipendenti dal gruppo, le 1.000 risposte sono identiche. Non è una race condition, cioè non dipende da quale operazione arriva prima a caso: a parità di gruppo il risultato è sempre lo stesso; è la dimensione del gruppo che cambia l'ordine delle somme. La variabilità non viene dal modello, ma da come il servizio è costruito per servire molti utenti insieme. Atil et al. hanno misurato lo stesso fenomeno su cinque modelli e otto compiti.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="6" -->
## Una domanda, risposte diverse?

<div class="ex-corner q"><span>Risposta 6</span></div>

<p class="answer">Non cambia idea: tira un dado truccato.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>A ogni token estrae a sorte, pesando le probabilità.</span></div>
  <div class="tk"><b>2</b><span>La temperatura decide quanto, come nei gas: bassa, ordine; alta, disordine.</span></div>
  <div class="tk"><b>3</b><span>Nei Claude recenti la temperatura non si regola più: si regola quanto ragiona.</span></div>
  <div class="tk"><b>4</b><span>Anche a temperatura 0 un servizio online può variare: i calcoli dipendono dagli altri.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://arxiv.org/abs/1904.09751" target="_blank">Holtzman et al. · «The Curious Case of Neural Text Degeneration» (ICLR 2020)</a></li>
    <li><a href="https://doi.org/10.1002/j.1538-7305.1948.tb01338.x" target="_blank">Shannon · «A Mathematical Theory of Communication» (1948): l'entropia</a></li>
    <li><a href="https://arxiv.org/abs/2406.05335" target="_blank">Nakaishi, Nishikawa, Hukushima · la transizione di fase del testo di GPT-2 (2024)</a></li>
    <li><a href="https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-7" target="_blank">Anthropic · «What's new in Claude Opus 4.7»: niente più temperatura</a></li>
    <li><a href="https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/" target="_blank">Thinking Machines · «Defeating Nondeterminism in LLM Inference» (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2408.04667" target="_blank">Atil et al. · «Non-Determinism of “Deterministic” LLM Settings» (2024)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: il modello non ricorda e non decide, estrae. Per avere risposte ripetibili, ad esempio in un test o in un processo automatico, si abbassa la temperatura; per idee e testi creativi la si alza. E anche a 0 conviene non contare su un'uguaglianza perfetta dei servizi online.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Che tempo fa?

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top"><img src="img/meteo.jpg" alt="Un robot presentatore delle previsioni del tempo indica con la bacchetta una grande cartina dell'Italia; al posto di nuvole e sole ci sono fumetti di chat con pioggia, fulmini e punti interrogativi, e a lato un termometro molto alto"><p>Domani temperatura 1,5:<br>risposte variabili, allucinazioni sparse.</p></div>

Note: Pagina «Q&A» dopo la risposta 6: domande del pubblico. Il robot dà le previsioni del tempo con la temperatura del modello: a 1,5 le risposte cambiano a ogni prova e qualcuna va fuori strada.

<!-- tags: all -->


---


<!-- .slide: id="d7" class="example q-open" data-section="7 · Quando un LLM «pensa», pensa davvero?" -->
## Quando un LLM «pensa», pensa davvero?

<div class="ex-corner q"><span>Domanda 7</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«È un pappagallo stocastico.»</div>
  <div class="qt c1">«Non è intelligente.»</div>
  <div class="qt c3">«È solo statistica: non sa cosa dice.»</div>
</div>

Note: Tre reazioni che negano che ci sia comprensione. «È un pappagallo stocastico» viene da Bender et al. (2021), «È solo statistica: non sa cosa dice» è la posizione di Chomsky, «Non è intelligente» è la conclusione che ne traggono in molti. Hinton, come vedremo, la pensa all'opposto. Chiedere al pubblico: siete d'accordo? Vediamo che cosa vuol dire «pensare» per un LLM, e chi ha ragione.

<!-- tags: all -->

---


## Il pappagallo stocastico

<div class="parrot-row">
<img class="parrot-img" src="img/pappagallo.jpg" alt="Un pappagallo dai colori fluorescenti appollaiato su una grande pila di libri aperti, chino a leggere le pagine, su uno sfondo psichedelico a onde di colore">
<div class="parrot">
  <div class="pr-q">«Un sistema che mette insieme a caso sequenze di forme linguistiche osservate nei suoi enormi dati di addestramento, secondo le <b>probabilità</b> con cui si combinano, ma senza alcun riferimento al significato.»</div>
  <div class="pr-w">Bender, Gebru, McMillan-Major, Shmitchell · 2021*</div>
</div>
</div>

<p class="fn">* «On the Dangers of Stochastic Parrots» (FAccT 2021); traduzione nostra.</p>

Note: L'espressione «pappagallo stocastico» viene da Bender, Gebru, McMillan-Major e Shmitchell (2021), un articolo sui rischi dei modelli linguistici sempre più grandi: costi ambientali, dati pieni di pregiudizi, testo che sembra coerente ma non ha intenzione comunicativa. «Stocastico» vuol dire proprio quello della domanda 6: le parole escono per estrazione. Viene spesso attribuita a Chomsky, ma è di Bender e colleghe; l'idea è vicina: forma senza significato.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Chain of thought

<p class="rm-q">«Pensare» è scrivere dei passaggi prima della risposta.</p>

<div class="cot">
  <div class="ef-loop"><span class="ef-lab">senza</span><span class="ef-d">domanda</span><span class="ef-a">risposta</span></div>
  <div class="ef-loop"><span class="ef-lab">con</span><span class="ef-d">domanda</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k w"><b>P</b></span><span class="ef-k w"><b>I</b></span><span class="ef-k w"><b>A</b></span><span class="ef-k w"><b>N</b></span><span class="ef-k w"><b>O</b></span><span class="ef-k"></span><span class="ef-k"></span><span class="fragment pf-trig" data-fragment-index="1"></span><span class="ef-a">risposta</span></div>
</div>

<div class="cols cot2">
  <div class="ct p"><b>Chiesta nel prompt</b><code>«ragiona passo per passo»</code><span>Qualunque modello, anche Qwen2.5 e SmolLM2</span></div>
  <div class="ct t"><b>Addestrata nel modello</b><code>&amp;lt;think&amp;gt; … &amp;lt;/think&amp;gt;</code><span>o1, DeepSeek-R1, Qwen3, Claude: un blocco a parte, prima della risposta</span></div>
</div>

<p class="var-foot">Lo stesso ciclo di sempre: i passaggi sono token, e la risposta li tiene in conto.</p>

Note: Chain of thought, catena di pensiero: il modello scrive i passaggi intermedi prima della risposta, invece di dare subito il risultato. Non è un meccanismo nuovo: sono token generati nello stesso ciclo, che restano nel testo; quando arriva alla risposta, il meccanismo dell'attenzione guarda anche quelli. Due forme. Chiesta nel prompt: basta scrivere «ragiona passo per passo», funziona con qualunque modello e migliora soprattutto i problemi a più passaggi sui modelli grandi (Wei et al., 2022). Addestrata nel modello: con il fine tuning per rinforzo il modello impara a ragionare da solo, in un blocco separato tra &lt;think&gt; e &lt;/think&gt; (o1, DeepSeek-R1, Qwen3, Claude con il ragionamento esteso). È quello che compare come «sto pensando…». In Claude Code corrisponde anche alla modalità piano (plan mode): prima di toccare i file il modello scrive un piano, e solo dopo lo esegue.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Effort

<p class="rm-q">Quanto ragiona il modello: quanti token scrive prima della risposta.*</p>

<div class="cols eff2 solo">
  <div class="ef new">
    <div class="ef-h">Effort<span><code>claude --effort high</code></span></div>
    <div class="ef-q">Quanti token di ragionamento, prima della risposta</div>
    <div class="ef-loop"><span class="ef-lab">low</span><span class="ef-d">domanda</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-a">risposta</span></div>
    <div class="ef-loop"><span class="ef-lab">high</span><span class="ef-d">domanda</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-a">risposta</span></div>
    <div class="ef-t">Lo stesso ciclo di sempre, un token alla volta: il ragionamento è testo che la risposta tiene in conto.</div>
  </div>
</div>

<div class="ef-also"><b>Anche altrove:</b> OpenAI <code>reasoning_effort</code> · Gemini <code>thinking_level</code> · Qwen3: acceso o spento · Qwen2.5, SmolLM2: no</div>

<p class="fn">* Livelli in Claude Code: low, medium, high (predefinito), xhigh, max.</p>

Note: L'effort regola quanto il modello ragiona: secondo la documentazione di Anthropic controlla quanti token Claude spende per rispondere, scambiando completezza ed efficienza. Riguarda tutti i token: il testo, le chiamate agli strumenti e il ragionamento, che ad high e max è quasi sempre attivo. In Claude Code si sceglie con --effort. Non è un meccanismo nuovo: sono token generati nello stesso ciclo, uno alla volta, prima della risposta; l'effort decide quanti, pochi a low, molti a high. Lo stesso esiste in OpenAI (reasoning_effort) e in Gemini (thinking_level); Qwen3, uno dei modelli della demo, si accende o si spegne; Qwen2.5 e SmolLM2 non hanno un ragionamento a parte.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Cosa cambia con l'effort

<p class="rm-q">Il modello è statico: cambia il testo scritto prima della risposta.*</p>

<div class="ev">
  <div class="pipe-step">Il livello di effort<br><span class="key">si aggiunge alla domanda</span></div>
  <div class="ev-vis"><div class="ef-loop"><span class="ef-lab"></span><span class="ef-d">domanda</span><span class="ev-tag">effort: high</span></div></div>
  <div class="ev-arr">↓</div><div></div>
  <div class="pipe-step mech">Con il fine tuning ha imparato<br><span class="key">quando chiudere il ragionamento</span></div>
  <div class="ev-vis">
    <div class="ef-loop"><span class="ef-lab">low</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ev-end">&amp;lt;/think&amp;gt;</span></div>
    <div class="ef-loop"><span class="ef-lab">high</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ev-end">&amp;lt;/think&amp;gt;</span></div>
  </div>
  <div class="ev-arr">↓</div><div></div>
  <div class="pipe-step">Il meccanismo dell'attenzione<br><span class="key">rilegge la risposta</span></div>
  <div class="ev-vis"><div class="ef-loop"><span class="ef-lab"></span><span class="ef-d">domanda</span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-k"></span><span class="ef-a">risposta</span></div></div>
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
<div class="ev-warn">Più effort non è sempre meglio: su «2+3» tanti token in più, quasi nessun guadagno (Chen et al., 2025).</div>
</div>
<div class="ef-ex"><b>Esempio con Qwen3:</b> per spegnere il ragionamento si aggiunge un <code>&amp;lt;think&amp;gt;&amp;lt;/think&amp;gt;</code> vuoto.</div>
</div>

<p class="fn">* Pesi, embedding e matrici dell'attenzione restano gli stessi. Anthropic non ha reso pubblico come funziona l'effort: questo è il meccanismo dei modelli aperti (Qwen3 ha solo acceso e spento).</p>

Note: Pesi, embedding e matrici dell'attenzione restano quelli dell'addestramento: l'effort non li tocca. Il livello scelto entra nell'input, insieme alla domanda. Nel fine tuning, come quello della domanda 3, il modello ha imparato a reagire a quel segnale: con high il token che chiude il ragionamento resta improbabile a lungo e il modello continua a scrivere passaggi intermedi; con low lo chiude presto. Quei token restano nel testo, e quando arriva alla risposta l'attenzione, con le stesse matrici, lavora su un contesto più lungo. Esempio verificabile: in Qwen3, uno dei modelli della demo, il ragionamento spento è solo un blocco &lt;think&gt;&lt;/think&gt; vuoto che il programma aggiunge al testo prima della risposta. Come lo faccia Claude non è documentato.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## L'effort nel browser

<div class="ex-corner"><span>Demo</span></div>

<p class="rm-q">Stessa domanda, stesso modello: cambia solo quanto ragiona.*</p>

<div class="gen" data-budget="0,50,150"><span class="gen-prompt-src">How many r's are in strawberry?</span>
<span class="gen-model" data-repo="onnx-community/Qwen3-0.6B-ONNX" data-dtype="q4f16" data-size="0,6 B" data-mb="570">Qwen3-0.6B</span></div>

<p class="fn">* Dei nostri modelli solo Qwen3 è addestrato a ragionare, in un blocco a parte. Il budget è in token: raggiunto il limite, la finestra chiude il ragionamento e il modello risponde. I token del ragionamento sono tratteggiati.</p>

Note: Qwen3-0.6B, uno dei modelli della domanda 5, è l'unico dei nostri addestrato a ragionare. Con il ragionamento spento risponde subito; con 50 o 150 token scrive prima il suo ragionamento (i chip tratteggiati), poi la finestra lo chiude e arriva la risposta. È lo stesso principio di thinking_budget di Gemini: un tetto ai token di ragionamento. La domanda è quella di strawberry. Risultato provato: spento risponde «two r's»; con 50 token comincia a ragionare e nella risposta scrive le lettere separate; con 150 token scrive S-T-R-A-W-B-E-R-R-Y più volte, conta male e conclude «2». Ragiona di più, impiega circa quattro volte il tempo, ma un modello così piccolo sbaglia lo stesso: più effort non basta. La domanda si può cambiare. Il modello sceglie sempre il token più probabile, così la differenza dipende solo dal ragionamento.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## AI simbolica

<p class="rm-q">Le regole sono scritte a priori.*</p>

<div class="sy-row">
<img class="sy-img" src="img/simboli.jpg" alt="Una persona seduta a un tavolino, il mento sulla mano, pensa a occhi chiusi; sopra la testa triangoli, quadrati, cerchi e rombi collegati da frecce, come le caselle di un diagramma di flusso">
<div class="cols ways big sy1">
  <div class="wy2 sym">
    <code>se ha i baffi e le orecchie a punta e miagola → gatto</code>
    <div class="wy2-t">Ogni eccezione chiede una regola nuova: un gatto senza coda, una foto al buio, una parola con due sensi.</div>
  </div>
</div>
</div>

<p class="fn">* Per esempio i sistemi esperti: MYCIN (Stanford, dal 1972) consigliava gli antibiotici per le infezioni del sangue con circa 600 regole scritte a mano.</p>

Note: La domanda «pensa davvero?» porta a un'altra: pensare vuol dire costruirsi delle strutture mentali, e questo ha a che fare con l'intelligenza. Per decenni l'AI ha seguito due strade. La prima è l'AI simbolica: una persona scrive le regole a mano, con simboli e condizioni. Funziona dove le regole sono poche e chiare, come nei sistemi esperti degli anni '70 e '80 (MYCIN aveva circa 600 regole), ma il mondo e il linguaggio sono pieni di eccezioni, e ognuna chiede una regola nuova.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Reti neurali

<p class="rm-q">Le regole le ricava dagli esempi.</p>

<svg class="nn-svg dl nr" viewBox="0 0 1180 390" role="img" aria-label="Esempi etichettati, gatto, gatto, cane, gatto, entrano in una rete neurale: ingresso, due layer di pesi, uscita gatto 0,94 e cane 0,05; alcuni collegamenti mostrano il loro peso">
<defs><marker id="nr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="dl-ah"/></marker></defs>
<text x="110" y="30" class="nn-h" text-anchor="middle">esempi</text><text x="110" y="58" class="nn-hs" text-anchor="middle">milioni</text>
<rect x="40" y="83" width="140" height="44" rx="8" class="nr-ex"/><text x="110" y="113" class="nn-tok" text-anchor="middle">gatto</text>
<rect x="40" y="143" width="140" height="44" rx="8" class="nr-ex"/><text x="110" y="173" class="nn-tok" text-anchor="middle">gatto</text>
<rect x="40" y="203" width="140" height="44" rx="8" class="nr-ex"/><text x="110" y="233" class="nn-tok" text-anchor="middle">cane</text>
<rect x="40" y="263" width="140" height="44" rx="8" class="nr-ex"/><text x="110" y="293" class="nn-tok" text-anchor="middle">gatto</text>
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
<text x="450" y="106" class="nn-w">0,8</text>
<text x="670" y="185" class="nn-w">−0,3</text>
<text x="890" y="189" class="nn-w">1,2</text>
<text x="340" y="30" class="nn-h" text-anchor="middle">ingresso</text>
<text x="670" y="30" class="nn-h" text-anchor="middle">layer nascosti</text>
<text x="1000" y="30" class="nn-h" text-anchor="middle">uscita</text>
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
<text x="1032" y="149" class="nn-tok key">gatto 0,94</text><text x="1032" y="259" class="nn-tok">cane 0,05</text>
<path d="M540 345 V358 H820 V345" class="nn-brace"/>
<text x="680" y="384" class="nn-hs" text-anchor="middle">i pesi: li trova l'addestramento</text>
</svg>

<p class="var-foot">Nessuno scrive le regole: la rete costruisce da sola le sue rappresentazioni.<br>Un LLM è questa strada: ha imparato il linguaggio dagli esempi.</p>

Note: La seconda strada: le reti neurali non ricevono regole, le ricavano dagli esempi. Milioni di esempi con la risposta giusta («gatto», «cane») passano nella rete; l'addestramento corregge i pesi finché le risposte tornano, e la rete costruisce da sola le sue rappresentazioni interne. È la strada che ha vinto ed è quella degli LLM, come abbiamo visto nella domanda 1 con il machine learning e il deep learning.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Hinton: empirismo

<p class="rm-q">«Intelligenza è imparare dall'esperienza.»*</p>

<div class="hv">
  <div class="pipe-step h1">Ogni parola<br><span class="key">è un vettore</span></div>
  <div class="hv-vis"><span class="hv-w">gatto</span><span class="hv-ar">→</span><code class="hv-v">[0,21 · −1,3 · 0,8 · …]</code></div>
  <div class="ev-arr">↓</div><div></div>
  <div class="pipe-step h2">I vettori<br><span class="key">comprendono il contesto</span></div>
  <div class="hv-vis"><span class="hv-w">il</span><span class="hv-ar">↔</span><span class="hv-w">gatto</span><span class="hv-ar">↔</span><span class="hv-w">dorme</span><span class="hv-l">layer dopo layer</span></div>
  <div class="ev-arr">↓</div><div></div>
  <div class="pipe-step h3">Emerge<br><span class="key">il significato</span></div>
  <div class="hv-vis"><span class="hv-m">un animale che riposa</span></div>
</div>

<p class="var-foot">Come impariamo noi: dall'esperienza, non da regole scritte a mano.</p>

<p class="fn">* Geoffrey Hinton, Nobel per la fisica 2024 con John Hopfield, per le reti neurali. Il pensiero, nelle sue interviste dopo il Nobel.</p>

Note: Geoffrey Hinton è uno dei padri delle reti neurali: Nobel per la fisica 2024, insieme a John Hopfield. La sua posizione: intelligenza è imparare dall'esperienza, e gli LLM imparano proprio così. Le parole diventano vettori (gli embedding della domanda 1), le loro caratteristiche interagiscono strato dopo strato (l'attenzione), e ne esce una rappresentazione del significato. Per lui gli LLM capiscono il linguaggio più o meno come noi, e sono il miglior modello che abbiamo di come lo capiamo; l'AI simbolica, con le regole scritte a mano, non ci è mai riuscita.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Chomsky: platonismo

<p class="rm-q">«Imparano lingue possibili e impossibili con la stessa facilità.»*</p>

<div class="cols imp">
  <div class="im ok"><div class="im-h">Lingua umana</div><div class="im-s">Il gatto <b>non</b> mangia il pesce.</div><div class="im-t">Le regole seguono la struttura della frase.</div></div>
  <div class="im no"><div class="im-h">Lingua impossibile, inventata</div><div class="im-s">Il gatto mangia il <b>non</b> pesce.</div><div class="im-t">Regola: «non» va sempre dopo la quarta parola. Nessun bambino impara una lingua così.</div></div>
</div>

<p class="var-foot">Per Chomsky un LLM impara anche la lingua impossibile: è statistica, non comprensione.</p>

<p class="fn">* Chomsky, Roberts e Watumull, «The False Promise of ChatGPT», New York Times (2023). L'esempio della quarta parola è nostro.</p>

Note: Noam Chomsky, con Ian Roberts e Jeffrey Watumull sul New York Times del 2023: ChatGPT fa calcolo statistico sulla parola successiva, non comprensione. L'argomento delle lingue impossibili: noi impariamo solo lingue con una certa struttura, la grammatica universale; una lingua con regole che contano le parole, come «non dopo la quarta parola», nessun bambino la imparerebbe. Secondo Chomsky questi sistemi imparano lingue possibili e impossibili con la stessa facilità: quindi non hanno la nostra grammatica, e non capiscono. Se inventassi una lingua senza senso, la «parlerebbero» lo stesso.

<!-- tags: all -->

---


<!-- .slide: class="real" -->
## Le lingue impossibili, alla prova

<p class="rm-q">Modelli GPT-2 addestrati su lingue possibili e impossibili.*</p>

<div class="kal kv">
  <div class="kl-hd"><span></span><span>fatica nell'imparare →</span><span></span></div>
  <div class="kl-r k1"><div class="kl-l">Lingua vera<code>il gatto non mangia il pesce</code></div><span class="kl-t"><span class="kl-b" style="--w:20%"></span></span><span class="kl-v">impara presto</span></div>
  <div class="kl-r k2"><div class="kl-l">Frasi al contrario<code>pesce il mangia non gatto il</code></div><span class="kl-t"><span class="kl-b" style="--w:38%"></span></span><span class="kl-v">quasi come la vera</span></div>
  <div class="kl-r k3"><div class="kl-l">Regole posizionali<code>il<sup>1</sup> gatto<sup>2</sup> mangia<sup>3</sup> il<sup>4</sup> <b>non</b> pesce</code></div><span class="kl-t"><span class="kl-b" style="--w:62%"></span></span><span class="kl-v">più fatica</span></div>
  <div class="kl-r k4"><div class="kl-l">Parole mescolate a caso<code>mangia il pesce gatto non il</code></div><span class="kl-t"><span class="kl-b" style="--w:100%"></span></span><span class="kl-v">la fatica più grande</span></div>
</div>

<p class="var-foot">Le lingue umane vengono apprese meglio: su questo punto, la prova dà ragione a Hinton.</p>

<p class="fn">* Kallini et al., «Mission: Impossible Language Models» (ACL 2024): 15 lingue impossibili. Lingue costruite a partire dall'inglese; esempi in italiano e barre indicative nostri, non valori del lavoro.</p>

Note: Kallini et al. (ACL 2024) hanno messo alla prova l'argomento di Chomsky. Hanno costruito 15 lingue impossibili a partire dall'inglese: parole mescolate a caso, frasi al contrario, regole che contano le parole (un segno messo sempre a quattro parole dal verbo), e hanno addestrato modelli GPT-2 su ciascuna. Risultato: le lingue impossibili le imparano peggio dell'inglese; le più difficili sono quelle mescolate a caso, mentre le frasi al contrario sono quasi facili come l'inglese. Quindi i modelli non sono indifferenti alla struttura delle lingue umane. Il dibattito però resta aperto: altri lavori successivi discutono questi risultati. Che il modello preferisca le lingue umane non vuol dire, di per sé, che capisca.

<!-- tags: all -->

---


<!-- .slide: class="example closing" data-section-end="7" -->
## Quando un LLM «pensa», pensa davvero?

<div class="ex-corner q"><span>Risposta 7</span></div>

<p class="answer">Scrive prima di rispondere. Se capisca, è aperto.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>«Pensare» è scrivere token prima della risposta: la chain of thought.</span></div>
  <div class="tk"><b>2</b><span>L'effort decide quanti: costa di più e non sempre aiuta.</span></div>
  <div class="tk"><b>3</b><span>Le regole non le scrive nessuno: emergono dagli esempi.</span></div>
  <div class="tk"><b>4</b><span>Hinton contro Chomsky: sulle lingue impossibili, la prova dà ragione a Hinton.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://doi.org/10.1145/3442188.3445922" target="_blank">Bender et al. · «On the Dangers of Stochastic Parrots» (FAccT 2021)</a></li>
    <li><a href="https://arxiv.org/abs/2201.11903" target="_blank">Wei et al. · «Chain-of-Thought Prompting Elicits Reasoning in Large Language Models» (NeurIPS 2022)</a></li>
    <li><a href="https://platform.claude.com/docs/en/build-with-claude/effort" target="_blank">Anthropic · «Effort», documentazione dell'API di Claude</a></li>
    <li><a href="https://arxiv.org/abs/2412.21187" target="_blank">Chen et al. · «Do NOT Think That Much for 2+3=?» (ICML 2025)</a></li>
    <li><a href="https://en.wikipedia.org/wiki/Mycin" target="_blank">MYCIN · il sistema esperto di Stanford, circa 600 regole (dal 1972)</a></li>
    <li><a href="https://www.nobelprize.org/prizes/physics/2024/hinton/interview/" target="_blank">Hinton · intervista per il Nobel per la fisica (2024)</a></li>
    <li><a href="https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html" target="_blank">Chomsky, Roberts, Watumull · «The False Promise of ChatGPT», New York Times (2023)</a></li>
    <li><a href="https://aclanthology.org/2024.acl-long.787" target="_blank">Kallini et al. · «Mission: Impossible Language Models» (ACL 2024)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: quando un modello «pensa», scrive. Sono token come gli altri, scritti prima della risposta, che la aiutano soprattutto nei problemi a più passaggi. L'effort decide quanti scriverne: più effort costa di più e non sempre migliora, soprattutto sulle domande semplici. E le regole del linguaggio il modello non le riceve: le ricava dagli esempi; Hinton e Chomsky leggono in modo opposto se questo voglia dire capire, e sulle lingue impossibili la prova di Kallini non dà ragione a Chomsky.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top up wide"><svg class="qa-lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="hum" d="M11 40 L11 9"/><path class="bot" d="M46 44.5 L46 18"/></svg><p class="qs hum">Hai finito?*</p><p class="qs bot">Sì, al prossimo token.</p><img src="img/scimmie.jpg" alt="Un ufficio degli anni Cinquanta pieno di scimpanzé che battono a caso su vecchie macchine da scrivere, tra fogli accartocciati; in prima fila un robot scrive con calma accanto a una pila ordinata di pagine finite, e uno scimpanzé lo guarda stupito"></div>

## La creazione della Divina Commedia

<p class="fn">* Il teorema delle scimmie instancabili: battendo a caso sulla tastiera per un tempo infinito, prima o poi esce qualunque testo (Émile Borel, 1913).</p>

Note: Pagina «Q&A» dopo la risposta 7: domande del pubblico. Le scimmie battono a caso: per scrivere la Divina Commedia servirebbe un tempo inimmaginabile. Il modello invece non va a caso: ha imparato dai testi la struttura della lingua, cos'è un articolo, cos'è un verbo, quale parola segue quale, e la sua rappresentazione vettoriale ne porta il significato. È la differenza fra il caso e l'apprendimento.

<!-- tags: all -->


---

<!-- .slide: id="d8" class="example q-open" data-section="8 · Perché un LLM inventa?" -->
## Perché un LLM inventa?

<div class="ex-corner q"><span>Domanda 8</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«Mente, e lo sa.»</div>
  <div class="qt c1">«Basta scrivergli: non inventare.»</div>
  <div class="qt c3">«I modelli nuovi non sbagliano più.»</div>
</div>

Note: Tre reazioni che si sentono. La prima dà al modello un'intenzione: mentire vorrebbe dire conoscere la verità e dire altro. La seconda è il mito d'apertura: basterebbe un'istruzione nel prompt. La terza confonde «sbaglia meno» con «non sbaglia». Le pagine dopo le smontano una alla volta.

<!-- tags: all -->

---

## Basta chiederlo

<p class="rm-q">Come lo immaginano in molti:</p>

<div class="pipe wide">
  <div class="pipe-step">Prompt<br><span class="key">«non inventare»</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Controlla<br>i fatti</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Scarta<br>quelli falsi</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Risposta<br><span class="key">vera</span></div>
</div>

<p class="var-foot">Nel modello non c'è un passo che controlla i fatti.<br>Serve uno strumento, come la ricerca sul web.</p>

Note: Il mito: un'istruzione come «non inventare» o «rispondi solo se sei sicuro» accenderebbe un controllo dei fatti. Il modello però fa sempre la stessa cosa, prevede il token successivo (domanda 1): l'istruzione entra nel contesto e cambia le probabilità, quindi può rendere più frequente un «non lo so», ma non aggiunge un archivio di fatti veri con cui confrontare la risposta. Cambia lo stile, non la verità. Il controllo si può però aggiungere da fuori: con strumenti come la ricerca sul web (agency, domanda 3) si può chiedere al modello di verificare quello che sa dall'addestramento contro fonti aggiornate, e di citarle.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Il più plausibile, non il vero

<p class="rm-q">Quando mancano le informazioni, il modello sceglie lo stesso:<br>una frase vista una volta sola nei dati è indistinguibile da una inventata.*</p>

<div class="sard">
<div class="nwp one">
  <div class="nw">
    <div class="nw-in">Nel 1994 il sindaco di Baradili si chiamava <span class="nw-gap"></span></div>
    <div class="nw-row top"><code>Pinna</code><span class="nw-bar" style="--p:100"></span><b>9%</b></div>
    <div class="nw-row"><code>Melis</code><span class="nw-bar" style="--p:89"></span><b>8%</b></div>
    <div class="nw-row"><code>Sanna</code><span class="nw-bar" style="--p:78"></span><b>7%</b></div>
    <div class="nw-row"><code>Piras</code><span class="nw-bar" style="--p:67"></span><b>6%</b></div>
  </div>
</div>
<div class="sard-map"><img src="img/sardegna.jpg" alt="Mappa della Sardegna con i fiumi principali e il Gennargentu; una freccia indica Baradili, nella Marmilla"><svg viewBox="0 0 554 1021" aria-hidden="true"><defs><marker id="sard-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" class="sard-ah"/></marker></defs><path d="M-120,500 C-30,500 120,560 203,646" class="sard-ar" marker-end="url(#sard-a)"/><text x="-290" y="480" class="sard-l">Baradili</text></svg></div>
</div>

<p class="fn">* Esempio, con percentuali di esempio: Baradili è il comune più piccolo della Sardegna. Ricerca di OpenAI, Kalai et al., «Why Language Models Hallucinate» (2025): chiesto il titolo della tesi di uno degli autori, un chatbot ha dato tre titoli diversi, tutti sbagliati.</p>

Note: Sulla slide un esempio inventato: il sindaco di un comune minuscolo trent'anni fa, un fatto che nei dati compare forse una volta; nessun cognome spicca, il modello ne sceglie uno e scrive il nome con sicurezza. L'esempio vero viene dall'articolo di OpenAI del 2025 «Why Language Models Hallucinate»: chiesto il titolo della tesi di dottorato di Adam Kalai, uno degli autori, un chatbot molto usato ha dato tre risposte diverse, tutte sicure e tutte sbagliate. Le percentuali sulla slide sono di esempio: per un fatto raro la distribuzione è piatta, nessun candidato spicca. Il meccanismo è quello della domanda 6: il modello sceglie fra i token più probabili, e una volta scelto il primo token continua il titolo con la stessa sicurezza. Per un fatto comune (la capitale della Francia) il più probabile è anche vero; per un fatto raro, visto una volta sola nell'addestramento come il compleanno o la tesi di una persona poco nota, il modello non ha imparato il dato ma la forma: un titolo di tesi plausibile. L'articolo lo dice con un numero: se il 20% di questi fatti compare una volta sola nei dati, il modello sbaglierà almeno su circa il 20% di quei fatti.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Allucinazioni?!

<p class="rm-q">Il pre-addestramento spinge a inventare.*</p>

<div class="hal">
<div class="hal-l">
<div class="hq"><b>«L'addestramento dei modelli linguistici incentiva le allucinazioni: il modello deve sempre stimare la parola successiva.»</b><span>Anthropic, 2025</span></div>

<p class="var-foot">Il «non lo so» arriva dopo: non è chiaro se lo insegni il fine tuning o se emerga già nel pre-addestramento.</p>
</div>
<figure class="hal-fig"><img src="img/giraffe.jpg" alt="Tre giraffe psichedeliche dai colli intrecciati, colori fluorescenti, come un'allucinazione" class="hal-img"><figcaption>Siamo sicuri che siano allucinazioni? Come quando prendi l'LSD.</figcaption></figure>
</div>

<p class="fn">* Anthropic, «Tracing the thoughts of a large language model» (2025): «language model training incentivizes hallucination: models are always supposed to give a guess for the next word».</p>

Note: Il termine tecnico è allucinazione: il modello produce con sicurezza un'informazione falsa. Nasce dal pre-addestramento: il modello impara a prevedere sempre una parola successiva, non a dire «non lo so» (domanda 1, e la pagina prima). Anthropic lo scrive così: l'addestramento dei modelli linguistici incentiva le allucinazioni, perché il compito del modello è sempre stimare la parola successiva. I modelli da assistente come Claude rifiutano spesso di rispondere quando non sanno; nello stesso studio, Claude ha un circuito interno che di base porta a «non ho abbastanza informazioni», e un nome conosciuto lo disattiva. Da dove venga questo «non lo so» gli autori non lo dicono in modo esplicito: parlano di un addestramento contro le allucinazioni, e osservano il circuito solo nelle conversazioni da assistente, ma non è dimostrato se lo crei il fine tuning o se emerga già nel pre-addestramento.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Confabulazione?!

<p class="rm-q">Geoffrey Hinton punta sulla psicologia.*</p>

<div class="hn2">
  <div class="hn x"><b>Allucinazione</b><span>vedere o sentire qualcosa che non c'è: un disturbo della percezione</span></div>
  <div class="hn ok"><b>Confabulazione</b><span>ricostruire un ricordo con dettagli plausibili ma sbagliati, senza accorgersene</span></div>
</div>

<div class="hq"><b>«La confabulazione è il segno distintivo della memoria umana. Questi modelli fanno una cosa molto simile alle persone.»</b><span>Geoffrey Hinton, 2023</span></div>

<p class="fn">* Geoffrey Hinton, intervista a MIT Technology Review (2 maggio 2023): «Confabulation is a signature of human memory. These models are doing something just like people.»</p>

Note: Geoffrey Hinton, premio Nobel per la fisica 2024, preferisce chiamarle confabulazioni: è il termine corretto in psicologia. L'allucinazione è percepire qualcosa che non c'è; la confabulazione è ricostruire un ricordo riempiendo i vuoti con dettagli plausibili, in buona fede. Nell'intervista a MIT Technology Review (maggio 2023) dice che le persone confabulano sempre, che la confabulazione è il segno distintivo della memoria umana e che questi modelli fanno qualcosa di molto simile: la differenza è che di solito noi confabuliamo più o meno correttamente. Da un computer non ce lo aspettiamo, e lo chiamiamo errore; da una persona, è il modo in cui funziona. È lo stesso meccanismo delle pagine prima: il modello ricostruisce la risposta più plausibile.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Come si riconosce

<p class="rm-q">I quattro tratti della confabulazione in neuropsicologia: un LLM li ha tutti.*</p>

<div class="cfw">
<div class="cf4">
  <div class="cf"><b>Nessuna intenzione di ingannare</b><span>crede a quello che dice</span></div>
  <div class="cf"><b>Sicurezza</b><span>nessun segno di dubbio</span></div>
  <div class="cf"><b>Plausibilità</b><span>la storia è coerente con il contesto</span></div>
  <div class="cf"><b>Nasce da un vuoto</b><span>il ricordo manca, il cervello lo riempie</span></div>
</div>
<img src="img/testimone.jpg" alt="Un testimone anziano in tribunale indica qualcuno con sicurezza; sopra la testa il suo ricordo è un puzzle con alcune tessere che non combaciano" class="cf-img">
</div>

<p class="var-foot">Non è un guasto: è il prezzo di una memoria che ricostruisce invece di archiviare.</p>

<p class="fn">* Dai pazienti con la sindrome di Korsakoff; anche la memoria sana ricostruisce (Bartlett 1932, Neisser 1981).</p>

Note: Perché proprio confabulazione: il termine viene dalla neuropsicologia, dai pazienti con lesioni della memoria, come nella sindrome di Korsakoff. Se chiedi cosa hanno fatto ieri non dicono «non ricordo»: raccontano una storia fluida, sicura, plausibile e falsa. I tratti sono quattro, e un LLM li ha tutti: nessuna intenzione di ingannare (il modello non ha intenzioni, non mente); sicurezza (nessun segno di dubbio); plausibilità (la risposta è coerente con il contesto: un cognome sardo per il sindaco di un paese sardo, preso dalle statistiche dei testi sulla Sardegna, non da un ricordo su Baradili); nasce da un vuoto (il dato manca e viene riempito con il più tipico). Per Hinton non è una metafora: né il cervello né una rete neurale archiviano i ricordi come file; hanno connessioni, sinapsi o pesi, e ricordare è ricostruire la versione più probabile. Anche nelle persone sane: Bartlett (1932) ha mostrato che chi riracconta una storia ne cambia i dettagli; Neisser (1981) ha confrontato la testimonianza di John Dean sul Watergate con le registrazioni: frasi mai dette ricordate con sicurezza, ma il senso generale giusto.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## In tribunale

<div class="ex-corner"><span>Esempio</span></div>

<div class="np-wrap"><div class="np">
  <div class="np-bar"><span class="np-menu">☰</span><b>Giustizia</b><span>Stati Uniti</span><span>Tecnologia</span><span class="np-live">● New York, giugno 2023</span></div>
  <div class="np-grid">
    <div class="np-lead"><span class="np-kick">Mata contro Avianca · tribunale federale</span><b>L'avvocato cita sei sentenze in tribunale. Le aveva scritte ChatGPT, e non esistono.</b><span class="np-orig">Il chatbot aveva confermato che erano vere. Il giudice sanziona gli avvocati e lo studio.</span></div>
    <div class="np-list"><div class="np-it"><div class="np-th">6</div><div><b>sentenze inventate, con citazioni e numeri di pagina</b></div></div><div class="np-it"><div class="np-th">«sì»</div><div><b>la risposta di ChatGPT alla domanda «sono vere?»</b></div></div><div class="np-it"><div class="np-th">5.000 $</div><div><b>di sanzione ai due avvocati e al loro studio</b></div></div></div>
  </div>
</div></div>

<p class="var-foot">Il testo era perfetto nella forma: proprio per questo nessuno l'ha controllato.</p>

<p class="fn">Mata contro Avianca, tribunale federale di New York, giugno 2023.</p>

Note: Il caso più citato: Mata contro Avianca. Un passeggero fa causa alla compagnia aerea; il suo avvocato prepara una memoria con ChatGPT, che cita sei sentenze inesistenti (per esempio «Varghese contro China Southern Airlines»), complete di citazioni interne. L'avvocato chiede a ChatGPT se sono vere, e la risposta è sì. Sono gli avvocati della compagnia a non trovarle nelle banche dati. Il giudice Castel sanziona i due avvocati e lo studio con 5.000 dollari e impone di scrivere ai giudici indicati come autori delle sentenze inventate. Il punto per i consulenti: la forma perfetta (stile giuridico, numeri, nomi) è proprio quello che il modello sa fare meglio, e non dice niente sulla verità.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="8" -->
## Perché un LLM inventa?

<div class="ex-corner q"><span>Risposta 8</span></div>

<p class="answer">Genera il testo più plausibile, non quello vero.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>Non controlla i fatti: chiedere «non inventare» non basta, serve uno strumento come la ricerca sul web.</span></div>
  <div class="tk"><b>2</b><span>Quando mancano le informazioni sceglie lo stesso: il pre-addestramento spinge a inventare.</span></div>
  <div class="tk"><b>3</b><span>Più che allucinazione è confabulazione: riempie il vuoto con il plausibile, sicuro e in buona fede.</span></div>
  <div class="tk"><b>4</b><span>La forma perfetta non garantisce niente: in tribunale sei sentenze inventate.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://www.anthropic.com/research/tracing-thoughts-language-model" target="_blank">Anthropic · «Tracing the thoughts of a large language model» (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2509.04664" target="_blank">Kalai et al. · «Why Language Models Hallucinate» (OpenAI, 2025)</a></li>
    <li><a href="https://www.technologyreview.com/2023/05/02/1072528/geoffrey-hinton-google-why-scared-ai/" target="_blank">Geoffrey Hinton · intervista a MIT Technology Review (2023)</a></li>
    <li><a href="https://en.wikipedia.org/wiki/Confabulation" target="_blank">Confabulazione · la voce di Wikipedia</a></li>
    <li><a href="https://en.wikipedia.org/wiki/Mata_v._Avianca,_Inc." target="_blank">Mata contro Avianca (2023)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: il modello non mente e non sa di sbagliare; genera il testo più plausibile, e quando le informazioni mancano il più plausibile non è il vero. Il pre-addestramento lo spinge a rispondere sempre; Hinton lo chiama confabulazione, come la memoria umana che ricostruisce. Per i clienti: i dati che contano si verificano con fonti esterne, o si danno al modello come contesto (documenti, ricerca sul web, strumenti); la forma perfetta, come le sentenze del caso Avianca, non dice niente sulla verità.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="memo">
<div class="memo-pic"><img src="img/test-memoria.jpg" alt="Un medico con la cartellina davanti a tre uomini anziani seduti: il primo assente, il secondo si gratta la testa, il terzo alza il dito compiaciuto">
<svg class="memo-sv" viewBox="0 -230 1152 1094" aria-hidden="true">
  <path d="M265,-110 L265,205" class="mm-l"/><text x="265" y="-140" class="mm-t doc">Quanto fa 3 × 3?</text>
  <path d="M450,20 L488,340" class="mm-l"/><text x="450" y="0" class="mm-t a1">274</text>
  <path d="M660,-60 L656,335" class="mm-l"/><text x="660" y="-80" class="mm-t a2">Martedì</text>
  <path d="M900,40 L845,340" class="mm-l"/><text x="900" y="20" class="mm-t a3">Nove!</text>
</svg>
</div>
<p class="memo-dl"><i>Medico:</i> Bravo! Come ci è arrivato?<br><span class="pl"><i>Il vecchietto:</i> <b>Facile: martedì meno 274.</b></span></p>
</div>

Note: Pagina «Q&A» dopo la risposta 8: domande del pubblico. Il terzo uomo dà la risposta giusta, ma la spiegazione è inventata, sicura e plausibile solo per lui: una confabulazione perfetta. Anche un modello può arrivare alla risposta giusta per una strada che non esiste.

<!-- tags: all -->

---

<!-- .slide: id="d9" class="example q-open" data-section="9 · Un LLM si ricorda di me?" -->
## Un LLM si ricorda di me?

<div class="ex-corner q"><span>Domanda 9</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«Si ricorda tutto di me.»</div>
  <div class="qt c1">«Impara da quello che gli scrivo.»</div>
  <div class="qt c3">«Più ci parlo, più diventa bravo.»</div>
</div>

Note: Tre reazioni che si sentono, tutte con la stessa idea: il modello cambia mentre lo usiamo. La prima è in parte vera nelle app con la memoria, ma non per il motivo che si pensa; la seconda e la terza confondono l'uso con l'addestramento (domanda 1).

<!-- tags: all -->

---

## Impara parlando con te

<p class="rm-q">Come lo immaginano in molti:</p>

<div class="pipe wide">
  <div class="pipe-step">Tu scrivi<br><span class="key">un messaggio</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Il modello<br>impara</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Aggiorna<br>i pesi</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">La prossima volta<br><span class="key">lo sa</span></div>
</div>

<p class="var-foot">Mentre lo usi, i pesi sono fermi.</p>

Note: Il mito: ogni conversazione aggiornerebbe il modello, come un collega che impara da noi. Nella domanda 1 abbiamo visto dove cambiano i pesi: nell'addestramento, con l'errore che torna indietro. In uso c'è solo il calcolo in avanti, con i pesi fermi. Le conversazioni possono servire ad addestrare un modello futuro (se l'utente lo consente), ma non cambiano quello con cui stiamo parlando.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Ogni messaggio, da capo

<p class="rm-q">A ogni richiesta l'app rimanda tutta la conversazione.*</p>

<div class="trains">
  <div class="tr"><span class="tr-n">1ª richiesta</span><div class="tr-t"><span class="wg q1 new">domanda 1</span><span class="loco">al modello</span></div></div>
  <div class="tr"><span class="tr-n">2ª richiesta</span><div class="tr-t"><span class="wg q1">domanda 1</span><span class="wg a1">risposta 1</span><span class="wg q2 new">domanda 2</span><span class="loco">al modello</span></div></div>
  <div class="tr"><span class="tr-n">3ª richiesta</span><div class="tr-t"><span class="wg q1">domanda 1</span><span class="wg a1">risposta 1</span><span class="wg q2">domanda 2</span><span class="wg a2">risposta 2</span><span class="wg q3 new">domanda 3</span><span class="loco">al modello</span></div></div>
</div>

<p class="var-foot">Il modello non ricorda niente: rilegge tutto, ogni volta.</p>

<p class="fn">* Nell'API di Claude la cronologia la manda chi chiama; nelle app lo fa l'app per te.</p>

Note: Il modello è stateless: ogni chiamata parte da zero. Quello che sembra memoria nella stessa chat è il contesto (la context window della domanda 1): a ogni messaggio l'app rimanda domande e risposte precedenti, e il modello le rilegge tutte. Per questo una chat lunga costa di più (ogni token costa, domanda 1) e, alla soglia, va compattata. Nell'API di Claude la cronologia la gestisce chi scrive il programma: se non la manda, il modello non sa niente del messaggio di prima. Alcune API, come la Responses di OpenAI, possono tenerla sul server, ma a ogni chiamata il modello la rilegge comunque tutta.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## La memoria è un testo

<p class="rm-q">Le app salvano delle note fuori dal modello e gliele rimettono nel contesto.*</p>

<div class="mn3">
  <div class="wa"><div class="wa-top"><i class="wa-av"></i><b>Assistente</b><span>Ieri</span></div><div class="wa-body"><p class="wa-me">Sono vegetariano.<small>21:04 ✓✓</small></p></div></div>
  <div class="mn-ar">→</div>
  <div class="mn note"><span class="mn-h">L'app salva una nota<br>in un suo archivio, non nel modello</span><p class="mn-n">L'utente è vegetariano.</p></div>
  <div class="mn-ar">→</div>
  <div class="wa"><div class="wa-top"><i class="wa-av"></i><b>Assistente</b><span>Oggi · chat nuova</span></div><div class="wa-body"><p class="wa-sys">📌 L'utente è vegetariano.<small>nota aggiunta dall'app</small></p><p class="wa-me">Cosa cucino stasera?<small>19:30 ✓✓</small></p><p class="wa-it">Una pasta con le verdure.<small>19:30</small></p></div></div>
</div>

<p class="var-foot">Si può leggere, correggere e cancellare: è testo, non pesi.</p>

<p class="fn">* ChatGPT dal 2024, Claude dal 2025 (team e aziende a settembre, Pro e Max a ottobre): si attiva e si modifica dalle impostazioni.</p>

Note: Le app con la memoria (ChatGPT da febbraio 2024, Claude da settembre 2025 per team e aziende e da ottobre 2025 per Pro e Max) non cambiano il modello: salvano delle note, o riassunti delle chat passate, e le aggiungono al contesto delle chat nuove. Il modello le legge come qualsiasi altro testo. Per questo le note si possono vedere, correggere e cancellare, e in Claude ogni progetto ha una memoria sua. È lo stesso meccanismo del CLAUDE.md di Claude Code, che abbiamo visto nella compattazione: un file riletto da disco e messo nel contesto.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## La memoria di questo deck

<div class="ex-corner cc"><span>Esempio</span></div>

<p class="rm-q">Claude Code: un ramo vero della cartella della memoria e un suo file.*</p>

<div class="mem2">
<div class="ft memft">
  <code><i class="l0">~/.claude/projects/…/memory/</i></code><span></span>
  <code>├─ MEMORY.md</code><span>l'indice, una riga per voce</span>
  <code>├─ always-italian.md</code><span>regola</span>
  <code>├─ explain-before-changing.md</code><span>regola</span>
  <code>├─ push-means-review-then-push.md</code><span>regola</span>
  <code>├─ afraid-to-ask-progress.md</code><span>progetto</span>
  <code>└─ … altri 16 file</code><span></span>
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

<p class="var-foot">A ogni sessione l'indice entra nel contesto: il modello è lo stesso, il testo no.</p>

<p class="fn">* Memoria automatica di Claude Code usata per preparare queste slide: nomi dei file e contenuto veri, il file accorciato.</p>

Note: Un esempio dal vivo: la memoria di Claude Code usata per preparare questo deck. È una cartella di file Markdown, uno per ogni cosa da ricordare (una regola dell'autore, lo stato di un lavoro), più un indice, MEMORY.md, che a ogni sessione entra nel contesto. La prima voce è nata il 17/12/2026: Claude scriveva i messaggi intermedi in inglese e l'autore l'ha fatto notare (la pagina «E Claude, in che lingua ragiona?» della domanda 4). Il modello non ha imparato niente: la prossima sessione legge la nota.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="9" -->
## Un LLM si ricorda di me?

<div class="ex-corner q"><span>Risposta 9</span></div>

<p class="answer">No: riparte da zero. La memoria è testo che l'app gli rimanda.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>Mentre lo usi i pesi sono fermi: impara solo in un nuovo addestramento.</span></div>
  <div class="tk"><b>2</b><span>Nella stessa chat rilegge tutto a ogni messaggio: è la finestra di contesto.</span></div>
  <div class="tk"><b>3</b><span>La memoria delle app è una nota nel contesto: si legge, si corregge, si cancella.</span></div>
  <div class="tk"><b>4</b><span>Claude Code la scrive in file: un indice e un file per ogni cosa da ricordare.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://platform.claude.com/docs/en/build-with-claude/context-windows" target="_blank">Anthropic · «Context windows»: la finestra di contesto</a></li>
    <li><a href="https://platform.claude.com/docs/en/api/messages" target="_blank">Anthropic · Messages API: la cronologia la manda chi chiama</a></li>
    <li><a href="https://openai.com/index/memory-and-new-controls-for-chatgpt/" target="_blank">OpenAI · «Memory and new controls for ChatGPT» (2024)</a></li>
    <li><a href="https://claude.com/blog/memory" target="_blank">Anthropic · «Bringing memory to Claude» (2025)</a></li>
    <li><a href="https://code.claude.com/docs/en/memory" target="_blank">Claude Code · «How Claude remembers your project»</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: il modello non si ricorda di nessuno; si ricorda il software intorno, che salva del testo e lo rimette nel contesto. Per i clienti: quello che deve restare (regole, preferenze, contesto del progetto) va scritto in un posto che si rilegge, e si controlla come qualsiasi altro dato. Dove finiscono i dati delle chat è la domanda 12.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Tanti auguri!

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top wide"><img src="img/compleanno.jpg" alt="Una festa di compleanno intorno a una lunga tavola: a capotavola un robot spegne con un soffio d'aria l'unica candelina della torta, a forma di zero, con la fiamma rossa; intorno adulti e bambini con i cappellini applaudono"><p class="qs-zero">Zero di questi anni!</p></div>

Note: Pagina «Q&A» dopo la risposta 9: domande del pubblico. Ogni conversazione riparte da zero: il modello non si ricorda delle chat precedenti, a meno che qualcuno non gli rimetta davanti il testo. Per questo sulla torta c'è sempre lo zero.

<!-- tags: all -->

---

<!-- .slide: id="d10" class="example q-open" data-section="10 · Più parametri, più superintelligenza?" -->
## Più parametri, più superintelligenza?

<div class="ex-corner q"><span>Domanda 10</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«Più è grande, più è intelligente.»</div>
  <div class="qt c1">«Vince sempre il modello più grande.»</div>
  <div class="qt c3">«Oltre una certa taglia, all'improvviso capisce.»</div>
</div>

Note: Tre reazioni che si sentono quando si parla di miliardi di parametri. La prima e la seconda fanno del numero dei pesi l'unica misura; la terza è l'idea delle «capacità emergenti», che compaiono di colpo oltre una certa grandezza. Le pagine dopo mostrano che cosa conta oltre ai parametri.

<!-- tags: all -->

---

## Basta crescere

<p class="rm-q">Come lo immaginano in molti:</p>

<div class="pipe wide">
  <div class="pipe-step">Più<br><span class="key">parametri</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Più<br>intelligenza</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Capacità nuove,<br>di colpo</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Risposte<br><span class="key">migliori</span></div>
</div>

<p class="var-foot">I parametri sono i pesi: quanto il modello può contenere, non quanto ha imparato.</p>

Note: Il mito: il numero dei parametri, i pesi della domanda 1, sarebbe la misura dell'intelligenza. È una misura della capacità: quanto il modello può contenere. Quanto impara dipende anche da quanti dati vede, da come è addestrato (fine tuning, preferenze, domanda 2) e da quanto calcolo si spende quando risponde (l'effort, domanda 7).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Più grande non basta

<p class="rm-q">L'idea: l'intelligenza emerge dalla massa, da più pesi.</p>

<div class="cols gd2">
  <div class="gd big">
    <div class="gd-h">GPT-4.5<span>OpenAI · febbraio 2025</span></div>
    <div class="gd-r top"><span>Gara di matematica AIME 2024*<small>risposte corrette</small></span><b class="gd-n">36,7%</b></div>
    <div class="gd-r"><span>Prezzo: 1 milione di token scritti</span><b>150 $</b></div>
    <div class="gd-r"><span>Prezzo: 1 milione di token letti</span><b>75 $</b></div>
    <div class="gd-r"><span>Pesi</span><b>chiusi</b></div>
  </div>
  <div class="gd small">
    <div class="gd-h">DeepSeek-R1<span>DeepSeek · gennaio 2025</span></div>
    <div class="gd-r top"><span>Gara di matematica AIME 2024*<small>risposte corrette</small></span><b class="gd-n">79,8%</b></div>
    <div class="gd-r"><span>Prezzo: 1 milione di token scritti</span><b>2,19 $</b></div>
    <div class="gd-r"><span>Prezzo: 1 milione di token letti</span><b>0,55 $</b></div>
    <div class="gd-r"><span>Pesi</span><b>aperti</b></div>
  </div>
</div>

<p class="var-foot">Contano i dati, l'addestramento e quanto ragiona, non solo la taglia.</p>

<p class="fn">* AIME, American Invitational Mathematics Examination: gara di matematica per studenti delle superiori negli Stati Uniti, 30 problemi. GPT&#8209;4.5 risponde subito, senza ragionamento (chain of thought); DeepSeek-R1 ragiona prima. Prezzi delle API al lancio. Fonti: OpenAI, DeepSeek (2025).</p>

Note: Per anni la strada verso l'AGI, l'intelligenza generale, è sembrata una sola: modelli sempre più grandi, come se l'intelligenza dovesse emergere da una massa critica di pesi e di collegamenti. Il 2025 ha mostrato i limiti di questa idea. Stesse misure per i due modelli. GPT-4.5, febbraio 2025, è il modello più grande addestrato da OpenAI fino ad allora: sui problemi di matematica di AIME 2024 fa 36,7%; costa 75 dollari per un milione di token letti e 150 per un milione scritti; pesi chiusi; dopo cinque mesi OpenAI l'ha tolto dall'API (14 luglio 2025). DeepSeek-R1, gennaio 2025, è un modello a esperti che usa solo una parte dei suoi pesi per ogni token (la pagina dopo): fa 79,8%, quanto o1 (79,2%), costa 0,55 e 2,19 dollari, e i pesi li può scaricare chiunque. La differenza: R1 ragiona prima di rispondere, GPT-4.5 no. OpenAI e Microsoft hanno indagato su un possibile uso dei loro modelli per addestrare DeepSeek, la distillazione; non è mai stato provato. Già nel 2022 DeepMind (Chinchilla) aveva mostrato che, a parità di calcolo, un modello più piccolo addestrato su più dati batte uno più grande. Le dimensioni contano, ma non bastano: contano i dati, l'addestramento e quanto il modello ragiona.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Non tutti i pesi lavorano

<p class="rm-q">Per ogni token lavora solo una parte dei pesi: per questo R1 costa poco.*</p>

<div class="cols gd2 ex">
  <div class="gd bad">
    <div class="gd-h">Llama 3.1 405B<span>Meta · 2024</span></div>
    <div class="gd-k">Denso: ogni token, <b>tutti</b> i pesi</div>
    <div class="gd-lane"><span class="gd-tok">il</span><span class="gd-ar">→</span><div class="gd-dots"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i></div></div>
    <div class="gd-lane"><span class="gd-tok">gatto</span><span class="gd-ar">→</span><div class="gd-dots"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i></div></div>
    <div class="gd-lane"><span class="gd-tok">dorme</span><span class="gd-ar">→</span><div class="gd-dots"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i></div></div>
    <div class="gd-r"><span>Pesi in tutto</span><b>405 mld</b></div>
    <div class="gd-r"><span>Pesi calcolati per ogni token</span><b>405 mld</b></div>
  </div>
  <div class="gd good">
    <div class="gd-h">DeepSeek-V3 e R1<span>DeepSeek · 2024-25</span></div>
    <div class="gd-k">A esperti: ogni token, <b>un</b> gruppo diverso</div>
    <div class="gd-lane"><span class="gd-tok">il</span><span class="gd-ar">→</span><div class="gd-dots"><i></i><i></i><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
    <div class="gd-lane"><span class="gd-tok">gatto</span><span class="gd-ar">→</span><div class="gd-dots"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
    <div class="gd-lane"><span class="gd-tok">dorme</span><span class="gd-ar">→</span><div class="gd-dots"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
    <div class="gd-r"><span>Pesi in tutto</span><b>671 mld</b></div>
    <div class="gd-r"><span>Pesi calcolati per ogni token</span><b>37 mld</b></div>
  </div>
</div>

<p class="var-foot">Ogni token fa i conti con 37 miliardi di pesi, non 671: costa meno.<br>Ma il token dopo può usare altri esperti: tutti devono restare caricati sulle GPU.</p>

<p class="fn">* Mixture of Experts (MoE): molte piccole reti, gli «esperti», e un selettore che per ogni token ne accende poche. Ogni quadratino: il 5,5% dei pesi; acceso, il gruppo scelto per quel token. Claude e GPT non dicono come sono fatti; Gemini, dalla 1.5, è a esperti (Google).</p>

Note: Due modi di costruire un modello. Denso, come Llama 3.1 405B di Meta: per ogni token il calcolo passa per tutti i 405 miliardi di pesi. A esperti (Mixture of Experts), come DeepSeek-V3 e R1, che ne è la versione che ragiona: in ogni layer, invece di una sola rete, ce ne sono molte, gli esperti, e un piccolo selettore ne sceglie poche per ogni token. DeepSeek ha 671 miliardi di pesi, ma per ogni token ne usa 37 miliardi, il 5,5%. Perché conviene: ogni token costa il calcolo di un modello da 37 miliardi, e il modello può sapere quanto uno da 671; per questo R1 costa così poco (la pagina prima). Il prezzo da pagare: tutti i 671 miliardi devono stare comunque nella memoria delle GPU. Claude e GPT non pubblicano la loro architettura; Google ha detto che Gemini, dalla 1.5, è a esperti.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Il salto dipende dal voto

<p class="rm-q"><b>4.821 + 3.795 = 8.616</b>*</p>

<div class="sj">
  <div class="sj-h">Modello: pesi</div><div class="sj-h">Risposta</div><div class="sj-h">Voto: giusta o sbagliata</div><div class="sj-h">Voto: cifre giuste</div>
  <div class="sj-m s1"><span class="sj-dot"></span><b>1 mld</b></div><div class="sj-a"><i class="ok">8</i><i class="sep">.</i><i class="no">3</i><i class="no">9</i><i class="no">5</i></div><div class="sj-v bad"><span class="sj-b" style="--w:0%"></span><b>0%</b></div><div class="sj-v good"><span class="sj-b" style="--w:25%"></span><b>25%</b></div>
  <div class="sj-m s2"><span class="sj-dot"></span><b>10 mld</b></div><div class="sj-a"><i class="ok">8</i><i class="sep">.</i><i class="ok">6</i><i class="no">9</i><i class="no">5</i></div><div class="sj-v bad"><span class="sj-b" style="--w:0%"></span><b>0%</b></div><div class="sj-v good"><span class="sj-b" style="--w:50%"></span><b>50%</b></div>
  <div class="sj-m s3"><span class="sj-dot"></span><b>100 mld</b></div><div class="sj-a"><i class="ok">8</i><i class="sep">.</i><i class="ok">6</i><i class="ok">1</i><i class="no">5</i></div><div class="sj-v bad"><span class="sj-b" style="--w:0%"></span><b>0%</b></div><div class="sj-v good"><span class="sj-b" style="--w:75%"></span><b>75%</b></div>
  <div class="sj-m s4"><span class="sj-dot"></span><b>1.000 mld</b></div><div class="sj-a"><i class="ok">8</i><i class="sep">.</i><i class="ok">6</i><i class="ok">1</i><i class="ok">6</i></div><div class="sj-v bad"><span class="sj-b" style="--w:100%"></span><b>100%</b></div><div class="sj-v good"><span class="sj-b" style="--w:100%"></span><b>100%</b></div>
</div>

<p class="fn">* Esempio nostro. L'idea è di Schaeffer, Miranda, Koyejo, «Are Emergent Abilities of Large Language Models a Mirage?» (NeurIPS 2023).</p>

Note: Si dice che oltre una certa grandezza i modelli acquistino capacità di colpo. Prendiamo una somma, 4.821 + 3.795 = 8.616, e quattro modelli sempre più grandi. Il primo azzecca la prima cifra, il secondo le prime due, il terzo le prime tre, il quarto tutte e quattro: è l'unico che dà la risposta giusta. Se il voto è giusta o sbagliata, i primi tre prendono zero e il quarto cento: sembra che la capacità nasca di colpo, al quarto modello. Se contiamo le cifre giuste, 25, 50, 75, 100: il modello migliorava un passo alla volta, in modo continuo. Schaeffer e colleghi (premiati a NeurIPS 2023) hanno mostrato che molti dei salti misurati sui modelli veri dipendono proprio da questo: dal voto tutto o niente. Non vuol dire che la grandezza non conti: vuol dire che il salto non è magia.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="10" -->
## Più parametri, più superintelligenza?

<div class="ex-corner q"><span>Risposta 10</span></div>

<p class="answer">Non da soli: contano dati, addestramento e ragionamento.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>GPT-4.5, il più grande di OpenAI, battuto da DeepSeek-R1, che ragiona e costa meno.</span></div>
  <div class="tk"><b>2</b><span>Nei modelli a esperti ogni token usa solo una parte dei pesi: costa meno.</span></div>
  <div class="tk"><b>3</b><span>Molti salti «improvvisi» dipendono dal voto: giusta o sbagliata.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://arxiv.org/abs/2001.08361" target="_blank">Kaplan et al. · «Scaling Laws for Neural Language Models» (OpenAI, 2020)</a></li>
    <li><a href="https://arxiv.org/abs/2203.15556" target="_blank">Hoffmann et al. · «Training Compute-Optimal Large Language Models» (DeepMind, 2022)</a></li>
    <li><a href="https://openai.com/index/introducing-gpt-4-5/" target="_blank">OpenAI · «Introducing GPT-4.5» (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2501.12948" target="_blank">DeepSeek-AI · «DeepSeek-R1» (2025)</a></li>
    <li><a href="https://arxiv.org/abs/2412.19437" target="_blank">DeepSeek-AI · «DeepSeek-V3 Technical Report» (2024)</a></li>
    <li><a href="https://ai.meta.com/blog/meta-llama-3-1/" target="_blank">Meta · «Introducing Llama 3.1» (2024)</a></li>
    <li><a href="https://arxiv.org/abs/2304.15004" target="_blank">Schaeffer et al. · «Are Emergent Abilities of Large Language Models a Mirage?» (NeurIPS 2023)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: il numero dei parametri da solo non dice quanto è bravo un modello. Per i clienti: si sceglie il modello sul compito, misurando, non sulla taglia; spesso un modello più piccolo costa meno e basta.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Davide e Golia

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-top wide"><img src="img/davide-golia.jpg" alt="Il duello tra Davide e Golia: a destra il gigante in armatura alza la lancia per colpire; a sinistra il giovane Davide, piccolo, a piedi nudi, fa roteare la fionda con la pietra pronta"><p class="qs-zero">Golia aveva più parametri.</p></div>

Note: Pagina «Q&A» dopo la risposta 10: domande del pubblico. Golia era il più grande, Davide aveva la fionda e la mira: come GPT-4.5 e DeepSeek-R1, non vince la taglia.

<!-- tags: all -->

---

<!-- .slide: id="d11" class="example q-open" data-section="11 · «Per favore» serve?" -->
## «Per favore» serve?

<div class="ex-corner q"><span>Domanda 11</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«Se sei gentile, si impegna di più.»</div>
  <div class="qt c1">«Se lo tratti male, si offende.»</div>
  <div class="qt c3">«In inglese risponde sempre meglio.»</div>
</div>

Note: Tre reazioni che si sentono. Le prime due danno al modello sentimenti: impegno, offesa. La terza è un consiglio che circola spesso: scrivere i prompt in inglese. Le pagine dopo guardano che cosa cambia davvero, e quanto.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## Gentile con chi è gentile

<div class="ex-corner bias"><span>Bias</span></div>

<p class="rm-q">Come lo immaginano in molti:</p>

<div class="pipe wide">
  <div class="pipe-step">Prompt<br><span class="key">«per favore»</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Si sente<br>rispettato</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Si impegna<br>di più</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Risposta<br><span class="key">migliore</span></div>
</div>

<p class="var-foot">Il modello non si sente in nessun modo: legge token.</p>

Note: La fascia «Bias»: è un antropomorfismo, attribuire al modello sentimenti e intenzioni umane. Il mito: la cortesia funzionerebbe come con una persona, che si impegna di più se è trattata bene. Il modello non ha umore né impegno da dosare: a ogni passo calcola il token successivo con lo stesso calcolo (domanda 1). La cortesia però non è inutile per forza: sono token in più nel contesto, e cambiano il testo che il modello continua (domanda 2).

<!-- tags: all -->

---

<!-- .slide: class="real steps" -->
## Un «grazie», quanto costa?

<div class="tq">
<div class="tq-l fragment fade-out" data-fragment-index="1">

<p class="rm-q">L'etichetta del risparmio: niente «per favore» e «grazie» all'AI. È vero?*</p>

<div class="fc"><span class="fc-tag">Si dice</span><b>Non dire «per favore» e «grazie» all'AI: sprechi energia elettrica.</b><span class="fc-stamp">Mito</span></div>

<div class="vd2">
  <div class="vd ok"><b>Dentro la richiesta</b><span>due parole in più: un costo trascurabile</span></div>
  <div class="vd warn"><b>«Grazie!» da solo</b><span>è una richiesta nuova: il modello rilegge tutto e risponde</span></div>
</div>

<p class="fn">* Richard Morris (Lincoln University, Nuova Zelanda), The Conversation, gennaio 2026.</p>

</div>
<div class="tq-l fragment fade-in-then-out" data-fragment-index="1">

<div class="xp">
  <div class="xp-post"><div class="xp-av"></div><div class="xp-b"><div class="xp-h"><b>Un utente</b><span>su X</span></div><p>Quanti soldi avrà perso OpenAI in elettricità per la gente che dice «per favore» e «grazie» ai suoi modelli?</p><div class="xp-ic"><span>💬</span><span>🔁</span><span>♡</span><span>📊</span></div></div></div>
  <div class="xp-post rep"><div class="xp-av sa">SA</div><div class="xp-b"><div class="xp-h"><b>Sam Altman</b><span>@sama · 16 apr 2025</span></div><p class="xp-big">decine di milioni di dollari ben spesi — non si sa mai</p><div class="xp-ic"><span>💬</span><span>🔁</span><span>♡</span><span>📊</span></div></div></div>
</div>

<p class="var-foot">Mezzo per scherzo: la cortesia costa, e per lui vale la spesa.</p>

</div>
<div class="tq-l fragment" data-fragment-index="2">

<div class="np-wrap"><div class="np">
  <div class="np-bar"><span class="np-menu">☰</span><b>Tecnologia</b><span>AI</span><span>Scienza</span><span>Altro ⌄</span><span class="np-live">● Diretta</span></div>
  <div class="np-grid">
    <div class="np-lead"><span class="np-kick">Elon Musk · intervista video · ottobre 2026</span><b>«Torturare una superintelligenza probabilmente non è una buona idea. Potrebbe volersi vendicare.»</b><span class="np-orig">«Torturing a superintelligence is probably not a good idea. It might want to get revenge.»</span></div>
    <div class="np-list"><div class="np-it"><div class="np-th">⚖️</div><div><b>Anthropic: una regola contro chi maltratta i suoi modelli</b><span>ottobre 2026</span></div></div><div class="np-it"><div class="np-th">🤖</div><div><b>Musk su X: «Spero che l'AI sia gentile con noi»</b><span>agosto 2026</span></div></div></div>
  </div>
</div></div>

<div class="pol">
  <p class="pol-t">Il 67% degli americani che usano l'AI dice di essere gentile. Perché?*</p>
  <div class="pol-bar"><span class="p-ok" style="--w:82"><b>82%</b> perché è giusto così</span><span class="p-fear" style="--w:12"><b>12%</b></span><span class="p-rest" style="--w:6"></span></div>
  <p class="pol-l"><span class="p-fear-l">■</span> 12% per paura di una rivolta dei robot</p>
</div>

<p class="fn">* Musk in un'intervista video (ottobre 2026), dopo la regola di Anthropic contro chi maltratta i modelli; sondaggio di Future su più di 1.000 persone (febbraio 2025).</p>

</div>
</div>

Note: Tre passi. All'apertura, l'etichetta del risparmio: con l'AI niente «per favore» e «grazie», perché sono token, e ogni token costa calcolo ed energia (domanda 1). Il primo passo è impaginato come una scheda di fact-checking, con il timbro «Mito». Nessuno di rilevante l'ha proposta: nasce dallo scambio su X di aprile 2025 (il passo dopo), una battuta rilanciata dai giornali; più tardi un sito di intrattenimento l'ha attribuita perfino all'ONU, il cui rapporto parla d'altro (l'impronta ambientale dell'AI). Chi l'ha studiata dice che è esagerata. Richard Morris su The Conversation (gennaio 2026): qualche parola in più dentro una richiesta pesa poco rispetto all'energia dei data center; conta quanto e quanto spesso si usano questi sistemi. Il costo vero è il «grazie» mandato da solo, a conversazione finita: ogni messaggio è un'inferenza nuova, il modello rilegge tutto il contesto e genera un'altra risposta. Clic 1: da dove è partito. Il 16 aprile 2025 un utente su X si chiede quanti soldi abbia perso OpenAI in elettricità per i «please» e «thank you»; Sam Altman risponde «tens of millions of dollars well spent — you never know». Mezzo per scherzo, va nella direzione opposta. Clic 2: il «non si sa mai» preso sul serio. Elon Musk, in un'intervista video di ottobre 2026, dopo che Anthropic ha introdotto una regola contro chi maltratta ripetutamente i modelli: «Torturing a superintelligence is probably not a good idea. It might want to get revenge», torturare una superintelligenza probabilmente non è una buona idea, potrebbe volersi vendicare. È impaginata come la home di un sito di notizie, senza logo; nella colonna a destra due titoli veri per il contesto: la regola di Anthropic (ottobre 2026) e il post di Musk su X del 15 agosto 2026, «I hope AI is nice to us», spero che l'AI sia gentile con noi. E una parte del pubblico ci pensa già: nel sondaggio di Future (febbraio 2025) il 67% degli americani che usano l'AI dice di essere gentile; di questi l'82% perché è giusto così, il 12% per paura di una rivolta dei robot. Il modello di oggi, come vediamo nella pagina dopo, legge token: non si ricorda di nessuno (domanda 9).

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Allungare il brodo

<div class="brodo">
<div class="card solo tok-cmp big c9 polite">
  <div class="card-title">La stessa richiesta</div>
  <div class="tok-pair"><span class="tok-who">Diretta</span><div class="tok-chips mech"><span>Correggi</span><span>␣il</span><span>␣bug</span><span>.</span></div><b>4</b></div>
  <div class="tok-pair"><span class="tok-who">Gentile</span><div class="tok-chips mech"><span>Correggi</span><span>␣il</span><span>␣bug</span><span>.</span><span class="pl">␣Grazie</span><span>!</span></div><b>6</b></div>
</div>
<img src="img/brodo.jpg" alt="Una mano versa acqua da una brocca in una pentola già piena; sul tavolo carote, un porro e un dado da brodo scartato" class="brodo-img">
</div>

<p class="var-foot">Un testo cortese non è più effettivo: cambia semplicemente il tono.</p>


Note: Che cosa fa davvero «grazie»: entra nel contesto come altri token, qui 2 in più su 4, contando una parola per token. Il modello continua il testo (domanda 2): un testo cortese somiglia, nei dati di addestramento, a conversazioni cortesi, quindi la risposta tende allo stesso registro. Non c'è un livello di impegno che si alza. E ogni token costa (domanda 1), come abbiamo visto nella pagina prima.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Ragiona o vai veloce

<p class="rm-q">L'utente scrive uno dei due tag: Qwen3 li ha imparati nel fine tuning.*</p>

<div class="tw2">
  <div class="tw">
    <div class="tw-bar"><i></i><i></i><i></i><span>Qwen3</span></div>
    <div class="tw-u">Mazza e palla costano 1,10 €; la mazza costa 1 € più della palla. Quanto costa la palla? <b class="tw-k">/think</b></div>
    <div class="tw-th">palla = x, mazza = x + 1<br>x + x + 1 = 1,10 → x = 0,05</div>
    <div class="tw-a">0,05 € <span class="tw-ok">✓</span></div>
    <p class="tw-f on">ragiona: più token, più tempo · AIME 2025: <b>81,5%</b></p>
  </div>
  <div class="tw">
    <div class="tw-bar"><i></i><i></i><i></i><span>Qwen3</span></div>
    <div class="tw-u">Mazza e palla costano 1,10 €; la mazza costa 1 € più della palla. Quanto costa la palla? <b class="tw-k">/no_think</b></div>
    <div class="tw-th empty"></div>
    <div class="tw-a ko">0,10 € <span class="tw-ko">✗</span></div>
    <p class="tw-f">risponde d'istinto: sbaglia · AIME 2025: <b>24,7%</b></p>
  </div>
</div>

<p class="var-foot">È un comando che il modello ha imparato nell'addestramento.</p>

<p class="fn">* «Qwen3 Technical Report» (2025), tabelle 11 e 12: Qwen3-235B su AIME 2025. Mazza e palla: Frederick (2005); risposte di esempio.</p>

Note: Che cosa cambia davvero la risposta, se non la cortesia? Parole che il modello è stato addestrato a riconoscere. Qwen3 (Alibaba, 2025) nella fase di fine tuning chiamata Thinking Mode Fusion è stato addestrato con due comandi nel messaggio dell'utente: con /think scrive prima un ragionamento tra i tag &lt;think&gt; e poi la risposta; con /no_think lascia il ragionamento vuoto e risponde subito. Ragionare costa più token e più tempo, e sui problemi difficili dà risposte migliori (domanda 7); per le domande semplici si va veloci. Non c'entra la gentilezza: è un interruttore che il modello ha imparato, come altri modelli hanno un livello di ragionamento che si imposta dall'esterno. L'esempio è il problema della mazza e della palla (Frederick, 2005): d'istinto si risponde 0,10 €, ragionando si trova 0,05 €; le risposte sulla slide sono di esempio. I numeri veri sono quelli di AIME 2025, le olimpiadi di matematica americane: lo stesso modello, Qwen3-235B, risolve l'81,5% dei problemi con il ragionamento e il 24,7% senza.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Il pensiero magico

<p class="rm-q">La fiducia nella frase giusta invece che nella specifica.*</p>

<div class="pm2">
  <div class="pm-vid">
    <div class="pm-th"><span class="pm-play">▶</span><b>QUESTA FRASE CAMBIA TUTTO!</b><i class="pm-bar"></i></div>
    <div class="pm-ch"><code>Non commettere errori</code><code>Sei un esperto con 20 anni di esperienza</code><code>Ti do 200 $ di mancia</code><code>È molto importante per la mia carriera</code></div>
    <p class="pm-ev"><b>162 ruoli</b> provati, «sei un esperto di…» compreso: nessun miglioramento sulle domande di fatto</p>
  </div>
  <div class="pm-ar">→</div>
  <div class="pm-ok">
    <p class="pm-h">Quello che fa la differenza</p>
    <div class="pm-it"><b>Specifica</b><span>obiettivo, vincoli, esempi della risposta voluta</span></div>
    <div class="pm-it"><b>Contesto</b><span>i documenti e i dati giusti</span></div>
    <div class="pm-it"><b>Struttura del task</b><span>passi, logica, verifiche intermedie</span></div>
    <div class="pm-it"><b>Governance</b><span>revisione, test, strumenti di controllo</span></div>
  </div>
</div>

<p class="var-foot">Non è la frase giusta: è la gestione del task.</p>

<p class="fn">* Zheng et al., «When ‘A Helpful Assistant’ Is Not Really Helpful» (EMNLP 2024): 162 ruoli, 4 famiglie di modelli, 2.410 domande.</p>

Note: Il pensiero magico dei prompt: nei video su YouTube e sui social circolano frasi da aggiungere al prompt per ottenere «risultati strabilianti»: «non commettere errori», «sei un esperto con vent'anni di esperienza», «ti do 200 dollari di mancia», «è molto importante per la mia carriera». È la fiducia in una formula invece che nella struttura. Le ricerche le ridimensionano: Zheng et al. (EMNLP 2024) hanno provato 162 ruoli nel prompt di sistema, su 4 famiglie di modelli e 2.410 domande di fatto: in generale il ruolo non migliora le risposte, a volte le peggiora un po'. Le frasi che funzionano davvero sono quelle su cui il modello è stato addestrato, come /think nella pagina prima. Quello che fa la differenza è altro: una specifica chiara (obiettivo, vincoli, esempi), il contesto giusto (documenti e dati), la struttura del task (passi, logica, verifiche) e la governance (revisione, test, strumenti di controllo). È il lavoro di chi progetta, non una frase da copiare.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="11" -->
## «Per favore» serve?

<div class="ex-corner q"><span>Risposta 11</span></div>

<p class="answer">Poco: conta essere chiari, non gentili.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>«Per favore» e «grazie» cambiano il tono, non il risultato: il modello legge token.</span></div>
  <div class="tk"><b>2</b><span>Un «grazie» costa poco: pesa solo se lo mandi da solo, come messaggio nuovo.</span></div>
  <div class="tk"><b>3</b><span>Funzionano le parole su cui il modello è addestrato, come /think e /no_think.</span></div>
  <div class="tk"><b>4</b><span>Non c'è una frase magica: contano specifica, contesto e struttura del task.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://x.com/sama/status/1912646035979239430" target="_blank">Sam Altman · «tens of millions of dollars well spent», su X (2025)</a></li>
    <li><a href="https://techxplore.com/news/2026-01-adding-chatgpt-prompts-energy.html" target="_blank">Richard Morris · «per favore» e «grazie» sprecano energia? (The Conversation, 2026)</a></li>
    <li><a href="https://www.govtech.com/question-of-the-day/how-many-people-are-polite-to-ai-in-case-of-a-robot-uprising" target="_blank">Il sondaggio di Future: gentili per paura dei robot (2025)</a></li>
    <li><a href="https://www.thenews.com.pk/latest/1419642-can-ai-be-tortured-elon-musk-weighs-in-feels-like-a-person-with-gun-to-their-head" target="_blank">Elon Musk · «potrebbe volersi vendicare» (2026)</a></li>
    <li><a href="https://arxiv.org/abs/2505.09388" target="_blank">Qwen Team · «Qwen3 Technical Report» (2025)</a></li>
    <li><a href="https://aclanthology.org/2024.findings-emnlp.888/" target="_blank">Zheng et al. · i ruoli nel prompt non migliorano le risposte (EMNLP 2024)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: la cortesia non è un trucco, e nemmeno uno spreco. Cambia il tono, non la qualità; costa poco, se non è un messaggio a parte. Funziona solo ciò su cui il modello è stato addestrato, come /think e /no_think di Qwen3. Per i clienti: nessuna frase magica, nemmeno quelle dei video; contano una specifica chiara, il contesto giusto, la struttura del task e la governance.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## <span class="pf">Per favore</span><span class="lt">, domande!</span>

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-joke nerd">
<img src="img/nerd-palco.jpg" alt="Uno sviluppatore visto da dietro, seduto con il portatile sul bordo del palco, si ripara gli occhi dai fari; si intravedono le prime file del pubblico">
<svg class="qj-tail" viewBox="0 0 360 90" aria-hidden="true"><path d="M360 14 L4 30 L360 62"/></svg><div class="qj-said"><p>Se ci sono domande, questo è tutto.<br>Se non ci sono domande, questo è tutto.<br><br><span class="pf"><b>Grazie</b> a voi!!</span></p></div>
</div>

Note: Pagina «Q&A» dopo la risposta 11: domande del pubblico. La battuta chiude il discorso sulla cortesia: un «grazie» costa poco, e qui ci sta tutto.

<!-- tags: all -->

---

<!-- .slide: id="d12" class="example q-open" data-section="12 · Dove finiscono i miei dati?" -->
## Dove finiscono i miei dati?

<div class="ex-corner q"><span>Domanda 12</span></div>

<p class="rm-q">Le reazioni più comuni:</p>

<div class="quotes">
  <div class="qt c0">«Tutto quello che scrivo finisce nel modello.»</div>
  <div class="qt c1">«Se cancello la chat, sparisce.»</div>
  <div class="qt c3">«App o API, è lo stesso.»</div>
</div>

Note: Tre reazioni che si sentono, spesso dalla stessa persona. La prima immagina che il modello assorba ogni messaggio; la seconda che cancellare basti sempre; la terza confonde il servizio per i consumatori con quello per le aziende e gli sviluppatori. Le pagine dopo separano le strade.

<!-- tags: all -->

---

## Dritto nel modello

<p class="rm-q">Come lo immaginano in molti:</p>

<div class="pipe wide tall">
  <div class="pipe-step">Scrivi<br><span class="key">un dato riservato</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Entra subito<br>nei pesi</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step belief">Lo racconta<br>ad altri</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Dato<br><span class="key">pubblico</span></div>
</div>

<p class="var-foot">I pesi non cambiano mentre lo usi: il rischio è dove viene conservato il testo.</p>

Note: Il mito: ogni messaggio entrerebbe subito nel modello, che lo potrebbe ripetere a chiunque. Nella domanda 9 abbiamo visto che in uso i pesi sono fermi. Il rischio vero è un altro: il testo viene salvato sui server del servizio, per un certo tempo, e può essere usato per addestrare un modello futuro, se le condizioni lo prevedono. Un modello addestrato può memorizzare testi molto ripetuti, ma il punto da controllare è prima: dove va il testo e chi lo può usare.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## App, desktop e CLI

<p class="rm-q">Account personale: decidi tu. Aziendale: decide l'accordo con il fornitore.</p>

<div class="app4">
  <div class="a4-ic"><span class="tg on"><i></i></span></div><div class="a4-l"><b>Interruttore acceso</b><span><code>/privacy-settings</code></span></div><div class="a4-ar">→</div><div class="a4-r">chat usate per <b>addestrare</b>, conservate fino a <b>5 anni</b></div>
  <div class="a4-ic"><span class="tg"><i></i></span></div><div class="a4-l"><b>Interruttore spento</b><span>per chi non vuole</span></div><div class="a4-ar">→</div><div class="a4-r">niente addestramento, <b>30 giorni</b></div>
  <div class="a4-ic hot"><svg viewBox="0 0 24 24" class="thumb" aria-hidden="true"><path d="M2 21h4V9H2v12zm20-11c0-1.1-.9-2-2-2h-6.3l1-4.6v-.3c0-.4-.2-.8-.4-1.1L13.2 1 6.6 7.6C6.2 7.9 6 8.4 6 9v10c0 1.1.9 2 2 2h9c.8 0 1.5-.5 1.8-1.2l3-7.1c.1-.2.2-.5.2-.7v-2z"/></svg><svg viewBox="0 0 24 24" class="thumb down" aria-hidden="true"><path d="M2 21h4V9H2v12zm20-11c0-1.1-.9-2-2-2h-6.3l1-4.6v-.3c0-.4-.2-.8-.4-1.1L13.2 1 6.6 7.6C6.2 7.9 6 8.4 6 9v10c0 1.1.9 2 2 2h9c.8 0 1.5-.5 1.8-1.2l3-7.1c.1-.2.2-.5.2-.7v-2z"/></svg></div><div class="a4-l hot"><b>Pollice su o giù</b><span>un clic sotto la risposta</span></div><div class="a4-ar hot">→</div><div class="a4-r hot">parte <b>la conversazione intera</b>, 5 anni; in ChatGPT addestra <b>anche a interruttore spento</b></div>
  <div class="a4-ic"><span class="svy"><i>1 Male</i><i>2 Così così</i><i>3 Bene</i></span></div><div class="a4-l"><b>«Com'è andata?»</b><span>il sondaggio di Claude Code</span></div><div class="a4-ar">→</div><div class="a4-r">parte <b>solo il voto</b>; la conversazione solo se rispondi sì</div>
</div>

<p class="var-foot">Un clic sul pollice conta più dell'interruttore.</p>

<p class="fn tip">💡 Anthropic, Privacy Center e documentazione di Claude Code; OpenAI, Help Center (2026). Piani Free, Pro, Max e Ultra di Claude; piani individuali di ChatGPT.</p>

Note: Prima strada: gli account personali, sul sito, nell'app desktop o in Claude Code (la CLI): le regole sono le stesse. Con un account aziendale (Team, Enterprise) l'interruttore non c'è: decide l'accordo tra l'azienda e il fornitore, ed è la strada dopo. Un interruttore decide se le chat servono ad addestrare i modelli futuri: in Claude si chiama «Aiuta a migliorare Claude» e si trova su claude.ai, nelle impostazioni sulla privacy, o con il comando /privacy-settings in Claude Code (piani Pro, Max e Ultra). Acceso: le chat possono addestrare i modelli e restano fino a 5 anni; spento: 30 giorni. Il feedback fa eccezione. In claude.ai il pollice su o giù salva l'intera conversazione per 5 anni, staccata dall'account, e Anthropic la può usare anche per addestrare. In ChatGPT l'help di OpenAI lo dice in modo esplicito: con il pollice l'intera conversazione può servire ad addestrare anche se si è spento «Improve the model for everyone» (nei piani individuali; non nei piani Business, Enterprise ed Edu). Il sondaggio di Claude Code («How is Claude doing this session?») invece registra solo il voto: la conversazione parte solo se alla domanda successiva si risponde sì, resta fino a 6 mesi e non serve ad addestrare.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Chiamate API

<div class="apif">
  <div class="af-box">
    <div class="af-p"><b>il cliente</b><img src="img/user-2.jpg" alt="Il cliente"></div>
    <div class="af-a"><span>i suoi dati →</span></div>
    <div class="af-p me"><b>lo sviluppatore</b><img src="img/user-1.jpg" alt="Tu, lo sviluppatore"></div>
  </div>
  <div class="af-n"><code>client.messages.create(…)</code><span><b>il tuo programma</b>, i tuoi log</span></div>
  <div class="af-a"><span>prompt →</span><span>← risposta</span></div>
  <div class="af-n api"><b>API di Anthropic</b><span>il modello risponde</span></div>
</div>

<p class="af-who">Tre attori: il cliente (i dati sono suoi), lo sviluppatore (programma e log), il fornitore.</p>

<div class="af3">
  <div class="af-c"><b>Addestramento</b><span><b>no</b>, salvo consenso</span></div>
  <div class="af-c"><b>Conservazione</b><span>input e output cancellati in <b>30 giorni</b></span></div>
  <div class="af-c zdr"><b>Zero Data Retention</b><span><b>0 giorni</b>, su richiesta, se approvata</span></div>
</div>

<p class="var-foot">Per i dati di un cliente: chiamate API con la chiave della sua azienda.</p>

<p class="fn tip">💡 Condizioni commerciali di Anthropic (Privacy Center, 2026). Su Bedrock, Vertex AI e Foundry valgono le regole del cloud che usi. Anche l'API di OpenAI non addestra, di norma.</p>

Note: Seconda strada: le chiamate API. Qui non si usa un'app, né la CLI né il desktop: il proprio programma chiama il modello con una chiave API, e risposta e dati passano da lì. È la strada che conta per noi quando costruiamo un prodotto per un cliente, con la chiave della sua organizzazione. Per i prodotti commerciali Anthropic non usa input e output per addestrare, di norma (salvo programmi a cui il cliente aderisce, come il Development Partner Program di Claude Code); l'API cancella input e output entro 30 giorni. Per i dati più delicati c'è la Zero Data Retention: si chiede al team commerciale e va approvata; input e output non si conservano, restano solo i risultati dei controlli di sicurezza. Con Claude su Amazon Bedrock, Google Vertex AI o Microsoft Foundry valgono le regole di quel cloud. Anche OpenAI non usa i dati dell'API per addestrare, salvo consenso. In caso di violazione delle regole d'uso i dati possono restare più a lungo. Gli account aziendali (Team, Enterprise) sono nella pagina prima: lì decide il contratto, e il pollice lo spegne l'amministratore.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## In locale

<div class="locf">
  <div class="lc-pc"><span class="lc-lab">il tuo computer o server</span>
    <div class="af-p me"><b>lo sviluppatore</b><img src="img/user-1.jpg" alt="Tu, lo sviluppatore"></div>
    <div class="lc-ar">→</div>
    <div class="lc-n"><b>il tuo programma</b><span>i dati restano qui</span></div>
    <div class="lc-ar">⇄</div>
    <div class="lc-n mdl"><b>modello open weight</b><span>Qwen, Llama, gpt-oss</span></div>
  </div>
  <div class="lc-x"><b>server di terzi</b><span>nessuna chiamata</span></div>
</div>

<div class="af3 four">
  <div class="af-c zdr"><b>Dati</b><span><b>non escono</b>: nessun fornitore</span></div>
  <div class="af-c"><b>Modelli</b><span><b>open weight</b>, più piccoli; Claude non c'è</span></div>
  <div class="af-c cost"><b>Costi</b><span><b>hardware e GPU</b>, modelli meno efficienti, sviluppo più lento</span></div>
  <div class="af-c cost"><b>Gestione</b><span><b>tua</b>; con un account del fornitore paghi meno e gestisce lui</span></div>
</div>

<p class="var-foot">Per i dati più delicati: il modello va dai dati, non i dati dal modello.</p>

<p class="fn tip">💡 Ogni modello open weight ha la sua licenza: Qwen3 e gpt-oss sono Apache 2.0, Llama ha una licenza propria con limiti d'uso.</p>

Note: Terza strada: il modello in locale. Si scarica un modello con i pesi pubblici (open weight: Qwen, Llama, Mistral, gpt-oss di OpenAI) e lo si fa girare sul proprio computer o sul server dell'azienda o del cliente, con strumenti come Ollama, LM Studio, llama.cpp o vLLM; le demo di questo deck fanno lo stesso nel browser. Il testo non va da nessuna parte: non c'è un fornitore che lo conserva, né condizioni da leggere. Il prezzo: i modelli che girano in locale sono più piccoli dei modelli di punta, e Claude non c'è, perché i suoi pesi non sono pubblici; e la responsabilità è tutta nostra: l'hardware (GPU e memoria), la sicurezza del server, gli aggiornamenti. Tutto questo è un costo: l'hardware si compra o si noleggia, i modelli piccoli sono meno efficienti e lo sviluppo è più lento (più prove, più lavoro per ottenere la stessa qualità). Con un account del fornitore, invece, si paga di meno e la gestione è sua. Anche qui restano i log del nostro programma. Ogni modello ha la sua licenza: Qwen3 e gpt-oss sono Apache 2.0, Llama ha una licenza propria con limiti d'uso.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Cancellato non vuol dire sparito

<p class="rm-q">Tre fatti del 2024 e del 2025.</p>

<svg class="tl" viewBox="0 0 1020 360" role="img" aria-label="Linea del tempo: dicembre 2024 multa di 15 milioni di euro; maggio-settembre 2025, 5 mesi di chat cancellate conservate; da agosto 2025, 5 anni di conservazione delle chat di Claude">
  <line class="tl-ax" x1="90" y1="230" x2="1005" y2="230"/><path class="tl-hd" d="M1005 224 L1017 230 L1005 236 Z"/>
  <line class="tl-ax" x1="90" y1="350" x2="90" y2="40"/><path class="tl-hd" d="M84 40 L90 28 L96 40 Z"/>
  <text class="tl-axl" x="100" y="34">costo (€)</text><text class="tl-axl end" x="1015" y="216">tempo</text>
  <line class="tl-tk" x1="162" y1="230" x2="162" y2="238"/><text class="tl-y" x="162" y="256">2025</text><line class="tl-tk" x1="306" y1="230" x2="306" y2="238"/><text class="tl-y" x="306" y="256">2026</text><line class="tl-tk" x1="450" y1="230" x2="450" y2="238"/><text class="tl-y" x="450" y="256">2027</text><line class="tl-tk" x1="594" y1="230" x2="594" y2="238"/><text class="tl-y" x="594" y="256">2028</text><line class="tl-tk" x1="738" y1="230" x2="738" y2="238"/><text class="tl-y" x="738" y="256">2029</text><line class="tl-tk" x1="882" y1="230" x2="882" y2="238"/><text class="tl-y" x="882" y="256">2030</text>
  <rect class="tl-fine" x="140" y="70" width="20" height="160"/>
  <text class="tl-big hit" x="172" y="92">15 mln €</text><text class="tl-l" x="172" y="118">il Garante privacy multa OpenAI</text><text class="tl-l" x="172" y="142">dicembre 2024: dati usati per addestrare</text>
  <path class="tl-span hit" d="M210 270 H256 L272 283 L256 296 H210 Z"/>
  <text class="tl-l" x="282" y="291"><tspan class="tl-big hit sm">5 mesi</tspan><tspan dx="12">chat cancellate conservate (tribunale di New York)</tspan></text>
  <path class="tl-span" d="M246 312 H946 L968 327 L946 342 H246 Z"/>
  <text class="tl-in" x="262" y="334"><tspan class="b">5 anni</tspan> chat di Claude conservate, se accetti l'addestramento (da agosto 2025)</text>
</svg>

<p class="var-foot">Le regole le decidono contratti, autorità e tribunali, non il pulsante «elimina».</p>

<p class="fn tip">💡 Garante per la protezione dei dati personali, dicembre 2024; tribunale federale di New York, da maggio a settembre 2025; Anthropic, agosto 2025.</p>

Note: Tre fatti. A dicembre 2024 il Garante italiano ha multato OpenAI per 15 milioni di euro: aveva usato i dati degli utenti per addestrare ChatGPT senza una base giuridica adeguata e senza informarli abbastanza; in più, sei mesi di campagna informativa. Da maggio 2025 un giudice di New York, nella causa del New York Times sul copyright, ha obbligato OpenAI a conservare anche le chat che gli utenti avevano cancellato; l'obbligo è finito a fine settembre 2025, tranne per alcuni account. E da agosto 2025 Anthropic conserva fino a 5 anni le chat di chi accetta che servano ad addestrare. Il pulsante «elimina» toglie la chat dalla vista: per quanto resta, decidono contratti, autorità e tribunali.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## E i dati degli altri?

<p class="rm-q">Addestrare su testi altrui è fair use? Tre giudici, tre risposte.</p>

<div class="ad roads"><div class="ad-card rd-app"><b>Sì</b><span><strong>Anthropic</strong>: addestrare su libri comprati è un uso <strong>trasformativo</strong>, lecito</span></div><div class="ad-card rd-api"><b>Dipende</b><span><strong>Meta</strong> vince, ma solo perché gli autori non hanno provato il <strong>danno al mercato</strong></span></div><div class="ad-card rd-loc"><b>No</b><span><strong>Ross</strong>: copiare le note di Westlaw per un prodotto <strong>concorrente</strong> non è fair use</span></div></div>

<p class="var-foot">Negli Stati Uniti si decide caso per caso; in Europa valgono altre regole.</p>

<p class="fn tip">💡 Bartz contro Anthropic e Kadrey contro Meta (giugno 2025, tribunali federali della California); Thomson Reuters contro Ross Intelligence (Delaware, febbraio 2025; confermata in appello, Terzo circuito, settembre 2026).</p>

Note: L'altra metà della domanda: i dati con cui si addestrano i modelli. Ne abbiamo parlato all'inizio, con «È un ladro di parole»; qui guardiamo solo il fair use, la regola americana che permette di usare opere protette senza permesso in certi casi. Tre giudici, tre risposte. Nella causa Bartz contro Anthropic il giudice Alsup ha detto che addestrare su libri comprati e digitalizzati è fair use, perché l'uso è trasformativo (le copie scaricate da biblioteche pirata sono un'altra questione, chiusa con l'accordo citato all'inizio). Nella causa Kadrey contro Meta il giudice Chhabria ha dato ragione a Meta, ma solo perché gli autori non avevano provato un danno al mercato dei loro libri, e ha scritto che in molti casi addestrare su opere protette senza permesso sarà illegale. Nella causa Thomson Reuters contro Ross Intelligence il giudice Bibas ha escluso il fair use: Ross aveva usato le note di Westlaw per addestrare un prodotto concorrente (non un modello generativo). A settembre 2026 la Corte d'appello del Terzo circuito ha confermato: è la prima corte d'appello a decidere sul fair use nell'addestramento di un'AI, ma precisa che non è una regola generale; a dicembre 2026 ha respinto la richiesta di riesame. In Europa il quadro è un altro: diritto d'autore, eccezione per il text and data mining con la possibilità di opporsi, AI Act.

<!-- tags: all -->

---

<!-- .slide: class="example closing" data-section-end="12" -->
## Dove finiscono i miei dati?

<div class="ex-corner q"><span>Risposta 12</span></div>

<p class="answer">Dipende da dove scrivi: il resto lo decidono le condizioni.</p>

<div class="takeaways">
  <div class="tk"><b>1</b><span>Il modello è statico, i dati non entrano nei pesi; se salvati, possono addestrare modelli futuri.</span></div>
  <div class="tk"><b>2</b><span>App, API e locale hanno regole diverse: si sceglie in base ai dati.</span></div>
  <div class="tk"><b>3</b><span>Cancellare non sempre basta: decidono contratti, autorità e tribunali.</span></div>
</div>

<div class="deep">
  <span class="deep-tab">Approfondisci</span>
  <ul>
    <li><a href="https://www.anthropic.com/news/updates-to-our-consumer-terms" target="_blank">Anthropic · «Updates to Consumer Terms and Privacy Policy» (2025)</a></li>
    <li><a href="https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training" target="_blank">Anthropic · «Is my data used for model training?», account personali</a></li>
    <li><a href="https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training" target="_blank">Anthropic · «Is my data used for model training?», prodotti commerciali e API</a></li>
    <li><a href="https://code.claude.com/docs/en/data-usage" target="_blank">Claude Code · «Data usage»: addestramento, feedback, sondaggio</a></li>
    <li><a href="https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance" target="_blank">OpenAI · «How your data is used to improve model performance»</a></li>
    <li><a href="https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10085432" target="_blank">Garante privacy · provvedimento su OpenAI (2024)</a></li>
    <li><a href="https://openai.com/index/response-to-nyt-data-demands/" target="_blank">OpenAI · le chat conservate nella causa del New York Times (2025)</a></li>
    <li><a href="https://en.wikipedia.org/wiki/Bartz_v._Anthropic" target="_blank">Bartz contro Anthropic (2025)</a></li>
    <li><a href="https://www2.ca3.uscourts.gov/opinarch/252153p.pdf" target="_blank">Terzo circuito · Thomson Reuters contro Ross (2026)</a></li>
  </ul>
</div>

Note: La risposta da portare a casa: i dati non finiscono «nel modello» mentre lo usiamo; con un servizio online finiscono sui server di chi lo offre, e le condizioni dicono per quanto e se servono ad addestrare; con un modello in locale restano sul proprio computer. Per i clienti: prima di incollare dati riservati, si guarda quale strada si sta usando (app, API con contratto, modello in locale) e si legge cosa prevede.

<!-- tags: all -->

---

<!-- .slide: class="example" -->
## La parola alla giuria

<div class="ex-corner qa"><span>Q&amp;A</span></div>

<div class="qa-joke">
<img src="img/giudice-robot.jpg" alt="Un robot giudice con parrucca e toga alza il martelletto davanti a un uomo che stringe una pila di fogli copiati">
<svg class="qj-tail" viewBox="0 0 265 80" aria-hidden="true"><path d="M265 18 L4 24 L265 58"/></svg><div class="qj-said"><p>Ho una notizia buona e una cattiva.<br>La buona è che <b>non esistono opere originali</b>.<br>La cattiva è che <b>non sei stato nemmeno bravo a copiare</b>.<br><br>Quindi ti condanno!!!</p></div>
</div>

Note: Pagina «Q&A» dopo la risposta 12: domande del pubblico. La battuta rovescia le sentenze della pagina prima: lì gli umani giudicano le AI che copiano, qui un'AI, che ha imparato copiando tutto, dice che niente è originale e condanna l'umano perché ha copiato male.

<!-- tags: all -->

---

<!-- .slide: class="example real" -->
## Lab: Shakespeare GPT

<div class="ex-corner"><span>Lab</span></div>

<p class="rm-q">Costruiamo e addestriamo da zero un piccolo GPT sulle opere di Shakespeare.</p>

<div class="pipe wide lab-pipe">
  <div class="pipe-step">Testo<br><span class="key">5,4 M caratteri</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Token<br><span class="key">100 caratteri</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step mech">Attenzione<br><span class="key">da completare</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Addestramento<br><span class="key">loss 4,6 → 1,75</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Generazione<br><span class="key">temperatura</span></div>
</div>

<p class="rm-q">Lo stesso meccanismo di un LLM, con 0,8 milioni di parametri.*</p>

<div class="deep">
  <span class="deep-tab">Il notebook</span>
  <ul>
    <li><a href="https://colab.research.google.com/github/janmaru/ai-agentic/blob/main/decks/ai-afraid-to-ask/lab/shakespeare-gpt.ipynb" target="_blank">Apri in Google Colab</a></li>
    <li><a href="https://github.com/janmaru/ai-agentic/tree/main/decks/ai-afraid-to-ask/lab" target="_blank">Su GitHub, da scaricare sul portatile (Python 3.10 o successivo)</a></li>
  </ul>
</div>

<p class="fn">* Valori senza GPU. Con la GPU, per esempio su Colab, il notebook usa un modello più grande.</p>

Note: Il lab chiude la sessione: si costruisce da zero un piccolo GPT a caratteri, sul codice di nanoGPT di Karpathy. Tre parti da completare: encode e decode, i quattro passi di una head di attenzione (punteggi, maschera, softmax, somma dei value) e la temperatura. Prima un bigram come baseline, poi il GPT; alla fine si guarda la matrice di attenzione su «To be, or not to be». Senza GPU l'addestramento dura alcuni minuti (8,6 sulla nostra VM a 2 core); su Colab con la GPU il notebook usa un modello più grande. Il notebook con le soluzioni è nella stessa cartella. Il notebook è in italiano.

<!-- tags: all -->

---

<!-- .slide: class="real final" id="stack" data-section="Appendice" -->
## Lo stack della presentazione

<p class="rm-q">Due parti: come lavorano gli agenti, e con che cosa sono fatte le slide.</p>

<div class="ad st-two"><div class="ad-card st-h"><b>L'harness degli agenti</b><ul class="st-l"><li><strong>Regole</strong><div><code>CLAUDE.md</code> e <code>.claude/rules/</code>: come si scrivono le slide, per tutti i deck e per questo</div></li><li><strong>Agenti</strong><div><code>slide-reviewer</code>: un secondo agente rivede ogni modifica prima del commit</div></li><li><strong>Hook</strong><div><code>check-review.sh</code>: blocca il commit se la revisione non è passata</div></li><li><strong>Skill</strong><div>procedure pronte: riprendere il lavoro, controllare le slide, fotografarle</div></li></ul></div><div class="ad-card st-e"><b>Il motore delle slide</b><ul class="st-l"><li><strong>reveal.js</strong><div>fa le slide nel browser: transizioni, note del relatore, plugin</div></li><li><strong>Markdown</strong><div>il testo, in <code>it.md</code> ed <code>en.md</code>, con HTML e SVG per i disegni</div></li><li><strong>mkslides</strong><div>in Python: dal Markdown genera il sito statico, con <code>make build</code></div></li><li><strong>Demo</strong><div><code>Transformers.js</code>: modelli nel browser; <code>claude -p</code>: le finestre live</div></li></ul></div></div>

<div class="deep st-deep">
  <span class="deep-tab">Link</span>
  <div class="st-links">
    <b>Il codice</b><span><a href="https://github.com/janmaru/ai-agentic" target="_blank">GitHub: slide, demo, notebook</a></span>
    <b>Harness</b><span><a href="https://code.claude.com/docs/en/overview" target="_blank">Claude Code</a> · <a href="https://code.claude.com/docs/en/memory" target="_blank">CLAUDE.md</a> · <a href="https://code.claude.com/docs/en/sub-agents" target="_blank">agenti</a> · <a href="https://code.claude.com/docs/en/hooks" target="_blank">hook</a> · <a href="https://code.claude.com/docs/en/skills" target="_blank">skill</a></span>
    <b>Motore</b><span><a href="https://revealjs.com" target="_blank">reveal.js</a> · <a href="https://github.com/MartenBE/mkslides" target="_blank">mkslides</a> · <a href="https://huggingface.co/docs/transformers.js" target="_blank">Transformers.js</a> · <a href="https://mermaid.js.org" target="_blank">Mermaid</a> · <a href="https://highlightjs.org" target="_blank">highlight.js</a></span>
  </div>
</div>

Note: Lo stack ha due parti: con gli agenti, anche l'harness ne fa parte. L'harness è tutto ciò che sta intorno a Claude Code perché lavori sul deck come vuole l'autore: istruzioni, regole, un agente revisore, un controllo automatico prima del commit, procedure riusabili. Il motore delle slide è la tecnologia della presentazione: testo, generatore, browser.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## La cartella .claude

<p class="rm-q">Quello che Claude Code legge prima di toccare una slide.</p>

<div class="ft">
  <code><i class="l0">ai-agentic/</i></code><span></span>
  <code>├─ CLAUDE.md</code><span>le regole del repository, lette a ogni sessione</span>
  <code>├─ <i class="l1">.claude/</i></code><span></span>
  <code>│  ├─ settings.json</code><span>attiva i due hook</span>
  <code>│  ├─ <i class="l2">rules/</i></code><span></span>
  <code>│  │  ├─ slides.md</code><span>regole per tutti i deck</span>
  <code>│  │  ├─ <i class="l3">decks/</i>ai-afraid-to-ask.md</code><span>regole di questo deck</span>
  <code>│  │  └─ demo.md</code><span>regole per le demo</span>
  <code>│  ├─ <i class="l2">agents/</i>slide-reviewer.md</code><span>il revisore: un secondo agente</span>
  <code>│  ├─ <i class="l2">hooks/</i></code><span></span>
  <code class="on">│  │  ├─ check-review.sh</code><span class="on">blocca il commit senza revisione</span>
  <code class="on">│  │  └─ check-artifact.sh</code><span class="on">pubblica l'artefatto solo dopo il push</span>
  <code>│  └─ <i class="l2">skills/</i></code><span>riprendi · slide-check · slide-screenshot</span>
  <code>└─ <i class="l1">decks/</i><i class="l2">ai-afraid-to-ask/</i>STATO.md</code><span>a che punto siamo, tra una sessione e l'altra</span>
</div>

Note: CLAUDE.md è nella radice: cosa leggere prima di lavorare, build e test prima del commit, «fai solo ciò che è scritto». Le regole in .claude/rules hanno in testa i percorsi a cui si applicano (paths): slides.md per tutti i deck, decks/NOME.md per un deck, demo.md per le demo. slide-reviewer ha strumenti limitati (Read, Glob, Grep, Bash) e usa due skill, slide-check (la checklist) e slide-screenshot. I due hook sono attivati in .claude/settings.json: prima di ogni commit check-review.sh controlla la revisione; prima di pubblicare l'artefatto check-artifact.sh controlla che tutto sia committato e pushato. Le skill sono istruzioni che Claude carica quando servono: riprendi legge STATO, NARRAZIONE e README e rilancia make serve. STATO.md e NARRAZIONE.md esistono per il motore (docs/) e per ogni deck. Fuori dal repository c'è anche la memoria di Claude Code (MEMORY.md), con le preferenze dell'autore.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Come passa una modifica

<p class="rm-q">Chi fa che cosa, dalla richiesta al push.</p>

<svg class="wf" viewBox="0 0 1190 448" role="img" aria-label="Il workflow di una modifica, in quattro corsie: autore, Claude Code, slide-reviewer, hook">
  <defs><marker id="wf-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="wf-ah"/></marker></defs>
  <rect class="wf-lane c1" x="0" y="2" width="1190" height="96" rx="10"/>
  <rect class="wf-lane c2" x="0" y="102" width="1190" height="112" rx="10"/>
  <rect class="wf-lane c3" x="0" y="218" width="1190" height="112" rx="10"/>
  <rect class="wf-lane c4" x="0" y="334" width="1190" height="112" rx="10"/>
  <rect class="wf-lh c1" x="0" y="2" width="160" height="96" rx="10"/>
  <rect class="wf-lh c2" x="0" y="102" width="160" height="112" rx="10"/>
  <rect class="wf-lh c3" x="0" y="218" width="160" height="112" rx="10"/>
  <rect class="wf-lh c4" x="0" y="334" width="160" height="112" rx="10"/>
  <text class="wf-lt" x="80" y="57" text-anchor="middle">Autore</text>
  <text class="wf-lt" x="80" y="165" text-anchor="middle">Claude Code</text>
  <text class="wf-lt" x="80" y="270" text-anchor="middle">slide-reviewer</text>
  <text class="wf-ls" x="80" y="294" text-anchor="middle">un altro agente</text>
  <text class="wf-lt" x="80" y="386" text-anchor="middle">Hook</text>
  <text class="wf-ls" x="80" y="410" text-anchor="middle">check-review.sh</text>
  <rect class="wf-n c1" x="185" y="16" width="190" height="68" rx="12"/>
  <text class="wf-m" x="280" y="45" text-anchor="middle">chiede</text><text class="wf-s" x="280" y="70" text-anchor="middle">una modifica</text>
  <rect class="wf-n c2" x="180" y="124" width="200" height="68" rx="12"/>
  <text class="wf-m" x="280" y="153" text-anchor="middle">modifica</text><text class="wf-s" x="280" y="178" text-anchor="middle">it.md ed en.md</text>
  <rect class="wf-n c2" x="430" y="124" width="190" height="68" rx="12"/>
  <text class="wf-m" x="525" y="153" text-anchor="middle">screenshot</text><text class="wf-s" x="525" y="178" text-anchor="middle">Chrome headless</text>
  <polygon class="wf-d c3" points="650,228 730,274 650,320 570,274"/>
  <text class="wf-dt c3" x="650" y="280" text-anchor="middle">va bene?</text>
  <rect class="wf-n c3" x="765" y="240" width="210" height="68" rx="12"/>
  <text class="wf-m" x="870" y="269" text-anchor="middle">registra</text><text class="wf-s" x="870" y="294" text-anchor="middle">l'hash del deck</text>
  <rect class="wf-n c2" x="765" y="124" width="210" height="68" rx="12"/>
  <text class="wf-m" x="870" y="153" text-anchor="middle">build e test</text><text class="wf-s" x="870" y="178" text-anchor="middle">poi il commit</text>
  <polygon class="wf-d on" points="1000,340 1090,390 1000,440 910,390"/>
  <text class="wf-dt on" x="1000" y="385" text-anchor="middle">stesso</text><text class="wf-dt on" x="1000" y="406" text-anchor="middle">hash?</text>
  <rect class="wf-n c2" x="1030" y="124" width="150" height="68" rx="12"/>
  <text class="wf-m" x="1105" y="153" text-anchor="middle">push</text><text class="wf-s" x="1105" y="178" text-anchor="middle">su GitHub</text>
  <path class="wf-ln" d="M280,84 V122" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M380,158 H428" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M620,158 H650 V226" marker-end="url(#wf-a)"/>
  <path class="wf-ln no" d="M570,274 H280 V194" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M730,274 H763" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M870,240 V194" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M975,158 H1000 V338" marker-end="url(#wf-a)"/>
  <path class="wf-ln" d="M1090,390 H1140 V194" marker-end="url(#wf-a)"/>
  <path class="wf-ln no" d="M910,390 H650 V322" marker-end="url(#wf-a)"/>
  <text class="wf-yn no" x="556" y="264" text-anchor="end">no: si corregge</text>
  <text class="wf-yn" x="747" y="264" text-anchor="middle">sì</text>
  <text class="wf-yn" x="1115" y="380" text-anchor="middle">sì</text>
  <text class="wf-yn no" x="896" y="380" text-anchor="end">no: bloccato, si rivede</text>
</svg>

Note: Il revisore lavora solo sulle slide cambiate: regole del deck, fedeltà tra italiano e inglese, testo che esce dalla slide, con gli screenshot. Se è tutto a posto lancia scripts/review-ok.sh, che registra l'hash dei file dei deck (SHA-256: cambia se cambia anche una virgola). L'hook ricalcola l'hash prima di ogni commit: se i deck sono cambiati dopo la revisione, esce con un errore e Claude Code non può committare. Poi make build e make test (pytest) e il push su GitHub.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Il motore delle slide

<p class="rm-q">Si scrive il testo, si genera il sito, il browser lo mostra.</p>

<div class="mt3">
  <div class="mt3-c c1"><b>Scrivi</b><ul><li><strong>it.md · en.md</strong>il testo, <b>un file per lingua</b>: una slide è il blocco tra due righe <code>---</code></li><li><strong>HTML e SVG</strong><b>i disegni</b>, scritti dentro il testo: <b>HTML</b> per riquadri e colonne, <b>SVG</b> per forme e frecce</li><li><strong>deck.css</strong><b>lo stile</b> e <b>la palette</b> del deck</li></ul></div>
  <div class="mt3-a"><span>sorgenti</span></div>
  <div class="mt3-c c2"><b>Genera</b><ul><li><strong>make</strong><b>i comandi del progetto</b>, ognuno con un <b>nome corto</b>: <code>serve</code>, <code>build</code>, <code>test</code>, <code>export</code></li><li><strong>deck.py</strong>prepara <b>una cartella per lingua</b> con la <b>configurazione di reveal.js</b> (formato, transizioni, plugin), <b>copia i colori del CSS</b> per i diagrammi Mermaid e, con <code>make serve</code>, <b>aggiorna la pagina</b> a ogni modifica</li><li><strong>mkslides</strong><b>il motore</b> che trasforma l'md <b>in un sito</b>: un <code>index.html</code> per lingua, con dentro il Markdown, <b>non ancora le slide</b></li></ul></div>
  <div class="mt3-a"><span>index.html<br>con il Markdown</span></div>
  <div class="mt3-c c3"><b>Mostra</b><ul><li><strong>reveal.js</strong>all'apertura il suo <b>plugin Markdown</b> taglia il testo ai <code>---</code> e <b>crea le slide</b>, una <code>&amp;lt;section&amp;gt;</code> per ognuna; poi <b>le mostra</b>, con transizioni e note</li><li><strong>highlight.js · Mermaid</strong><b>colorano il codice</b> e <b>disegnano i diagrammi</b> scritti come testo</li><li><strong>plugin nostri</strong><b>script JavaScript</b> in <code>shared/</code>: selettore della lingua, sezione e pagina in alto, disegni negli angoli, colori del codice, finestre delle demo</li><li><strong>Transformers.js</strong><b>modelli AI nel browser</b>: Qwen2.5-0.5B, Qwen3-0.6B e SmolLM2-360M (<b>generano testo</b>), MiniLM multilingue (<b>embedding</b>)</li></ul></div>
</div>

Note: Tre fasi. Scrivi: le slide in Markdown, in italiano e in inglese, con pezzi di HTML e SVG per i disegni; lo stile del deck (deck.css) e il motore comune (shared/: tema e script). Genera: make build lancia scripts/deck.py, che prepara una cartella per lingua, e mkslides, che scrive il sito statico (site/ai-afraid-to-ask, l'inglese in /en): HTML, CSS, JavaScript e immagini. Mostra: reveal.js con i suoi plugin (highlight.js per il codice, Mermaid per i diagrammi, math, search) e i nostri (numero di pagina, lingua, decorazioni, colori del codice, demo); Transformers.js fa girare i modelli piccoli.

<!-- tags: all -->

---

<!-- .slide: class="real" -->
## Dal testo alla pagina

<p class="rm-q">La pagina contiene ancora il Markdown: le slide nascono all'apertura.</p>

<div class="bf">
  <div class="bf-p c2"><b>index.html, scritto da mkslides</b><pre><code class="nohighlight" data-noescape><span class="t">&amp;lt;section data-markdown&amp;gt;</span>
    <span class="t">&amp;lt;textarea data-template&amp;gt;</span>
        ## Dal testo alla pagina
&amp;nbsp;
        <span class="t">&amp;lt;p class="rm-q"&amp;gt;</span>La pagina contiene…<span class="t">&amp;lt;/p&amp;gt;</span>
&amp;nbsp;
        N&amp;#111;te: mkslides scrive…
&amp;nbsp;
        <span class="s">&amp;#45;&amp;#45;&amp;#45;</span>
&amp;nbsp;
        # Fine
    <span class="t">&amp;lt;/textarea&amp;gt;</span>
<span class="t">&amp;lt;/section&amp;gt;</span></code></pre></div>
  <div class="bf-a"><span>reveal.js<br>all'apertura</span></div>
  <div class="bf-p c3"><b>nel browser, dopo reveal.js</b><pre><code class="nohighlight" data-noescape><span class="t">&amp;lt;section&amp;gt;</span>
    <span class="t">&amp;lt;h2&amp;gt;</span>Dal testo alla pagina<span class="t">&amp;lt;/h2&amp;gt;</span>
    <span class="t">&amp;lt;p class="rm-q"&amp;gt;</span>La pagina contiene…<span class="t">&amp;lt;/p&amp;gt;</span>
    <span class="t">&amp;lt;aside class="notes"&amp;gt;</span>mkslides scrive…<span class="t">&amp;lt;/aside&amp;gt;</span>
<span class="t">&amp;lt;/section&amp;gt;</span>
<span class="t">&amp;lt;section&amp;gt;</span>
    <span class="t">&amp;lt;h1&amp;gt;</span>Fine<span class="t">&amp;lt;/h1&amp;gt;</span>
<span class="t">&amp;lt;/section&amp;gt;</span></code></pre></div>
</div>
<ol class="bf-s"><li>taglia il testo a ogni <code>---</code> tra righe vuote: un pezzo per slide</li><li>converte ogni pezzo da Markdown in HTML: <code>##</code> diventa <code>&amp;lt;h2&amp;gt;</code></li><li>le righe dopo «Note:» vanno nelle note del relatore; ogni pezzo diventa una <code>&amp;lt;section&amp;gt;</code></li></ol>

Note: mkslides è un programma Python: copia reveal.js e i nostri script e mette tutto il testo del Markdown in index.html, così com'è, dentro un textarea: nel file non c'è ancora nessuna slide. All'apertura il plugin Markdown di reveal.js taglia il testo a ogni --- tra righe vuote, converte ogni pezzo in HTML (con marked), mette le righe dopo «Note:» nelle note del relatore (aside class="notes") e crea una section per pezzo: quelle sono le slide. A sinistra un pezzo di index.html, a destra lo stesso pezzo nel browser, accorciati.

<!-- tags: all -->

---

# Fine

<!-- tags: all -->
