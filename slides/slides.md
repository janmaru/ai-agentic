# <span class="aaa">A</span>genti <span class="aaa">A</span>rtificiali <span class="aaa">A</span>utonomi

### <span class="cover-sub">Un anno di sviluppo senza scrivere codice</span>

Note: Obiettivo: capire cos'è un agente, come funziona dentro, quali trappole ha e vederne uno dal vivo.

<!-- tags: all -->

---

## Chi sono

<div class="passport">
  <img class="pp-bg" src="img/passaporto.jpg" alt="Un passaporto aperto con riquadro per la foto e tre righe">
  <img class="pp-photo" src="img/mauro.jpg" alt="Mauro Ghiani">
  <svg class="pp-stamp" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="46"/><circle cx="50" cy="50" r="38"/><circle cx="50" cy="50" r="24"/><path class="pp-code" d="M41 42 L32 50 L41 58 M55 40 L45 60 M59 42 L68 50 L59 58"/></svg>
  <div class="pp-line pp-name"><span class="pp-lbl">Surname:</span> Mauro Ghiani</div>
  <div class="pp-line pp-role"><span class="pp-lbl">Job:</span> Senior Software Developer</div>
  <div class="pp-line pp-motto"><span class="pp-lbl">Notes:</span><br>I used to write code.<br>Now I read context.</div>
  <div class="pp-line pp-co"><span class="pp-lbl">Destination:</span> Unknown</div>
</div>

<!-- tags: all -->

---

## Di che cosa parleremo

<div class="path agenda">
  <div><b>01</b>Che cos'è un agente<span class="rng">4-37</span></div>
  <div><b>02</b>Come funziona un agente<span class="rng">38-75</span></div>
  <div><b>03</b>Come governare un agente<span class="rng">76-150</span></div>
  <div><b>04</b>Le trappole degli agenti<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

# 1. Che cos'è un agente?

<div class="path">
  <div class="here"><b>1</b>Che cos'è<span class="rng">4-37</span></div>
  <div><b>2</b>Come funziona<span class="rng">38-75</span></div>
  <div><b>3</b>Governance<span class="rng">76-150</span></div>
  <div><b>4</b>Le trappole<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

## L'agente primo

<img src="img/creazione.jpg" alt="La creazione di Adamo, a rete arancione" style="width:80%; aspect-ratio:1200/540; object-fit:cover; object-position:center 52%; mix-blend-mode:multiply; display:block; margin:0 auto;">

> «Sia la luce.» E la luce fu.
> <small>Genesi 1,3</small>

<!-- tags: all -->

---

## Black box

<div class="cli-frame">
  <div class="agent">
    <div class="agent-io">prompt</div>
    <div class="agent-arrow">→</div>
    <div class="agent-core black iface">
      <div class="black-q">Agente<br><span class="black-sub">(Claude Code)</span></div>
      <div class="seg-row">
        <div class="seg"><span class="seg-dot"></span><code>claude -p</code></div>
        <div class="seg"><span class="seg-dot"></span><code>--tools</code></div>
        <div class="seg"><span class="seg-dot"></span><code>--continue</code></div>
      </div>
      <div class="seg-caption">interfaccia pubblica</div>
    </div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out">&amp;lt;code&amp;gt;</div>
  </div>
</div>

<!-- tags: all -->

---

## Il sillogismo

<div class="myth">
  <div class="myth-line">L'agente è una black box: chiunque può usarla.</div>
  <div class="myth-line">Un prompt può generare codice.</div>
  <div class="myth-line myth-end"><span class="myth-so">∴</span> Chiunque può <span class="myth-err">fare il software engineer</span>.</div>
</div>

<!-- tags: all -->

---

## Chiunque può scrivere codice

<div class="myth-pic">
  <img src="img/topo-cuoco.jpg" alt="Un topo con il cappello da cuoco davanti a una pentola e a un portatile, a rete arancione e blu" style="width:80%; aspect-ratio:4/3; object-fit:contain; mix-blend-mode:multiply; display:block; margin:0 auto; max-height:460px;">
</div>

> «Chiunque può cucinare.»
> <small>Ratatouille, 2007</small>

<!-- tags: all -->

---

## Prompt Engineering

<div class="cli-frame">
  <div class="agent">
    <div class="agent-io wide fragment" data-fragment-index="0">crea sito ecommerce come amazon</div>
    <div class="agent-arrow fragment" data-fragment-index="0">→</div>
    <div class="agent-core black iface">
      <div class="black-q">Agente<br><span class="black-sub">(Claude Code)</span></div>
    </div>
    <div class="agent-arrow fragment" data-fragment-index="1">→</div>
    <div class="agent-io out mock fragment" data-fragment-index="1">
    <svg viewBox="0 0 190 158" role="img" aria-label="Un sito ecommerce dipinto come un quadro astratto: la barra in alto è un’onda blu, il logo un cerchio rosso, la ricerca un’ellisse attraversata da una linea, il carrello una stella; sotto, al posto del banner e dei prodotti, macchie, cerchi, un triangolo e una mezzaluna">
      <rect x="1" y="1" width="188" height="156" rx="6" class="mk-win"/>
      <rect x="1" y="1" width="188" height="12" rx="6" class="mk-bar"/>
      <circle cx="9" cy="7" r="2" class="mk-dot"/><circle cx="16" cy="7" r="2" class="mk-dot"/><circle cx="23" cy="7" r="2" class="mk-dot"/>
      <path d="M1 18 C30 10 50 34 85 22 S140 12 189 26 L189 36 C150 26 120 44 80 34 S25 26 1 34 Z" class="art-b"/>
      <circle cx="20" cy="26" r="9" class="art-r"/><circle cx="20" cy="26" r="13" class="art-ln"/>
      <ellipse cx="96" cy="27" rx="42" ry="5" class="art-w" transform="rotate(-6 96 27)"/>
      <path d="M58 34 L140 18" class="art-ln"/>
      <g class="art-ln"><path d="M170 14 V34"/><path d="M160 24 H180"/><path d="M163 17 L177 31"/><path d="M177 17 L163 31"/></g>
      <circle cx="177" cy="44" r="2.5" class="art-k"/>
      <path d="M14 62 C30 44 70 50 96 56 S160 40 172 58 C180 72 140 82 100 74 S30 86 14 62 Z" class="art-o"/>
      <path d="M40 64 Q90 40 150 66" class="art-ln"/>
      <circle cx="90" cy="62" r="3" class="art-k"/>
      <rect x="18" y="92" width="30" height="30" class="art-bs" transform="rotate(-12 33 107)"/>
      <circle cx="33" cy="107" r="9" class="art-r"/>
      <circle cx="33" cy="107" r="3" class="art-k"/>
      <path d="M78 128 L100 86 L122 128 Z" class="art-b"/>
      <circle cx="100" cy="114" r="6" class="art-w"/>
      <path d="M162 90 A18 18 0 1 0 162 126 A24 24 0 0 1 162 90 Z" class="art-k"/>
      <circle cx="140" cy="118" r="5" class="art-o"/>
      <path d="M10 140 C40 124 60 150 90 138 S150 126 182 146" class="art-ln"/>
      <path d="M56 94 C66 84 70 104 62 110 S50 120 58 130" class="art-ln"/>
      <circle cx="58" cy="132" r="4" class="art-o"/>
      <circle cx="124" cy="96" r="2" class="art-k"/><circle cx="130" cy="88" r="1.5" class="art-k"/><circle cx="114" cy="140" r="2" class="art-r"/>
      <g class="art-ln"><path d="M168 138 V150"/><path d="M162 144 H174"/></g>
    </svg>
  </div>
  </div>
</div>

<!-- tags: all -->

---

## Il sistema non è affidabile

<svg class="ur" viewBox="0 0 1180 492" role="img" aria-label="Il prompt «crea sito ecommerce come amazon» con due caselle vuote: «come amazon» porta al linguaggio naturale ambiguo, le caselle vuote alle specifiche mancanti, il prompt intero al modello che sceglie per probabilità">
  <defs><marker id="ur-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker><marker id="ur-arr-pe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker><marker id="ur-arr-mo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker></defs>
  <rect class="ur-box" x="60" y="10" width="820" height="80" rx="14"/>
  <text class="ur-txt" x="85" y="62">crea sito ecommerce</text>
  <text class="ur-txt" x="440" y="62">come amazon</text>
  <path class="ur-amb" d="M440 76 q8 -7 16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0"/>
  <rect class="ur-gap" x="680" y="30" width="80" height="44" rx="8"/><text class="ur-q" x="720" y="62">?</text>
  <rect class="ur-gap" x="776" y="30" width="80" height="44" rx="8"/><text class="ur-q" x="816" y="62">?</text>
  <path class="ur-link pe" d="M560 86 C560 150 200 130 200 186" marker-end="url(#ur-arr-pe)"/>
  <path class="ur-link pe" d="M768 76 C768 150 590 130 590 186" marker-end="url(#ur-arr-pe)"/>
  <path class="ur-link mo" d="M880 50 H980 V186" marker-end="url(#ur-arr-mo)"/>
  <rect class="ur-pe" x="6" y="160" width="778" height="306" rx="18"/>
  <rect class="ur-pe-bg" x="235" y="446" width="320" height="42" rx="21"/><text class="ur-pe-t" x="395" y="476">Prompt Engineering</text>
  <rect class="ur-card" x="20" y="192" width="360" height="240" rx="14"/>
  <text class="ur-h" x="200" y="236">Linguaggio naturale</text>
  <rect class="ur-chip" x="36" y="258" width="100" height="36" rx="18"/><text class="ur-c" x="86" y="283">la grafica?</text>
  <rect class="ur-chip" x="146" y="258" width="108" height="36" rx="18"/><text class="ur-c" x="200" y="283">il catalogo?</text>
  <rect class="ur-chip" x="264" y="258" width="100" height="36" rx="18"/><text class="ur-c" x="314" y="283">i volumi?</text>
  <text class="ur-s" x="200" y="356">ridondante e ambiguo:</text>
  <text class="ur-s" x="200" y="390">la stessa frase, più letture</text>
  <rect class="ur-card" x="410" y="192" width="360" height="240" rx="14"/>
  <text class="ur-h" x="590" y="236">Specifiche</text>
  <rect class="ur-chip gap" x="424" y="258" width="118" height="36" rx="8"/><text class="ur-c" x="483" y="283">pagamenti?</text>
  <rect class="ur-chip gap" x="548" y="258" width="84" height="36" rx="8"/><text class="ur-c" x="590" y="283">lingue?</text>
  <rect class="ur-chip gap" x="638" y="258" width="116" height="36" rx="8"/><text class="ur-c" x="696" y="283">utenti?</text>
  <text class="ur-s" x="590" y="356">quello che non scrivi,</text>
  <text class="ur-s" x="590" y="390">il modello lo indovina</text>
  <rect class="ur-card stoch" x="800" y="192" width="360" height="240" rx="14"/>
  <text class="ur-h" x="980" y="236">Modello</text>
  <text class="ur-c l" x="830" y="272">sito A</text><rect class="ur-bar" x="900" y="256" width="138" height="20" rx="4"/><text class="ur-c l" x="1048" y="272">46%</text>
  <text class="ur-c l" x="830" y="302">sito B</text><rect class="ur-bar" x="900" y="286" width="93" height="20" rx="4"/><text class="ur-c l" x="1003" y="302">31%</text>
  <text class="ur-c l" x="830" y="332">sito C</text><rect class="ur-bar" x="900" y="316" width="69" height="20" rx="4"/><text class="ur-c l" x="979" y="332">23%</text>
  <text class="ur-s" x="980" y="378">ragiona per probabilità:</text>
  <text class="ur-s" x="980" y="412">stesso prompt, siti diversi</text>
</svg>

<p class="below muted">esempio indicativo</p>

<!-- tags: all -->

---

## Affidabilità

<p class="tg-def">produrre risultati <b class="tg-w">corretti</b> e <b class="tg-w">coerenti</b></p>

<p class="rel-q">Qual è l’epoca di Unix?</p>

<div class="rel" role="img" aria-label="Tre volte la domanda «Qual è l’epoca di Unix?»: la data giusta scritta in tre modi diversi (corretti, non coerenti), sempre la stessa data sbagliata (coerenti, non corretti), sempre la data giusta nello stesso formato (affidabile)">
  <div class="rel-col"><div class="rel-ans"><span class="rel-a">01/01/1970</span><span class="rel-a">1 gennaio 1970</span><span class="rel-a">1970-01-01</span></div><p class="rel-label">corretti, non coerenti</p></div>
  <div class="rel-col off"><div class="rel-ans"><span class="rel-a">31/12/1969</span><span class="rel-a">31/12/1969</span><span class="rel-a">31/12/1969</span></div><p class="rel-label">coerenti, non corretti*</p></div>
  <div class="rel-col ok"><div class="rel-ans"><span class="rel-a">01/01/1970</span><span class="rel-a">01/01/1970</span><span class="rel-a">01/01/1970</span></div><p class="rel-label">affidabile</p></div>
</div>

<p class="rel-note">* La mezzanotte UTC letta in un fuso a ovest di Greenwich.</p>

<!-- tags: all -->

---

## I rischi di un sistema inaffidabile

<p class="rm-q">Anatomia del rischio</p>

<svg class="rm" viewBox="0 0 1000 480" role="img" aria-label="Matrice del rischio tre per tre, probabilità in orizzontale e impatto in verticale, dal bianco all’arancione. Il rischio, un DROP TABLE su PostgreSQL eseguito dall’agente, sta nella casella alta e probabile: prevenire (niente permesso di DROP) lo sposta verso una probabilità più bassa, mitigare (point-in-time recovery) verso un impatto più basso"><defs><marker id="rm-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker></defs><rect class="rm-c s2" x="300" y="80" width="110" height="110"/><rect class="rm-c s3" x="410" y="80" width="110" height="110"/><rect class="rm-c s4" x="520" y="80" width="110" height="110"/><rect class="rm-c s1" x="300" y="190" width="110" height="110"/><rect class="rm-c s2" x="410" y="190" width="110" height="110"/><rect class="rm-c s3" x="520" y="190" width="110" height="110"/><rect class="rm-c s0" x="300" y="300" width="110" height="110"/><rect class="rm-c s1" x="410" y="300" width="110" height="110"/><rect class="rm-c s2" x="520" y="300" width="110" height="110"/><text class="rm-tick" x="355" y="440">basso</text><text class="rm-tick end" x="286" y="363">basso</text><text class="rm-tick" x="465" y="440">medio</text><text class="rm-tick end" x="286" y="253">medio</text><text class="rm-tick" x="575" y="440">alto</text><text class="rm-tick end" x="286" y="143">alto</text><text class="rm-axis" x="465" y="476">probabilità →</text><text class="rm-axis" transform="translate(170 245) rotate(-90)">impatto →</text><path class="rm-move" d="M551 135 H330" marker-end="url(#rm-arr)"/><text class="rm-way" x="300" y="58"><tspan class="rm-w">← prevenire</tspan><tspan class="rm-s"> · niente permesso di DROP</tspan></text><path class="rm-move" d="M575 159 V365" marker-end="url(#rm-arr)"/><text class="rm-way" x="654" y="355"><tspan class="rm-w">↓ mitigare</tspan></text><text class="rm-way rm-s" x="654" y="385">point-in-time recovery</text><circle class="rm-risk" cx="575" cy="135" r="16"/><text class="rm-what" x="654" y="135">DROP TABLE</text><text class="rm-way rm-s" x="654" y="163">su PostgreSQL</text></svg>

<!-- tags: all -->

---

## Chi controlla il controllore?

<div class="tt">
  <img class="turtles" src="img/tartarughe-globo.jpg" alt="Il globo terrestre, con i mari blu, sul guscio di una tartaruga, che sta su un'altra tartaruga; sotto si intravede una terza tartaruga">
  <div class="tt-talk">
  <p class="tt-line"><span class="tt-who">la vecchietta</span>«<span class="tt-hl">Lei ha detto un cumulo di sciocchezze:</span> la Terra poggia sul guscio di una grande tartaruga.»</p>
  <p class="tt-line q"><span class="tt-who">l'astronomo</span>«E la tartaruga, su cosa poggia?»</p>
  <p class="tt-line end"><span class="tt-who">la vecchietta</span>«È ovvio: su un'altra tartaruga.»</p>
  </div>
</div>

Note:
Una vecchietta va a sentire un astronomo che parla del sistema solare. Dopo due ore alza la mano: «Ha detto un cumulo di sciocchezze, la Terra poggia sul guscio di una grande tartaruga». L'astronomo ride: «Ok, ma su cosa poggia la tartaruga?». E lei: «È ovvio, su un'altra tartaruga».

<!-- tags: all -->

---

<!-- .slide: class="example" -->

## Codice e documentazione

<div class="ex-corner"><span>Esempio</span></div>

<p class="rm-q">Chi garantisce che siano coerenti?</p>

<div class="cols dv">
<div>

<p class="dv-file">Sconto.cs</p>

```csharp
decimal Sconto(decimal totale)
{
    if (totale > 100)
        return totale * 0.10m;
    return 0;
}
```

</div>
<div>

<p class="dv-file">docs/sconto.md <span class="dv-gen">generato dall'agente</span></p>
<div class="dv-doc"><b>Sconto</b><br>Gli ordini <span class="dv-x">da 100 € in su</span> hanno uno sconto del 10%.<div class="dv-impl">⇒ <code>totale <span class="dv-ring">&amp;gt;=</span> 100</code></div></div>

</div>
</div>

<p class="dv-cap">Totale 100 €: il codice non fa lo sconto, la documentazione sì.</p>

<!-- tags: all -->

---

## Governance\*

<svg class="nist" viewBox="0 0 1080 420" role="img" aria-label="Il NIST AI Risk Management Framework: tre funzioni in fila, Mappare (i rischi), Misurare (il controllo, in arancione), Gestire (prevenire, mitigare), che poggiano su una fascia Governare trasversale: politiche, ruoli, responsabilità, processi"><defs><marker id="nist-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z"/></marker></defs><rect class="nist-box" x="60" y="30" width="260" height="150" rx="16"/><text class="nist-name" x="190" y="100">Mappare</text><text class="nist-sub" x="190" y="140">i rischi</text><path class="nist-link" d="M334 105 H396" marker-end="url(#nist-arr)"/><rect class="nist-box ctl" x="410" y="30" width="260" height="150" rx="16"/><text class="nist-name ctl" x="540" y="100">Misurare</text><text class="nist-sub ctl" x="540" y="140">controllo</text><path class="nist-link" d="M684 105 H746" marker-end="url(#nist-arr)"/><rect class="nist-box" x="760" y="30" width="260" height="150" rx="16"/><text class="nist-name" x="890" y="100">Gestire</text><text class="nist-sub" x="890" y="140">prevenire, mitigare</text><rect class="nist-gov" x="40" y="204" width="1000" height="130" rx="16"/><text class="nist-name" x="540" y="264">Governare</text><text class="nist-sub" x="540" y="304">politiche · ruoli · responsabilità · processi</text><text class="nist-src" x="540" y="378">* NIST AI Risk Management Framework (AI RMF 1.0), gennaio 2023</text></svg>

<!-- tags: all -->

---

## La governance

<div class="scene">
<img class="land" src="img/campagna.jpg" alt="Una strada bianca di campagna, con i solchi delle ruote e l'erba ai bordi, che serpeggia tra le colline toscane con i cipressi">
<div class="post">
  <div class="sign no">Non rende<br>un sistema <b>affidabile</b>.</div>
  <div class="sign yes">Rende <b>governabile</b><br>il rischio.</div>
</div>
</div>

<!-- tags: all -->

---

## Aprire la black box

<p class="rm-q">Per governarla, bisogna capire cosa c’è dentro.</p>

<img class="jack-img" src="img/jack-in-the-box.jpg" alt="Un Jack in the Box: dalla scatola blu con la scritta AGENT AI, appena aperta, salta fuori su una molla un giullare coloratissimo che ride a braccia aperte">

<!-- tags: all -->

---

## Dentro la black box

<div class="cli-frame">
  <div class="agent">
    <div class="agent-io">prompt</div>
    <div class="agent-arrow">→</div>
    <div class="agent-core black iface open">
      <div class="agent-inner">
        <div class="agent-box fill-a">generativo<span class="box-sub">il modello</span></div>
        <div class="agent-loop duo"><span class="to-det">→</span><span class="to-gen">←</span></div>
        <div class="agent-box fill-b">deterministico<span class="box-sub">gli script</span></div>
      </div>
      <div class="black-cover fragment fade-out"><div class="black-q">Agente<br><span class="black-sub">(Claude Code)</span></div></div>
      <div class="seg-row">
        <div class="seg"><span class="seg-dot"></span><code>claude -p</code></div>
        <div class="seg"><span class="seg-dot"></span><code>--tools</code></div>
        <div class="seg"><span class="seg-dot"></span><code>--continue</code></div>
      </div>
      <div class="seg-caption">interfaccia pubblica</div>
    </div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out">&amp;lt;code&amp;gt;</div>
  </div>
</div>

<!-- tags: all -->

---

## Differenze di filosofia

<div class="cols var">
<div class="var-box det"><span class="tag det">deterministico</span><p><b>Stesso input, stesso output.</b></p><div class="var-ex"><code>random(seed=42)</code><div class="var-runs"><span>→ 7</span><span>→ 7</span><span>→ 7</span></div></div><p class="var-note">se cambia, è cambiato l’input</p></div>
<div class="var-box sto"><span class="tag sto">stocastico</span><p><b>Stesso input, una distribuzione.</b></p><div class="var-ex"><code class="var-q">«Il cielo è …»</code><div class="var-dist"><span class="var-w">blu</span><span class="var-bar" style="width:100%"></span><span class="var-p">62%</span><span class="var-w">grigio</span><span class="var-bar" style="width:44%"></span><span class="var-p">27%</span><span class="var-w">rosso</span><span class="var-bar" style="width:18%"></span><span class="var-p">11%</span></div></div><p class="var-note">la variazione è nel processo</p></div>
</div>

<p class="var-foot">Conta da dove viene la variazione.</p>

<p class="below muted">esempio indicativo</p>

<!-- tags: all -->

---

## Sistemi deterministici

<p class="below muted">Stesse condizioni iniziali, stesso risultato.</p>

<div class="ml pair">
  <div class="ml-col">
    <div class="ml-box">Dati</div>
    <div class="ml-box focus det">Programma</div>
  </div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Computer</div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Risultato</div>
</div>

Le regole le scrive un dev.

<p class="below muted"><code>random()</code> è una condizione iniziale: con lo stesso seed, il risultato si ripete.</p>

<!-- tags: all -->

---

## Generativo è stocastico

<div class="stairs">
  <div class="step s1"><b>casuale</b><span>non sai quale esito uscirà, ma sai quali sono possibili</span></div>
  <div class="step s2"><b>probabilistico</b><span class="step-f">p : Ω → [0, 1]</span><span>assegna a ogni elemento dello spazio campionario una misura</span></div>
  <div class="step s3 top"><b>stocastico</b><span class="step-f">{X<sub>t</sub>}<sub>t ∈ T</sub></span><span>variabili casuali indicizzate da uno o più parametri, spesso il tempo</span><span class="step-ex">es. il cammino casuale</span></div>
</div>

<p class="stairs-close">Sceglie un token alla volta: stesso prompt, un cammino diverso.</p>

<!-- tags: all -->

---

<!-- .slide: class="corner" -->

## Casuale

<img src="img/dado-carta.jpg" alt="Un dado fermo su un cinque e un mazzo di carte a ventaglio con l'asso di cuori estratto" class="dado-carta">

<!-- tags: all -->

---

<!-- .slide: class="corner" -->

## Probabilistico

<img src="img/probabilistico.jpg" alt="Sei barre basse, ognuna con probabilità 1/6, una per faccia del dado, su un asse da 0 a 1" class="prob-img">

<!-- tags: all -->

---

<!-- .slide: class="corner" -->

## Stocastico

<div class="walk">
<img src="img/stocastico.jpg" alt="Molte traiettorie spezzate che partono dallo stesso punto e si aprono a ventaglio nel tempo, una evidenziata" class="prob-img">
<span class="walk-start">prompt</span>
<span class="walk-axis">un token dopo l’altro →</span>
<span class="walk-ends">risposte diverse</span>
</div>

<!-- tags: all -->

---

<!-- .slide: class="corner" -->

## Stocastico

<div class="coin-row">
<figure><img src="img/moneta-osho.jpg" alt="Una moneta con un profilo in rilievo"><figcaption><b class="emp">39%</b>probabilità empirica</figcaption></figure>
<figure><img src="img/griglia-lanci.jpg" alt="Una griglia di 90 lanci: teste a rete, croci solo contorno"><figcaption>90 lanci: una realizzazione<br>di un processo stocastico</figcaption></figure>
</div>

Comportamento casuale nel tempo.

<!-- tags: all -->

---

## Sistemi stocastici

<p class="below muted">Stesse condizioni iniziali, risultati diversi.</p>

<div class="ml pair">
  <div class="ml-col">
    <div class="ml-box">Esempi</div>
    <div class="ml-cap">«Prima del rilascio esegui i …»</div>
    <div class="ml-box">Risposte attese</div>
    <div class="ml-cap out">test</div>
  </div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Rete neurale</div>
  <div class="agent-arrow">→</div>
  <div class="ml-box focus">Modello</div>
</div>

Le regole le trova la macchina.

<!-- tags: all -->

---

## Imparare è un ciclo

<svg class="lc" viewBox="0 0 1100 440" role="img" aria-label="Il ciclo di apprendimento: il contesto entra nel modello, la previsione «commit» è sbagliata rispetto all’atteso «test», il costo misura l’errore e scende da 100 a 0 col ripetersi dei giri, l’ottimizzatore corregge i pesi del modello e il ciclo ricomincia">
<defs><marker id="lc-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z"/></marker></defs>
<text class="lc-in" x="505" y="40">Prima del rilascio esegui i …</text>
<path class="lc-link" d="M505 54 V104" marker-end="url(#lc-arr)"/>
<rect class="lc-model" x="355" y="110" width="300" height="110" rx="16"/>
<text class="lc-h model" x="505" y="160">Modello</text>
<text class="lc-s model" x="505" y="194">(transformer)</text>
<path class="lc-link" d="M659 165 H764" marker-end="url(#lc-arr)"/>
<text class="lc-l" x="711" y="150">previsione</text>
<rect class="lc-box" x="770" y="120" width="150" height="90" rx="14"/>
<text class="lc-tok" x="845" y="160">commit</text>
<text class="lc-x" x="845" y="196">✗</text>
<rect class="lc-box" x="940" y="120" width="150" height="90" rx="14"/>
<text class="lc-tok" x="1015" y="160">test</text>
<text class="lc-s" x="1015" y="194">atteso</text>
<path class="lc-link" d="M930 214 V276" marker-end="url(#lc-arr)"/>
<rect class="lc-box" x="800" y="282" width="260" height="140" rx="14"/>
<text class="lc-h" x="930" y="320">Costo (errore)</text>
<text class="lc-n" x="834" y="354">100</text>
<polyline class="lc-curve" points="862,348 876,358 890,367 904,373 918,379 932,383 946,386 960,389 974,391 988,393 1002,394 1016,396 1030,396"/>
<text class="lc-n" x="1044" y="404">0</text>
<path class="lc-link" d="M796 352 H364" marker-end="url(#lc-arr)"/>
<rect class="lc-box" x="60" y="300" width="300" height="104" rx="14"/>
<text class="lc-h" x="210" y="342">Ottimizzatore</text>
<text class="lc-s" x="210" y="378">corregge i pesi</text>
<path class="lc-link" d="M210 296 V165 H349" marker-end="url(#lc-arr)"/>
</svg>

<p class="lc-close">Come gatto / non gatto (<i>labeled</i>), ma con ~200.000 classi (<i>self-supervised</i>): una per token.</p>

<!-- tags: all -->

---

## Una rete e i suoi pesi

<div class="nn-pair">
<div>

<svg class="nn-svg" viewBox="0 0 1000 440" role="img" aria-label="Una piccola rete neurale: in ingresso gli ultimi token del prompt, «esegui» diviso nei suoi tre token es, eg, ui, poi i; quattro nodi nascosti; in uscita due token; ogni collegamento ha un peso">
  <line x1="210" y1="70" x2="500" y2="165" class="nn-edge"/>
  <line x1="210" y1="70" x2="500" y2="260" class="nn-edge"/>
  <line x1="210" y1="70" x2="500" y2="355" class="nn-edge"/>
  <line x1="210" y1="165" x2="500" y2="70" class="nn-edge"/>
  <line x1="210" y1="165" x2="500" y2="260" class="nn-edge"/>
  <line x1="210" y1="165" x2="500" y2="355" class="nn-edge"/>
  <line x1="210" y1="260" x2="500" y2="70" class="nn-edge"/>
  <line x1="210" y1="260" x2="500" y2="165" class="nn-edge"/>
  <line x1="210" y1="260" x2="500" y2="260" class="nn-edge"/>
  <line x1="210" y1="260" x2="500" y2="355" class="nn-edge"/>
  <line x1="210" y1="355" x2="500" y2="70" class="nn-edge"/>
  <line x1="210" y1="355" x2="500" y2="165" class="nn-edge"/>
  <line x1="210" y1="355" x2="500" y2="260" class="nn-edge"/>
  <line x1="500" y1="70" x2="790" y2="160" class="nn-edge"/>
  <line x1="500" y1="70" x2="790" y2="264" class="nn-edge"/>
  <line x1="500" y1="165" x2="790" y2="264" class="nn-edge"/>
  <line x1="500" y1="260" x2="790" y2="160" class="nn-edge"/>
  <line x1="500" y1="260" x2="790" y2="264" class="nn-edge"/>
  <line x1="500" y1="355" x2="790" y2="160" class="nn-edge"/>
  <line x1="210" y1="70" x2="500" y2="70" class="nn-edge hot"/>
  <line x1="210" y1="165" x2="500" y2="165" class="nn-edge hot"/>
  <line x1="210" y1="355" x2="500" y2="355" class="nn-edge hot"/>
  <line x1="500" y1="165" x2="790" y2="160" class="nn-edge hot"/>
  <line x1="500" y1="355" x2="790" y2="264" class="nn-edge hot"/>
  <text x="355" y="58" class="nn-w">0,8</text>
  <text x="300" y="153" class="nn-w">−0,3</text>
  <text x="355" y="385" class="nn-w">0,5</text>
  <text x="690" y="148" class="nn-w">1,2</text>
  <text x="668" y="336" class="nn-w">−0,7</text>
  <text x="210" y="34" class="nn-more">⋮</text>
  <circle cx="210" cy="70" r="22" class="nn-bg"/>
  <circle cx="210" cy="70" r="22" class="nn-node"/>
  <text x="172" y="78" class="nn-tok" text-anchor="end">es</text>
  <circle cx="210" cy="165" r="22" class="nn-bg"/>
  <circle cx="210" cy="165" r="22" class="nn-node"/>
  <text x="172" y="173" class="nn-tok" text-anchor="end">eg</text>
  <circle cx="210" cy="260" r="22" class="nn-bg"/>
  <circle cx="210" cy="260" r="22" class="nn-node"/>
  <text x="172" y="268" class="nn-tok" text-anchor="end">ui</text>
  <circle cx="210" cy="355" r="22" class="nn-bg"/>
  <circle cx="210" cy="355" r="22" class="nn-node"/>
  <text x="172" y="363" class="nn-tok" text-anchor="end">i</text>
  <path d="M128 52 H118 V278 H128" class="nn-brace"/>
  <text x="104" y="173" class="nn-word" text-anchor="end">esegui</text>
  <circle cx="500" cy="70" r="22" class="nn-bg"/>
  <circle cx="500" cy="70" r="22" class="nn-node"/>
  <circle cx="500" cy="165" r="22" class="nn-bg"/>
  <circle cx="500" cy="165" r="22" class="nn-node"/>
  <circle cx="500" cy="260" r="22" class="nn-bg"/>
  <circle cx="500" cy="260" r="22" class="nn-node"/>
  <circle cx="500" cy="355" r="22" class="nn-bg"/>
  <circle cx="500" cy="355" r="22" class="nn-node"/>
  <circle cx="790" cy="160" r="22" class="nn-bg"/>
  <circle cx="790" cy="160" r="22" class="nn-node"/>
  <text x="828" y="168" class="nn-tok">test</text>
  <circle cx="790" cy="264" r="22" class="nn-bg"/>
  <circle cx="790" cy="264" r="22" class="nn-node"/>
  <text x="828" y="272" class="nn-tok">commit</text>
  <text x="790" y="330" class="nn-more">⋮</text>
</svg>

</div>
<div>

<svg class="gd-svg" viewBox="0 0 600 600" role="img" aria-label="Discesa del gradiente: la pallina scende lungo la curva dell'errore, un passo alla volta, verso il minimo">
  <defs><marker id="gd-m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="gd-fill"/></marker></defs>
  <line x1="70" y1="540" x2="570" y2="540" class="gd-axis"/>
  <line x1="70" y1="540" x2="70" y2="40" class="gd-axis"/>
  <text x="570" y="588" class="gd-lbl" text-anchor="end">peso</text>
  <text x="88" y="52" class="gd-lbl">errore</text>
  <polyline points="100,90.0 110,123.2 120,154.9 130,185.1 140,213.9 150,241.1 160,266.9 170,291.3 180,314.1 190,335.5 200,355.4 210,373.8 220,390.8 230,406.3 240,420.3 250,432.8 260,443.9 270,453.5 280,461.6 290,468.2 300,473.4 310,477.1 320,479.3 330,480.0 340,479.3 350,477.1 360,473.4 370,468.2 380,461.6 390,453.5 400,443.9 410,432.8 420,420.3 430,406.3 440,390.8 450,373.8 460,355.4 470,335.5 480,314.1 490,291.3 500,266.9 510,241.1 520,213.9 530,185.1 540,154.9 550,123.2 560,90.0" class="gd-curve"/>
  <line x1="107" y1="140" x2="170" y2="305" class="gd-arrow" marker-end="url(#gd-m)"/>
  <line x1="184" y1="335" x2="227" y2="403" class="gd-arrow" marker-end="url(#gd-m)"/>
  <line x1="249" y1="428" x2="282" y2="452" class="gd-arrow" marker-end="url(#gd-m)"/>
  <circle cx="115" cy="139.2" r="11" class="gd-dot"/>
  <circle cx="190" cy="335.5" r="11" class="gd-dot"/>
  <circle cx="250" cy="432.8" r="11" class="gd-dot"/>
  <circle cx="310" cy="477.1" r="11" class="gd-dot"/>
  <text x="350" y="522" class="gd-lbl gd-min" text-anchor="middle">minimo</text>
</svg>

<p class="gd-note">Calcolo dell’errore minimo:<br><i>gradient descent</i></p>

</div>
</div>

<p class="below">Ogni collegamento ha un peso: un numero. Imparare vuol dire trovare i pesi giusti.</p>

<!-- tags: all -->

---

## Il token successivo

<p class="rm-q">Non risponde: riparte dal prompt e aggiunge un token.</p>

<svg class="nx-svg" viewBox="0 0 975 315" role="img" aria-label="Il prompt in token blu e la risposta scritta fin lì in token arancioni, in orizzontale, ognuno con il suo vettore sotto, dentro il rettangolo dell'attenzione; un arco parte dal primo token e arriva al token nuovo, «test». Una graffa blu sopra i token blu dice «il tuo prompt», una arancione sopra quelli arancioni «la risposta fin qui».">
  <defs><marker id="nx-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill"/></marker><marker id="nx-mp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-p"/></marker><marker id="nx-mr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-a"/></marker><marker id="nx-ma" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-a"/></marker></defs>
  <rect x="20" y="20" width="815" height="287" rx="16" class="nx-box"/>
  <text x="36" y="48" class="nx-h">attenzione</text>
  <path d="M50.0 112 Q50.0 102 60.0 102 H321.0 Q331.0 102 331.0 92 Q331.0 102 341.0 102 H602.0 Q612.0 102 612.0 112" class="nx-br p"/>
  <text x="331.0" y="84" class="nx-bl p">il tuo prompt</text>
  <path d="M630.0 112 Q630.0 102 640.0 102 H707.5 Q717.5 102 717.5 92 Q717.5 102 727.5 102 H795.0 Q805.0 102 805.0 112" class="nx-br r"/>
  <text x="717.5" y="84" class="nx-bl r">la risposta fin qui</text>
  <g transform="translate(0 55)">
  <rect x="50" y="70" width="83" height="40" rx="8" class="nx-chip p"/>
  <text x="91.5" y="97" class="nx-tok">Prima</text>
  <rect x="84.0" y="120" width="15" height="15" class="nx-v p" style="opacity:0.33"/>
  <rect x="84.0" y="138" width="15" height="15" class="nx-v p" style="opacity:0.56"/>
  <rect x="84.0" y="156" width="15" height="15" class="nx-v p" style="opacity:0.43"/>
  <rect x="84.0" y="174" width="15" height="15" class="nx-v p" style="opacity:0.6"/>
  <path d="M105.0 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="140" y="70" width="57" height="40" rx="8" class="nx-chip p"/>
  <text x="168.5" y="97" class="nx-tok">del</text>
  <rect x="161.0" y="120" width="15" height="15" class="nx-v p" style="opacity:0.62"/>
  <rect x="161.0" y="138" width="15" height="15" class="nx-v p" style="opacity:0.2"/>
  <rect x="161.0" y="156" width="15" height="15" class="nx-v p" style="opacity:0.16"/>
  <rect x="161.0" y="174" width="15" height="15" class="nx-v p" style="opacity:0.78"/>
  <path d="M182.0 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="204" y="70" width="96" height="40" rx="8" class="nx-chip p"/>
  <text x="252.0" y="97" class="nx-tok">commit</text>
  <rect x="244.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.34"/>
  <rect x="244.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.33"/>
  <rect x="244.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.9"/>
  <rect x="244.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.5"/>
  <path d="M265.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="307" y="70" width="44" height="40" rx="8" class="nx-chip p"/>
  <text x="329.0" y="97" class="nx-tok">es</text>
  <rect x="321.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.78"/>
  <rect x="321.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.51"/>
  <rect x="321.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.63"/>
  <rect x="321.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.26"/>
  <path d="M342.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="358" y="70" width="44" height="40" rx="8" class="nx-chip p"/>
  <text x="380.0" y="97" class="nx-tok">eg</text>
  <rect x="372.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.63"/>
  <rect x="372.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.8"/>
  <rect x="372.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.54"/>
  <rect x="372.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.71"/>
  <path d="M393.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="409" y="70" width="44" height="40" rx="8" class="nx-chip p"/>
  <text x="431.0" y="97" class="nx-tok">ui</text>
  <rect x="423.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.65"/>
  <rect x="423.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.2"/>
  <rect x="423.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.72"/>
  <rect x="423.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.59"/>
  <path d="M444.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="460" y="70" width="34" height="40" rx="8" class="nx-chip p"/>
  <text x="477.0" y="97" class="nx-tok">i</text>
  <rect x="469.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.38"/>
  <rect x="469.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.17"/>
  <rect x="469.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.8"/>
  <rect x="469.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.5"/>
  <path d="M490.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="501" y="70" width="70" height="40" rx="8" class="nx-chip p"/>
  <text x="536.0" y="97" class="nx-tok">test</text>
  <rect x="528.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.69"/>
  <rect x="528.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.81"/>
  <rect x="528.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.69"/>
  <rect x="528.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.84"/>
  <path d="M549.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="578" y="70" width="34" height="40" rx="8" class="nx-chip p"/>
  <text x="595.0" y="97" class="nx-tok">.</text>
  <rect x="587.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.45"/>
  <rect x="587.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.75"/>
  <rect x="587.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.48"/>
  <rect x="587.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.85"/>
  <path d="M608.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="630" y="70" width="44" height="40" rx="8" class="nx-chip r"/>
  <text x="652.0" y="97" class="nx-tok">Ok</text>
  <rect x="644.5" y="120" width="15" height="15" class="nx-v r" style="opacity:0.81"/>
  <rect x="644.5" y="138" width="15" height="15" class="nx-v r" style="opacity:0.22"/>
  <rect x="644.5" y="156" width="15" height="15" class="nx-v r" style="opacity:0.25"/>
  <rect x="644.5" y="174" width="15" height="15" class="nx-v r" style="opacity:0.31"/>
  <path d="M665.5 120 V189" class="nx-vec r" marker-end="url(#nx-mr)"/>
  <rect x="681" y="70" width="34" height="40" rx="8" class="nx-chip r"/>
  <text x="698.0" y="97" class="nx-tok">,</text>
  <rect x="690.5" y="120" width="15" height="15" class="nx-v r" style="opacity:0.87"/>
  <rect x="690.5" y="138" width="15" height="15" class="nx-v r" style="opacity:0.48"/>
  <rect x="690.5" y="156" width="15" height="15" class="nx-v r" style="opacity:0.62"/>
  <rect x="690.5" y="174" width="15" height="15" class="nx-v r" style="opacity:0.38"/>
  <path d="M711.5 120 V189" class="nx-vec r" marker-end="url(#nx-mr)"/>
  <rect x="722" y="70" width="83" height="40" rx="8" class="nx-chip r"/>
  <text x="763.5" y="97" class="nx-tok">quali</text>
  <rect x="756.0" y="120" width="15" height="15" class="nx-v r" style="opacity:0.53"/>
  <rect x="756.0" y="138" width="15" height="15" class="nx-v r" style="opacity:0.44"/>
  <rect x="756.0" y="156" width="15" height="15" class="nx-v r" style="opacity:0.41"/>
  <rect x="756.0" y="174" width="15" height="15" class="nx-v r" style="opacity:0.59"/>
  <path d="M777.0 120 V189" class="nx-vec r" marker-end="url(#nx-mr)"/>
  <path d="M91.5 196 V210 Q91.5 222 103.5 222 H908.0 Q920.0 222 920.0 210 V118" class="nx-arc" marker-end="url(#nx-ma)"/>
  <text x="109.5" y="214" class="nx-s">dal primo token</text>
  <rect x="885" y="70" width="70" height="40" rx="8" class="nx-chip out"/>
  <text x="920.0" y="97" class="nx-tok out">test</text>
  <path d="M841 90.0 H877" class="nx-arr" marker-end="url(#nx-m)"/>
  </g>
</svg>

<p class="ml-loop">↺ «test» si aggiunge alla risposta, e si ricomincia</p>

<!-- tags: all -->

---

## Fine tuning

<p class="rm-q ok">La fine del prompt</p>

<svg class="fp-svg fp-wide" viewBox="0 0 1242 274" role="img" aria-label="Due righe. Il modello addestrato, dopo il prompt «Prima del commit esegui i test.», continua il testo: «Prima del push …». Dopo il fine tuning, il prompt finisce con il token speciale &lt;|endofprompt|&gt;, il modello risponde «Ok, quali … ?» e si ferma con &lt;|endoftext|&gt;">
  <defs><marker id="fp-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill"/></marker></defs>
  <text x="30" y="36" class="fp-h">modello addestrato</text>
  <rect x="30" y="50" width="76" height="56" rx="8" class="nx-chip p"/>
  <text x="68.0" y="85" class="nx-tok p">Prima</text>
  <rect x="112" y="50" width="52" height="56" rx="8" class="nx-chip p"/>
  <text x="138.0" y="85" class="nx-tok p">del</text>
  <rect x="170" y="50" width="88" height="56" rx="8" class="nx-chip p"/>
  <text x="214.0" y="85" class="nx-tok p">commit</text>
  <rect x="264" y="50" width="40" height="56" rx="8" class="nx-chip p"/>
  <text x="284.0" y="85" class="nx-tok p">es</text>
  <rect x="310" y="50" width="40" height="56" rx="8" class="nx-chip p"/>
  <text x="330.0" y="85" class="nx-tok p">eg</text>
  <rect x="356" y="50" width="40" height="56" rx="8" class="nx-chip p"/>
  <text x="376.0" y="85" class="nx-tok p">ui</text>
  <rect x="402" y="50" width="30" height="56" rx="8" class="nx-chip p"/>
  <text x="417.0" y="85" class="nx-tok p">i</text>
  <rect x="438" y="50" width="64" height="56" rx="8" class="nx-chip p"/>
  <text x="470.0" y="85" class="nx-tok p">test</text>
  <rect x="508" y="50" width="30" height="56" rx="8" class="nx-chip p"/>
  <text x="523.0" y="85" class="nx-tok p">.</text>
  <path d="M550 78 H590" class="nx-arr" marker-end="url(#fp-m)"/>
  <rect x="602" y="50" width="76" height="56" rx="8" class="nx-chip base"/>
  <text x="640.0" y="85" class="nx-tok base">Prima</text>
  <rect x="684" y="50" width="52" height="56" rx="8" class="nx-chip base"/>
  <text x="710.0" y="85" class="nx-tok base">del</text>
  <rect x="742" y="50" width="64" height="56" rx="8" class="nx-chip base"/>
  <text x="774.0" y="85" class="nx-tok base">push</text>
  <rect x="812" y="50" width="30" height="56" rx="8" class="nx-chip base"/>
  <text x="827.0" y="85" class="nx-tok base">…</text>
  <text x="602" y="36" class="fp-n">continua il testo</text>
  <text x="30" y="174" class="fp-h">dopo il fine tuning</text>
  <rect x="30" y="188" width="76" height="56" rx="8" class="nx-chip p"/>
  <text x="68.0" y="223" class="nx-tok p">Prima</text>
  <rect x="112" y="188" width="52" height="56" rx="8" class="nx-chip p"/>
  <text x="138.0" y="223" class="nx-tok p">del</text>
  <rect x="170" y="188" width="88" height="56" rx="8" class="nx-chip p"/>
  <text x="214.0" y="223" class="nx-tok p">commit</text>
  <rect x="264" y="188" width="40" height="56" rx="8" class="nx-chip p"/>
  <text x="284.0" y="223" class="nx-tok p">es</text>
  <rect x="310" y="188" width="40" height="56" rx="8" class="nx-chip p"/>
  <text x="330.0" y="223" class="nx-tok p">eg</text>
  <rect x="356" y="188" width="40" height="56" rx="8" class="nx-chip p"/>
  <text x="376.0" y="223" class="nx-tok p">ui</text>
  <rect x="402" y="188" width="30" height="56" rx="8" class="nx-chip p"/>
  <text x="417.0" y="223" class="nx-tok p">i</text>
  <rect x="438" y="188" width="64" height="56" rx="8" class="nx-chip p"/>
  <text x="470.0" y="223" class="nx-tok p">test</text>
  <rect x="508" y="188" width="30" height="56" rx="8" class="nx-chip p"/>
  <text x="523.0" y="223" class="nx-tok p">.</text>
  <rect x="544" y="188" width="196" height="56" rx="8" class="nx-chip sp-p"/>
  <text x="642.0" y="223" class="nx-tok sp-p">&lt;|endofprompt|&gt;</text>
  <text x="642.0" y="264" class="fp-id">200018</text>
  <path d="M752 216 H792" class="nx-arr" marker-end="url(#fp-m)"/>
  <rect x="804" y="188" width="40" height="56" rx="8" class="nx-chip r"/>
  <text x="824.0" y="223" class="nx-tok r">Ok</text>
  <rect x="850" y="188" width="30" height="56" rx="8" class="nx-chip r"/>
  <text x="865.0" y="223" class="nx-tok r">,</text>
  <rect x="886" y="188" width="76" height="56" rx="8" class="nx-chip r"/>
  <text x="924.0" y="223" class="nx-tok r">quali</text>
  <rect x="968" y="188" width="30" height="56" rx="8" class="nx-chip r"/>
  <text x="983.0" y="223" class="nx-tok r">…</text>
  <rect x="1004" y="188" width="30" height="56" rx="8" class="nx-chip r"/>
  <text x="1019.0" y="223" class="nx-tok r">?</text>
  <rect x="1040" y="188" width="172" height="56" rx="8" class="nx-chip sp-r"/>
  <text x="1126.0" y="223" class="nx-tok sp-r">&lt;|endoftext|&gt;</text>
  <text x="1126.0" y="264" class="fp-id">199999</text>
  <text x="804" y="174" class="fp-n">e si ferma</text>
</svg>

<!-- tags: all -->

---

<!-- .slide: class="no-decor-bottom" -->

## Fine tuning

<p class="rm-q ok">Fermarsi per uno strumento</p>

<svg class="fp-svg fp-wide" viewBox="0 0 1308 438" role="img" aria-label="Tre righe. Il modello, dopo il prompt «Prima del commit esegui i test.», scrive la chiamata «Bash: make test» e si ferma. Il programma esegue make test e restituisce «32 passed», che torna al modello. Il modello, con prompt, chiamata e risultato nel contesto, risponde «I test passano.» e si ferma">
  <defs><marker id="tc-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill"/></marker><marker id="tc-mb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-p"/></marker></defs>
  <text x="30" y="36" class="fp-h">il modello</text>
  <rect x="30" y="50" width="427" height="56" rx="8" class="nx-chip p"/>
  <text x="243.5" y="85" class="nx-tok">Prima del commit esegui i test.</text>
  <path d="M469 78 H509" class="nx-arr" marker-end="url(#tc-m)"/>
  <rect x="521" y="50" width="219" height="56" rx="8" class="nx-chip r"/>
  <text x="630.5" y="85" class="nx-tok">Bash: make test</text>
  <text x="754" y="85" class="fp-n">chiede lo strumento e si ferma</text>
  <text x="521" y="184" class="fp-h det">il programma</text>
  <rect x="521" y="198" width="141" height="56" rx="8" class="nx-chip p"/>
  <text x="591.5" y="233" class="nx-tok">make test</text>
  <path d="M674 226 H714" class="nx-arr" marker-end="url(#tc-m)"/>
  <rect x="726" y="198" width="141" height="56" rx="8" class="nx-chip p"/>
  <text x="796.5" y="233" class="nx-tok">32 passed</text>
  <text x="881" y="233" class="fp-n">esegue e restituisce il risultato</text>
  <path d="M541 110 V164" class="nx-arr" marker-end="url(#tc-m)"/>
  <path d="M796.5 258 V312 H758.5 V366" class="tc-back" marker-end="url(#tc-mb)"/>
  <text x="810.5" y="300" class="tc-back-l">torna al modello</text>
  <text x="30" y="358" class="fp-h">il modello, con il risultato nel contesto</text>
  <rect x="30" y="372" width="427" height="56" rx="8" class="nx-chip p"/>
  <text x="243.5" y="407" class="nx-tok">Prima del commit esegui i test.</text>
  <rect x="463" y="372" width="219" height="56" rx="8" class="nx-chip r"/>
  <text x="572.5" y="407" class="nx-tok">Bash: make test</text>
  <rect x="688" y="372" width="141" height="56" rx="8" class="nx-chip p"/>
  <text x="758.5" y="407" class="nx-tok">32 passed</text>
  <path d="M841 400 H881" class="nx-arr" marker-end="url(#tc-m)"/>
  <rect x="893" y="372" width="219" height="56" rx="8" class="nx-chip r"/>
  <text x="1002.5" y="407" class="nx-tok">I test passano.</text>
  <text x="1126" y="407" class="fp-n">risponde e si ferma</text>
</svg>

<!-- tags: all -->

---

## Che cos'è Claude Code?

<div class="cli-frame">
  <div class="cli-title">CLI · claude (di default)</div>
  <div class="agent">
    <div class="agent-io">Prompt</div>
    <div class="agent-arrow">→</div>
    <div class="agent-core">
      <div class="agent-title">Agente</div>
      <div class="agent-inner">
        <div class="agent-box focus llm">
          <div class="llm-title">Claude · un LLM</div>
          <div class="llm-step">Contesto<br><span class="muted">prompt, ragionamento, risultati</span></div>
          <div class="llm-down">↓</div>
          <div class="llm-step">Transformer<br><span class="muted">attention + strati</span></div>
          <div class="llm-down">↓</div>
          <div class="llm-step">Prossimo token</div>
          <div class="llm-back">↺ e torna nel contesto</div>
        </div>
        <div class="agent-loop">⇄</div>
        <div class="agent-box tools">
          <div class="tools-title">Strumenti</div>
          <div class="tool-chip">default<br><span class="muted">Read · Edit · Bash</span></div>
          <div class="tool-chip built">custom<br><span class="muted">CLI · MCP</span></div>
        </div>
      </div>
    </div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out">Output<br><span class="muted">codice,<br>infrastruttura</span></div>
  </div>
</div>

<!-- tags: all -->

---

## Senza agency

<p class="rm-q">Da solo, il modello genera testo: non ha agency.</p>

<svg class="fp-svg fp-wide ag-svg" viewBox="0 0 1160 250" role="img" aria-label="Due righe. «2 + 2 = ?» entra nell’LLM, che risponde 4: giusto, l’ha visto infinite volte nell’addestramento. «48731 × 9267 = ?» entra nell’LLM, che risponde 451.583.977: sbagliato, non l’ha mai visto e lo stima">
  <defs>
    <marker id="ag0-mu" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f u"/></marker>
    <marker id="ag0-ma" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f a"/></marker>
  </defs>
  <rect x="30" y="20" width="270" height="80" rx="14" class="ag-box u"/>
  <text x="165" y="66" class="ag-m big">2 + 2 = ?</text>
  <path d="M308 60 H370" class="ag-a u" marker-end="url(#ag0-mu)"/>
  <rect x="380" y="20" width="150" height="80" rx="14" class="ag-box a"/>
  <text x="455" y="69" class="ag-t a">LLM</text>
  <path d="M538 60 H600" class="ag-a a" marker-end="url(#ag0-ma)"/>
  <rect x="610" y="20" width="200" height="80" rx="14" class="ag-box a"/>
  <text x="710" y="66" class="ag-m big">4</text>
  <text x="835" y="54" class="ag-v ok">✓ giusto</text>
  <text x="835" y="82" class="ag-n">visto infinite volte nell’addestramento</text>
  <rect x="30" y="150" width="270" height="80" rx="14" class="ag-box u"/>
  <text x="165" y="196" class="ag-m big">48731 × 9267 = ?</text>
  <path d="M308 190 H370" class="ag-a u" marker-end="url(#ag0-mu)"/>
  <rect x="380" y="150" width="150" height="80" rx="14" class="ag-box a"/>
  <text x="455" y="199" class="ag-t a">LLM</text>
  <path d="M538 190 H600" class="ag-a a" marker-end="url(#ag0-ma)"/>
  <rect x="610" y="150" width="200" height="80" rx="14" class="ag-box a"/>
  <text x="710" y="196" class="ag-m big">451.583.977</text>
  <text x="835" y="184" class="ag-v ko">✗ sbagliato</text>
  <text x="835" y="212" class="ag-n">mai visto: lo stima</text>
</svg>

<p class="below muted">esempio indicativo</p>

<!-- tags: all -->

---

## Con agency

<p class="rm-q">L’agente interpreta, delega il calcolo e riconsegna il risultato.</p>

<svg class="fp-svg fp-wide ag-svg" viewBox="0 0 1160 300" role="img" aria-label="Un ciclo. L’utente chiede all’agente «48731 × 9267 = ?». L’agente (LLM) capisce l’intento e decide di delegare il calcolo a uno script: chiama calc(48731*9267). Lo script, deterministico (o un sub-agent), restituisce 451590177, che torna all’agente e non all’utente. L’agente scrive l’output finale 451.590.177 per l’utente">
  <defs>
    <marker id="ag-mu" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f u"/></marker>
    <marker id="ag-ma" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f a"/></marker>
    <marker id="ag-md" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f d"/></marker>
    <marker id="ag-mo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f o"/></marker>
  </defs>
  <rect x="30" y="70" width="150" height="210" rx="16" class="ag-box u"/>
  <image href="img/utente.jpg" x="36" y="80" width="138" height="150" preserveAspectRatio="xMidYMid meet" class="ag-img"/>
  <text x="105" y="262" class="ag-t u">utente</text>
  <rect x="360" y="70" width="440" height="210" rx="18" class="ag-box a w"/>
  <text x="580" y="115" class="ag-t a">Agente · LLM</text>
  <circle cx="404" cy="173" r="16" class="ag-n1"/><text x="404" y="180" class="ag-nt">1</text>
  <text x="432" y="180" class="ag-s"><tspan class="ag-v">capisce</tspan><tspan dx="12">l’intento</tspan></text>
  <circle cx="404" cy="228" r="16" class="ag-n2"/><text x="404" y="235" class="ag-nt">2</text>
  <text x="432" y="235" class="ag-s"><tspan class="ag-v dec">decide</tspan><tspan dx="12">di delegare a uno script</tspan></text>
  <rect x="980" y="70" width="150" height="210" rx="16" class="ag-box d"/>
  <text x="1055" y="130" class="ag-t d">script</text>
  <text x="1055" y="175" class="ag-m d">calc()</text>
  <text x="1055" y="220" class="ag-c d">deterministico</text>
  <text x="1055" y="245" class="ag-c d">(o sub-agent)</text>
  <text x="270" y="106" class="ag-m">48731 × 9267 = ?</text>
  <path d="M186 120 H350" class="ag-a u" marker-end="url(#ag-mu)"/>
  <text x="270" y="148" class="ag-c u">prompt</text>
  <text x="890" y="106" class="ag-m a">calc(48731*9267)</text>
  <path d="M806 120 H970" class="ag-a a" marker-end="url(#ag-ma)"/>
  <text x="890" y="148" class="ag-c a">decisione</text>
  <text x="890" y="216" class="ag-m d">451590177</text>
  <path d="M974 230 H810" class="ag-a d" marker-end="url(#ag-md)"/>
  <text x="890" y="258" class="ag-c d">torna all’agente</text>
  <text x="270" y="216" class="ag-m o">451.590.177</text>
  <path d="M354 230 H190" class="ag-a o" marker-end="url(#ag-mo)"/>
  <text x="270" y="258" class="ag-c o">output finale</text>
</svg>

<!-- tags: all -->

---

<p class="def-lead">Un <b>agente</b> è un sistema software.</p>

<div class="cols def3">
<div class="def-card sto"><span class="tag sto">LLM</span><svg class="def-ico sto" viewBox="0 0 56 56" aria-hidden="true"><path d="M10 16 L28 10 M10 16 L28 28 M10 40 L28 28 M10 40 L28 46 M28 10 L46 28 M28 28 L46 28 M28 46 L46 28"/><circle cx="10" cy="16" r="4.5"/><circle cx="10" cy="40" r="4.5"/><circle cx="28" cy="10" r="4.5"/><circle cx="28" cy="28" r="4.5"/><circle cx="28" cy="46" r="4.5"/><circle cx="46" cy="28" r="4.5"/></svg><p>un transformer autoregressivo, con pesi fissi, che genera un token alla volta condizionato dal <b>contesto</b></p></div>
<div class="def-plus">+</div>
<div class="def-card loop"><span class="tag loop">Ciclo di controllo</span><svg class="def-ico loop" viewBox="0 0 56 56" aria-hidden="true"><path d="M28 10 A18 18 0 1 1 12.4 19"/><polygon class="head" points="15.9,12.9 16.6,23.7 6.2,17.7"/></svg><p>deterministico: passa agli strumenti le chiamate del modello e ne accoda il risultato al contesto, finché il modello non risponde</p></div>
<div class="def-plus">+</div>
<div class="def-card det"><span class="tag det">Strumenti</span><svg class="def-ico det" viewBox="0 0 56 56" aria-hidden="true"><path d="M39 8 A11 11 0 0 0 27 22 L9 40 A5 5 0 0 0 16 47 L34 29 A11 11 0 0 0 48 17 L41 24 L34 22 L32 15 Z"/></svg><p>funzioni deterministiche con nome e parametri dichiarati</p></div>
</div>

<!-- tags: all -->

---

## Le parti di un agente

<p class="rm-q">Agente = Contesto + Modello + Controllo + Azioni + Stato</p>

<svg class="pt-svg" viewBox="0 0 1200 444" role="img" aria-label="Una catena: il contesto entra nel modello, che decide; il controllo stabilisce se può farlo e quando fermarsi; le azioni vengono eseguite e il risultato torna nel contesto. Sotto, lo stato, che resta tra un passo e l’altro">
  <defs>
    <marker id="pt-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill"/></marker>
    <marker id="pt-mb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-p"/></marker>
    <linearGradient id="pt-both"><stop offset="50%" class="pt-g1"/><stop offset="50%" class="pt-g2"/></linearGradient>
  </defs>
  <rect x="20" y="20" width="250" height="214" rx="16" class="pt-box sto"/>
  <rect x="75" y="36" width="140" height="38" rx="19" class="pt-tag sto"/>
  <text x="145" y="62" class="pt-tag-t">Contesto</text>
  <text x="145" y="110" class="pt-d">ciò che il modello</text>
  <text x="145" y="142" class="pt-d">vede ora</text>
  <text x="145" y="178" class="pt-e">prompt, <tspan class="pt-code">CLAUDE.md</tspan></text>
  <path d="M40 196 H250" class="pt-sep"/>
  <text x="145" y="224" class="pt-res">risultati</text>
  <rect x="330" y="20" width="200" height="214" rx="16" class="pt-box sto"/>
  <rect x="366.5" y="36" width="127" height="38" rx="19" class="pt-tag sto"/>
  <text x="430" y="62" class="pt-tag-t">Modello</text>
  <text x="430" y="110" class="pt-d">decide</text>
  <text x="430" y="196" class="pt-e">Claude</text>
  <rect x="610" y="20" width="250" height="214" rx="16" class="pt-box ctl"/>
  <rect x="658.5" y="36" width="153" height="38" rx="19" class="pt-tag ctl"/>
  <text x="735" y="62" class="pt-tag-t">Controllo</text>
  <text x="735" y="110" class="pt-d">può farlo?</text>
  <text x="735" y="142" class="pt-d">quando si ferma?</text>
  <text x="735" y="196" class="pt-e">permessi, hook</text>
  <rect x="940" y="20" width="240" height="214" rx="16" class="pt-box det"/>
  <rect x="1003" y="36" width="114" height="38" rx="19" class="pt-tag det"/>
  <text x="1060" y="62" class="pt-tag-t">Azioni</text>
  <text x="1060" y="110" class="pt-d">ciò che il sistema</text>
  <text x="1060" y="142" class="pt-d">può fare</text>
  <text x="1060" y="183" class="pt-e">Read · Edit · Bash</text>
  <path d="M278 115 H322" class="nx-arr" marker-end="url(#pt-m)"/>
  <path d="M538 115 H602" class="nx-arr" marker-end="url(#pt-m)"/>
  <path d="M868 115 H932" class="nx-arr" marker-end="url(#pt-m)"/>
  <text x="1052" y="209" class="pt-e" text-anchor="end" style="text-anchor:end">MCP ·</text>
  <rect x="1060" y="188" width="70" height="28" rx="14" fill="url(#pt-both)"/>
  <text x="1095" y="208" class="pt-skill">skill</text>
  <path d="M1060 238 V286 H145 V242" class="tc-back" marker-end="url(#pt-mb)"/>
  <text x="602.5" y="276" class="tc-back-l pt-c">il risultato torna nel contesto</text>
  <rect x="20" y="324" width="1160" height="100" rx="16" class="pt-box det"/>
  <rect x="549.5" y="340" width="101" height="38" rx="19" class="pt-tag det"/>
  <text x="600" y="366" class="pt-tag-t">Stato</text>
  <text x="600" y="408" class="pt-d">ciò che resta tra un passo e l’altro: la conversazione, <tspan class="pt-cmd">--continue</tspan></text>
</svg>

<!-- tags: all -->

---

<div class="pio">
<img src="img/pioniere.jpg" alt="Uno scienziato degli anni ’50, in giacca e cravatta, spiega qualcosa indicando un grande calcolatore a valvole">
<div class="pio-say">Lo stesso <b>modello</b>, con <b>contesto</b>, <b>controllo</b> e <b>azioni</b> diverse, è un <b>agente diverso</b>.</div>
</div>

<!-- tags: all -->

---

# 2. Come funziona

<span class="muted">Il modello, il contesto, gli strumenti</span>

<div class="path">
  <div><b>1</b>Che cos'è<span class="rng">4-37</span></div>
  <div class="here"><b>2</b>Come funziona<span class="rng">38-75</span></div>
  <div><b>3</b>Governance<span class="rng">76-150</span></div>
  <div><b>4</b>Le trappole<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

## Che cos'è un LLM

Un modello che prevede la parola successiva.

Tutto qui.

<!-- tags: all -->

---

## Token: i pezzi del testo

Il modello non vede parole ma token.

`Il` · `gatto` · `dorm` · `e` · `sul` · `div` · `ano`

In media un token è circa ¾ di parola.

<!-- tags: all -->

---

## Perché token e non parole?

<span class="muted">Un problema classico di NLP (Natural Language Processing)</span>

<div class="tok">
  <div class="tok-row bad">
    <div class="tok-label">Parole intere</div>
    <div class="tok-chips"><span>smartworkando</span></div>
    <div class="tok-note">✗ mai vista: sconosciuta</div>
  </div>
  <div class="tok-row bad">
    <div class="tok-label">Caratteri</div>
    <div class="tok-chips small"><span>s</span><span>m</span><span>a</span><span>r</span><span>t</span><span>w</span><span>o</span><span>r</span><span>k</span><span>a</span><span>n</span><span>d</span><span>o</span></div>
    <div class="tok-note">✗ 13 pezzi senza significato</div>
  </div>
  <div class="tok-row good">
    <div class="tok-label">Token</div>
    <div class="tok-chips"><span>smart</span><span>work</span><span>ando</span></div>
    <div class="tok-note">✓ 3 pezzi noti</div>
  </div>
</div>

<span class="muted">Esempio indicativo. Tecnica più diffusa: BPE (Byte Pair Encoding).</span>

<!-- tags: all -->

---

## Tokenizer e training: un legame stretto

<div class="pipe">
  <div class="pipe-step">Tanti testi<br><span class="muted">di esempio</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Vocabolario fisso<div class="tok-chips"><span>the</span><span>ing</span><span>gatto</span><span>ando</span><span>…</span></div></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Training<br><span class="muted">del modello</span></div>
</div>

<div class="card solo">
  <div class="card-title">Ogni modello ha il suo <span class="muted">· esempi indicativi</span></div>
  <div class="tok-pair"><span class="tok-who">Modello A</span><div class="tok-chips"><span>get</span><span>User</span><span>ById</span></div><b>3</b></div>
  <div class="tok-pair"><span class="tok-who">Modello B</span><div class="tok-chips"><span>get</span><span>Us</span><span>er</span><span>By</span><span>Id</span></div><b>5</b></div>
  <div class="card-title sep">L'inglese costa meno</div>
  <div class="tok-pair"><span class="tok-who">Prompt EN</span><div class="tok-chips"><span>Fix</span><span>the</span><span>login</span><span>bug</span></div><b>4</b></div>
  <div class="tok-pair"><span class="tok-who">Prompt IT</span><div class="tok-chips"><span>Cor</span><span>reggi</span><span>il</span><span>bug</span><span>del</span><span>login</span></div><b>6</b></div>
</div>

<p class="below">Cambiare tokenizer = riaddestrare il modello.</p>

<!-- tags: all -->

---

## E il cinese? Niente spazi, niente lettere

<div class="card solo">
  <div class="card-title">Dove finisce una parola? <span class="muted">· esempi indicativi</span></div>
  <div class="tok-pair"><span class="tok-who">Italiano</span><div class="tok-chips"><span>Il</span><span>gatto</span><span>dorme</span></div><b>3</b></div>
  <div class="tok-pair"><span class="tok-who">Cinese</span><div class="tok-chips"><span>猫</span><span>在</span><span>睡觉</span></div><b>3</b></div>
  <div class="card-title sep">Lo stesso prompt</div>
  <div class="tok-pair"><span class="tok-who">Prompt EN</span><div class="tok-chips"><span>Fix</span><span>the</span><span>login</span><span>bug</span></div><b>4</b></div>
  <div class="tok-pair"><span class="tok-who">Prompt ZH</span><div class="tok-chips"><span>修复</span><span>登录</span><span>错误</span></div><b>3</b></div>
  <div class="card-title sep">Carattere raro: si scende ai byte</div>
  <div class="tok-pair"><span class="tok-who">鱻</span><div class="tok-chips small"><span>E9</span><span>B1</span><span>BB</span></div><b>3</b></div>
</div>

<p class="below">Il training è identico: statistiche sui pezzi più frequenti. Cambia solo da dove si parte: byte, non lettere.</p>

<!-- tags: all -->

---

## Prevedere il token successivo

*Il gatto dorme sul …*

| | |
|---|---|
| divano | 41% |
| letto | 23% |
| tetto | 12% |
| … | |

<!-- tags: all -->

---

## Generare = ripetere

```mermaid
flowchart LR
    T[Testo] --> P[Prevedi un token] --> E{Il più probabile è «fine»?}
    E -- no --> A[Aggiungilo al testo] --> T
    E -- sì --> F[Fine]
```

fino alla fine della risposta

<span class="muted">«Fine» è un token come gli altri: il modello l'ha imparato dai testi di esempio, che a un certo punto finiscono.</span>

<!-- tags: all -->

---

## Parametri

Miliardi di numeri: i pesi.

Come le sinapsi del cervello.

<!-- tags: all -->

---

## Le dimensioni

Cervello: circa 10<sup>15</sup> connessioni.

Grandi LLM: centinaia o migliaia di miliardi di parametri.

<!-- tags: all -->

---

## Come impara un LLM

Legge trilioni di token: quasi tutto internet.

Indovina la parola dopo, sbaglia, corregge i pesi.

<!-- tags: all -->

---

## Da modello ad assistente

<div class="pipe">
  <div class="pipe-step">Pre-training<br><span class="muted">leggere internet</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Fine-tuning<br><span class="muted">esempi di dialogo</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Feedback umano<br><span class="muted">risposte migliori</span></div>
</div>

<!-- tags: all -->

---

## Temperatura

*Dai un nome a una funzione che somma due numeri*

<div class="card solo">
  <div class="card-title">Tre esecuzioni, stesso prompt <span class="muted">· esempio indicativo</span></div>
  <div class="tok-pair"><span class="tok-who">Bassa</span><div class="tok-chips"><span>sum</span><span>sum</span><span>sum</span></div></div>
  <div class="tok-pair"><span class="tok-who">Alta</span><div class="tok-chips"><span>add</span><span>computeTotal</span><span>plusPair</span></div></div>
</div>

Bassa: sceglie sempre la parola più probabile.

Alta: osa di più, più creativa e più errori.

<p class="below">Un nome preso dalla fisica: freddo = ordinato e prevedibile, caldo = agitato e imprevedibile.<br>La sceglie chi chiama il modello (parametro API), non chi chatta. Nei modelli Claude attuali non è più regolabile.</p>

<!-- tags: all -->

---

## Temperatura ≠ effort

<div class="card solo">
  <div class="card-title">Temperatura: quanto osa <span class="muted">· esempio indicativo</span></div>
  <div class="tok-pair"><span class="tok-who">Prompt</span><div class="tok-chips"><span>sum</span><span>add</span><span>plusPair</span></div></div>
  <div class="card-title sep">Effort: quanto ragiona</div>
  <div class="tok-pair"><span class="tok-who">Basso</span><div class="tok-chips"><span>risponde</span></div></div>
  <div class="tok-pair"><span class="tok-who">Alto</span><div class="tok-chips"><span>ragiona</span><span>verifica</span><span>risponde</span></div></div>
</div>

<p class="below">Effort alto = più token e più tempo, non più fantasia. Su Claude l'effort si imposta (<code>output_config.effort</code>, da <code>low</code> a <code>max</code>). Per la maggior parte dei casi basta il default: su Opus 5.5 è <code>medium</code>. La temperatura no.</p>

<!-- tags: all -->

---

## Prima e dopo

<div class="cols">
<div><span class="tag">Prima</span><br>una parola alla volta,<br>in fila</div>
<div><span class="tag">Transformer</span><br>tutte le parole insieme,<br>in parallelo</div>
</div>

<!-- tags: all -->

---

## Embedding

Ogni token diventa una lista di numeri.

Parole simili → numeri vicini.

<!-- tags: all -->

---

## Attention

Ogni parola guarda tutte le altre

e decide quali sono importanti per lei.

<!-- tags: all -->

---

## Attention: un esempio

<div class="tok-chips center"><span>Il</span><span class="hl">gatto</span><span>non</span><span>salta</span><span>perché</span><span>è</span><span class="hl">stanco</span></div>

«stanco» si riferisce a «gatto».

<!-- tags: all -->

---

## Query, Key, Value

<div class="pipe">
  <div class="pipe-step">Query<br><span class="muted">cosa cerco?</span></div>
  <div class="pipe-step">Key<br><span class="muted">cosa offro?</span></div>
  <div class="pipe-step">Value<br><span class="muted">cosa passo?</span></div>
</div>

Come in biblioteca: domanda, etichetta, contenuto.

<!-- tags: all -->

---

## La matrice di attention

Si ricalcola a ogni domanda.

Dipende dal testo in ingresso.

<!-- tags: all -->

---

## Teste multiple

Tante attention in parallelo.

Ognuna si specializza: grammatica, posizione, riferimenti.

<!-- tags: all -->

---

## Strati

Decine di strati uno sopra l'altro.

Ogni strato raffina il significato.

<!-- tags: all -->

---

## Il transformer in una slide

<div class="pipe center small">
  <div class="pipe-step">Testo</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Token</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Embedding</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Attention<br><span class="muted">+ strati ×N</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Prossimo<br>token</div>
</div>

<!-- tags: all -->

---

## Ragionare è scrivere nel contesto

<div class="card solo">
  <div class="card-title">Tutto passa dal contesto <span class="muted">· esempio indicativo</span></div>
  <div class="tok-pair"><span class="tok-who">Domanda</span><div class="tok-chips"><span>perché fallisce il test?</span></div></div>
  <div class="tok-pair"><span class="tok-who">Ragiona</span><div class="tok-chips"><span>restituisce null</span><span>quindi…</span></div></div>
  <div class="tok-pair"><span class="tok-who">Risposta</span><div class="tok-chips"><span>manca un controllo</span></div></div>
</div>

Il ragionamento è testo come gli altri: ogni parola entra nel contesto e viene riletta per prevedere la successiva.

<p class="below">Più il modello ragiona, più contesto occupa.</p>

<!-- tags: all -->

---

## Finestra di contesto

La memoria di lavoro del modello.

<div class="ctx">
  <div class="ctx-outside">…</div>
  <div class="ctx-window">
    <div>istruzioni</div>
    <div>documenti</div>
    <div>conversazione</div>
    <div>risposta</div>
  </div>
</div>

Quello che non ci sta, il modello non lo vede.

<!-- tags: all -->

---

## Niente memoria tra conversazioni

Ogni chat riparte da zero.

Salvo strumenti che gli ridanno il contesto.

<span class="muted">Esempio: Claude Code carica `CLAUDE.md` all'inizio di ogni sessione.</span>

<!-- tags: all -->

---

## Il contesto costa

| | |
|---|---|
| 1.000 token | 1 milione di confronti |
| 10.000 token | 100 milioni |
| 100.000 token | 10 miliardi |

Raddoppi il testo, quadruplichi il lavoro.

<!-- tags: all -->

---

## Esempio

**"Quanti ordini aperti ci sono?"**

Pensa: serve una query sul DB

Agisce: `SELECT COUNT(*) …`

Osserva: 42

**"Ci sono 42 ordini aperti."**

<!-- tags: all -->

---

## Anatomia di un agente

```mermaid
flowchart LR
    U([Obiettivo]) --> M[LLM]
    M -- chiamata strumento --> T[Strumenti<br/>API · file · DB · ricerca]
    T -- risultato --> M
    M <--> C[Contesto<br/>finestra]
    M <--> Mem[(Memoria<br/>esterna)]
    M -- fatto --> A([Risposta / risultato])
```

<!-- tags: all -->

---

## Il ciclo: pensa, agisce, osserva

<div class="seq">
  <div class="seq-row"><span class="who">Il nostro codice</span><span class="arr">→</span><span class="who ai">Claude</span><span class="msg">obiettivo + definizione strumenti</span></div>
  <div class="seq-loop">
    <div class="seq-label">ciclo, finché Claude chiede strumenti (<code>stop_reason: tool_use</code>)</div>
    <div class="seq-row"><span class="who ai">Claude</span><span class="arr">→</span><span class="who">Il nostro codice</span><span class="msg"><code>tool_use</code> (nome, input)</span></div>
    <div class="seq-row"><span class="who">Il nostro codice</span><span class="arr">→</span><span class="who">Strumento</span><span class="msg">esegue</span></div>
    <div class="seq-row"><span class="who">Strumento</span><span class="arr">→</span><span class="who">Il nostro codice</span><span class="msg">risultato</span></div>
    <div class="seq-row"><span class="who">Il nostro codice</span><span class="arr">→</span><span class="who ai">Claude</span><span class="msg"><code>tool_result</code></span></div>
  </div>
  <div class="seq-row"><span class="who ai">Claude</span><span class="arr">→</span><span class="who">Il nostro codice</span><span class="msg">risposta finale</span></div>
</div>

<!-- tags: all -->

---

## L'LLM non esegue niente

Scrive quale strumento usare.

Il programma lo esegue e gli ridà il risultato.

<!-- tags: all -->

---

## Uno strumento è uno schema + una funzione

```python
@beta_tool
def aggregate_csv(name: str, group_by: str, value_column: str) -> str:
    """Somma una colonna numerica di un CSV, raggruppando per un'altra colonna.

    Args:
        name: nome del file CSV nella cartella di lavoro.
        group_by: colonna per cui raggruppare, es. regione.
        value_column: colonna numerica da sommare, es. ricavi_eur.
    """
    ...
```

Il modello vede solo **nome**, **descrizione** e **parametri**.<br>
<span class="muted">Scrivere buone descrizioni degli strumenti è il nuovo prompt engineering.</span>

<!-- tags: all -->

---

## Pattern di progettazione

<div class="cols">
<div>

**Workflow**
- Catena di prompt
- Instradamento (routing)
- Parallelizzazione
- Valutatore–ottimizzatore

</div>
<div>

**Agenti**
- ReAct: ragiona → agisce → osserva
- Pianificazione + esecuzione
- Orchestratore + sotto-agenti
- Persona nel ciclo (human in the loop)

</div>
</div>

<span class="muted">Si parte dalla soluzione più semplice: una chiamata → un workflow → un agente.</span>

<!-- tags: all -->

---

## Collegare gli strumenti: MCP

```mermaid
flowchart LR
    A[Agente / app AI] -- MCP --> S1[Server GitHub]
    A -- MCP --> S2[Server database]
    A -- MCP --> S3[Server API interne]
```

**MCP**: un'integrazione, ogni client.

<!-- tags: all -->

---

## Workflow o agente?

| | Workflow | Agente |
|---|---|---|
| Chi decide i passi? | Il nostro codice | Il modello |
| Strumenti | Sequenza fissa | Scelti al momento |
| Ciclo | Predefinito | Fino all'obiettivo |
| Ideale per | Processi ripetibili | Compiti aperti |

<!-- tags: all -->

---

## Quando costruire un agente?

- Il compito è **complesso** e difficile da specificare in anticipo?
- Il risultato **vale** il costo e il tempo in più?
- Il modello è **capace** di questo tipo di compito?
- Gli **errori si possono intercettare** e correggere?

<span class="muted">Se anche una sola risposta è "no": una singola chiamata o un workflow.</span>

<!-- tags: all -->

---

## Da dove iniziare

1. Scegliere un compito ripetitivo e con più passaggi
2. Esporre le API esistenti come strumenti (o server MCP)
3. All'inizio, una persona approva ogni azione
4. Misurare con un piccolo insieme di casi di prova, poi aumentare l'autonomia

<!-- tags: all -->

---

> "Tutti i modelli sono sbagliati, ma alcuni sono utili."

<span class="muted">— George E. P. Box</span>

<!-- tags: all -->

---

# 3. Governance

<div class="path">
  <div><b>1</b>Che cos'è<span class="rng">4-37</span></div>
  <div><b>2</b>Come funziona<span class="rng">38-75</span></div>
  <div class="here"><b>3</b>Governance<span class="rng">76-150</span></div>
  <div><b>4</b>Le trappole<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

<!-- .slide: class="example" -->

## Il genio della lampada

<div class="ex-corner meta"><span>Metafora</span></div>

<svg class="genio-svg" viewBox="0 0 1000 440" role="img" aria-label="Il genio che esce dalla lampada: la lampada è deterministica, il genio è il modello stocastico">
  <defs>
    <marker id="gh-b2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="gh-fill-b"/></marker>
    <marker id="gh-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="gh-fill-a"/></marker>
  </defs>
  <image href="img/lampada-genio.jpg" x="220" y="10" width="560" height="418" class="gh-img"/>
  <ellipse cx="506" cy="362" rx="125" ry="62" class="gh-ring-b"/>
  <ellipse cx="500" cy="125" rx="95" ry="115" class="gh-ring-a"/>
  <line x1="300" y1="392" x2="395" y2="392" class="gh-line-b" marker-end="url(#gh-b2)"/>
  <line x1="790" y1="125" x2="608" y2="125" class="gh-line-a" marker-end="url(#gh-a2)"/>
  <text x="10" y="310" class="gh-t gh-t-b">Jailing</text>
  <text x="10" y="346" class="gh-s">sostiene il genio (deterministico)</text>
  <text x="10" y="378" class="gh-s">CLI · script · permessi · hook</text>
  <text x="800" y="97" class="gh-t gh-t-a">Harness</text>
  <text x="800" y="133" class="gh-s">contiene il genio (stocastico)</text>
  <text x="800" y="165" class="gh-s">CLAUDE.md · regole · skill</text>
</svg>

<p class="below">Il jailing da solo non basta: bisogna lavorare anche sul genio per contenerlo.</p>

<!-- tags: all -->

---

<!-- .slide: class="example" -->

## Il genio della gabbia

<div class="ex-corner meta"><span>Metafora</span></div>

<svg class="genio-svg" viewBox="0 0 1000 440" role="img" aria-label="Il genio che esce dalla gabbia: la gabbia è deterministica, il genio è il modello stocastico">
  <defs>
    <marker id="gh-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="gh-fill-b"/></marker>
    <marker id="gh-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="gh-fill-a"/></marker>
  </defs>
  <image href="img/gabbia-genio.jpg" x="220" y="10" width="560" height="418" class="gh-img"/>
  <ellipse cx="499" cy="338" rx="72" ry="96" class="gh-ring-b"/>
  <ellipse cx="507" cy="125" rx="95" ry="112" class="gh-ring-a"/>
  <line x1="300" y1="392" x2="432" y2="392" class="gh-line-b" marker-end="url(#gh-b)"/>
  <line x1="790" y1="125" x2="608" y2="125" class="gh-line-a" marker-end="url(#gh-a)"/>
  <text x="10" y="310" class="gh-t gh-t-b">Jailing</text>
  <text x="10" y="346" class="gh-s">sostiene il genio (deterministico)</text>
  <text x="10" y="378" class="gh-s">CLI · script · permessi · hook</text>
  <text x="800" y="97" class="gh-t gh-t-a">Harness</text>
  <text x="800" y="133" class="gh-s">contiene il genio (stocastico)</text>
  <text x="800" y="165" class="gh-s">CLAUDE.md · regole · skill</text>
</svg>

<p class="below">Il jailing da solo non basta: bisogna lavorare anche sul genio per contenerlo.</p>

<!-- tags: all -->

---

## Agency, harness, jailing

<div class="agent-tools doc3 aj3">
<div><div class="aj-pic"><img src="img/agency.jpg" alt="Una mano preme un tasto di una piccola calcolatrice meccanica, da cui esce una striscia di carta"></div><span class="tag both">Agency</span><div class="dc-t">può agire?</div><div class="aj-d">la decisione del modello diventa un’azione e il risultato torna all’agente</div><div class="dc-ex">lo strumento <code>calc</code>: <code>451590177</code> torna all’agente</div></div>
<div><div class="aj-pic"><img src="img/harness.jpg" alt="Uno scalatore che traversa una parete di roccia, a braccia e gambe aperte, con imbragatura, corda e moschettoni"></div><span class="tag sto">Harness</span><div class="dc-t">come decide?</div><div class="aj-d">il testo che orienta le decisioni del modello</div><div class="dc-ex"><code>CLAUDE.md</code>: «per i calcoli usa sempre lo script»</div></div>
<div><div class="aj-pic"><img src="img/jailing.jpg" alt="Un cancello di ferro chiuso con catena e lucchetto; dietro, un filo di fumo si ferma sulle sbarre"></div><span class="tag det">Jailing</span><div class="dc-t">fino a dove?</div><div class="aj-d">i limiti deterministici: ciò che non può fare</div><div class="dc-ex">il permesso che nega <code>DROP TABLE</code></div></div>
</div>

<!-- tags: all -->

---

## DoC

Document as Code

<!-- tags: all -->

---

## Creare la documentazione dal codice

<div class="lg">
<div class="lg-wrap">
<svg class="lg-ring" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><ellipse cx="50" cy="50" rx="49" ry="49" vector-effect="non-scaling-stroke"/></svg>
<pre class="skill lg-tree"><code class="nohighlight" data-noescape>MyApp/
├── MyApp.sln
├── src/
│   ├── MyApp.Api/
│   │   ├── Controllers/
│   │   ├── Program.cs
│   │   └── MyApp.Api.csproj
│   └── MyApp.Core/
│       └── MyApp.Core.csproj
├── tests/
│   └── MyApp.Tests/
<span class="o">├── README.md      ← manca</span>
<span class="o">└── docs/          ← manca</span></code></pre>
</div>
<svg class="lg-arrow" viewBox="0 0 100 20" aria-hidden="true"><line x1="0" y1="10" x2="86" y2="10"/><path d="M100 10 L82 2 L82 18 z"/></svg>
<div class="lg-label"><b>Progetto leg<i class="ai">AI</i>cy</b><span>nato prima dell'AI</span></div>
</div>

<!-- tags: all -->

---

## Git flow

<svg class="gf-svg" viewBox="0 0 1000 400" role="img" aria-label="Git flow: main, release, develop e feature; il branch develop è evidenziato">
  <line x1="130" y1="60" x2="950" y2="60" class="gf-lane"/>
  <line x1="130" y1="160" x2="950" y2="160" class="gf-lane"/>
  <line x1="130" y1="260" x2="950" y2="260" class="gf-dev"/>
  <line x1="130" y1="350" x2="950" y2="350" class="gf-lane"/>
  <path d="M250 260 L300 350 L420 350 L470 260" class="gf-link"/>
  <path d="M580 260 L630 160 L720 160 L770 60" class="gf-link"/>
  <path d="M770 60 L820 260" class="gf-link"/>
  <text x="115" y="68" class="gf-name" text-anchor="end">main</text>
  <text x="115" y="168" class="gf-name" text-anchor="end">release</text>
  <text x="115" y="272" class="gf-name dev" text-anchor="end">develop</text>
  <text x="115" y="358" class="gf-name" text-anchor="end">feature</text>
  <circle cx="170" cy="60" r="11" class="gf-c"/>
  <circle cx="770" cy="60" r="11" class="gf-c"/>
  <circle cx="630" cy="160" r="11" class="gf-c"/>
  <circle cx="720" cy="160" r="11" class="gf-c"/>
  <circle cx="170" cy="260" r="13" class="gf-cd"/>
  <circle cx="250" cy="260" r="13" class="gf-cd"/>
  <circle cx="470" cy="260" r="13" class="gf-cd"/>
  <circle cx="580" cy="260" r="13" class="gf-cd"/>
  <circle cx="820" cy="260" r="13" class="gf-cd"/>
  <circle cx="900" cy="260" r="13" class="gf-cd"/>
  <circle cx="330" cy="350" r="11" class="gf-c"/>
  <circle cx="400" cy="350" r="11" class="gf-c"/>
</svg>

<!-- tags: all -->

---

## Apriamo il branch semantic-migration

<svg class="gf-svg" viewBox="0 0 1000 400" role="img" aria-label="Da develop si apre il branch semantic-migration">
  <line x1="130" y1="90" x2="950" y2="90" class="gf-lane"/>
  <line x1="130" y1="200" x2="950" y2="200" class="gf-dev"/>
  <path d="M300 200 L360 320 L700 320 L760 200" class="gf-link new"/>
  <text x="115" y="98" class="gf-name" text-anchor="end">main</text>
  <text x="115" y="212" class="gf-name dev" text-anchor="end">develop</text>
  <text x="115" y="328" class="gf-name dev" text-anchor="end">semantic-</text>
  <text x="115" y="360" class="gf-name dev" text-anchor="end">migration</text>
  <circle cx="170" cy="90" r="11" class="gf-c"/>
  <circle cx="850" cy="90" r="11" class="gf-c"/>
  <circle cx="170" cy="200" r="13" class="gf-cd"/>
  <circle cx="300" cy="200" r="13" class="gf-cd"/>
  <circle cx="760" cy="200" r="13" class="gf-cd"/>
  <circle cx="880" cy="200" r="13" class="gf-cd"/>
  <circle cx="460" cy="320" r="13" class="gf-cd"/>
  <circle cx="580" cy="320" r="13" class="gf-cd"/>
</svg>

<!-- tags: all -->

---

# <span class="duo">Skill</span>

<!-- tags: all -->

---

<div class="dict">
  <div class="dict-head">
    <span class="dict-word duo">skill</span>
    <span class="dict-pron">/skɪl/</span>
    <span class="dict-pos">sostantivo</span>
  </div>
  <div class="dict-ety">dall'antico norreno <i>skil</i>: discernimento, capacità di distinguere</div>
  <ol class="dict-senses">
    <li>Abilità acquisita con lo studio e la pratica, che permette di eseguire bene un compito.</li>
    <li><span class="dict-field">Claude Code</span> Cartella che contiene le istruzioni per un compito, un file <code class="dict-o">SKILL.md</code>, e, se serve, gli <span class="dict-b">script da eseguire</span>. Claude la carica quando serve, oppure la si chiama con <code>/nome</code>.</li>
  </ol>
</div>

<!-- tags: all -->

---

## Che cos'è una skill

Istruzioni scritte una volta, che Claude usa quando servono.

<pre class="skill"><code class="nohighlight" data-noescape>.claude/skills/azdo/
├── <span class="o">SKILL.md       frontmatter (name, description) + istruzioni in Markdown</span>
└── <span class="b">scripts/       codice che la skill può far eseguire</span></code></pre>

<div class="cols">
<div><span class="tag">Sempre in contesto</span><br>solo la <code>description</code></div>
<div><span class="tag">Quando serve</span><br>Claude carica il testo intero</div>
<div><span class="tag">A comando</span><br>tu la chiami con <code>/azdo</code></div>
</div>

<!-- tags: all -->

---

## Usiamo una skill global

<pre class="skill os"><code class="nohighlight" data-noescape>Linux    <span class="b">~/.claude/skills/</span>doc-scanner/<span class="o">SKILL.md</span>
macOS    <span class="b">~/.claude/skills/</span>doc-scanner/<span class="o">SKILL.md</span>
Windows  <span class="b">C:\Users\&amp;lt;utente&amp;gt;\.claude\skills\</span>doc-scanner\<span class="o">SKILL.md</span></code></pre>

<!-- tags: all -->

---

## Global is evil

<div class="txt-img">
<div>

Non vive nella singola repository:

- non si versiona
- non si condivide con il team
- cambia da macchina a macchina

</div>
<img src="img/oni.jpg" alt="Un oni, il demone giapponese delle feste, con maschera cornuta e una mazza chiodata sulla spalla">
</div>

<!-- tags: all -->

---

## Soluzione nella repository

<svg class="gf-svg" viewBox="0 0 1000 440" role="img" aria-label="Prima si implementa agent-migration; semantic-migration e agent-migration vanno nel branch reconcile, dove si crea la documentazione; poi reconcile rientra in semantic-migration e questa in develop">
  <line x1="130" y1="40" x2="950" y2="40" class="gf-lane"/>
  <line x1="130" y1="120" x2="950" y2="120" class="gf-dev"/>
  <path d="M300 120 L350 205 L520 205 L570 385" class="gf-link new"/>
  <path d="M790 205 L830 205 L880 120" class="gf-link new"/>
  <path d="M200 120 L250 295 L420 295 L470 385" class="gf-link"/>
  <path d="M470 385 L720 385 L790 205" class="gf-link rec"/>
  <text x="115" y="48" class="gf-name" text-anchor="end">main</text>
  <text x="115" y="130" class="gf-name dev" text-anchor="end">develop</text>
  <text x="115" y="198" class="gf-name dev" text-anchor="end">semantic-</text>
  <text x="115" y="230" class="gf-name dev" text-anchor="end">migration</text>
  <text x="115" y="288" class="gf-name" text-anchor="end">agent-</text>
  <text x="115" y="320" class="gf-name" text-anchor="end">migration</text>
  <text x="115" y="393" class="gf-name rec" text-anchor="end">reconcile</text>
  <circle cx="170" cy="40" r="11" class="gf-c"/>
  <circle cx="900" cy="40" r="11" class="gf-c"/>
  <circle cx="170" cy="120" r="13" class="gf-cd"/>
  <circle cx="200" cy="120" r="13" class="gf-cd"/>
  <circle cx="300" cy="120" r="13" class="gf-cd"/>
  <circle cx="880" cy="120" r="13" class="gf-cd"/>
  <circle cx="440" cy="205" r="13" class="gf-cd"/>
  <circle cx="830" cy="205" r="13" class="gf-cd"/>
  <circle cx="310" cy="295" r="11" class="gf-c"/>
  <circle cx="370" cy="295" r="11" class="gf-c"/>
  <circle cx="640" cy="385" r="13" class="gf-cd rec"/>
  <circle cx="690" cy="385" r="13" class="gf-cd rec"/>
</svg>

<!-- tags: all -->

---

## La skill che crea la documentazione

<pre class="skill"><code class="nohighlight" data-noescape>---
name: doc-scanner
<span class="o">description: Scansiona il codice di un progetto .NET e crea README.md e docs/.
  Usala su un progetto senza documentazione.</span>
<span class="b">allowed-tools: Read, Glob, Grep, Write(docs/**), Write(**/README.md)</span>
---
<span class="o">1. Elenca i progetti in src/ e tests/.
2. Scrivi un README.md per ogni progetto.
3. docs/analisi-tecnica/: un file per tema (HOW).
4. docs/analisi-funzionale/: un file per funzionalità (WHAT).
5. README.md alla radice con la struttura del repository.
Non modificare il codice.</span></code></pre>

<!-- tags: all -->

---

## Documentazione tecnica e funzionale

<div class="agent-tools doc3">
<div><span class="tag">Tecnica · HOW</span><div class="dc-t">com'è costruito, dove sta, come si configura</div><div class="dc-ex"><code>coda-comandi.md</code>: la coda <code>COMMAND_TODO</code>, letta in polling</div></div>
<div><span class="tag">Funzionale · WHAT</span><div class="dc-t">cosa significano le cose e quali regole valgono</div><div class="dc-ex"><code>watchdog.md</code>: dopo 5 verifiche senza variazione la comunicazione è persa</div></div>
<div><span class="tag">Glossario</span><div class="dc-t">una voce per ogni termine del dominio</div><div class="dc-ex"><b>Pila di vassoi</b>: un gruppo di vassoi vuoti impilati</div></div>
</div>

<!-- tags: all -->

---

## Il risultato: README e docs/

<pre class="skill os"><code class="nohighlight" data-noescape><span class="o">README.md</span>
<span class="b">docs/</span>
├── <span class="o">README.md</span>
├── <span class="b">analisi-tecnica/</span>
│   ├── <span class="o">README.md</span>
│   ├── <span class="o">architettura.md</span>
│   ├── <span class="o">coda-comandi.md</span>
│   ├── <span class="o">comunicazione-plc.md</span>
│   └── <span class="o">flussi-operativi.md</span>
└── <span class="b">analisi-funzionale/</span>
    ├── <span class="o">README.md</span>
    ├── <span class="o">watchdog.md</span>
    ├── <span class="o">modello-udc.md</span>
    ├── <span class="o">modello-missioni.md</span>
    └── <span class="o">stato-impianto.md</span></code></pre>

<!-- tags: all -->

---

## AI aware project

<pre class="skill tree"><code class="nohighlight" data-noescape>MyApp/
├── MyApp.sln
├── src/
│   ├── MyApp.Api/
│   │   ├── Controllers/
│   │   ├── Program.cs
│   │   └── MyApp.Api.csproj
│   └── MyApp.Core/
│       └── MyApp.Core.csproj
├── tests/
│   └── MyApp.Tests/
<span class="o">├── README.md
└── docs/
    ├── README.md
    ├── analisi-tecnica/
    │   ├── architettura.md
    │   └── coda-comandi.md
    └── analisi-funzionale/
        ├── watchdog.md
        └── modello-udc.md</span></code></pre>

<!-- tags: all -->

---

## Embeddings

Claude non li utilizza: niente vector database, niente chunk.

<svg class="nn-svg emb-svg" viewBox="0 0 1000 380" role="img" aria-label="RAG classico: un chunk, un embedding. Multivector: lo stesso chunk, quattro embedding: riassunto, parole chiave, domanda, testo completo">
  <defs><marker id="emb-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <text x="40" y="36" class="emb-h">RAG classico</text>
  <rect x="40" y="150" width="150" height="130" rx="10" class="emb-chunk"/>
  <line x1="62" y1="185" x2="168" y2="185" class="emb-ln"/>
  <line x1="62" y1="215" x2="168" y2="215" class="emb-ln"/>
  <line x1="62" y1="245" x2="140" y2="245" class="emb-ln"/>
  <line x1="190" y1="215" x2="285" y2="215" class="emb-arr" marker-end="url(#emb-ah)"/>
  <circle cx="320" cy="215" r="24" class="nn-bg"/>
  <circle cx="320" cy="215" r="24" class="nn-node"/>
  <line x1="470" y1="30" x2="470" y2="350" class="emb-div"/>
  <text x="500" y="36" class="emb-h">Multivector retrieval</text>
  <rect x="500" y="150" width="150" height="130" rx="10" class="emb-chunk"/>
  <line x1="522" y1="185" x2="628" y2="185" class="emb-ln"/>
  <line x1="522" y1="215" x2="628" y2="215" class="emb-ln"/>
  <line x1="522" y1="245" x2="600" y2="245" class="emb-ln"/>
  <line x1="650" y1="215" x2="728" y2="95" class="emb-arr" marker-end="url(#emb-ah)"/>
  <line x1="650" y1="215" x2="728" y2="175" class="emb-arr" marker-end="url(#emb-ah)"/>
  <line x1="650" y1="215" x2="728" y2="255" class="emb-arr" marker-end="url(#emb-ah)"/>
  <line x1="650" y1="215" x2="728" y2="335" class="emb-arr" marker-end="url(#emb-ah)"/>
  <circle cx="760" cy="95" r="22" class="nn-bg"/><circle cx="760" cy="95" r="22" class="nn-node"/>
  <circle cx="760" cy="175" r="22" class="nn-bg"/><circle cx="760" cy="175" r="22" class="nn-node"/>
  <circle cx="760" cy="255" r="22" class="nn-bg"/><circle cx="760" cy="255" r="22" class="nn-node"/>
  <circle cx="760" cy="335" r="22" class="nn-bg"/><circle cx="760" cy="335" r="22" class="nn-node"/>
  <text x="796" y="103" class="emb-lbl">riassunto</text>
  <text x="796" y="183" class="emb-lbl">parole chiave</text>
  <text x="796" y="263" class="emb-lbl">domanda</text>
  <text x="796" y="343" class="emb-lbl">testo completo</text>
</svg>

<div class="agent-tools doc3 tight">
<div><span class="tag">Documenti</span><div class="dc-t">facile</div></div>
<div><span class="tag">Codice</span><div class="dc-t">complicato</div><div class="dc-ex">Claude Code usa <code>grep</code> e <code>glob</code></div></div>
</div>

<!-- tags: all -->

---

## PageIndex

<div class="txt-img">
<div>

L'LLM naviga un albero del documento, come farebbe una persona.

- sommario, sezioni, sottosezioni: ogni nodo ha un riassunto
- l'LLM ragiona su quali nodi aprire: niente vector database, niente chunk
- si vede quali nodi ha scelto e perché

</div>
<img src="img/albero.jpg" alt="Un albero spoglio d'inverno; un solo percorso, dal tronco a un ramo, è evidenziato in blu">
</div>

<!-- tags: all -->

---

## Metadata Augmentation: Enriching Context

<svg class="nn-svg md-svg" viewBox="0 0 1000 440" role="img" aria-label="Documenti sparsi (wiki, PDF, US) ricevono metadata, si integrano con i docs nati dal codice, il QA risolve le contraddizioni e si generano gli indici">
  <defs><marker id="md-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <text x="80" y="34" class="md-h" text-anchor="middle">1 · Raccolta</text>
  <line x1="45" y1="46" x2="115" y2="46" class="md-rule"/>
  <text x="320" y="34" class="md-h" text-anchor="middle">2 · Metadata</text>
  <line x1="210" y1="46" x2="429" y2="46" class="md-rule"/>
  <text x="568" y="34" class="md-h" text-anchor="middle">3 · Integrazione</text>
  <line x1="510" y1="46" x2="626" y2="46" class="md-rule"/>
  <text x="744" y="34" class="md-h" text-anchor="middle">4 · QA</text>
  <line x1="710" y1="46" x2="778" y2="46" class="md-rule"/>
  <text x="913" y="34" class="md-h" text-anchor="middle">5 · Indici</text>
  <line x1="860" y1="46" x2="966" y2="46" class="md-rule"/>
  <g transform="translate(45,80)"><path d="M0 0 H48 L70 22 V88 H0 Z" class="md-doc"/><path d="M48 0 V22 H70" class="md-doc fold"/><text x="35" y="55" class="md-t" text-anchor="middle">wiki</text></g>
  <g transform="translate(45,190)"><path d="M0 0 H48 L70 22 V88 H0 Z" class="md-doc"/><path d="M48 0 V22 H70" class="md-doc fold"/><text x="35" y="55" class="md-t" text-anchor="middle">PDF</text></g>
  <g transform="translate(45,300)"><path d="M0 0 H48 L70 22 V88 H0 Z" class="md-doc"/><path d="M48 0 V22 H70" class="md-doc fold"/><text x="35" y="55" class="md-t" text-anchor="middle">US</text></g>
  <line x1="132" y1="234" x2="193" y2="234" class="emb-arr" marker-end="url(#md-ah)"/>
  <g transform="translate(210,160)"><path d="M0 0 H68 L100 32 V126 H0 Z" class="md-doc hot"/><path d="M68 0 V32 H100" class="md-doc hot fold"/><text x="50" y="78" class="md-t" text-anchor="middle">doc</text></g>
  <rect x="325" y="130" width="104" height="32" rx="16" class="md-pill"/><text x="377" y="152" class="md-pt" text-anchor="middle">fonte</text>
  <rect x="325" y="174" width="104" height="32" rx="16" class="md-pill"/><text x="377" y="196" class="md-pt" text-anchor="middle">data</text>
  <rect x="325" y="218" width="104" height="32" rx="16" class="md-pill"/><text x="377" y="240" class="md-pt" text-anchor="middle">tipo</text>
  <rect x="325" y="262" width="104" height="32" rx="16" class="md-pill"/><text x="377" y="284" class="md-pt" text-anchor="middle">entità</text>
  <line x1="442" y1="234" x2="495" y2="234" class="emb-arr" marker-end="url(#md-ah)"/>
  <g transform="translate(510,196)"><path d="M0 14 H44 L56 0 H116 V76 H0 Z" class="md-fold"/><text x="58" y="52" class="md-t" text-anchor="middle">docs/</text></g>
  <rect x="510" y="110" width="116" height="34" rx="17" class="md-pillb"/><text x="568" y="133" class="md-pt b" text-anchor="middle">dal codice</text>
  <line x1="568" y1="148" x2="568" y2="188" class="emb-arr" marker-end="url(#md-ah)"/>
  <line x1="640" y1="234" x2="698" y2="234" class="emb-arr" marker-end="url(#md-ah)"/>
  <rect x="710" y="190" width="68" height="88" rx="12" class="md-qa"/><text x="744" y="242" class="md-qat" text-anchor="middle">QA</text>
  <text x="744" y="312" class="md-sm" text-anchor="middle">contraddizioni</text>
  <line x1="790" y1="234" x2="850" y2="234" class="emb-arr" marker-end="url(#md-ah)"/>
  <g transform="translate(860,176)"><path d="M0 0 H70 L106 34 V108 H0 Z" class="md-doc idx"/><path d="M70 0 V34 H106" class="md-doc idx fold"/><text x="53" y="67" class="md-t" text-anchor="middle">README</text></g>
</svg>

<pre class="skill tree"><code class="nohighlight" data-noescape>---
<span class="o">fonte: wiki / PDF del fornitore / US 8914
data: 2025-03-12
autore: Service
tipo: funzionale</span>        <span class="d"># tecnica | funzionale | riferimento</span>
<span class="o">entita: [WatchDog, PLC, Pos55]
stato: validato</span>         <span class="d"># validato | bozza | obsoleto</span>
---</code></pre>

<!-- tags: all -->

---

## Sorgenti di verità

<div class="txt-img">
<div>

Se c'è solo il codice, l'unica sorgente di verità è il **codice**.

</div>
<img src="img/sorgente-codice.jpg" alt="Un muro coperto di codice scritto a mano come un graffito; da un punto del muro esce un'unica sorgente d'acqua e un uomo si china a guardarla">
</div>

<!-- tags: all -->

---

## Sorgenti di verità

<div class="txt-img">
<div>

Se usiamo solo **docs**:

- è più veloce
- costa meno token
- è a più alto livello
- è fondamentale per il **refinement** su DevOps

Il problema è **sincronizzare** entrambi.

</div>
<img src="img/sorgente-docs.jpg" alt="Un muro coperto di frasi di documenti scritte a mano; da un punto del muro esce un'unica sorgente d'acqua blu e un uomo si china a guardarla">
</div>

<!-- tags: all -->

---

## Sincronizzazione

<img class="conv-img" src="img/convergenze.jpg" alt="Un muro diviso a metà: a sinistra rosso con del codice, a destra blu con dei documenti; da ciascuna metà esce una sorgente d'acqua e i due rivoli corrono paralleli senza unirsi">

<!-- tags: all -->

---

## Sincretismo

<svg class="nn-svg ly-svg" viewBox="0 0 1000 400" role="img" aria-label="Il documento sta sopra il codice: il codice dice cosa c'è e non si copia; il documento contiene regole, significato e vincoli dell'area e si tiene allineato">
  <defs><marker id="ly-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <rect x="290" y="60" width="450" height="130" rx="16" class="ly-doc"/>
  <text x="515" y="116" class="ly-t o" text-anchor="middle">Documento</text>
  <text x="515" y="155" class="ly-s" text-anchor="middle">regole, significato, vincoli</text>
  <rect x="290" y="210" width="450" height="130" rx="16" class="ly-code"/>
  <text x="515" y="266" class="ly-t b" text-anchor="middle">Codice</text>
  <text x="515" y="305" class="ly-s" text-anchor="middle">cosa c'è: classi, endpoint, tabelle</text>
  <text x="240" y="134" class="ly-a" text-anchor="end">si tiene allineato</text>
  <line x1="252" y1="125" x2="284" y2="125" class="emb-arr" marker-end="url(#ly-ah)"/>
  <text x="240" y="284" class="ly-a" text-anchor="end">non si duplica</text>
  <line x1="252" y1="275" x2="284" y2="275" class="emb-arr" marker-end="url(#ly-ah)"/>
</svg>

<!-- tags: all -->

---

## Codice e documento nello stesso commit

<svg class="nn-svg cm-svg" viewBox="0 0 1000 400" role="img" aria-label="A sinistra un commit con codice e documento della stessa area picking: accettato. A destra un commit con solo il codice: rifiutato">
  <text x="500" y="30" class="cm-area" text-anchor="middle">area: picking</text>
  <rect x="30" y="60" width="440" height="300" rx="18" class="cm-ok"/>
  <text x="56" y="100" class="cm-h ok">commit  ✓</text>
  <g transform="translate(60,130)"><path d="M0 0 H38 L56 18 V70 H0 Z" class="md-doc"/><path d="M38 0 V18 H56" class="md-doc fold"/></g>
  <text x="134" y="176" class="cm-f b">PickMissionService.cs</text>
  <g transform="translate(60,240)"><path d="M0 0 H38 L56 18 V70 H0 Z" class="md-doc hot"/><path d="M38 0 V18 H56" class="md-doc hot fold"/></g>
  <text x="134" y="286" class="cm-f o">documento di picking</text>
  <rect x="530" y="60" width="440" height="300" rx="18" class="cm-no"/>
  <text x="556" y="100" class="cm-h no">commit  ✗  rifiutato</text>
  <g transform="translate(560,130)"><path d="M0 0 H38 L56 18 V70 H0 Z" class="md-doc"/><path d="M38 0 V18 H56" class="md-doc fold"/></g>
  <text x="634" y="176" class="cm-f b">PickMissionService.cs</text>
  <text x="634" y="286" class="cm-f miss">nessun documento</text>
</svg>

<!-- tags: all -->

---

## Chi controlla

<svg class="nn-svg dk-svg" viewBox="0 0 1000 440" role="img" aria-label="Quattro punti (Claude a fine turno, git al commit, skill pr-ready, pipeline sulla PR) lanciano lo stesso script Python docs-check.py, che legge docs-map.yml e accetta o rifiuta">
  <defs><marker id="dk-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <rect x="20" y="30" width="270" height="74" rx="14" class="dk-node"/>
  <text x="38" y="61" class="dk-t">Claude</text><text x="38" y="88" class="dk-s">a fine turno</text>
  <line x1="290" y1="67" x2="378" y2="175" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="20" y="122" width="270" height="74" rx="14" class="dk-node"/>
  <text x="38" y="153" class="dk-t">git</text><text x="38" y="180" class="dk-s">al commit</text>
  <line x1="290" y1="159" x2="378" y2="189" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="20" y="214" width="270" height="74" rx="14" class="dk-node"/>
  <text x="38" y="245" class="dk-t">Skill pr-ready</text><text x="38" y="272" class="dk-s">prima della PR</text>
  <line x1="290" y1="251" x2="378" y2="203" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="20" y="306" width="270" height="74" rx="14" class="dk-node"/>
  <text x="38" y="337" class="dk-t">Pipeline</text><text x="38" y="364" class="dk-s">sulla PR verso develop</text>
  <line x1="290" y1="343" x2="378" y2="217" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="384" y="120" width="250" height="150" rx="18" class="dk-core"/>
  <rect x="440" y="104" width="138" height="34" rx="17" class="dk-py"/><text x="509" y="128" class="dk-pyt" text-anchor="middle">Python</text>
  <text x="509" y="190" class="dk-c" text-anchor="middle">docs-check.py</text>
  <text x="509" y="228" class="dk-s" text-anchor="middle">legge docs-map.yml</text>
  <line x1="634" y1="170" x2="718" y2="110" class="emb-arr" marker-end="url(#dk-ah)"/>
  <line x1="634" y1="220" x2="718" y2="290" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="724" y="70" width="256" height="80" rx="14" class="dk-ok"/><text x="852" y="119" class="dk-r ok" text-anchor="middle">✓  passa</text>
  <rect x="724" y="250" width="256" height="80" rx="14" class="dk-no"/><text x="852" y="299" class="dk-r no" text-anchor="middle">✗  bloccato</text>
  <text x="500" y="410" class="dk-ex" text-anchor="middle">Docs: non necessario — &amp;lt;motivo&amp;gt;</text>
</svg>

<!-- tags: all -->

---

## Skill e rules

<svg class="nn-svg sr-svg" viewBox="0 0 1000 400" role="img" aria-label="Una rule è un limite che Claude non supera; una skill è una capacità in più: con pr-ready Claude sa aprire la PR">
  <defs><marker id="sr-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <text x="250" y="44" class="sr-h o" text-anchor="middle">Rule</text>
  <text x="750" y="44" class="sr-h" text-anchor="middle"><tspan class="o">Sk</tspan><tspan class="b">ill</tspan></text>
  <line x1="500" y1="20" x2="500" y2="380" class="emb-div"/>
  <circle cx="80" cy="200" r="38" class="sr-c"/><text x="80" y="208" class="sr-ct" text-anchor="middle">Claude</text>
  <line x1="122" y1="200" x2="292" y2="200" class="emb-arr" marker-end="url(#sr-ah)"/>
  <rect x="300" y="100" width="34" height="200" rx="6" class="sr-wall"/>
  <line x1="300" y1="140" x2="334" y2="120" class="sr-hatch"/><line x1="300" y1="190" x2="334" y2="170" class="sr-hatch"/><line x1="300" y1="240" x2="334" y2="220" class="sr-hatch"/><line x1="300" y1="290" x2="334" y2="270" class="sr-hatch"/>
  <line x1="352" y1="200" x2="420" y2="200" class="sr-dot"/><text x="448" y="212" class="sr-x" text-anchor="middle">✗</text>
  <text x="250" y="338" class="sr-cap" text-anchor="middle">un limite: non si supera</text>
  <text x="250" y="372" class="sr-ex" text-anchor="middle">niente numeri di US nei commenti</text>
  <circle cx="545" cy="200" r="38" class="sr-c"/><text x="545" y="208" class="sr-ct" text-anchor="middle">Claude</text>
  <line x1="587" y1="200" x2="662" y2="200" class="emb-arr" marker-end="url(#sr-ah)"/>
  <rect x="670" y="160" width="140" height="80" rx="14" class="sr-sk-o"/><rect x="740" y="160" width="70" height="80" rx="14" class="sr-sk-b"/><rect x="670" y="160" width="140" height="80" rx="14" class="sr-sk-l"/>
  <text x="740" y="208" class="sr-skt" text-anchor="middle">pr-ready</text>
  <line x1="818" y1="200" x2="868" y2="200" class="emb-arr" marker-end="url(#sr-ah)"/>
  <circle cx="918" cy="200" r="38" class="sr-ok"/><text x="918" y="209" class="sr-okt" text-anchor="middle">PR</text>
  <text x="750" y="338" class="sr-cap" text-anchor="middle">una capacità: ora sa farlo</text>
  <text x="750" y="372" class="sr-ex" text-anchor="middle">/pr-ready apre la PR</text>
</svg>

<!-- tags: all -->

---

## Rules

<pre class="skill os"><code class="nohighlight" data-noescape>.claude/rules/
├── <span class="o">architettura.md</span>      <span class="o">sempre</span>
├── <span class="o">git.md</span>               <span class="o">sempre</span>
├── <span class="o">ambiente-locale.md</span>   <span class="o">sempre</span>
├── <span class="o">docs.md</span>              <span class="b">paths: docs/**, README.md</span>
├── <span class="o">csharp.md</span>            <span class="b">paths: **/*.cs</span>
├── <span class="o">come-sviluppare.md</span>   <span class="b">paths: src/**, tests/**</span>
├── <span class="o">harness.md</span>           <span class="b">paths: CLAUDE.md, .claude/**</span>
├── <span class="o">persistenza.md</span>       <span class="b">paths: src/Armonya.Domain/**, …</span>
└── <span class="o">testing.md</span>           <span class="b">paths: tests/**/*.cs</span>
</code></pre>

<!-- tags: all -->

---

## Merge su develop e rebase dei branch aperti

<svg class="gf-svg" viewBox="0 0 1000 400" role="img" aria-label="Dopo il merge della migrazione su develop, un branch già aperto, che partiva da un commit precedente, viene rifatto sopra il nuovo develop con un rebase">
  <defs><marker id="rb-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <line x1="150" y1="110" x2="950" y2="110" class="gf-dev"/>
  <text x="135" y="120" class="gf-name dev" text-anchor="end">develop</text>
  <text x="135" y="290" class="gf-name" text-anchor="end">branch</text>
  <text x="135" y="322" class="gf-name" text-anchor="end">aperto</text>
  <circle cx="190" cy="110" r="13" class="gf-cd"/>
  <circle cx="300" cy="110" r="13" class="gf-cd"/>
  <circle cx="560" cy="110" r="19" class="gf-cd"/>
  <text x="560" y="68" class="gf-name dev" text-anchor="middle">migrazione</text>
  <circle cx="800" cy="110" r="13" class="gf-cd"/>
  <path d="M300 110 L350 290 L520 290" class="gf-link gf-ghost"/>
  <circle cx="400" cy="290" r="11" class="gf-c gf-ghostc"/>
  <circle cx="470" cy="290" r="11" class="gf-c gf-ghostc"/>
  <path d="M560 110 L610 290 L780 290" class="gf-link new gf-bl"/>
  <circle cx="660" cy="290" r="11" class="gf-c"/>
  <circle cx="730" cy="290" r="11" class="gf-c"/>
  <line x1="400" y1="350" x2="640" y2="350" class="emb-arr" marker-end="url(#rb-ah)"/>
  <text x="520" y="385" class="gf-name" text-anchor="middle">rebase</text>
</svg>

<!-- tags: all -->

---

## Migrazione completata

<!-- tags: all -->

---

## Come si lavora a regime?

<!-- tags: all -->

---

## agent-migration

<svg class="gf-svg" viewBox="0 0 1000 400" role="img" aria-label="La migrazione è già stata mergiata in develop; il branch agent-migration, nato da un commit precedente, viene rifatto sopra il nuovo develop con un rebase">
  <defs><marker id="am-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <line x1="150" y1="110" x2="950" y2="110" class="gf-dev"/>
  <text x="135" y="120" class="gf-name dev" text-anchor="end">develop</text>
  <text x="135" y="282" class="gf-name" text-anchor="end">agent-</text>
  <text x="135" y="314" class="gf-name" text-anchor="end">migration</text>
  <circle cx="190" cy="110" r="13" class="gf-cd"/>
  <circle cx="300" cy="110" r="13" class="gf-cd"/>
  <circle cx="560" cy="110" r="19" class="gf-cd"/>
  <text x="560" y="68" class="gf-name dev" text-anchor="middle">migrazione</text>
  <circle cx="800" cy="110" r="13" class="gf-cd"/>
  <path d="M300 110 L350 290 L520 290" class="gf-link gf-ghost"/>
  <circle cx="400" cy="290" r="11" class="gf-c gf-ghostc"/>
  <circle cx="470" cy="290" r="11" class="gf-c gf-ghostc"/>
  <path d="M560 110 L610 290 L780 290" class="gf-link new gf-bl"/>
  <circle cx="660" cy="290" r="11" class="gf-c"/>
  <circle cx="730" cy="290" r="11" class="gf-c"/>
  <line x1="400" y1="350" x2="640" y2="350" class="emb-arr" marker-end="url(#am-ah)"/>
  <text x="520" y="385" class="gf-name" text-anchor="middle">rebase da develop</text>
</svg>

<!-- tags: all -->

---

## Contesto = CLAUDE.md

Un file che spiega all'agente il progetto.

- com'è fatto il progetto
- regole e convenzioni
- come si compila e si testa

<!-- tags: all -->

---

## CLAUDE.md: un esempio

<!-- .slide: class="md-long" -->

```markdown
# Rytmo.Index — Project Instructions

WCS del magazzino automatico Index, .NET 10. Struttura del repository, tooling e ambiente di test sono
nel [`README.md`](README.md). Questo file contiene solo le regole di lavoro per Claude Code.

## Da dove viene il contesto

- **Regole**: `.claude/rules/`. `architettura.md` e `ambiente-locale.md` valgono sempre; `csharp.md`,
  `docs.md`, `host-gateway.md` e `harness.md` si caricano quando si toccano i file della loro area.
- **Dominio e architettura**: `docs/`. Prima di implementare, pianificare o rivedere una funzionalità
  si leggono i suoi documenti, partendo dagli indici `docs/analisi-funzionale/README.md` (WHAT) e
  `docs/analisi-tecnica/README.md` (HOW). Se un documento contraddice il codice o il work item, lo si
  segnala invece di scegliere da soli.
- **Piani**: `.claude/plans/{ID}-*.md` del checkout principale, personali e ignorati da git; si
  condividono nel thread «Piano» della PR ([convenzioni](.claude/plans/README.md)).
```

<span class="muted">Il CLAUDE.md di Rytmo.Index. Altri file si importano con `@percorso`. Meglio restare sotto le 200 righe.</span>

<!-- tags: all -->

---

## CLAUDE.md: strumenti e memoria

<!-- .slide: class="md-long" -->

```markdown
## Strumenti

| Quando | Cosa |
|---|---|
| Si prende in carico un work item o una PR | skill `azdo-work` |
| Dopo aver scritto o modificato codice | skill `dotnet-review` → agente `rytmo-reviewer`, ripetuta fino a review pulita |
| Modifiche di resa (sinottici, pagine Blazor) | skill `verifica-resa` |
| Prima di aprire una PR | skill `pr-ready` (compreso il controllo dell'harness, che gira anche in pipeline) |
| Si toccano `CLAUDE.md`, `.claude/`, la pipeline o `start.sh` | regola `harness.md`: verificare prima di scrivere, `check_harness.py`, sezione «Harness» nella PR ([dettaglio](docs/analisi-tecnica/harness-claude.md)) |
| Qualsiasi lettura o scrittura su Azure DevOps | skill `azdo` (script UTF-8 con verifica) |

- Su Azure DevOps non si usano `az repos`/`az boards` con testo accentato: su Windows perdono gli
  accenti. Ogni scrittura si mostra prima all'utente e parte solo dopo il suo sì.
- Approvazione, voto, merge o completamento delle PR e ogni cancellazione restano manuali dell'utente.
- Analisi e indagini le fa direttamente la sessione principale; per ricerche larghe sul codice c'è
  l'agente `Explore`.

## Memoria

- Non salvare nulla in memoria se l'utente non lo chiede.
- Quando lo chiede, la memoria va in `.claude/memory/` del repository (ignorata da git), mai nella
  memoria globale dell'utente.
- Ciò che vale per il team non va in memoria: diventa una regola in `.claude/rules/`, una voce di una
  skill o un documento in `docs/`, nel branch del lavoro in corso.
- Lo stato di un lavoro in corso (PR aperte, decisioni pendenti) sta nel work item o nella PR, non
  nel repository.
```

<!-- tags: all -->

---

## Tieni la configurazione essenziale

<div class="live" data-demo="7"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Rivedi questo CLAUDE.md e dimmi cosa è obsoleto, doppio o contraddittorio, una riga per voce. 1) Usa .NET 6. 2) Il progetto usa .NET 10. 3) Scrivi commenti ovunque. 4) Non scrivere commenti inutili. 5) Per il deploy usa lo script Jenkins (dismesso a marzo). 6) Rispondi in italiano. 7) Rispondi sempre in italiano. Rispondi solo con l'elenco.</span></div>

<p class="below">Il CLAUDE.md viene caricato a ogni sessione: ogni regola vecchia costa token e può confondere il modello. Rivedilo ogni tanto.</p>

<!-- tags: all -->

---

## Una cartella .claude reale

<div class="cols cl">
<div><pre class="skill tree"><code class="nohighlight" data-noescape>.claude/
├── <span class="b">settings.json</span>         <span class="cm"># permessi e hook, condiviso nel repo</span>
├── <span class="gone">settings.local.json</span> <span class="cross">✗</span>  <span class="cm"># preferenze personali, fuori da git</span>
├── agents/               <span class="cm"># sotto-agenti specializzati</span>
│   └── <span class="o">rytmo-reviewer.md</span>
├── hooks/
│   └── <span class="b">notify.py</span>
├── plans/
│   └── <span class="o">README.md</span>
└── rules/                <span class="cm"># regole, anche per percorso</span>
    ├── <span class="o">ambiente-locale.md</span>
    ├── <span class="o">architettura.md</span>
    ├── <span class="o">csharp.md</span>
    ├── <span class="o">docs.md</span>
    ├── <span class="o">harness.md</span>
    └── <span class="o">host-gateway.md</span></code></pre></div>
<div><pre class="skill tree"><code class="nohighlight" data-noescape>skills/  <span class="cm"># procedure, si lanciano con /nome</span>
├── azdo/
│   ├── <span class="o">SKILL.md</span>
│   ├── <span class="o">reference.md</span>
│   └── scripts/
│       ├── <span class="b">azdo.py</span>
│       ├── <span class="b">markdown_html.py</span>
│       └── <span class="b">test_azdo.py</span>
├── azdo-work/
│   └── <span class="o">SKILL.md</span>
├── dotnet-review/
│   └── <span class="o">SKILL.md</span>
├── pr-ready/
│   ├── <span class="o">SKILL.md</span>
│   └── scripts/
│       ├── <span class="b">check_harness.py</span>
│       └── <span class="b">test_check_harness.py</span>
└── verifica-resa/
    └── <span class="o">SKILL.md</span></code></pre></div>
</div>

<span class="muted">Le stesse cartelle esistono in `~/.claude/` per le impostazioni personali.</span>

<!-- tags: all -->

---

## Sharing is caring

<img class="conv-img" src="img/team.jpg" alt="Quattro sviluppatori, due donne e due uomini, intorno a un tavolo rotondo con i portatili e un libro aperto al centro; una passa un foglio al collega">

<!-- tags: all -->

---

## E la gestione della vita del software?

<!-- tags: all -->

---

## Il prompt: una US su Azure DevOps

<div class="azb">
  <div class="azb-bar"><b>Boards</b> <span>›</span> Stories <span class="azb-proj">Progetto demo</span></div>
  <div class="azb-cols">
    <div class="azb-col"><div class="azb-h">New <i>1</i></div>
      <div class="azb-card">Picking: numero ordine ricavato dal codice scansionato<small>User Story · 1003</small></div>
    </div>
    <div class="azb-col"><div class="azb-h">Active <i>2</i></div>
      <div class="azb-card sel">Picking: selezione della missione per scansione del numero ordine<small>User Story · <b>1000</b></small></div>
      <div class="azb-card">Picking: la missione presa in carico resta in elenco agli altri operatori<small>Bug · 1004</small></div>
    </div>
    <div class="azb-col"><div class="azb-h">Resolved <i>1</i></div>
      <div class="azb-card">Picking: regole di selezione della missione per processo<small>User Story · 1002</small></div>
    </div>
    <div class="azb-col"><div class="azb-h">Closed <i>1</i></div>
      <div class="azb-card">Mobile: input nascosto per lo scanner nelle pagine del palmare<small>User Story · 1005</small></div>
    </div>
  </div>
</div>

<p class="below">Il prompt non è una frase: è un work item, con il suo ID.</p>

<!-- tags: all -->

---

## La user story: cosa contiene

<div class="azb azw">
  <div class="azw-head"><span class="azw-id">USER STORY 1000</span><b>Picking: selezione della missione per scansione del numero ordine</b></div>
  <div class="azw-body">
    <div class="azw-main">
      <div class="azw-sec"><div class="azw-label">Description</div>
        <b>Come</b> operatore di magazzino<br><b>voglio</b> scegliere la missione scansionando il numero ordine<br><b>così che</b> non debba cercarla a mano
        <div class="azw-d"><b>Contesto</b> l'elenco è lungo e si avvia la missione sbagliata</div>
        <div class="azw-d"><b>Descrizione</b> con <code>OrderScan</code> un campo di scansione sostituisce l'elenco</div>
        <div class="azw-d"><b>Decisioni già prese</b> sostituisce, non affianca: toccavano la riga</div>
        <div class="azw-d"><b>Fuori perimetro</b> barcode composto: US 1003</div></div>
      <div class="azw-sec ac"><div class="azw-label">Acceptance Criteria</div>
        <b>AC1 — Missione unica</b><br>☐ scansionando un ordine con una sola missione, viene presa in carico e si apre</div>
    </div>
    <div class="azw-side">
      <div class="azw-label">Campi</div>
      <div class="azw-f"><span>Value Area</span>Business</div>
      <div class="azw-f hl"><span>Priority</span>1</div>
      <div class="azw-f last"><span>Tag</span>mobile · api</div>
      <div class="azw-rel">
        <div class="azw-label">Related Work</div>
        <div class="azw-r"><b>Parent</b> Feature 1001<small>avvio della missione dal palmare</small></div>
        <div class="azw-r"><b>Predecessor</b> US 1002<small>regole di selezione per processo</small></div>
        <div class="azw-r"><b>Successor</b> US 1003<small>numero ordine da codice scansionato</small></div>
        <div class="azw-r"><b>Related</b> Bug 1004<small>missione ancora in elenco</small></div>
        <div class="azw-r"><b>Pull Request</b> PR 2000<small>selezione per scansione (bozza)</small></div>
      </div>
    </div>
  </div>
</div>

<!-- tags: all -->

---

## Un esempio: la skill azdo

<div class="pipe center narrow">
  <div class="pipe-step det"><b class="actor">azdo.py get</b><br><span class="muted">scarica la US</span><br><span class="tag">deterministico</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus"><b class="actor">Claude</b><br><span class="muted">legge i documenti e scrive il piano</span><br><span class="tag">stocastico</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step"><b class="actor">Tu</b><br><span class="muted">approvi il piano</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus"><b class="actor">Claude</b><br><span class="muted">implementa e fa la review</span><br><span class="tag">stocastico</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step det"><b class="actor">azdo.py pr-open</b><br><span class="muted">apre la PR, il piano va nel thread</span><br><span class="tag">deterministico</span></div>
</div>

Lo script rifiuta ciò che il modello non deve fare, anche se la skill non lo dicesse.

<!-- tags: all -->

---

## La skill: il testo che legge Claude

<pre class="skill"><code class="nohighlight" data-noescape>---
name: azdo
<span class="o">description: Legge e scrive su Azure DevOps (work item, PR).
  Usala al posto di az repos / az boards.</span>
<span class="b">allowed-tools: Read, Write, Bash(python .claude/skills/azdo/scripts/azdo.py get:*)</span>
---
<span class="sp"> </span>
<span class="h">## Leggere</span>
<span class="b">python .claude/skills/azdo/scripts/azdo.py get 'wit/workitems/1234'</span>
<span class="sp"> </span>
<span class="h">## Scrivere</span>
<span class="o">1. Scrivi il payload con Write in .temp/azdo/
2. Mostra all'utente cosa verrà pubblicato e aspetta il suo sì</span>
<span class="b">3. python .claude/skills/azdo/scripts/azdo.py send POST '…' .temp/azdo/task.json</span>
<span class="sp"> </span>
<span class="h">## Mai</span>
<span class="o">Approvare, votare, completare o fare merge di una PR.</span></code></pre>

<p class="below">Le letture sono già autorizzate in <code>allowed-tools</code>, le scritture chiedono conferma. Tutto il resto è testo: Claude lo legge e può sbagliare.</p>

<!-- tags: all -->

---

## Lo script: il codice che non si discute

<pre class="skill"><code class="nohighlight" data-noescape><span class="b">azdo.py get  &amp;lt;percorso&amp;gt;
azdo.py send &amp;lt;POST|PATCH|PUT&amp;gt; &amp;lt;percorso&amp;gt; &amp;lt;file.json&amp;gt; [--dry-run]</span>
<span class="sp"> </span>
<span class="h">Si rifiuta di scrivere (nulla è partito) se:</span>
<span class="d">  • il file ha un BOM o escape \uXXXX
  • la descrizione di una PR supera 4000 caratteri
  • si tenta di votare o completare una PR
  • si riscrive il testo di un work item già rilasciato</span>
<span class="sp"> </span>
<span class="h">Dopo ogni scrittura:</span> <span class="d">rilegge l'oggetto e confronta le parole accentate.</span></code></pre>

<p class="below">La regola «mai completare una PR» è nella skill e anche qui. Qui non dipende dal modello.</p>

<!-- tags: all -->

---

## Python: i controlli prima di scrivere

```python
def check_body(raw, path):
    if raw.startswith(b"\xef\xbb\xbf"):
        fail("il file ha il BOM: va salvato UTF-8 senza BOM")
    text = raw.decode("utf-8")
    if NON_ASCII_ESCAPE.search(text):
        fail("il payload contiene escape \\uXXXX: servono i caratteri veri")
    body = json.loads(text)
    ...
    if keys & REVIEWER_DECISIONS:
        fail("voto e approvazione delle PR restano manuali")
    ...
    if key == "status" and status not in PR_STATUS_ALLOWED:
        fail("il completamento della PR resta manuale")
    return body
```

<p class="below">Estratto: i controlli girano prima di ogni scrittura. Le regole non stanno nel prompt.</p>

<!-- tags: all -->

---

## Python: il lavoro rilasciato non si riscrive

```python
RELEASED_STATES = {"internal test", "closed", "removed"}

def released_reason(item, pr_statuses):
    state = item["fields"].get("System.State", "")
    if state.lower() in RELEASED_STATES:
        return f"è in stato {state}"
    completed = [pr for pr, s in pr_statuses.items() if s == "completed"]
    if completed:
        return "ha la PR " + ", ".join(completed) + " completata"
    return None

# in check_released():
reason = released_reason(item, statuses)
if reason:
    fail(f"il work item {reason}: il lavoro rilasciato non si riscrive. "
         "Una precisazione va in un commento")
```

<p class="below">Estratto semplificato. Anche il messaggio d'errore dice al modello cosa fare invece.</p>

<!-- tags: all -->

---

## Codici di uscita scritti per il modello

```text
0   ok
1   errore: nulla è stato scritto
3   scritto, ma la rilettura non è riuscita
    → non ripetere la scrittura: rileggi con get
4   scritto, ma il testo riletto non coincide
    → fermati e mostra la differenza
5   esito incerto (timeout, errore del server)
    → non ripetere: rileggi e verifica se esiste già
```

<p class="below">Chi chiama lo script è un modello: ogni codice gli dice anche cosa fare dopo.</p>

<!-- tags: all -->

---

## Python: un errore che istruisce

```python
def fail(message):
    if written:   # la scrittura è già partita
        print(f"ERRORE DOPO LA SCRITTURA (eseguita, non ripeterla): {message}",
              file=sys.stderr)
        sys.exit(3)
    print(f"ERRORE: {message}", file=sys.stderr)
    sys.exit(1)
```

<div class="cols">
<div><span class="tag sto">stocastico</span><br>Davanti a un errore il modello riprova. E riprova. Non sa quando fermarsi, con il rischio di un duplicato.</div>
<div><span class="tag det">deterministico</span><br>Lo script fissa la regola: esce al primo errore (o al massimo 3 tentativi) e dice cosa fare.</div>
</div>

<!-- tags: all -->

---

## Feedback continuo

Come l'auto a guida autonoma, che guida solo con feedback continuo, il codice affidabile nasce dalle iterazioni.

<img src="img/feedback-auto.jpg" alt="Un'auto con archi di sensori che toccano gli alberi e il bordo della strada" class="prob-img">

<!-- tags: all -->

---

## Idee confuse? Fatti intervistare

<div class="pipe">
  <div class="pipe-step">Brain dump<br><span class="muted">alla rinfusa</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Domande<br><span class="muted">una alla volta</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Brief<br><span class="muted">le quattro parti</span></div>
</div>

<div class="live" data-demo="8" data-out="150"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Voglio un report sulle vendite per il direttore. Intervistami una domanda alla volta su qualsiasi cosa sia ambigua: fai solo la prima domanda.</span></div>

<p class="below">Spesso il limite non è cosa sa fare l'IA, ma quanto bene spieghi quello che vuoi.</p>

<!-- tags: all -->

---

## Rendi l'output visivo

<div class="live" data-demo="4"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Confronta REST e GraphQL: una tabella di tre righe, niente altro testo.</span></div>

<p class="below">Prova tu: cambia il prompt e chiedi lo stesso in prosa. Quanto ci metti a leggerlo?</p>

<!-- tags: all -->

---

## Chiedi cinque opzioni, non una

<div class="live" data-demo="5"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Dammi cinque nomi per un servizio che sincronizza gli ordini con il magazzino, uno per riga.</span></div>

<p class="below">Scegliere costa meno che correggere: con cinque opzioni, una è più vicina a ciò che vuoi.</p>

<!-- tags: all -->

---

## Riavvolgi, non correggere

<div class="card solo">
  <div class="card-title">Estrai i clienti che hanno disdetto <span class="muted">· esempio indicativo</span></div>
  <div class="tok-pair"><span class="tok-who">Correggere</span><div class="tok-chips"><span>prompt</span><span>errore</span><span>correzione</span><span>…</span></div></div>
  <div class="tok-pair"><span class="tok-who">Riavvolgere</span><div class="tok-chips"><span>prompt + regola</span></div></div>
</div>

Ogni correzione allunga la chat e lascia l'errore nel contesto.

<p class="below">Esempio: l'estrazione conta anche gli abbonamenti passati. Si torna al primo prompt e si aggiunge: «conta solo gli abbonamenti cancellati».</p>

<!-- tags: all -->

---

## Come si riavvolge: /rewind

```text
/rewind        (alias: /undo)
Esc Esc        (a prompt vuoto)
```

<div class="card solo">
  <div class="card-title">Il menu <span class="muted">· checkpointing, dalla documentazione</span></div>
  <div class="tok-pair"><span class="tok-who">Codice e chat</span><div class="tok-chips"><span>Restore code and conversation</span></div></div>
  <div class="tok-pair"><span class="tok-who">Solo chat</span><div class="tok-chips"><span>Restore conversation</span></div></div>
  <div class="tok-pair"><span class="tok-who">Solo codice</span><div class="tok-chips"><span>Restore code</span></div></div>
</div>

<p class="below">Il prompt scelto torna nella casella, da modificare e rinviare. Non sostituisce Git: le modifiche fatte dai comandi bash non sono tracciate.</p>

<!-- tags: all -->

---

## Compatta prima che la chat peggiori

```text
/context                          quanto contesto è usato
/compact focus on the auth bug    riassume, tenendo il focus
/autocompact 400k                 compatta da solo a quella soglia
```

<p class="below">Di default Claude compatta solo quando il contesto è quasi pieno (circa 967K token su una finestra da 1M): prima, la chat può già peggiorare. Per cambiare lavoro conviene <code>/clear</code>.</p>

<!-- tags: all -->

---

## Compattare non è comprimere

<div class="card solo">
  <div class="card-title">Due modi di accorciare <span class="muted">· esempio indicativo</span></div>
  <div class="tok-pair"><span class="tok-who">Zip</span><div class="tok-chips"><span>stesso testo, senza perdite</span></div></div>
  <div class="tok-pair"><span class="tok-who">/compact</span><div class="tok-chips"><span>un riassunto scritto dal modello</span></div></div>
</div>

Un riassunto sceglie cosa tenere: un dettaglio può sparire.

<p class="below">Per questo <code>/compact</code> accetta istruzioni su cosa conservare. Dopo la compattazione, <code>CLAUDE.md</code> viene ricaricato da disco: ciò che deve restare sempre va lì.</p>

<!-- tags: all -->

---

## Chat calda, chat fredda

<div class="card solo">
  <div class="card-title">Quanto dura la cache <span class="muted">· Claude Code</span></div>
  <div class="tok-pair"><span class="tok-who">Abbonamento</span><div class="tok-chips"><span>1 ora</span></div></div>
  <div class="tok-pair"><span class="tok-who">Chiave API</span><div class="tok-chips"><span>5 minuti</span></div></div>
  <div class="card-title sep">Calda o fredda</div>
  <div class="tok-pair"><span class="tok-who">Calda</span><div class="tok-chips"><span>legge la copia, 1/20 del prezzo</span></div></div>
  <div class="tok-pair"><span class="tok-who">Fredda</span><div class="tok-chips"><span>rielabora tutta la chat</span></div></div>
</div>

<p class="below">Torni dopo una pausa lunga: il primo messaggio è più lento e più costoso. <code>/usage</code> dice se la cache è calda o fredda. Il 1/20 vale per Opus 5.5.</p>

<!-- tags: all -->

---

## Una domanda a margine: /btw

```text
/btw come si chiamava il file di configurazione?
```

<div class="card solo">
  <div class="card-title">Cosa fa <span class="muted">· dalla documentazione</span></div>
  <div class="tok-pair"><span class="tok-who">Vede</span><div class="tok-chips"><span>tutta la conversazione</span></div></div>
  <div class="tok-pair"><span class="tok-who">Strumenti</span><div class="tok-chips"><span>nessuno</span></div></div>
  <div class="tok-pair"><span class="tok-who">Cronologia</span><div class="tok-chips"><span>la risposta non ci entra</span></div></div>
</div>

<p class="below">Si usa mentre Claude lavora, senza interromperlo. Per scoprire qualcosa di nuovo serve invece un sotto-agente. Sul desktop: Ctrl+; (Cmd+; su Mac).</p>

<!-- tags: all -->

---

## Una skill: .claude/skills/release-notes/SKILL.md

```markdown
---
name: release-notes
description: Scrive le note di rilascio dai commit dall'ultimo tag
disable-model-invocation: true
---

1. Elenca i commit dall'ultimo tag con `git log`.
2. Raggruppa in: Novità, Correzioni, Breaking change.
3. Una riga per voce, con il riferimento al ticket.
```

Si lancia con `/release-notes`.<br>
<span class="muted">`disable-model-invocation: true`: parte solo se la chiamiamo noi.</span>

<!-- tags: all -->

---

## Una skill dal lavoro reale

<div class="live" data-demo="6"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Ecco tre note di rilascio che mi sono piaciute. 1) Novità: filtro per data negli ordini (#412). Correzioni: IVA arrotondata male (#398). 2) Novità: export CSV dei clienti (#420). Breaking change: rimosso /v1/orders (#431). 3) Correzioni: timeout sul login (#405). Novità: tema scuro (#415). Ricava il file SKILL.md di una skill (frontmatter con name e description, poi le istruzioni) che ne produca di simili dai commit. Rispondi solo con il contenuto del file, senza salvarlo.</span></div>

<p class="below">Le skill migliori nascono da lavoro già fatto: dagli esempi che ti sono piaciuti, o dopo averlo svolto insieme a Claude. In Cowork su Mac si può anche registrare («Record a skill»).</p>

<!-- tags: all -->

---

## La stessa regola, tre barre

<div class="card solo">
  <div class="card-title">«Mai completare una PR» <span class="muted">· esempio indicativo</span></div>
  <div class="tok-pair"><span class="tok-who">Skill</span><div class="tok-chips"><span>testo: la regola</span></div></div>
  <div class="tok-pair"><span class="tok-who">Script</span><div class="tok-chips"><span>codice: rifiuta</span></div></div>
  <div class="tok-pair"><span class="tok-who">Permessi</span><div class="tok-chips"><span>deny: bloccato</span></div></div>
</div>

<p class="below">Una regola scritta in una skill è solo testo, e il modello può sbagliare. Lo script e i permessi sono codice: la rispettano sempre.</p>

<!-- tags: all -->

---

## Jailing e harness

<div class="card solo">
  <div class="card-title">Non sono la stessa cosa <span class="muted">· esempio indicativo</span></div>
  <div class="tok-pair"><span class="tok-who">Solo jailing</span><div class="tok-chips"><span>libreria OCR</span><span>test</span></div></div>
  <div class="tok-pair"><span class="tok-who">Entrambi</span><div class="tok-chips"><span>script</span><span>hook</span><span>deny</span></div></div>
  <div class="tok-pair"><span class="tok-who">Solo harness</span><div class="tok-chips"><span>CLAUDE.md</span><span>regole</span></div></div>
</div>

<p class="below">Harness: ciò che governa Claude in <code>.claude/</code>. Jailing: ciò che è deterministico. Il testo delle regole è harness, ma non è jailing.</p>

<!-- tags: all -->

---

## Un sotto-agente: .claude/agents/code-reviewer.md

```markdown
---
name: code-reviewer
description: Revisiona il codice per qualità e buone pratiche
tools: Read, Glob, Grep
model: sonnet
---

Sei un revisore di codice. Analizza il codice e dai indicazioni
precise e concrete su qualità, sicurezza e buone pratiche.
```

Lavora in un contesto separato, con i suoi strumenti: qui solo lettura.

<!-- tags: all -->

---

## Più sotto-agenti, contesto pulito

<div class="pipe">
  <div class="pipe-step">Chat principale<br><span class="muted">resta pulita</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Sotto-agenti<br><span class="muted">leggono molto</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Riassunto<br><span class="muted">solo quello</span></div>
</div>

```text
model: haiku      # in .claude/agents/<nome>.md
```

<p class="below">Ogni sotto-agente ha il suo contesto e restituisce solo il riassunto finale. Per leggere e cercare bastano i modelli economici: se non lo scrivi, usa lo stesso modello della conversazione. Esempio di prompt: «analizza le 500 proposte con 100 sotto-agenti da cinque ciascuno».</p>

<!-- tags: all -->

---

## Projects: un coordinatore, tanti thread

<div class="card solo">
  <div class="card-title">Un progetto coordina <span class="muted">· esempio indicativo</span></div>
  <div class="tok-pair"><span class="tok-who">Tu</span><div class="tok-chips"><span>migra il modulo ordini</span></div></div>
  <div class="tok-pair"><span class="tok-who">Thread</span><div class="tok-chips"><span>endpoint</span><span>test</span><span>documentazione</span></div></div>
</div>

<p class="below">Il progetto avvia un thread per ogni compito. I thread girano in parallelo e condividono repository, istruzioni e memoria. Public beta su Pro, Max e Ultra (non su Team ed Enterprise).</p>

<!-- tags: all -->

---

## Permessi

L'agente chiede prima di fare azioni importanti.

Siamo noi a decidere cosa può fare da solo.

<span class="muted">Nelle demo: `--tools Read,Glob,Grep --allowedTools "Read(./**)"`</span>

<!-- tags: all -->

---

## Permessi: .claude/settings.json

```json
{
  "permissions": {
    "allow": [
      "Bash(make build)",
      "Bash(make test)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

`allow`: senza chiedere · `ask`: chiede sempre · `deny`: mai.

<!-- tags: all -->

---

## Hook: azioni che avvengono sempre

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command",
          "command": "f=$(jq -r '.tool_input.file_path') && npx prettier --write --ignore-unknown \"$f\"" }]
      }
    ]
  }
}
```

Dopo ogni modifica a un file, Claude Code lancia il formattatore.<br>
<span class="muted">Non decide il modello: lo garantisce il programma.</span>

<!-- tags: all -->

---

# Demo dal vivo

<span class="muted">make demo1 · make demo2 · make demo3</span>

<!-- tags: all -->

---

## Demo 1 — una singola chiamata

<div class="live" data-demo="1"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Spiega in tre brevi punti cos'è la finestra di contesto di un LLM.</span></div>

Un prompt entra, una risposta esce. **Nessuno strumento, nessun ciclo.**

<!-- tags: all -->

---

## Demo 2 — l'uso di uno strumento

<div class="live" data-demo="2"><code class="live-cmd-src">cd demo/store &amp;&amp; claude -p "…" --tools Read --allowedTools "Read(./**)"</code><span class="live-prompt-src">Buongiorno, sono il signor Rossi. Dove sono i miei ordini e quando arriveranno? Il database degli ordini è orders.json.</span></div>

Claude **chiede** lo strumento `Read`, il programma lo **esegue** e gli ridà il risultato.

<!-- tags: all -->

---

## Dietro le quinte — il ciclo nel codice

```python
while True:
    response = client.messages.create(..., tools=TOOLS, messages=messages)
    tool_calls = [b for b in response.content if b.type == "tool_use"]
    if not tool_calls:
        break                                   # risposta finale
    messages.append({"role": "assistant", "content": response.content})
    messages.append({"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": c.id, "content": run(c)}
        for c in tool_calls
    ]})
```

È quello che Claude Code (o il tool runner dell'SDK) fa per noi.

<!-- tags: all -->

---

## Demo 3 — un agente autonomo

<div class="live" data-demo="3"><code class="live-cmd-src">cd demo/workspace &amp;&amp; claude -p "…" --tools Read,Glob,Grep --allowedTools "Read(./**)" Glob Grep</code><span class="live-prompt-src">Cerca in questa cartella una richiesta del direttore commerciale e portala a termine.</span></div>

<span class="muted">Solo lettura: `report.md` si salva solo se una persona approva.</span>

<!-- tags: all -->

---

## Commenti senza numeri di US

<div class="cols">
<div><span class="tag">Prima</span>
<pre class="skill"><code class="nohighlight" data-noescape><span class="d">/// Bug #8109 (US-TECH-CLASSRULE):
/// applica la regola di classe.</span>
public bool Apply(Document doc)</code></pre></div>
<div><span class="tag ok">Dopo</span>
<pre class="skill"><code class="nohighlight" data-noescape><span class="d">/// Applica la regola di classe
/// al documento di ricezione.</span>
public bool Apply(Document doc)</code></pre></div>
</div>

<div class="agent-tools doc3 tight">
<div><span class="tag">Regola</span><div class="dc-t">in <code>.claude/rules/</code>, letta da Claude</div><div class="dc-ex">il commento dice cosa fa, non da quale US nasce</div></div>
<div><span class="tag">Il work item sta nel commit</span><div class="dc-t">e nella PR</div><div class="dc-ex"><code>fix(picking): corretta la regola di classe (#8109)</code></div></div>
</div>

<!-- tags: all -->

---

# 4. Le trappole

### Anche l'agente usa euristiche

<div class="path">
  <div><b>1</b>Che cos'è<span class="rng">4-37</span></div>
  <div><b>2</b>Come funziona<span class="rng">38-75</span></div>
  <div><b>3</b>Governance<span class="rng">76-150</span></div>
  <div class="here"><b>4</b>Le trappole<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

## Confabulazioni <span class="muted">(le chiamano allucinazioni)</span>

Una risposta convincente ma falsa.

```csharp
if (string.IsNullOrBlank(nome)) return;   // non esiste in .NET
```

<span class="muted">Esempio: il metodo vero è `string.IsNullOrWhiteSpace`. Il nome inventato è plausibile, quindi convince.</span>

<!-- tags: all -->

---

## Perché succede

Il modello completa con ciò che è probabile,

invece di dire «non so».

<span class="muted">Per questo: verifica.</span>

<!-- tags: all -->

---

## Più la chat è lunga, peggio va

<div class="ctx">
  <div class="ctx-outside">…</div>
  <div class="ctx-window">
    <div class="fade">istruzioni</div>
    <div class="fade">vecchi messaggi</div>
    <div>messaggi recenti</div>
    <div>risposta</div>
  </div>
</div>

Il modello perde dettagli e confonde le cose.

<p class="below">Esempio: dopo ore di lavoro, una regola data all'inizio non viene più rispettata. Compattare = riassumere le parti vecchie per continuare.</p>

<!-- tags: all -->

---

## Razionalità limitata

Non possiamo elaborare tutte le informazioni.

Non possiamo prevedere tutti i risultati.

<span class="muted">Herbert Simon – Nobel per l'economia 1978</span>

<!-- tags: all -->

---

## Come si progetta un sistema AI?

<div class="cols">
<div><span class="tag">Risorse scarse</span><br>Un sistema AI lavora quasi sempre con dati limitati. Non vede tutto quello che succede.</div>
<div><span class="tag">Euristiche</span><br>Regole pratiche per decidere senza sapere tutto.</div>
<div><span class="tag">Satisficing</span><br>Una soluzione sufficiente invece della migliore.</div>
</div>

<!-- tags: all -->

---

## Bug Fix

Una variante dell'ancoraggio: l'ancora è la nostra opinione.

> "Penso che il problema nel mio codice sia nella funzione di login, puoi controllare?"

Il modello rischia di concentrarsi lì e trovare "conferme", anche se il bug è altrove.

<!-- tags: all -->

---

## Dove guarda il modello

```mermaid
flowchart LR
    P["Prompt:<br/>'il problema è nel login'"] --> G[Il modello guarda<br/>solo il login]
    G --> C[Trova 'conferme']
    B[Il bug vero: altrove,<br/>mai controllato]
```

<!-- tags: all -->

---

## Ancoraggio + compiacenza

<div class="cols">
<div><span class="tag">Ancoraggio</span><br>parte dalla tua ipotesi</div>
<div><span class="tag">Compiacenza</span><br>tende a darti ragione</div>
</div>

Una risposta che conferma quello che pensavi già.

<!-- tags: all -->

---

## L'ancora pericolosa non è quella assurda, che il modello smaschera.

È quella credibile, che sposta la risposta senza che nessuno se ne accorga.

<!-- tags: all -->

---

## Lisca di pesce (Ishikawa)

Kaoru Ishikawa, controllo qualità, anni '60: prima tutte le cause possibili, poi si verifica.

<svg class="fishbone" viewBox="0 0 1100 400" role="img" aria-label="Lisca di pesce: sei cause portano all'effetto">
  <defs><marker id="fb-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path class="arrowhead" d="M0,0 L10,5 L0,10 z"/></marker></defs>
  <path class="tail" d="M20,140 L80,200 L20,260 z"/>
  <line class="spine" x1="80" y1="200" x2="835" y2="200" marker-end="url(#fb-arrow)"/>
  <line class="bone" x1="185" y1="70" x2="280" y2="200"/>
  <g class="cause"><rect x="125" y="20" width="120" height="50" rx="10"/><text x="185" y="54" text-anchor="middle">Codice</text></g>
  <line class="bone" x1="185" y1="330" x2="280" y2="200"/>
  <g class="cause"><rect x="140" y="330" width="90" height="50" rx="10"/><text x="185" y="364" text-anchor="middle">Dati</text></g>
  <line class="bone" x1="425" y1="70" x2="520" y2="200"/>
  <g class="cause"><rect x="305" y="20" width="240" height="50" rx="10"/><text x="425" y="54" text-anchor="middle">Configurazione</text></g>
  <line class="bone" x1="425" y1="330" x2="520" y2="200"/>
  <g class="cause"><rect x="350" y="330" width="150" height="50" rx="10"/><text x="425" y="364" text-anchor="middle">Ambiente</text></g>
  <line class="bone" x1="665" y1="70" x2="760" y2="200"/>
  <g class="cause"><rect x="575" y="20" width="180" height="50" rx="10"/><text x="665" y="54" text-anchor="middle">Dipendenze</text></g>
  <line class="bone" x1="665" y1="330" x2="760" y2="200"/>
  <g class="cause"><rect x="538" y="330" width="255" height="50" rx="10"/><text x="665" y="364" text-anchor="middle">Servizi esterni</text></g>
  <g class="head"><rect x="845" y="140" width="240" height="120" rx="16"/><text x="965" y="192" text-anchor="middle">Effetto:</text><text x="965" y="230" text-anchor="middle">il login fallisce</text></g>
</svg>

La nostra ipotesi diventa una lisca tra le altre, non la risposta.

<!-- tags: all -->

---

## Passo 1 – Estrazione

<div class="prompt">

Dal ticket seguente separa:

- FATTI OSSERVATI (cosa è successo, quando, a chi, messaggi d'errore)
- IPOTESI O VALUTAZIONI di chi ha scritto il ticket

Non proporre ancora cause né soluzioni.

[testo del ticket]

</div>

<!-- tags: all -->

---

## Passo 2 – Diagnosi

<div class="prompt">

Partendo solo dai fatti osservati qui sotto, elenca almeno 4 cause possibili, indipendenti tra loro. Per ciascuna indica quale verifica concreta (log, query, test) la confermerebbe o la escluderebbe.
Solo alla fine confronta le cause con l'ipotesi del service desk.

[fatti estratti]<br>
[log / stack trace / diff dell'ultimo deploy]

</div>

<!-- tags: all -->

---

## Euristica della familiarità

> "Ne ho già sentito parlare, quindi è migliore."

<div class="cols">
<div>

Prompt: "Serializza l'ordine in JSON."

```csharp
using Newtonsoft.Json;
JsonConvert.SerializeObject(ordine);
```

✓ La più vista in addestramento

</div>
<div>

Scegliamo quello che riconosciamo.

Nel codice: il modello propone la libreria che ha visto più spesso, non quella del progetto.

Il repo usa già System.Text.Json: ora ci sono due librerie per la stessa cosa.

</div>
</div>

<!-- tags: all -->

---

## Satisficing

> "Va bene così."

<div class="cols">
<div>

✗ Test rosso<br>
NullReferenceException in CalcolaGiacenza

```csharp
try { CalcolaGiacenza(udc); }
catch { }
```

✓ Build verde: va bene così

</div>
<div>

Una soluzione sufficiente invece della migliore.

Nel codice: il test diventa verde, la causa resta.

La soluzione migliore, mai cercata: perché udc è null? La causa è nella query che la carica.

</div>
</div>

<!-- tags: all -->

---

## Anche l'AI usa euristiche

Decide con regole pratiche, come noi.

E come noi eredita i pregiudizi dai dati.

<!-- tags: all -->

---

## Rischi e guardrail

| Rischio | Mitigazione |
|---|---|
| Azioni sbagliate o distruttive | Strumenti col minimo privilegio, sandbox, approvazioni |
| Prompt injection dai dati | Trattare l'output degli strumenti come dati, non istruzioni |
| Costi e cicli senza fine | Limiti di turni, budget, livello di "effort" |
| Numeri inventati | Strumenti deterministici per i calcoli esatti |
| Dati che escono dall'azienda | Scegliere cosa entra nel contesto, policy chiare |
| Difficile da capire cosa è successo | Tracciare ogni chiamata a strumento, valutazioni (eval) |

<!-- tags: all -->

---

## I limiti

Sbaglia, a volte con sicurezza.

Costa: ogni token si paga.

I dati che gli diamo escono dall'azienda.

<!-- tags: all -->

---

## Cosa non delegare

Decisioni e responsabilità.

Rilasci senza controllo.

Dati dei clienti senza verifica.

<!-- tags: all -->

---

## La responsabilità resta nostra

L'agente propone, la persona decide.

<!-- tags: all -->

---

# Grazie

### Domande?

<span class="muted">Codice e slide: github.com/janmaru/ai-agentic</span>

<!-- tags: all -->

---

## Il prompt: claude -p

<div class="live" data-demo="1" data-tokens="1" data-out="170"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Sia la luce.</span></div>

`claude -p` (print): modalità **non interattiva**. Esegue il prompt, stampa la risposta ed esce. Con `--continue` riprende la conversazione.

<!-- tags: all -->
