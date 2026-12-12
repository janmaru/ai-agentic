# <span class="aaa">A</span>utonomous <span class="aaa">A</span>I <span class="aaa">A</span>gent

### <span class="cover-sub">One year of coding without writing code</span>

Note: Goal: understand what an agent is, how it works inside, what pitfalls it has, and see one live.

<!-- lang: en -->
<!-- tags: all -->

---

## Who I am

<div class="passport">
  <img class="pp-bg" src="img/passaporto.jpg" alt="An open passport with a photo box and three lines">
  <img class="pp-photo" src="img/mauro.jpg" alt="Mauro Ghiani">
  <svg class="pp-stamp" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="46"/><circle cx="50" cy="50" r="38"/><circle cx="50" cy="50" r="24"/><path class="pp-code" d="M41 42 L32 50 L41 58 M55 40 L45 60 M59 42 L68 50 L59 58"/></svg>
  <div class="pp-line pp-name"><span class="pp-lbl">Surname:</span> Mauro Ghiani</div>
  <div class="pp-line pp-role"><span class="pp-lbl">Job:</span> Senior Software Developer</div>
  <div class="pp-line pp-motto"><span class="pp-lbl">Notes:</span><br>I used to write code.<br>Now I read context.</div>
  <div class="pp-line pp-co"><span class="pp-lbl">Destination:</span> Unknown</div>
</div>

<!-- tags: all -->

---

## What we will talk about

<div class="path agenda">
  <div><b>01</b>What an agent is<span class="rng">4-37</span></div>
  <div><b>02</b>How an agent works<span class="rng">38-75</span></div>
  <div><b>03</b>How to govern an agent<span class="rng">76-150</span></div>
  <div><b>04</b>The pitfalls of agents<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

# 1. What is an agent?

<div class="path">
  <div class="here"><b>1</b>What is it<span class="rng">4-37</span></div>
  <div><b>2</b>How it works<span class="rng">38-75</span></div>
  <div><b>3</b>Governance<span class="rng">76-150</span></div>
  <div><b>4</b>The pitfalls<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

## The prime agent

<img src="img/creazione.jpg" alt="The Creation of Adam, in an orange net" style="width:80%; aspect-ratio:1200/540; object-fit:cover; object-position:center 52%; mix-blend-mode:multiply; display:block; margin:0 auto;">

> “Let there be light.” And there was light.
> <small>Genesis 1:3</small>

<!-- tags: all -->

---

## Black box

<div class="cli-frame">
  <div class="agent">
    <div class="agent-io">prompt</div>
    <div class="agent-arrow">→</div>
    <div class="agent-core black iface">
      <div class="black-q">Agent<br><span class="black-sub">(Claude Code)</span></div>
      <div class="seg-row">
        <div class="seg"><span class="seg-dot"></span><code>claude -p</code></div>
        <div class="seg"><span class="seg-dot"></span><code>--tools</code></div>
        <div class="seg"><span class="seg-dot"></span><code>--continue</code></div>
      </div>
      <div class="seg-caption">public interface</div>
    </div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out">&amp;lt;code&amp;gt;</div>
  </div>
</div>

<!-- tags: all -->

---

## The syllogism

<div class="myth">
  <div class="myth-line">The agent is a black box: anyone can use it.</div>
  <div class="myth-line">A prompt can generate code.</div>
  <div class="myth-line myth-end"><span class="myth-so">∴</span> Anyone can <span class="myth-err">be a software engineer</span>.</div>
</div>

<!-- tags: all -->

---

## Everyone can code

<div class="myth-pic">
  <img src="img/topo-cuoco.jpg" alt="A mouse in a chef's hat in front of a pot and a laptop, drawn in an orange and blue net" style="width:80%; aspect-ratio:4/3; object-fit:contain; mix-blend-mode:multiply; display:block; margin:0 auto; max-height:460px;">
</div>

> “Anyone can cook.”
> <small>Ratatouille, 2007</small>

<!-- tags: all -->

---

## Prompt Engineering

<div class="cli-frame">
  <div class="agent">
    <div class="agent-io wide fragment" data-fragment-index="0">create an ecommerce site like amazon</div>
    <div class="agent-arrow fragment" data-fragment-index="0">→</div>
    <div class="agent-core black iface">
      <div class="black-q">Agent<br><span class="black-sub">(Claude Code)</span></div>
    </div>
    <div class="agent-arrow fragment" data-fragment-index="1">→</div>
    <div class="agent-io out mock fragment" data-fragment-index="1">
    <svg viewBox="0 0 190 158" role="img" aria-label="An ecommerce site painted as an abstract picture: the top bar is a blue wave, the logo a red circle, the search bar an ellipse crossed by a line, the cart a star; below, in place of the banner and the products, blots, circles, a triangle and a crescent">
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

## The system is not reliable

<svg class="ur" viewBox="0 0 1180 492" role="img" aria-label="The prompt «create an ecommerce site like amazon» with two empty boxes: «like amazon» leads to ambiguous natural language, the empty boxes to missing specifications, the whole prompt to the model that chooses by probability">
  <defs><marker id="ur-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker><marker id="ur-arr-pe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker><marker id="ur-arr-mo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker></defs>
  <rect class="ur-box" x="60" y="10" width="880" height="80" rx="14"/>
  <text class="ur-txt" x="85" y="62">create an ecommerce site</text>
  <text class="ur-txt" x="530" y="62">like amazon</text>
  <path class="ur-amb" d="M530 76 q8 -7 16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0 t16 0"/>
  <rect class="ur-gap" x="745" y="30" width="80" height="44" rx="8"/><text class="ur-q" x="785" y="62">?</text>
  <rect class="ur-gap" x="841" y="30" width="80" height="44" rx="8"/><text class="ur-q" x="881" y="62">?</text>
  <path class="ur-link pe" d="M626 86 C626 150 200 130 200 186" marker-end="url(#ur-arr-pe)"/>
  <path class="ur-link pe" d="M833 76 C833 150 590 130 590 186" marker-end="url(#ur-arr-pe)"/>
  <path class="ur-link mo" d="M940 50 H980 V186" marker-end="url(#ur-arr-mo)"/>
  <rect class="ur-pe" x="6" y="160" width="778" height="306" rx="18"/>
  <rect class="ur-pe-bg" x="235" y="446" width="320" height="42" rx="21"/><text class="ur-pe-t" x="395" y="476">Prompt Engineering</text>
  <rect class="ur-card" x="20" y="192" width="360" height="240" rx="14"/>
  <text class="ur-h" x="200" y="236">Natural language</text>
  <rect class="ur-chip" x="34" y="258" width="96" height="36" rx="18"/><text class="ur-c" x="82" y="283">the look?</text>
  <rect class="ur-chip" x="136" y="258" width="120" height="36" rx="18"/><text class="ur-c" x="196" y="283">the catalog?</text>
  <rect class="ur-chip" x="262" y="258" width="104" height="36" rx="18"/><text class="ur-c" x="314" y="283">the scale?</text>
  <text class="ur-s" x="200" y="356">redundant and ambiguous:</text>
  <text class="ur-s" x="200" y="390">one sentence, many readings</text>
  <rect class="ur-card" x="410" y="192" width="360" height="240" rx="14"/>
  <text class="ur-h" x="590" y="236">Specifications</text>
  <rect class="ur-chip gap" x="424" y="258" width="110" height="36" rx="8"/><text class="ur-c" x="479" y="283">payments?</text>
  <rect class="ur-chip gap" x="540" y="258" width="116" height="36" rx="8"/><text class="ur-c" x="598" y="283">languages?</text>
  <rect class="ur-chip gap" x="662" y="258" width="92" height="36" rx="8"/><text class="ur-c" x="708" y="283">users?</text>
  <text class="ur-s" x="590" y="356">what you don't write,</text>
  <text class="ur-s" x="590" y="390">the model guesses</text>
  <rect class="ur-card stoch" x="800" y="192" width="360" height="240" rx="14"/>
  <text class="ur-h" x="980" y="236">Model</text>
  <text class="ur-c l" x="830" y="272">site A</text><rect class="ur-bar" x="900" y="256" width="138" height="20" rx="4"/><text class="ur-c l" x="1048" y="272">46%</text>
  <text class="ur-c l" x="830" y="302">site B</text><rect class="ur-bar" x="900" y="286" width="93" height="20" rx="4"/><text class="ur-c l" x="1003" y="302">31%</text>
  <text class="ur-c l" x="830" y="332">site C</text><rect class="ur-bar" x="900" y="316" width="69" height="20" rx="4"/><text class="ur-c l" x="979" y="332">23%</text>
  <text class="ur-s" x="980" y="378">reasons in probabilities:</text>
  <text class="ur-s" x="980" y="412">same prompt, different sites</text>
</svg>

<p class="below muted">indicative example</p>

<!-- tags: all -->

---

## Reliability

<p class="tg-def">producing <b class="tg-w">correct</b> and <b class="tg-w">consistent</b> results</p>

<p class="rel-q">What is the Unix epoch?</p>

<div class="rel" role="img" aria-label="The question “What is the Unix epoch?” asked three times: the right date written three different ways (correct, not consistent), always the same wrong date (consistent, not correct), always the right date in the same format (reliable)">
  <div class="rel-col"><div class="rel-ans"><span class="rel-a">01/01/1970</span><span class="rel-a">1 January 1970</span><span class="rel-a">1970-01-01</span></div><p class="rel-label">correct, not consistent</p></div>
  <div class="rel-col off"><div class="rel-ans"><span class="rel-a">12/31/1969</span><span class="rel-a">12/31/1969</span><span class="rel-a">12/31/1969</span></div><p class="rel-label">consistent, not correct*</p></div>
  <div class="rel-col ok"><div class="rel-ans"><span class="rel-a">01/01/1970</span><span class="rel-a">01/01/1970</span><span class="rel-a">01/01/1970</span></div><p class="rel-label">reliable</p></div>
</div>

<p class="rel-note">* Midnight UTC read in a time zone west of Greenwich.</p>

<!-- tags: all -->

---

## The risks of an unreliable system

<p class="rm-q">Anatomy of risk</p>

<svg class="rm" viewBox="0 0 1000 480" role="img" aria-label="Three by three risk matrix, likelihood across and impact up, from white to orange. The risk, a DROP TABLE on PostgreSQL run by the agent, sits in the high and likely cell: preventing (no DROP permission) moves it to a lower likelihood, mitigating (point-in-time recovery) to a lower impact"><defs><marker id="rm-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z"/></marker></defs><rect class="rm-c s2" x="300" y="80" width="110" height="110"/><rect class="rm-c s3" x="410" y="80" width="110" height="110"/><rect class="rm-c s4" x="520" y="80" width="110" height="110"/><rect class="rm-c s1" x="300" y="190" width="110" height="110"/><rect class="rm-c s2" x="410" y="190" width="110" height="110"/><rect class="rm-c s3" x="520" y="190" width="110" height="110"/><rect class="rm-c s0" x="300" y="300" width="110" height="110"/><rect class="rm-c s1" x="410" y="300" width="110" height="110"/><rect class="rm-c s2" x="520" y="300" width="110" height="110"/><text class="rm-tick" x="355" y="440">low</text><text class="rm-tick end" x="286" y="363">low</text><text class="rm-tick" x="465" y="440">medium</text><text class="rm-tick end" x="286" y="253">medium</text><text class="rm-tick" x="575" y="440">high</text><text class="rm-tick end" x="286" y="143">high</text><text class="rm-axis" x="465" y="476">likelihood →</text><text class="rm-axis" transform="translate(170 245) rotate(-90)">impact →</text><path class="rm-move" d="M551 135 H330" marker-end="url(#rm-arr)"/><text class="rm-way" x="300" y="58"><tspan class="rm-w">← prevent</tspan><tspan class="rm-s"> · no DROP permission</tspan></text><path class="rm-move" d="M575 159 V365" marker-end="url(#rm-arr)"/><text class="rm-way" x="654" y="355"><tspan class="rm-w">↓ mitigate</tspan></text><text class="rm-way rm-s" x="654" y="385">point-in-time recovery</text><circle class="rm-risk" cx="575" cy="135" r="16"/><text class="rm-what" x="654" y="135">DROP TABLE</text><text class="rm-way rm-s" x="654" y="163">on PostgreSQL</text></svg>

<!-- tags: all -->

---

## Who watches the watchmen?

<div class="tt">
  <img class="turtles" src="img/tartarughe-globo.jpg" alt="The globe, with blue oceans, on the shell of a turtle, which stands on another turtle; below, the hint of a third turtle">
  <div class="tt-talk">
  <p class="tt-line"><span class="tt-who">the old lady</span>“<span class="tt-hl">You've talked a load of nonsense:</span> the Earth rests on the shell of a great turtle.”</p>
  <p class="tt-line q"><span class="tt-who">the astronomer</span>“And what does the turtle rest on?”</p>
  <p class="tt-line end"><span class="tt-who">the old lady</span>“Obviously: on another turtle.”</p>
  </div>
</div>

Note:
An old lady goes to hear an astronomer talk about the solar system. After two hours she raises her hand: “You've said a load of nonsense, the Earth rests on the shell of a great turtle.” The astronomer laughs: “Fine, but what does the turtle rest on?” And she says: “Obviously, on another turtle.”

<!-- tags: all -->

---

<!-- .slide: class="example" -->

## Code and documentation

<div class="ex-corner"><span>Example</span></div>

<p class="rm-q">Who guarantees they are consistent?</p>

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

<p class="dv-file">docs/sconto.md <span class="dv-gen">generated by the agent</span></p>
<div class="dv-doc"><b>Discount</b><br>Orders <span class="dv-x">of €100 or more</span> get a 10% discount.<div class="dv-impl">⇒ <code>totale <span class="dv-ring">&amp;gt;=</span> 100</code></div></div>

</div>
</div>

<p class="dv-cap">Total €100: the code gives no discount, the documentation says it does.</p>

<!-- tags: all -->

---

## Governance\*

<svg class="nist" viewBox="0 0 1080 420" role="img" aria-label="The NIST AI Risk Management Framework: three functions in a row, Map (the risks), Measure (control, in orange), Manage (prevent, mitigate), resting on a cross-cutting Govern band: policies, roles, responsibilities, processes"><defs><marker id="nist-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z"/></marker></defs><rect class="nist-box" x="60" y="30" width="260" height="150" rx="16"/><text class="nist-name" x="190" y="100">Map</text><text class="nist-sub" x="190" y="140">the risks</text><path class="nist-link" d="M334 105 H396" marker-end="url(#nist-arr)"/><rect class="nist-box ctl" x="410" y="30" width="260" height="150" rx="16"/><text class="nist-name ctl" x="540" y="100">Measure</text><text class="nist-sub ctl" x="540" y="140">control</text><path class="nist-link" d="M684 105 H746" marker-end="url(#nist-arr)"/><rect class="nist-box" x="760" y="30" width="260" height="150" rx="16"/><text class="nist-name" x="890" y="100">Manage</text><text class="nist-sub" x="890" y="140">prevent, mitigate</text><rect class="nist-gov" x="40" y="204" width="1000" height="130" rx="16"/><text class="nist-name" x="540" y="264">Govern</text><text class="nist-sub" x="540" y="304">policies · roles · responsibilities · processes</text><text class="nist-src" x="540" y="378">* NIST AI Risk Management Framework (AI RMF 1.0), January 2023</text></svg>

<!-- tags: all -->

---

## Governance

<div class="scene">
<img class="land" src="img/campagna.jpg" alt="A white country road, with wheel ruts and grass along its edges, winding through Tuscan hills with cypress trees">
<div class="post">
  <div class="sign no">It does not make<br>a system <b>reliable</b>.</div>
  <div class="sign yes">It makes the risk<br><b>governable</b>.</div>
</div>
</div>

<!-- tags: all -->

---

## Opening the black box

<p class="rm-q">To govern it, we need to know what’s inside.</p>

<img class="jack-img" src="img/jack-in-the-box.jpg" alt="A jack-in-the-box: out of the blue box marked AGENT AI, just opened, a very colourful jester springs up on a coil, laughing with open arms">

<!-- tags: all -->

---

## Inside the black box

<div class="cli-frame">
  <div class="agent">
    <div class="agent-io">prompt</div>
    <div class="agent-arrow">→</div>
    <div class="agent-core black iface open">
      <div class="agent-inner">
        <div class="agent-box fill-a">generative<span class="box-sub">the model</span></div>
        <div class="agent-loop duo"><span class="to-det">→</span><span class="to-gen">←</span></div>
        <div class="agent-box fill-b">deterministic<span class="box-sub">the scripts</span></div>
      </div>
      <div class="black-cover fragment fade-out"><div class="black-q">Agent<br><span class="black-sub">(Claude Code)</span></div></div>
      <div class="seg-row">
        <div class="seg"><span class="seg-dot"></span><code>claude -p</code></div>
        <div class="seg"><span class="seg-dot"></span><code>--tools</code></div>
        <div class="seg"><span class="seg-dot"></span><code>--continue</code></div>
      </div>
      <div class="seg-caption">public interface</div>
    </div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out">&amp;lt;code&amp;gt;</div>
  </div>
</div>

<!-- tags: all -->

---

## A difference in philosophy

<div class="cols var">
<div class="var-box det"><span class="tag det">deterministic</span><p><b>Same input, same output.</b></p><div class="var-ex"><code>random(seed=42)</code><div class="var-runs"><span>→ 7</span><span>→ 7</span><span>→ 7</span></div></div><p class="var-note">if it changes, the input changed</p></div>
<div class="var-box sto"><span class="tag sto">stochastic</span><p><b>Same input, a distribution.</b></p><div class="var-ex"><code class="var-q">“The sky is …”</code><div class="var-dist"><span class="var-w">blue</span><span class="var-bar" style="width:100%"></span><span class="var-p">62%</span><span class="var-w">grey</span><span class="var-bar" style="width:44%"></span><span class="var-p">27%</span><span class="var-w">red</span><span class="var-bar" style="width:18%"></span><span class="var-p">11%</span></div></div><p class="var-note">the variation is in the process</p></div>
</div>

<p class="var-foot">What matters is where the variation comes from.</p>

<p class="below muted">indicative example</p>

<!-- tags: all -->

---

## Deterministic systems

<p class="below muted">Same initial conditions, same result.</p>

<div class="ml pair">
  <div class="ml-col">
    <div class="ml-box">Data</div>
    <div class="ml-box focus det">Program</div>
  </div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Computer</div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Result</div>
</div>

The rules are written by a dev.

<p class="below muted"><code>random()</code> is an initial condition: with the same seed, the result repeats.</p>

<!-- tags: all -->

---

## Generative is stochastic

<div class="stairs">
  <div class="step s1"><b>random</b><span>you don’t know which outcome, but you know the possible ones</span></div>
  <div class="step s2"><b>probabilistic</b><span class="step-f">p : Ω → [0, 1]</span><span>assigns each element of the sample space a measure</span></div>
  <div class="step s3 top"><b>stochastic</b><span class="step-f">{X<sub>t</sub>}<sub>t ∈ T</sub></span><span>random variables indexed by one or more parameters, often time</span><span class="step-ex">e.g. the random walk</span></div>
</div>

<p class="stairs-close">It picks one token at a time: same prompt, a different path.</p>

<!-- tags: all -->

---

<!-- .slide: class="corner" -->

## Random

<img src="img/dado-carta.jpg" alt="A die resting on a five and a fanned deck of cards with the ace of hearts drawn" class="dado-carta">

<!-- tags: all -->

---

<!-- .slide: class="corner" -->

## Probabilistic

<img src="img/probabilistico.jpg" alt="Six low bars, each with probability 1/6, one per face of the die, on an axis from 0 to 1" class="prob-img">

<!-- tags: all -->

---

<!-- .slide: class="corner" -->

## Stochastic

<div class="walk">
<img src="img/stocastico.jpg" alt="Many broken trajectories starting from the same point and fanning out over time, one highlighted" class="prob-img">
<span class="walk-start">prompt</span>
<span class="walk-axis">one token after another →</span>
<span class="walk-ends">different answers</span>
</div>

<!-- tags: all -->

---

<!-- .slide: class="corner" -->

## Stochastic

<div class="coin-row">
<figure><img src="img/moneta-osho.jpg" alt="A coin with an embossed profile"><figcaption><b class="emp">39%</b>empirical probability</figcaption></figure>
<figure><img src="img/griglia-lanci.jpg" alt="A grid of 90 flips: heads as a net, tails as an outline only"><figcaption>90 flips: one realization<br>of a stochastic process</figcaption></figure>
</div>

Random behavior over time.

<!-- tags: all -->

---

## Stochastic systems

<p class="below muted">Same initial conditions, different results.</p>

<div class="ml pair">
  <div class="ml-col">
    <div class="ml-box">Examples</div>
    <div class="ml-cap">“Before the release, run the …”</div>
    <div class="ml-box">Expected answers</div>
    <div class="ml-cap out">tests</div>
  </div>
  <div class="agent-arrow">→</div>
  <div class="ml-box">Neural network</div>
  <div class="agent-arrow">→</div>
  <div class="ml-box focus">Model</div>
</div>

The rules are found by the machine.

<!-- tags: all -->

---

## Learning is a cycle

<svg class="lc" viewBox="0 0 1100 440" role="img" aria-label="The learning loop: the context goes into the model, the prediction “commit” is wrong against the expected “tests”, the cost measures the error and falls from 100 to 0 as the loop repeats, the optimizer corrects the model’s weights and the loop starts again">
<defs><marker id="lc-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z"/></marker></defs>
<text class="lc-in" x="505" y="40">Before the release, run the …</text>
<path class="lc-link" d="M505 54 V104" marker-end="url(#lc-arr)"/>
<rect class="lc-model" x="355" y="110" width="300" height="110" rx="16"/>
<text class="lc-h model" x="505" y="160">Model</text>
<text class="lc-s model" x="505" y="194">(transformer)</text>
<path class="lc-link" d="M659 165 H764" marker-end="url(#lc-arr)"/>
<text class="lc-l" x="711" y="150">prediction</text>
<rect class="lc-box" x="770" y="120" width="150" height="90" rx="14"/>
<text class="lc-tok" x="845" y="160">commit</text>
<text class="lc-x" x="845" y="196">✗</text>
<rect class="lc-box" x="940" y="120" width="150" height="90" rx="14"/>
<text class="lc-tok" x="1015" y="160">tests</text>
<text class="lc-s" x="1015" y="194">expected</text>
<path class="lc-link" d="M930 214 V276" marker-end="url(#lc-arr)"/>
<rect class="lc-box" x="800" y="282" width="260" height="140" rx="14"/>
<text class="lc-h" x="930" y="320">Cost (error)</text>
<text class="lc-n" x="834" y="354">100</text>
<polyline class="lc-curve" points="862,348 876,358 890,367 904,373 918,379 932,383 946,386 960,389 974,391 988,393 1002,394 1016,396 1030,396"/>
<text class="lc-n" x="1044" y="404">0</text>
<path class="lc-link" d="M796 352 H364" marker-end="url(#lc-arr)"/>
<rect class="lc-box" x="60" y="300" width="300" height="104" rx="14"/>
<text class="lc-h" x="210" y="342">Optimizer</text>
<text class="lc-s" x="210" y="378">corrects the weights</text>
<path class="lc-link" d="M210 296 V165 H349" marker-end="url(#lc-arr)"/>
</svg>

<p class="lc-close">Like cat / not cat (<i>labeled</i>), but with ~200,000 classes (<i>self-supervised</i>): one per token.</p>

<!-- tags: all -->

---

## A network and its weights

<div class="nn-pair">
<div>

<svg class="nn-svg" viewBox="0 0 1000 440" role="img" aria-label="A small neural network: the last tokens of the prompt as inputs, four hidden nodes, two tokens as outputs; every connection has a weight">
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
  <text x="355" y="58" class="nn-w">0.8</text>
  <text x="300" y="153" class="nn-w">−0.3</text>
  <text x="355" y="385" class="nn-w">0.5</text>
  <text x="690" y="148" class="nn-w">1.2</text>
  <text x="668" y="336" class="nn-w">−0.7</text>
  <text x="210" y="34" class="nn-more">⋮</text>
  <circle cx="210" cy="70" r="22" class="nn-bg"/>
  <circle cx="210" cy="70" r="22" class="nn-node"/>
  <text x="172" y="78" class="nn-tok" text-anchor="end">release</text>
  <circle cx="210" cy="165" r="22" class="nn-bg"/>
  <circle cx="210" cy="165" r="22" class="nn-node"/>
  <text x="172" y="173" class="nn-tok" text-anchor="end">,</text>
  <circle cx="210" cy="260" r="22" class="nn-bg"/>
  <circle cx="210" cy="260" r="22" class="nn-node"/>
  <text x="172" y="268" class="nn-tok" text-anchor="end">run</text>
  <circle cx="210" cy="355" r="22" class="nn-bg"/>
  <circle cx="210" cy="355" r="22" class="nn-node"/>
  <text x="172" y="363" class="nn-tok" text-anchor="end">the</text>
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
  <text x="828" y="168" class="nn-tok">tests</text>
  <circle cx="790" cy="264" r="22" class="nn-bg"/>
  <circle cx="790" cy="264" r="22" class="nn-node"/>
  <text x="828" y="272" class="nn-tok">commit</text>
  <text x="790" y="330" class="nn-more">⋮</text>
</svg>

</div>
<div>

<svg class="gd-svg" viewBox="0 0 600 600" role="img" aria-label="Gradient descent: the ball rolls down the error curve, one step at a time, toward the minimum">
  <defs><marker id="gd-m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="gd-fill"/></marker></defs>
  <line x1="70" y1="540" x2="570" y2="540" class="gd-axis"/>
  <line x1="70" y1="540" x2="70" y2="40" class="gd-axis"/>
  <text x="570" y="588" class="gd-lbl" text-anchor="end">weight</text>
  <text x="88" y="52" class="gd-lbl">error</text>
  <polyline points="100,90.0 110,123.2 120,154.9 130,185.1 140,213.9 150,241.1 160,266.9 170,291.3 180,314.1 190,335.5 200,355.4 210,373.8 220,390.8 230,406.3 240,420.3 250,432.8 260,443.9 270,453.5 280,461.6 290,468.2 300,473.4 310,477.1 320,479.3 330,480.0 340,479.3 350,477.1 360,473.4 370,468.2 380,461.6 390,453.5 400,443.9 410,432.8 420,420.3 430,406.3 440,390.8 450,373.8 460,355.4 470,335.5 480,314.1 490,291.3 500,266.9 510,241.1 520,213.9 530,185.1 540,154.9 550,123.2 560,90.0" class="gd-curve"/>
  <line x1="107" y1="140" x2="170" y2="305" class="gd-arrow" marker-end="url(#gd-m)"/>
  <line x1="184" y1="335" x2="227" y2="403" class="gd-arrow" marker-end="url(#gd-m)"/>
  <line x1="249" y1="428" x2="282" y2="452" class="gd-arrow" marker-end="url(#gd-m)"/>
  <circle cx="115" cy="139.2" r="11" class="gd-dot"/>
  <circle cx="190" cy="335.5" r="11" class="gd-dot"/>
  <circle cx="250" cy="432.8" r="11" class="gd-dot"/>
  <circle cx="310" cy="477.1" r="11" class="gd-dot"/>
  <text x="350" y="522" class="gd-lbl gd-min" text-anchor="middle">minimum</text>
</svg>

<p class="gd-note">Finding the minimum error:<br><i>gradient descent</i></p>

</div>
</div>

<p class="below">Every connection has a weight: a number. Learning means finding the right weights.</p>

<!-- tags: all -->

---

## The next token

<p class="rm-q">It does not answer: it restarts from the prompt and adds a token.</p>

<svg class="nx-svg" viewBox="0 0 989 315" role="img" aria-label="The prompt as blue tokens and the answer written so far as orange tokens, in a row, each with its vector below, inside the attention rectangle; an arc starts from the first token and reaches the new token, “tests”. A blue brace above the blue tokens says “your prompt”, an orange one above the orange tokens “the answer so far”.">
  <defs><marker id="nx-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill"/></marker><marker id="nx-mp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-p"/></marker><marker id="nx-mr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-a"/></marker><marker id="nx-ma" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-a"/></marker></defs>
  <rect x="20" y="20" width="816" height="287" rx="16" class="nx-box"/>
  <text x="36" y="48" class="nx-h">attention</text>
  <path d="M50.0 112 Q50.0 102 60.0 102 H321.5 Q331.5 102 331.5 92 Q331.5 102 341.5 102 H603.0 Q613.0 102 613.0 112" class="nx-br p"/>
  <text x="331.5" y="84" class="nx-bl p">your prompt</text>
  <path d="M631.0 112 Q631.0 102 641.0 102 H708.5 Q718.5 102 718.5 92 Q718.5 102 728.5 102 H796.0 Q806.0 102 806.0 112" class="nx-br r"/>
  <text x="718.5" y="84" class="nx-bl r">the answer so far</text>
  <g transform="translate(0 55)">
  <rect x="50" y="70" width="96" height="40" rx="8" class="nx-chip p"/>
  <text x="98.0" y="97" class="nx-tok">Before</text>
  <rect x="90.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.33"/>
  <rect x="90.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.56"/>
  <rect x="90.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.43"/>
  <rect x="90.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.6"/>
  <path d="M111.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="153" y="70" width="57" height="40" rx="8" class="nx-chip p"/>
  <text x="181.5" y="97" class="nx-tok">the</text>
  <rect x="174.0" y="120" width="15" height="15" class="nx-v p" style="opacity:0.62"/>
  <rect x="174.0" y="138" width="15" height="15" class="nx-v p" style="opacity:0.2"/>
  <rect x="174.0" y="156" width="15" height="15" class="nx-v p" style="opacity:0.16"/>
  <rect x="174.0" y="174" width="15" height="15" class="nx-v p" style="opacity:0.78"/>
  <path d="M195.0 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="217" y="70" width="96" height="40" rx="8" class="nx-chip p"/>
  <text x="265.0" y="97" class="nx-tok">commit</text>
  <rect x="257.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.34"/>
  <rect x="257.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.33"/>
  <rect x="257.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.9"/>
  <rect x="257.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.5"/>
  <path d="M278.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="320" y="70" width="34" height="40" rx="8" class="nx-chip p"/>
  <text x="337.0" y="97" class="nx-tok">,</text>
  <rect x="329.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.78"/>
  <rect x="329.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.51"/>
  <rect x="329.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.63"/>
  <rect x="329.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.26"/>
  <path d="M350.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="361" y="70" width="57" height="40" rx="8" class="nx-chip p"/>
  <text x="389.5" y="97" class="nx-tok">run</text>
  <rect x="382.0" y="120" width="15" height="15" class="nx-v p" style="opacity:0.63"/>
  <rect x="382.0" y="138" width="15" height="15" class="nx-v p" style="opacity:0.8"/>
  <rect x="382.0" y="156" width="15" height="15" class="nx-v p" style="opacity:0.54"/>
  <rect x="382.0" y="174" width="15" height="15" class="nx-v p" style="opacity:0.71"/>
  <path d="M403.0 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="425" y="70" width="57" height="40" rx="8" class="nx-chip p"/>
  <text x="453.5" y="97" class="nx-tok">the</text>
  <rect x="446.0" y="120" width="15" height="15" class="nx-v p" style="opacity:0.65"/>
  <rect x="446.0" y="138" width="15" height="15" class="nx-v p" style="opacity:0.2"/>
  <rect x="446.0" y="156" width="15" height="15" class="nx-v p" style="opacity:0.72"/>
  <rect x="446.0" y="174" width="15" height="15" class="nx-v p" style="opacity:0.59"/>
  <path d="M467.0 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="489" y="70" width="83" height="40" rx="8" class="nx-chip p"/>
  <text x="530.5" y="97" class="nx-tok">tests</text>
  <rect x="523.0" y="120" width="15" height="15" class="nx-v p" style="opacity:0.38"/>
  <rect x="523.0" y="138" width="15" height="15" class="nx-v p" style="opacity:0.17"/>
  <rect x="523.0" y="156" width="15" height="15" class="nx-v p" style="opacity:0.8"/>
  <rect x="523.0" y="174" width="15" height="15" class="nx-v p" style="opacity:0.5"/>
  <path d="M544.0 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="579" y="70" width="34" height="40" rx="8" class="nx-chip p"/>
  <text x="596.0" y="97" class="nx-tok">.</text>
  <rect x="588.5" y="120" width="15" height="15" class="nx-v p" style="opacity:0.69"/>
  <rect x="588.5" y="138" width="15" height="15" class="nx-v p" style="opacity:0.81"/>
  <rect x="588.5" y="156" width="15" height="15" class="nx-v p" style="opacity:0.69"/>
  <rect x="588.5" y="174" width="15" height="15" class="nx-v p" style="opacity:0.84"/>
  <path d="M609.5 120 V189" class="nx-vec p" marker-end="url(#nx-mp)"/>
  <rect x="631" y="70" width="44" height="40" rx="8" class="nx-chip r"/>
  <text x="653.0" y="97" class="nx-tok">OK</text>
  <rect x="645.5" y="120" width="15" height="15" class="nx-v r" style="opacity:0.45"/>
  <rect x="645.5" y="138" width="15" height="15" class="nx-v r" style="opacity:0.75"/>
  <rect x="645.5" y="156" width="15" height="15" class="nx-v r" style="opacity:0.48"/>
  <rect x="645.5" y="174" width="15" height="15" class="nx-v r" style="opacity:0.85"/>
  <path d="M666.5 120 V189" class="nx-vec r" marker-end="url(#nx-mr)"/>
  <rect x="682" y="70" width="34" height="40" rx="8" class="nx-chip r"/>
  <text x="699.0" y="97" class="nx-tok">,</text>
  <rect x="691.5" y="120" width="15" height="15" class="nx-v r" style="opacity:0.81"/>
  <rect x="691.5" y="138" width="15" height="15" class="nx-v r" style="opacity:0.22"/>
  <rect x="691.5" y="156" width="15" height="15" class="nx-v r" style="opacity:0.25"/>
  <rect x="691.5" y="174" width="15" height="15" class="nx-v r" style="opacity:0.31"/>
  <path d="M712.5 120 V189" class="nx-vec r" marker-end="url(#nx-mr)"/>
  <rect x="723" y="70" width="83" height="40" rx="8" class="nx-chip r"/>
  <text x="764.5" y="97" class="nx-tok">which</text>
  <rect x="757.0" y="120" width="15" height="15" class="nx-v r" style="opacity:0.87"/>
  <rect x="757.0" y="138" width="15" height="15" class="nx-v r" style="opacity:0.48"/>
  <rect x="757.0" y="156" width="15" height="15" class="nx-v r" style="opacity:0.62"/>
  <rect x="757.0" y="174" width="15" height="15" class="nx-v r" style="opacity:0.38"/>
  <path d="M778.0 120 V189" class="nx-vec r" marker-end="url(#nx-mr)"/>
  <path d="M98.0 196 V210 Q98.0 222 110.0 222 H915.5 Q927.5 222 927.5 210 V118" class="nx-arc" marker-end="url(#nx-ma)"/>
  <text x="116.0" y="214" class="nx-s">from the first token</text>
  <rect x="886" y="70" width="83" height="40" rx="8" class="nx-chip out"/>
  <text x="927.5" y="97" class="nx-tok out">tests</text>
  <path d="M842 90.0 H878" class="nx-arr" marker-end="url(#nx-m)"/>
  </g>
</svg>

<p class="ml-loop">↺ “tests” is appended to the answer, and it starts again</p>

<!-- tags: all -->

---

## Fine tuning

<p class="rm-q ok">The end of the prompt</p>

<svg class="fp-svg fp-wide" viewBox="0 0 1244 274" role="img" aria-label="Two rows. The trained model, after the prompt “Before the commit, run the tests.”, continues the text: “Before the push, …”. After fine tuning, the prompt ends with the special token &lt;|endofprompt|&gt;, the model answers “OK, which … ?” and stops with &lt;|endoftext|&gt;">
  <defs><marker id="fp-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill"/></marker></defs>
  <text x="30" y="36" class="fp-h">trained model</text>
  <rect x="30" y="50" width="88" height="56" rx="8" class="nx-chip p"/>
  <text x="74.0" y="85" class="nx-tok p">Before</text>
  <rect x="124" y="50" width="52" height="56" rx="8" class="nx-chip p"/>
  <text x="150.0" y="85" class="nx-tok p">the</text>
  <rect x="182" y="50" width="88" height="56" rx="8" class="nx-chip p"/>
  <text x="226.0" y="85" class="nx-tok p">commit</text>
  <rect x="276" y="50" width="30" height="56" rx="8" class="nx-chip p"/>
  <text x="291.0" y="85" class="nx-tok p">,</text>
  <rect x="312" y="50" width="52" height="56" rx="8" class="nx-chip p"/>
  <text x="338.0" y="85" class="nx-tok p">run</text>
  <rect x="370" y="50" width="52" height="56" rx="8" class="nx-chip p"/>
  <text x="396.0" y="85" class="nx-tok p">the</text>
  <rect x="428" y="50" width="76" height="56" rx="8" class="nx-chip p"/>
  <text x="466.0" y="85" class="nx-tok p">tests</text>
  <rect x="510" y="50" width="30" height="56" rx="8" class="nx-chip p"/>
  <text x="525.0" y="85" class="nx-tok p">.</text>
  <path d="M552 78 H592" class="nx-arr" marker-end="url(#fp-m)"/>
  <rect x="604" y="50" width="88" height="56" rx="8" class="nx-chip base"/>
  <text x="648.0" y="85" class="nx-tok base">Before</text>
  <rect x="698" y="50" width="52" height="56" rx="8" class="nx-chip base"/>
  <text x="724.0" y="85" class="nx-tok base">the</text>
  <rect x="756" y="50" width="64" height="56" rx="8" class="nx-chip base"/>
  <text x="788.0" y="85" class="nx-tok base">push</text>
  <rect x="826" y="50" width="30" height="56" rx="8" class="nx-chip base"/>
  <text x="841.0" y="85" class="nx-tok base">,</text>
  <rect x="862" y="50" width="30" height="56" rx="8" class="nx-chip base"/>
  <text x="877.0" y="85" class="nx-tok base">…</text>
  <text x="604" y="36" class="fp-n">continues the text</text>
  <text x="30" y="174" class="fp-h">after fine tuning</text>
  <rect x="30" y="188" width="88" height="56" rx="8" class="nx-chip p"/>
  <text x="74.0" y="223" class="nx-tok p">Before</text>
  <rect x="124" y="188" width="52" height="56" rx="8" class="nx-chip p"/>
  <text x="150.0" y="223" class="nx-tok p">the</text>
  <rect x="182" y="188" width="88" height="56" rx="8" class="nx-chip p"/>
  <text x="226.0" y="223" class="nx-tok p">commit</text>
  <rect x="276" y="188" width="30" height="56" rx="8" class="nx-chip p"/>
  <text x="291.0" y="223" class="nx-tok p">,</text>
  <rect x="312" y="188" width="52" height="56" rx="8" class="nx-chip p"/>
  <text x="338.0" y="223" class="nx-tok p">run</text>
  <rect x="370" y="188" width="52" height="56" rx="8" class="nx-chip p"/>
  <text x="396.0" y="223" class="nx-tok p">the</text>
  <rect x="428" y="188" width="76" height="56" rx="8" class="nx-chip p"/>
  <text x="466.0" y="223" class="nx-tok p">tests</text>
  <rect x="510" y="188" width="30" height="56" rx="8" class="nx-chip p"/>
  <text x="525.0" y="223" class="nx-tok p">.</text>
  <rect x="546" y="188" width="196" height="56" rx="8" class="nx-chip sp-p"/>
  <text x="644.0" y="223" class="nx-tok sp-p">&lt;|endofprompt|&gt;</text>
  <text x="644.0" y="264" class="fp-id">200018</text>
  <path d="M754 216 H794" class="nx-arr" marker-end="url(#fp-m)"/>
  <rect x="806" y="188" width="40" height="56" rx="8" class="nx-chip r"/>
  <text x="826.0" y="223" class="nx-tok r">OK</text>
  <rect x="852" y="188" width="30" height="56" rx="8" class="nx-chip r"/>
  <text x="867.0" y="223" class="nx-tok r">,</text>
  <rect x="888" y="188" width="76" height="56" rx="8" class="nx-chip r"/>
  <text x="926.0" y="223" class="nx-tok r">which</text>
  <rect x="970" y="188" width="30" height="56" rx="8" class="nx-chip r"/>
  <text x="985.0" y="223" class="nx-tok r">…</text>
  <rect x="1006" y="188" width="30" height="56" rx="8" class="nx-chip r"/>
  <text x="1021.0" y="223" class="nx-tok r">?</text>
  <rect x="1042" y="188" width="172" height="56" rx="8" class="nx-chip sp-r"/>
  <text x="1128.0" y="223" class="nx-tok sp-r">&lt;|endoftext|&gt;</text>
  <text x="1128.0" y="264" class="fp-id">199999</text>
  <text x="806" y="174" class="fp-n">and stops</text>
</svg>

<!-- tags: all -->

---

<!-- .slide: class="no-decor-bottom" -->

## Fine tuning

<p class="rm-q ok">Stopping for a tool</p>

<svg class="fp-svg fp-wide" viewBox="0 0 1334 438" role="img" aria-label="Three rows. The model, after the prompt “Before the commit, run the tests.”, writes the call “Bash: make test” and stops. The program runs make test and returns “32 passed”, which goes back to the model. The model, with prompt, call and result in the context, answers “The tests pass.” and stops">
  <defs><marker id="tc-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill"/></marker><marker id="tc-mb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-p"/></marker></defs>
  <text x="30" y="36" class="fp-h">the model</text>
  <rect x="30" y="50" width="453" height="56" rx="8" class="nx-chip p"/>
  <text x="256.5" y="85" class="nx-tok">Before the commit, run the tests.</text>
  <path d="M495 78 H535" class="nx-arr" marker-end="url(#tc-m)"/>
  <rect x="547" y="50" width="219" height="56" rx="8" class="nx-chip r"/>
  <text x="656.5" y="85" class="nx-tok">Bash: make test</text>
  <text x="780" y="85" class="fp-n">asks for the tool and stops</text>
  <text x="547" y="184" class="fp-h det">the program</text>
  <rect x="547" y="198" width="141" height="56" rx="8" class="nx-chip p"/>
  <text x="617.5" y="233" class="nx-tok">make test</text>
  <path d="M700 226 H740" class="nx-arr" marker-end="url(#tc-m)"/>
  <rect x="752" y="198" width="141" height="56" rx="8" class="nx-chip p"/>
  <text x="822.5" y="233" class="nx-tok">32 passed</text>
  <text x="907" y="233" class="fp-n">runs it and returns the result</text>
  <path d="M567 110 V164" class="nx-arr" marker-end="url(#tc-m)"/>
  <path d="M822.5 258 V312 H784.5 V366" class="tc-back" marker-end="url(#tc-mb)"/>
  <text x="836.5" y="300" class="tc-back-l">back to the model</text>
  <text x="30" y="358" class="fp-h">the model, with the result in the context</text>
  <rect x="30" y="372" width="453" height="56" rx="8" class="nx-chip p"/>
  <text x="256.5" y="407" class="nx-tok">Before the commit, run the tests.</text>
  <rect x="489" y="372" width="219" height="56" rx="8" class="nx-chip r"/>
  <text x="598.5" y="407" class="nx-tok">Bash: make test</text>
  <rect x="714" y="372" width="141" height="56" rx="8" class="nx-chip p"/>
  <text x="784.5" y="407" class="nx-tok">32 passed</text>
  <path d="M867 400 H907" class="nx-arr" marker-end="url(#tc-m)"/>
  <rect x="919" y="372" width="219" height="56" rx="8" class="nx-chip r"/>
  <text x="1028.5" y="407" class="nx-tok">The tests pass.</text>
  <text x="1152" y="407" class="fp-n">answers and stops</text>
</svg>

<!-- tags: all -->

---

## What is Claude Code?

<div class="cli-frame">
  <div class="cli-title">CLI · claude (by default)</div>
  <div class="agent">
    <div class="agent-io">Prompt</div>
    <div class="agent-arrow">→</div>
    <div class="agent-core">
      <div class="agent-title">Agent</div>
      <div class="agent-inner">
        <div class="agent-box focus llm">
          <div class="llm-title">Claude · an LLM</div>
          <div class="llm-step">Context<br><span class="muted">prompt, reasoning, results</span></div>
          <div class="llm-down">↓</div>
          <div class="llm-step">Transformer<br><span class="muted">attention + layers</span></div>
          <div class="llm-down">↓</div>
          <div class="llm-step">Next token</div>
          <div class="llm-back">↺ and back into the context</div>
        </div>
        <div class="agent-loop">⇄</div>
        <div class="agent-box tools">
          <div class="tools-title">Tools</div>
          <div class="tool-chip">default<br><span class="muted">Read · Edit · Bash</span></div>
          <div class="tool-chip built">custom<br><span class="muted">CLI · MCP</span></div>
        </div>
      </div>
    </div>
    <div class="agent-arrow">→</div>
    <div class="agent-io out">Output<br><span class="muted">code,<br>infrastructure</span></div>
  </div>
</div>

<!-- tags: all -->

---

## Without agency

<p class="rm-q">On its own, the model generates text: it has no agency.</p>

<svg class="fp-svg fp-wide ag-svg" viewBox="0 0 1160 250" role="img" aria-label="Two rows. “2 + 2 = ?” goes into the LLM, which answers 4: right, it has seen it countless times in training. “48731 × 9267 = ?” goes into the LLM, which answers 451,583,977: wrong, it has never seen it and guesses">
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
  <text x="835" y="54" class="ag-v ok">✓ right</text>
  <text x="835" y="82" class="ag-n">seen countless times in training</text>
  <rect x="30" y="150" width="270" height="80" rx="14" class="ag-box u"/>
  <text x="165" y="196" class="ag-m big">48731 × 9267 = ?</text>
  <path d="M308 190 H370" class="ag-a u" marker-end="url(#ag0-mu)"/>
  <rect x="380" y="150" width="150" height="80" rx="14" class="ag-box a"/>
  <text x="455" y="199" class="ag-t a">LLM</text>
  <path d="M538 190 H600" class="ag-a a" marker-end="url(#ag0-ma)"/>
  <rect x="610" y="150" width="200" height="80" rx="14" class="ag-box a"/>
  <text x="710" y="196" class="ag-m big">451,583,977</text>
  <text x="835" y="184" class="ag-v ko">✗ wrong</text>
  <text x="835" y="212" class="ag-n">never seen: it guesses</text>
</svg>

<p class="below muted">indicative example</p>

<!-- tags: all -->

---

## With agency

<p class="rm-q">The agent interprets, delegates the calculation and hands back the result.</p>

<svg class="fp-svg fp-wide ag-svg" viewBox="0 0 1160 300" role="img" aria-label="A loop. The user asks the agent “48731 × 9267 = ?”. The agent (LLM) understands the intent and decides to delegate the calculation to a script: it calls calc(48731*9267). The script, deterministic (or a sub-agent), returns 451590177, which goes back to the agent, not to the user. The agent writes the final output 451,590,177 for the user">
  <defs>
    <marker id="ag-mu" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f u"/></marker>
    <marker id="ag-ma" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f a"/></marker>
    <marker id="ag-md" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f d"/></marker>
    <marker id="ag-mo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="ag-f o"/></marker>
  </defs>
  <rect x="30" y="70" width="150" height="210" rx="16" class="ag-box u"/>
  <image href="img/utente.jpg" x="36" y="80" width="138" height="150" preserveAspectRatio="xMidYMid meet" class="ag-img"/>
  <text x="105" y="262" class="ag-t u">user</text>
  <rect x="360" y="70" width="440" height="210" rx="18" class="ag-box a w"/>
  <text x="580" y="115" class="ag-t a">Agent · LLM</text>
  <circle cx="404" cy="173" r="16" class="ag-n1"/><text x="404" y="180" class="ag-nt">1</text>
  <text x="432" y="180" class="ag-s"><tspan class="ag-v">understands</tspan><tspan dx="12">the intent</tspan></text>
  <circle cx="404" cy="228" r="16" class="ag-n2"/><text x="404" y="235" class="ag-nt">2</text>
  <text x="432" y="235" class="ag-s"><tspan class="ag-v dec">decides</tspan><tspan dx="12">to delegate to a script</tspan></text>
  <rect x="980" y="70" width="150" height="210" rx="16" class="ag-box d"/>
  <text x="1055" y="130" class="ag-t d">script</text>
  <text x="1055" y="175" class="ag-m d">calc()</text>
  <text x="1055" y="220" class="ag-c d">deterministic</text>
  <text x="1055" y="245" class="ag-c d">(or a sub-agent)</text>
  <text x="270" y="106" class="ag-m">48731 × 9267 = ?</text>
  <path d="M186 120 H350" class="ag-a u" marker-end="url(#ag-mu)"/>
  <text x="270" y="148" class="ag-c u">prompt</text>
  <text x="890" y="106" class="ag-m a">calc(48731*9267)</text>
  <path d="M806 120 H970" class="ag-a a" marker-end="url(#ag-ma)"/>
  <text x="890" y="148" class="ag-c a">decision</text>
  <text x="890" y="216" class="ag-m d">451590177</text>
  <path d="M974 230 H810" class="ag-a d" marker-end="url(#ag-md)"/>
  <text x="890" y="258" class="ag-c d">back to the agent</text>
  <text x="270" y="216" class="ag-m o">451,590,177</text>
  <path d="M354 230 H190" class="ag-a o" marker-end="url(#ag-mo)"/>
  <text x="270" y="258" class="ag-c o">final output</text>
</svg>

<!-- tags: all -->

---

<p class="def-lead">An <b>agent</b> is a software system.</p>

<div class="cols def3">
<div class="def-card sto"><span class="tag sto">LLM</span><svg class="def-ico sto" viewBox="0 0 56 56" aria-hidden="true"><path d="M10 16 L28 10 M10 16 L28 28 M10 40 L28 28 M10 40 L28 46 M28 10 L46 28 M28 28 L46 28 M28 46 L46 28"/><circle cx="10" cy="16" r="4.5"/><circle cx="10" cy="40" r="4.5"/><circle cx="28" cy="10" r="4.5"/><circle cx="28" cy="28" r="4.5"/><circle cx="28" cy="46" r="4.5"/><circle cx="46" cy="28" r="4.5"/></svg><p>an autoregressive transformer with fixed weights that generates one token at a time, conditioned on the <b>context</b></p></div>
<div class="def-plus">+</div>
<div class="def-card loop"><span class="tag loop">Control loop</span><svg class="def-ico loop" viewBox="0 0 56 56" aria-hidden="true"><path d="M28 10 A18 18 0 1 1 12.4 19"/><polygon class="head" points="15.9,12.9 16.6,23.7 6.2,17.7"/></svg><p>deterministic: it passes the model’s calls to the tools and appends their results to the context, until the model answers</p></div>
<div class="def-plus">+</div>
<div class="def-card det"><span class="tag det">Tools</span><svg class="def-ico det" viewBox="0 0 56 56" aria-hidden="true"><path d="M39 8 A11 11 0 0 0 27 22 L9 40 A5 5 0 0 0 16 47 L34 29 A11 11 0 0 0 48 17 L41 24 L34 22 L32 15 Z"/></svg><p>deterministic functions with a declared name and parameters</p></div>
</div>

<!-- tags: all -->

---

## The parts of an agent

<p class="rm-q">Agent = Context + Model + Control + Actions + State</p>

<svg class="pt-svg" viewBox="0 0 1200 444" role="img" aria-label="A chain: the context goes into the model, which decides; the control establishes whether it may do it and when to stop; the actions are executed and the result goes back into the context. Below, the state, which persists between steps">
  <defs>
    <marker id="pt-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill"/></marker>
    <marker id="pt-mb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="nx-fill-p"/></marker>
    <linearGradient id="pt-both"><stop offset="50%" class="pt-g1"/><stop offset="50%" class="pt-g2"/></linearGradient>
  </defs>
  <rect x="20" y="20" width="250" height="214" rx="16" class="pt-box sto"/>
  <rect x="81.5" y="36" width="127" height="38" rx="19" class="pt-tag sto"/>
  <text x="145" y="62" class="pt-tag-t">Context</text>
  <text x="145" y="110" class="pt-d">what the model</text>
  <text x="145" y="142" class="pt-d">sees now</text>
  <text x="145" y="178" class="pt-e">prompt, <tspan class="pt-code">CLAUDE.md</tspan></text>
  <path d="M40 196 H250" class="pt-sep"/>
  <text x="145" y="224" class="pt-res">results</text>
  <rect x="330" y="20" width="200" height="214" rx="16" class="pt-box sto"/>
  <rect x="379.5" y="36" width="101" height="38" rx="19" class="pt-tag sto"/>
  <text x="430" y="62" class="pt-tag-t">Model</text>
  <text x="430" y="110" class="pt-d">decides</text>
  <text x="430" y="196" class="pt-e">Claude</text>
  <rect x="610" y="20" width="250" height="214" rx="16" class="pt-box ctl"/>
  <rect x="671.5" y="36" width="127" height="38" rx="19" class="pt-tag ctl"/>
  <text x="735" y="62" class="pt-tag-t">Control</text>
  <text x="735" y="110" class="pt-d">may it do it?</text>
  <text x="735" y="142" class="pt-d">when does it stop?</text>
  <text x="735" y="196" class="pt-e">permissions, hooks</text>
  <rect x="940" y="20" width="240" height="214" rx="16" class="pt-box det"/>
  <rect x="996.5" y="36" width="127" height="38" rx="19" class="pt-tag det"/>
  <text x="1060" y="62" class="pt-tag-t">Actions</text>
  <text x="1060" y="110" class="pt-d">what the system</text>
  <text x="1060" y="142" class="pt-d">can do</text>
  <text x="1060" y="183" class="pt-e">Read · Edit · Bash</text>
  <path d="M278 115 H322" class="nx-arr" marker-end="url(#pt-m)"/>
  <path d="M538 115 H602" class="nx-arr" marker-end="url(#pt-m)"/>
  <path d="M868 115 H932" class="nx-arr" marker-end="url(#pt-m)"/>
  <text x="1052" y="209" class="pt-e" text-anchor="end" style="text-anchor:end">MCP ·</text>
  <rect x="1060" y="188" width="70" height="28" rx="14" fill="url(#pt-both)"/>
  <text x="1095" y="208" class="pt-skill">skill</text>
  <path d="M1060 238 V286 H145 V242" class="tc-back" marker-end="url(#pt-mb)"/>
  <text x="602.5" y="276" class="tc-back-l pt-c">the result goes back into the context</text>
  <rect x="20" y="324" width="1160" height="100" rx="16" class="pt-box det"/>
  <rect x="549.5" y="340" width="101" height="38" rx="19" class="pt-tag det"/>
  <text x="600" y="366" class="pt-tag-t">State</text>
  <text x="600" y="408" class="pt-d">what persists between steps: the conversation, <tspan class="pt-cmd">--continue</tspan></text>
</svg>

<!-- tags: all -->

---

<div class="pio">
<img src="img/pioniere.jpg" alt="A 1950s scientist in a jacket and tie explains something, pointing at a large vacuum-tube computer">
<div class="pio-say">The same <b>model</b>, with a different <b>context</b>, <b>control</b> and <b>actions</b>, is a <b>different agent</b>.</div>
</div>

<!-- tags: all -->

---

# 2. How it works

<span class="muted">The model, the context, the tools</span>

<div class="path">
  <div><b>1</b>What is it<span class="rng">4-37</span></div>
  <div class="here"><b>2</b>How it works<span class="rng">38-75</span></div>
  <div><b>3</b>Governance<span class="rng">76-150</span></div>
  <div><b>4</b>The pitfalls<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

## What is an LLM

A model that predicts the next word.

That's all.

<!-- tags: all -->

---

## Tokens: the pieces of text

The model does not see words but tokens.

`Il` · `gatto` · `dorm` · `e` · `sul` · `div` · `ano`

On average a token is about ¾ of a word.

<!-- tags: all -->

---

## Why tokens and not words?

<span class="muted">A classic NLP (Natural Language Processing) problem</span>

<div class="tok">
  <div class="tok-row bad">
    <div class="tok-label">Whole words</div>
    <div class="tok-chips"><span>smartworkable</span></div>
    <div class="tok-note">✗ never seen: unknown</div>
  </div>
  <div class="tok-row bad">
    <div class="tok-label">Characters</div>
    <div class="tok-chips small"><span>s</span><span>m</span><span>a</span><span>r</span><span>t</span><span>w</span><span>o</span><span>r</span><span>k</span><span>a</span><span>b</span><span>l</span><span>e</span></div>
    <div class="tok-note">✗ 13 meaningless pieces</div>
  </div>
  <div class="tok-row good">
    <div class="tok-label">Tokens</div>
    <div class="tok-chips"><span>smart</span><span>work</span><span>able</span></div>
    <div class="tok-note">✓ 3 known pieces</div>
  </div>
</div>

<span class="muted">Indicative example. Most widespread technique: BPE (Byte Pair Encoding).</span>

<!-- tags: all -->

---

## Tokenizer and training: a close link

<div class="pipe">
  <div class="pipe-step">Lots of texts<br><span class="muted">as examples</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Fixed vocabulary<div class="tok-chips"><span>the</span><span>ing</span><span>cat</span><span>able</span><span>…</span></div></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Training<br><span class="muted">of the model</span></div>
</div>

<div class="card solo">
  <div class="card-title">Every model has its own <span class="muted">· indicative examples</span></div>
  <div class="tok-pair"><span class="tok-who">Model A</span><div class="tok-chips"><span>get</span><span>User</span><span>ById</span></div><b>3</b></div>
  <div class="tok-pair"><span class="tok-who">Model B</span><div class="tok-chips"><span>get</span><span>Us</span><span>er</span><span>By</span><span>Id</span></div><b>5</b></div>
  <div class="card-title sep">English costs less</div>
  <div class="tok-pair"><span class="tok-who">Prompt EN</span><div class="tok-chips"><span>Fix</span><span>the</span><span>login</span><span>bug</span></div><b>4</b></div>
  <div class="tok-pair"><span class="tok-who">Prompt IT</span><div class="tok-chips"><span>Cor</span><span>reggi</span><span>il</span><span>bug</span><span>del</span><span>login</span></div><b>6</b></div>
</div>

<p class="below">Changing the tokenizer = retraining the model.</p>

<!-- tags: all -->

---

## And Chinese? No spaces, no letters

<div class="card solo">
  <div class="card-title">Where does a word end? <span class="muted">· indicative examples</span></div>
  <div class="tok-pair"><span class="tok-who">English</span><div class="tok-chips"><span>The</span><span>cat</span><span>sleeps</span></div><b>3</b></div>
  <div class="tok-pair"><span class="tok-who">Chinese</span><div class="tok-chips"><span>猫</span><span>在</span><span>睡觉</span></div><b>3</b></div>
  <div class="card-title sep">The same prompt</div>
  <div class="tok-pair"><span class="tok-who">Prompt EN</span><div class="tok-chips"><span>Fix</span><span>the</span><span>login</span><span>bug</span></div><b>4</b></div>
  <div class="tok-pair"><span class="tok-who">Prompt ZH</span><div class="tok-chips"><span>修复</span><span>登录</span><span>错误</span></div><b>3</b></div>
  <div class="card-title sep">Rare character: it falls back to bytes</div>
  <div class="tok-pair"><span class="tok-who">鱻</span><div class="tok-chips small"><span>E9</span><span>B1</span><span>BB</span></div><b>3</b></div>
</div>

<p class="below">Same training: statistics on the most frequent pieces. Only the starting point changes: bytes, not letters.</p>

<!-- tags: all -->

---

## Predicting the next token

*The cat sleeps on the …*

| | |
|---|---|
| couch | 41% |
| bed | 23% |
| roof | 12% |
| … | |

<!-- tags: all -->

---

## Generating = repeating

```mermaid
flowchart LR
    T[Text] --> P[Predict a token] --> E{Is the most probable one “end”?}
    E -- no --> A[Add it to the text] --> T
    E -- yes --> F[End]
```

until the end of the answer

<span class="muted">“End” is a token like any other: the model learned it from the example texts, which at some point end.</span>

<!-- tags: all -->

---

## Parameters

Billions of numbers: the weights.

Like the synapses of the brain.

<!-- tags: all -->

---

## The sizes

Brain: about 10<sup>15</sup> connections.

Large LLMs: hundreds or thousands of billions of parameters.

<!-- tags: all -->

---

## How an LLM learns

It reads trillions of tokens: almost the whole internet.

It guesses the next word, gets it wrong, corrects the weights.

<!-- tags: all -->

---

## From model to assistant

<div class="pipe">
  <div class="pipe-step">Pre-training<br><span class="muted">reading the internet</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Fine-tuning<br><span class="muted">dialogue examples</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Human feedback<br><span class="muted">better answers</span></div>
</div>

<!-- tags: all -->

---

## Temperature

*Name a function that adds two numbers*

<div class="card solo">
  <div class="card-title">Three runs, same prompt <span class="muted">· indicative example</span></div>
  <div class="tok-pair"><span class="tok-who">Low</span><div class="tok-chips"><span>sum</span><span>sum</span><span>sum</span></div></div>
  <div class="tok-pair"><span class="tok-who">High</span><div class="tok-chips"><span>add</span><span>computeTotal</span><span>plusPair</span></div></div>
</div>

Low: always picks the most probable word.

High: dares more, more creative and more mistakes.

<p class="below">A name taken from physics: cold = orderly and predictable, hot = agitated and unpredictable.<br>It is chosen by whoever calls the model (API parameter), not by whoever chats. In current Claude models it can no longer be adjusted.</p>

<!-- tags: all -->

---

## Temperature ≠ effort

<div class="card solo">
  <div class="card-title">Temperature: how daring <span class="muted">· indicative example</span></div>
  <div class="tok-pair"><span class="tok-who">Prompt</span><div class="tok-chips"><span>sum</span><span>add</span><span>plusPair</span></div></div>
  <div class="card-title sep">Effort: how much it reasons</div>
  <div class="tok-pair"><span class="tok-who">Low</span><div class="tok-chips"><span>answers</span></div></div>
  <div class="tok-pair"><span class="tok-who">High</span><div class="tok-chips"><span>reasons</span><span>verifies</span><span>answers</span></div></div>
</div>

<p class="below">High effort = more tokens and more time, not more imagination. On Claude the effort is set (<code>output_config.effort</code>, from <code>low</code> to <code>max</code>). For most cases the default is enough: on Opus 5.5 it is <code>medium</code>. Temperature is not.</p>

<!-- tags: all -->

---

## Before and after

<div class="cols">
<div><span class="tag">Before</span><br>one word at a time,<br>in a row</div>
<div><span class="tag">Transformer</span><br>all the words together,<br>in parallel</div>
</div>

<!-- tags: all -->

---

## Embedding

Every token becomes a list of numbers.

Similar words → nearby numbers.

<!-- tags: all -->

---

## Attention

Every word looks at all the others

and decides which ones matter to it.

<!-- tags: all -->

---

## Attention: an example

<div class="tok-chips center"><span>The</span><span class="hl">cat</span><span>doesn't</span><span>jump</span><span>because</span><span>it's</span><span class="hl">tired</span></div>

“tired” refers to “cat”.

<!-- tags: all -->

---

## Query, Key, Value

<div class="pipe">
  <div class="pipe-step">Query<br><span class="muted">what am I looking for?</span></div>
  <div class="pipe-step">Key<br><span class="muted">what do I offer?</span></div>
  <div class="pipe-step">Value<br><span class="muted">what do I pass on?</span></div>
</div>

Like in a library: question, label, content.

<!-- tags: all -->

---

## The attention matrix

It is recomputed at every question.

It depends on the input text.

<!-- tags: all -->

---

## Multiple heads

Many attentions in parallel.

Each one specializes: grammar, position, references.

<!-- tags: all -->

---

## Layers

Dozens of layers one on top of the other.

Each layer refines the meaning.

<!-- tags: all -->

---

## The transformer in one slide

<div class="pipe center small">
  <div class="pipe-step">Text</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Tokens</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Embedding</div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Attention<br><span class="muted">+ layers ×N</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Next<br>token</div>
</div>

<!-- tags: all -->

---

## Reasoning is writing in the context

<div class="card solo">
  <div class="card-title">Everything goes through the context <span class="muted">· indicative example</span></div>
  <div class="tok-pair"><span class="tok-who">Question</span><div class="tok-chips"><span>why does the test fail?</span></div></div>
  <div class="tok-pair"><span class="tok-who">Reasons</span><div class="tok-chips"><span>returns null</span><span>so…</span></div></div>
  <div class="tok-pair"><span class="tok-who">Answer</span><div class="tok-chips"><span>a check is missing</span></div></div>
</div>

Reasoning is text like any other: every word enters the context and is reread to predict the next one.

<p class="below">The more the model reasons, the more context it takes up.</p>

<!-- tags: all -->

---

## Context window

The model's working memory.

<div class="ctx">
  <div class="ctx-outside">…</div>
  <div class="ctx-window">
    <div>instructions</div>
    <div>documents</div>
    <div>conversation</div>
    <div>answer</div>
  </div>
</div>

What does not fit, the model does not see.

<!-- tags: all -->

---

## No memory between conversations

Every chat starts from zero.

Unless tools give it the context back.

<span class="muted">Example: Claude Code loads `CLAUDE.md` at the start of every session.</span>

<!-- tags: all -->

---

## Context costs

| | |
|---|---|
| 1,000 tokens | 1 million comparisons |
| 10,000 tokens | 100 million |
| 100,000 tokens | 10 billion |

Double the text, quadruple the work.

<!-- tags: all -->

---

## Example

**"How many open orders are there?"**

Thinks: a DB query is needed

Acts: `SELECT COUNT(*) …`

Observes: 42

**"There are 42 open orders."**

<!-- tags: all -->

---

## Anatomy of an agent

```mermaid
flowchart LR
    U([Goal]) --> M[LLM]
    M -- tool call --> T[Tools<br/>API · files · DB · search]
    T -- result --> M
    M <--> C[Context<br/>window]
    M <--> Mem[(External<br/>memory)]
    M -- done --> A([Answer / result])
```

<!-- tags: all -->

---

## The loop: think, act, observe

<div class="seq">
  <div class="seq-row"><span class="who">Our code</span><span class="arr">→</span><span class="who ai">Claude</span><span class="msg">goal + tool definitions</span></div>
  <div class="seq-loop">
    <div class="seq-label">loop, as long as Claude asks for tools (<code>stop_reason: tool_use</code>)</div>
    <div class="seq-row"><span class="who ai">Claude</span><span class="arr">→</span><span class="who">Our code</span><span class="msg"><code>tool_use</code> (name, input)</span></div>
    <div class="seq-row"><span class="who">Our code</span><span class="arr">→</span><span class="who">Tool</span><span class="msg">runs</span></div>
    <div class="seq-row"><span class="who">Tool</span><span class="arr">→</span><span class="who">Our code</span><span class="msg">result</span></div>
    <div class="seq-row"><span class="who">Our code</span><span class="arr">→</span><span class="who ai">Claude</span><span class="msg"><code>tool_result</code></span></div>
  </div>
  <div class="seq-row"><span class="who ai">Claude</span><span class="arr">→</span><span class="who">Our code</span><span class="msg">final answer</span></div>
</div>

<!-- tags: all -->

---

## The LLM does not execute anything

It writes which tool to use.

The program runs it and gives the result back to it.

<!-- tags: all -->

---

## A tool is a schema + a function

```python
@beta_tool
def aggregate_csv(name: str, group_by: str, value_column: str) -> str:
    """Sums a numeric column of a CSV, grouping by another column.

    Args:
        name: name of the CSV file in the working folder.
        group_by: column to group by, e.g. region.
        value_column: numeric column to sum, e.g. revenue_eur.
    """
    ...
```

The model sees only the **name**, **description** and **parameters**.<br>
<span class="muted">Writing good tool descriptions is the new prompt engineering.</span>

<!-- tags: all -->

---

## Design patterns

<div class="cols">
<div>

**Workflows**
- Prompt chaining
- Routing
- Parallelization
- Evaluator–optimizer

</div>
<div>

**Agents**
- ReAct: reasons → acts → observes
- Planning + execution
- Orchestrator + sub-agents
- Human in the loop

</div>
</div>

<span class="muted">Start from the simplest solution: a single call → a workflow → an agent.</span>

<!-- tags: all -->

---

## Connecting the tools: MCP

```mermaid
flowchart LR
    A[Agent / AI app] -- MCP --> S1[GitHub server]
    A -- MCP --> S2[Database server]
    A -- MCP --> S3[Internal API server]
```

**MCP**: one integration, every client.

<!-- tags: all -->

---

## Workflow or agent?

| | Workflow | Agent |
|---|---|---|
| Who decides the steps? | Our code | The model |
| Tools | Fixed sequence | Chosen at the moment |
| Loop | Predefined | Until the goal is reached |
| Ideal for | Repeatable processes | Open-ended tasks |

<!-- tags: all -->

---

## When to build an agent?

- Is the task **complex** and hard to specify in advance?
- Is the result **worth** the extra cost and time?
- Is the model **capable** of this kind of task?
- Can **errors be caught** and corrected?

<span class="muted">If even a single answer is "no": a single call or a workflow.</span>

<!-- tags: all -->

---

## Where to start

1. Choose a repetitive task with several steps
2. Expose existing APIs as tools (or MCP servers)
3. At the start, a person approves every action
4. Measure with a small set of test cases, then increase autonomy

<!-- tags: all -->

---

> "All models are wrong, but some are useful."

<span class="muted">— George E. P. Box</span>

<!-- tags: all -->

---

# 3. Governance

<div class="path">
  <div><b>1</b>What is it<span class="rng">4-37</span></div>
  <div><b>2</b>How it works<span class="rng">38-75</span></div>
  <div class="here"><b>3</b>Governance<span class="rng">76-150</span></div>
  <div><b>4</b>The pitfalls<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

<!-- .slide: class="example" -->

## The genie in the lamp

<div class="ex-corner meta"><span>Metaphor</span></div>

<svg class="genio-svg" viewBox="0 0 1000 440" role="img" aria-label="The genie coming out of the lamp: the lamp is deterministic, the genie is the stochastic model">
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
  <text x="10" y="346" class="gh-s">supports the genie (deterministic)</text>
  <text x="10" y="378" class="gh-s">CLI · scripts · permissions · hooks</text>
  <text x="800" y="97" class="gh-t gh-t-a">Harness</text>
  <text x="800" y="133" class="gh-s">contains the genie (stochastic)</text>
  <text x="800" y="165" class="gh-s">CLAUDE.md · rules · skills</text>
</svg>

<p class="below">Jailing alone is not enough: we must also work on the genie to contain it.</p>

<!-- tags: all -->

---

<!-- .slide: class="example" -->

## The genie in the cage

<div class="ex-corner meta"><span>Metaphor</span></div>

<svg class="genio-svg" viewBox="0 0 1000 440" role="img" aria-label="The genie coming out of the cage: the cage is deterministic, the genie is the stochastic model">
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
  <text x="10" y="346" class="gh-s">supports the genie (deterministic)</text>
  <text x="10" y="378" class="gh-s">CLI · scripts · permissions · hooks</text>
  <text x="800" y="97" class="gh-t gh-t-a">Harness</text>
  <text x="800" y="133" class="gh-s">contains the genie (stochastic)</text>
  <text x="800" y="165" class="gh-s">CLAUDE.md · rules · skills</text>
</svg>

<p class="below">Jailing alone is not enough: we must also work on the genie to contain it.</p>

<!-- tags: all -->

---

## Agency, harness, jailing

<div class="agent-tools doc3 aj3">
<div><div class="aj-pic"><img src="img/agency.jpg" alt="A hand presses a key on a small mechanical calculator, from which a strip of paper comes out"></div><span class="tag both">Agency</span><div class="dc-t">can it act?</div><div class="aj-d">the model’s decision becomes an action and the result goes back to the agent</div><div class="dc-ex">the <code>calc</code> tool: <code>451590177</code> goes back to the agent</div></div>
<div><div class="aj-pic"><img src="img/harness.jpg" alt="A climber traversing a rock face, arms and legs spread wide, with a harness, a rope and carabiners"></div><span class="tag sto">Harness</span><div class="dc-t">how does it decide?</div><div class="aj-d">the text that steers the model’s decisions</div><div class="dc-ex"><code>CLAUDE.md</code>: “always use the script for calculations”</div></div>
<div><div class="aj-pic"><img src="img/jailing.jpg" alt="An iron gate closed with a chain and a padlock; behind it, a wisp of smoke stops at the bars"></div><span class="tag det">Jailing</span><div class="dc-t">how far?</div><div class="aj-d">the deterministic limits: what it cannot do</div><div class="dc-ex">the permission that denies <code>DROP TABLE</code></div></div>
</div>

<!-- tags: all -->

---

## DoC

Document as Code

<!-- tags: all -->

---

## Creating documentation from code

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
<span class="o">├── README.md      ← missing</span>
<span class="o">└── docs/          ← missing</span></code></pre>
</div>
<svg class="lg-arrow" viewBox="0 0 100 20" aria-hidden="true"><line x1="0" y1="10" x2="86" y2="10"/><path d="M100 10 L82 2 L82 18 z"/></svg>
<div class="lg-label"><b>leg<i class="ai">AI</i>cy project</b><span>born before AI</span></div>
</div>

<!-- tags: all -->

---

## Git flow

<svg class="gf-svg" viewBox="0 0 1000 400" role="img" aria-label="Git flow: main, release, develop and feature; the develop branch is highlighted">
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

## Let's open the semantic-migration branch

<svg class="gf-svg" viewBox="0 0 1000 400" role="img" aria-label="The semantic-migration branch is opened from develop">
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
    <span class="dict-pos">noun</span>
  </div>
  <div class="dict-ety">from Old Norse <i>skil</i>: discernment, the ability to distinguish</div>
  <ol class="dict-senses">
    <li>Ability acquired through study and practice, which allows a task to be performed well.</li>
    <li><span class="dict-field">Claude Code</span> A folder that contains the instructions for a task, a <code class="dict-o">SKILL.md</code> file, and, if needed, the <span class="dict-b">scripts to run</span>. Claude loads it when needed, or you call it with <code>/name</code>.</li>
  </ol>
</div>

<!-- tags: all -->

---

## What is a skill

Instructions written once, which Claude uses when needed.

<pre class="skill"><code class="nohighlight" data-noescape>.claude/skills/azdo/
├── <span class="o">SKILL.md       frontmatter (name, description) + instructions in Markdown</span>
└── <span class="b">scripts/       code that the skill can have run</span></code></pre>

<div class="cols">
<div><span class="tag">Always in context</span><br>only the <code>description</code></div>
<div><span class="tag">When needed</span><br>Claude loads the full text</div>
<div><span class="tag">On command</span><br>you call it with <code>/azdo</code></div>
</div>

<!-- tags: all -->

---

## Let's use a global skill

<pre class="skill os"><code class="nohighlight" data-noescape>Linux    <span class="b">~/.claude/skills/</span>doc-scanner/<span class="o">SKILL.md</span>
macOS    <span class="b">~/.claude/skills/</span>doc-scanner/<span class="o">SKILL.md</span>
Windows  <span class="b">C:\Users\&amp;lt;user&amp;gt;\.claude\skills\</span>doc-scanner\<span class="o">SKILL.md</span></code></pre>

<!-- tags: all -->

---

## Global is evil

<div class="txt-img">
<div>

It does not live in the single repository:

- it is not versioned
- it is not shared with the team
- it changes from machine to machine

</div>
<img src="img/oni.jpg" alt="An oni, the Japanese festival demon, with a horned mask and a spiked club on its shoulder">
</div>

<!-- tags: all -->

---

## The solution in the repository

<svg class="gf-svg" viewBox="0 0 1000 440" role="img" aria-label="First agent-migration is implemented; semantic-migration and agent-migration go into the reconcile branch, where the documentation is created; then reconcile is merged back into semantic-migration and that into develop">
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

## The skill that creates the documentation

<pre class="skill"><code class="nohighlight" data-noescape>---
name: doc-scanner
<span class="o">description: Scans the code of a .NET project and creates README.md and docs/.
  Use it on a project without documentation.</span>
<span class="b">allowed-tools: Read, Glob, Grep, Write(docs/**), Write(**/README.md)</span>
---
<span class="o">1. List the projects in src/ and tests/.
2. Write a README.md for each project.
3. docs/analisi-tecnica/: one file per topic (HOW).
4. docs/analisi-funzionale/: one file per feature (WHAT).
5. README.md at the root with the structure of the repository.
Do not modify the code.</span></code></pre>

<!-- tags: all -->

---

## Technical and functional documentation

<div class="agent-tools doc3">
<div><span class="tag">Technical · HOW</span><div class="dc-t">how it is built, where it lives, how it is configured</div><div class="dc-ex"><code>coda-comandi.md</code>: the <code>COMMAND_TODO</code> queue, read by polling</div></div>
<div><span class="tag">Functional · WHAT</span><div class="dc-t">what things mean and which rules apply</div><div class="dc-ex"><code>watchdog.md</code>: after 5 checks with no change, the communication is lost</div></div>
<div><span class="tag">Glossary</span><div class="dc-t">one entry for each term of the domain</div><div class="dc-ex"><b>Tray stack</b>: a group of empty trays stacked together</div></div>
</div>

<!-- tags: all -->

---

## The result: README and docs/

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

Claude does not use them: no vector database, no chunks.

<svg class="nn-svg emb-svg" viewBox="0 0 1000 380" role="img" aria-label="Classic RAG: one chunk, one embedding. Multivector: the same chunk, four embeddings: summary, keywords, question, full text">
  <defs><marker id="emb-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <text x="40" y="36" class="emb-h">Classic RAG</text>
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
  <text x="796" y="103" class="emb-lbl">summary</text>
  <text x="796" y="183" class="emb-lbl">keywords</text>
  <text x="796" y="263" class="emb-lbl">question</text>
  <text x="796" y="343" class="emb-lbl">full text</text>
</svg>

<div class="agent-tools doc3 tight">
<div><span class="tag">Documents</span><div class="dc-t">easy</div></div>
<div><span class="tag">Code</span><div class="dc-t">complicated</div><div class="dc-ex">Claude Code uses <code>grep</code> and <code>glob</code></div></div>
</div>

<!-- tags: all -->

---

## PageIndex

<div class="txt-img">
<div>

The LLM navigates a tree of the document, as a person would.

- table of contents, sections, subsections: each node has a summary
- the LLM reasons about which nodes to open: no vector database, no chunks
- you can see which nodes it chose and why

</div>
<img src="img/albero.jpg" alt="A bare tree in winter; a single path, from the trunk to a branch, is highlighted in blue">
</div>

<!-- tags: all -->

---

## Metadata Augmentation: Enriching Context

<svg class="nn-svg md-svg" viewBox="0 0 1000 440" role="img" aria-label="Scattered documents (wiki, PDFs, user stories) receive metadata, are integrated with the docs born from the code, QA resolves the contradictions and the indexes are generated">
  <defs><marker id="md-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <text x="80" y="34" class="md-h" text-anchor="middle">1 · Collection</text>
  <line x1="45" y1="46" x2="115" y2="46" class="md-rule"/>
  <text x="320" y="34" class="md-h" text-anchor="middle">2 · Metadata</text>
  <line x1="210" y1="46" x2="429" y2="46" class="md-rule"/>
  <text x="568" y="34" class="md-h" text-anchor="middle">3 · Integration</text>
  <line x1="510" y1="46" x2="626" y2="46" class="md-rule"/>
  <text x="744" y="34" class="md-h" text-anchor="middle">4 · QA</text>
  <line x1="710" y1="46" x2="778" y2="46" class="md-rule"/>
  <text x="913" y="34" class="md-h" text-anchor="middle">5 · Indexes</text>
  <line x1="860" y1="46" x2="966" y2="46" class="md-rule"/>
  <g transform="translate(45,80)"><path d="M0 0 H48 L70 22 V88 H0 Z" class="md-doc"/><path d="M48 0 V22 H70" class="md-doc fold"/><text x="35" y="55" class="md-t" text-anchor="middle">wiki</text></g>
  <g transform="translate(45,190)"><path d="M0 0 H48 L70 22 V88 H0 Z" class="md-doc"/><path d="M48 0 V22 H70" class="md-doc fold"/><text x="35" y="55" class="md-t" text-anchor="middle">PDF</text></g>
  <g transform="translate(45,300)"><path d="M0 0 H48 L70 22 V88 H0 Z" class="md-doc"/><path d="M48 0 V22 H70" class="md-doc fold"/><text x="35" y="55" class="md-t" text-anchor="middle">US</text></g>
  <line x1="132" y1="234" x2="193" y2="234" class="emb-arr" marker-end="url(#md-ah)"/>
  <g transform="translate(210,160)"><path d="M0 0 H68 L100 32 V126 H0 Z" class="md-doc hot"/><path d="M68 0 V32 H100" class="md-doc hot fold"/><text x="50" y="78" class="md-t" text-anchor="middle">doc</text></g>
  <rect x="325" y="130" width="104" height="32" rx="16" class="md-pill"/><text x="377" y="152" class="md-pt" text-anchor="middle">source</text>
  <rect x="325" y="174" width="104" height="32" rx="16" class="md-pill"/><text x="377" y="196" class="md-pt" text-anchor="middle">date</text>
  <rect x="325" y="218" width="104" height="32" rx="16" class="md-pill"/><text x="377" y="240" class="md-pt" text-anchor="middle">type</text>
  <rect x="325" y="262" width="104" height="32" rx="16" class="md-pill"/><text x="377" y="284" class="md-pt" text-anchor="middle">entities</text>
  <line x1="442" y1="234" x2="495" y2="234" class="emb-arr" marker-end="url(#md-ah)"/>
  <g transform="translate(510,196)"><path d="M0 14 H44 L56 0 H116 V76 H0 Z" class="md-fold"/><text x="58" y="52" class="md-t" text-anchor="middle">docs/</text></g>
  <rect x="510" y="110" width="116" height="34" rx="17" class="md-pillb"/><text x="568" y="133" class="md-pt b" text-anchor="middle">from code</text>
  <line x1="568" y1="148" x2="568" y2="188" class="emb-arr" marker-end="url(#md-ah)"/>
  <line x1="640" y1="234" x2="698" y2="234" class="emb-arr" marker-end="url(#md-ah)"/>
  <rect x="710" y="190" width="68" height="88" rx="12" class="md-qa"/><text x="744" y="242" class="md-qat" text-anchor="middle">QA</text>
  <text x="744" y="312" class="md-sm" text-anchor="middle">contradictions</text>
  <line x1="790" y1="234" x2="850" y2="234" class="emb-arr" marker-end="url(#md-ah)"/>
  <g transform="translate(860,176)"><path d="M0 0 H70 L106 34 V108 H0 Z" class="md-doc idx"/><path d="M70 0 V34 H106" class="md-doc idx fold"/><text x="53" y="67" class="md-t" text-anchor="middle">README</text></g>
</svg>

<pre class="skill tree"><code class="nohighlight" data-noescape>---
<span class="o">source: wiki / supplier PDF / US 8914
date: 2025-03-12
author: Service
type: functional</span>        <span class="d"># technical | functional | reference</span>
<span class="o">entities: [WatchDog, PLC, Pos55]
status: validated</span>       <span class="d"># validated | draft | obsolete</span>
---</code></pre>

<!-- tags: all -->

---

## Sources of truth

<div class="txt-img">
<div>

If there is only the code, the only source of truth is the **code**.

</div>
<img src="img/sorgente-codice.jpg" alt="A wall covered with handwritten code like graffiti; a single spring of water comes out of one point of the wall and a man bends over to look at it">
</div>

<!-- tags: all -->

---

## Sources of truth

<div class="txt-img">
<div>

If we use only **docs**:

- it is faster
- it costs fewer tokens
- it is at a higher level
- it is essential for **refinement** on DevOps

The problem is **synchronizing** both.

</div>
<img src="img/sorgente-docs.jpg" alt="A wall covered with handwritten sentences from documents; a single spring of blue water comes out of one point of the wall and a man bends over to look at it">
</div>

<!-- tags: all -->

---

## Synchronization

<img class="conv-img" src="img/convergenze.jpg" alt="A wall split in half: on the left red with some code, on the right blue with some documents; from each half a spring of water comes out and the two streams run parallel without joining">

<!-- tags: all -->

---

## Syncretism

<svg class="nn-svg ly-svg" viewBox="0 0 1000 400" role="img" aria-label="The document sits above the code: the code says what is there and is not copied; the document contains the area's rules, meaning and constraints and is kept aligned">
  <defs><marker id="ly-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <rect x="290" y="60" width="450" height="130" rx="16" class="ly-doc"/>
  <text x="515" y="116" class="ly-t o" text-anchor="middle">Document</text>
  <text x="515" y="155" class="ly-s" text-anchor="middle">rules, meaning, constraints</text>
  <rect x="290" y="210" width="450" height="130" rx="16" class="ly-code"/>
  <text x="515" y="266" class="ly-t b" text-anchor="middle">Code</text>
  <text x="515" y="305" class="ly-s" text-anchor="middle">what is there: classes, endpoints, tables</text>
  <text x="240" y="134" class="ly-a" text-anchor="end">kept aligned</text>
  <line x1="252" y1="125" x2="284" y2="125" class="emb-arr" marker-end="url(#ly-ah)"/>
  <text x="240" y="284" class="ly-a" text-anchor="end">not duplicated</text>
  <line x1="252" y1="275" x2="284" y2="275" class="emb-arr" marker-end="url(#ly-ah)"/>
</svg>

<!-- tags: all -->

---

## Code and document in the same commit

<svg class="nn-svg cm-svg" viewBox="0 0 1000 400" role="img" aria-label="On the left a commit with code and document of the same picking area: accepted. On the right a commit with only the code: rejected">
  <text x="500" y="30" class="cm-area" text-anchor="middle">area: picking</text>
  <rect x="30" y="60" width="440" height="300" rx="18" class="cm-ok"/>
  <text x="56" y="100" class="cm-h ok">commit  ✓</text>
  <g transform="translate(60,130)"><path d="M0 0 H38 L56 18 V70 H0 Z" class="md-doc"/><path d="M38 0 V18 H56" class="md-doc fold"/></g>
  <text x="134" y="176" class="cm-f b">PickMissionService.cs</text>
  <g transform="translate(60,240)"><path d="M0 0 H38 L56 18 V70 H0 Z" class="md-doc hot"/><path d="M38 0 V18 H56" class="md-doc hot fold"/></g>
  <text x="134" y="286" class="cm-f o">picking document</text>
  <rect x="530" y="60" width="440" height="300" rx="18" class="cm-no"/>
  <text x="556" y="100" class="cm-h no">commit  ✗  rejected</text>
  <g transform="translate(560,130)"><path d="M0 0 H38 L56 18 V70 H0 Z" class="md-doc"/><path d="M38 0 V18 H56" class="md-doc fold"/></g>
  <text x="634" y="176" class="cm-f b">PickMissionService.cs</text>
  <text x="634" y="286" class="cm-f miss">no document</text>
</svg>

<!-- tags: all -->

---

## Who checks

<svg class="nn-svg dk-svg" viewBox="0 0 1000 440" role="img" aria-label="Four points (Claude at the end of the turn, git at commit time, the pr-ready skill, the pipeline on the PR) run the same Python script docs-check.py, which reads docs-map.yml and accepts or rejects">
  <defs><marker id="dk-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <rect x="20" y="30" width="270" height="74" rx="14" class="dk-node"/>
  <text x="38" y="61" class="dk-t">Claude</text><text x="38" y="88" class="dk-s">at the end of the turn</text>
  <line x1="290" y1="67" x2="378" y2="175" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="20" y="122" width="270" height="74" rx="14" class="dk-node"/>
  <text x="38" y="153" class="dk-t">git</text><text x="38" y="180" class="dk-s">at commit</text>
  <line x1="290" y1="159" x2="378" y2="189" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="20" y="214" width="270" height="74" rx="14" class="dk-node"/>
  <text x="38" y="245" class="dk-t">pr-ready skill</text><text x="38" y="272" class="dk-s">before the PR</text>
  <line x1="290" y1="251" x2="378" y2="203" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="20" y="306" width="270" height="74" rx="14" class="dk-node"/>
  <text x="38" y="337" class="dk-t">Pipeline</text><text x="38" y="364" class="dk-s">on the PR to develop</text>
  <line x1="290" y1="343" x2="378" y2="217" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="384" y="120" width="250" height="150" rx="18" class="dk-core"/>
  <rect x="440" y="104" width="138" height="34" rx="17" class="dk-py"/><text x="509" y="128" class="dk-pyt" text-anchor="middle">Python</text>
  <text x="509" y="190" class="dk-c" text-anchor="middle">docs-check.py</text>
  <text x="509" y="228" class="dk-s" text-anchor="middle">reads docs-map.yml</text>
  <line x1="634" y1="170" x2="718" y2="110" class="emb-arr" marker-end="url(#dk-ah)"/>
  <line x1="634" y1="220" x2="718" y2="290" class="emb-arr" marker-end="url(#dk-ah)"/>
  <rect x="724" y="70" width="256" height="80" rx="14" class="dk-ok"/><text x="852" y="119" class="dk-r ok" text-anchor="middle">✓  passes</text>
  <rect x="724" y="250" width="256" height="80" rx="14" class="dk-no"/><text x="852" y="299" class="dk-r no" text-anchor="middle">✗  blocked</text>
  <text x="500" y="410" class="dk-ex" text-anchor="middle">Docs: non necessario — &amp;lt;motivo&amp;gt;</text>
</svg>

<!-- tags: all -->

---

## Skills and rules

<svg class="nn-svg sr-svg" viewBox="0 0 1000 400" role="img" aria-label="A rule is a limit that Claude does not cross; a skill is an extra capability: with pr-ready Claude knows how to open the PR">
  <defs><marker id="sr-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <text x="250" y="44" class="sr-h o" text-anchor="middle">Rule</text>
  <text x="750" y="44" class="sr-h" text-anchor="middle"><tspan class="o">Sk</tspan><tspan class="b">ill</tspan></text>
  <line x1="500" y1="20" x2="500" y2="380" class="emb-div"/>
  <circle cx="80" cy="200" r="38" class="sr-c"/><text x="80" y="208" class="sr-ct" text-anchor="middle">Claude</text>
  <line x1="122" y1="200" x2="292" y2="200" class="emb-arr" marker-end="url(#sr-ah)"/>
  <rect x="300" y="100" width="34" height="200" rx="6" class="sr-wall"/>
  <line x1="300" y1="140" x2="334" y2="120" class="sr-hatch"/><line x1="300" y1="190" x2="334" y2="170" class="sr-hatch"/><line x1="300" y1="240" x2="334" y2="220" class="sr-hatch"/><line x1="300" y1="290" x2="334" y2="270" class="sr-hatch"/>
  <line x1="352" y1="200" x2="420" y2="200" class="sr-dot"/><text x="448" y="212" class="sr-x" text-anchor="middle">✗</text>
  <text x="250" y="338" class="sr-cap" text-anchor="middle">a limit: it is not crossed</text>
  <text x="250" y="372" class="sr-ex" text-anchor="middle">no US numbers in comments</text>
  <circle cx="545" cy="200" r="38" class="sr-c"/><text x="545" y="208" class="sr-ct" text-anchor="middle">Claude</text>
  <line x1="587" y1="200" x2="662" y2="200" class="emb-arr" marker-end="url(#sr-ah)"/>
  <rect x="670" y="160" width="140" height="80" rx="14" class="sr-sk-o"/><rect x="740" y="160" width="70" height="80" rx="14" class="sr-sk-b"/><rect x="670" y="160" width="140" height="80" rx="14" class="sr-sk-l"/>
  <text x="740" y="208" class="sr-skt" text-anchor="middle">pr-ready</text>
  <line x1="818" y1="200" x2="868" y2="200" class="emb-arr" marker-end="url(#sr-ah)"/>
  <circle cx="918" cy="200" r="38" class="sr-ok"/><text x="918" y="209" class="sr-okt" text-anchor="middle">PR</text>
  <text x="750" y="338" class="sr-cap" text-anchor="middle">a capability: now it knows how</text>
  <text x="750" y="372" class="sr-ex" text-anchor="middle">/pr-ready opens the PR</text>
</svg>

<!-- tags: all -->

---

## Rules

<pre class="skill os"><code class="nohighlight" data-noescape>.claude/rules/
├── <span class="o">architettura.md</span>      <span class="o">always</span>
├── <span class="o">git.md</span>               <span class="o">always</span>
├── <span class="o">ambiente-locale.md</span>   <span class="o">always</span>
├── <span class="o">docs.md</span>              <span class="b">paths: docs/**, README.md</span>
├── <span class="o">csharp.md</span>            <span class="b">paths: **/*.cs</span>
├── <span class="o">come-sviluppare.md</span>   <span class="b">paths: src/**, tests/**</span>
├── <span class="o">harness.md</span>           <span class="b">paths: CLAUDE.md, .claude/**</span>
├── <span class="o">persistenza.md</span>       <span class="b">paths: src/Armonya.Domain/**, …</span>
└── <span class="o">testing.md</span>           <span class="b">paths: tests/**/*.cs</span>
</code></pre>

<!-- tags: all -->

---

## Merge into develop and rebase of the open branches

<svg class="gf-svg" viewBox="0 0 1000 400" role="img" aria-label="After the migration is merged into develop, a branch that is already open, which started from an earlier commit, is redone on top of the new develop with a rebase">
  <defs><marker id="rb-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <line x1="150" y1="110" x2="950" y2="110" class="gf-dev"/>
  <text x="135" y="120" class="gf-name dev" text-anchor="end">develop</text>
  <text x="135" y="290" class="gf-name" text-anchor="end">branch</text>
  <text x="135" y="322" class="gf-name" text-anchor="end">open</text>
  <circle cx="190" cy="110" r="13" class="gf-cd"/>
  <circle cx="300" cy="110" r="13" class="gf-cd"/>
  <circle cx="560" cy="110" r="19" class="gf-cd"/>
  <text x="560" y="68" class="gf-name dev" text-anchor="middle">migration</text>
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

## Migration completed

<!-- tags: all -->

---

## How do we work in steady state?

<!-- tags: all -->

---

## agent-migration

<svg class="gf-svg" viewBox="0 0 1000 400" role="img" aria-label="The migration has already been merged into develop; the agent-migration branch, created from an earlier commit, is redone on top of the new develop with a rebase">
  <defs><marker id="am-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" class="emb-ahp"/></marker></defs>
  <line x1="150" y1="110" x2="950" y2="110" class="gf-dev"/>
  <text x="135" y="120" class="gf-name dev" text-anchor="end">develop</text>
  <text x="135" y="282" class="gf-name" text-anchor="end">agent-</text>
  <text x="135" y="314" class="gf-name" text-anchor="end">migration</text>
  <circle cx="190" cy="110" r="13" class="gf-cd"/>
  <circle cx="300" cy="110" r="13" class="gf-cd"/>
  <circle cx="560" cy="110" r="19" class="gf-cd"/>
  <text x="560" y="68" class="gf-name dev" text-anchor="middle">migration</text>
  <circle cx="800" cy="110" r="13" class="gf-cd"/>
  <path d="M300 110 L350 290 L520 290" class="gf-link gf-ghost"/>
  <circle cx="400" cy="290" r="11" class="gf-c gf-ghostc"/>
  <circle cx="470" cy="290" r="11" class="gf-c gf-ghostc"/>
  <path d="M560 110 L610 290 L780 290" class="gf-link new gf-bl"/>
  <circle cx="660" cy="290" r="11" class="gf-c"/>
  <circle cx="730" cy="290" r="11" class="gf-c"/>
  <line x1="400" y1="350" x2="640" y2="350" class="emb-arr" marker-end="url(#am-ah)"/>
  <text x="520" y="385" class="gf-name" text-anchor="middle">rebase onto develop</text>
</svg>

<!-- tags: all -->

---

## Context = CLAUDE.md

A file that explains the project to the agent.

- how the project is structured
- rules and conventions
- how to build and test

<!-- tags: all -->

---

## CLAUDE.md: an example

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

<span class="muted">The CLAUDE.md of Rytmo.Index. Other files are imported with `@path`. Better to stay under 200 lines.</span>

<!-- tags: all -->

---

## CLAUDE.md: tools and memory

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

## Keep the configuration essential

<div class="live" data-demo="7"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Review this CLAUDE.md and tell me what is outdated, duplicated or contradictory, one line per item. 1) Use .NET 6. 2) The project uses .NET 10. 3) Write comments everywhere. 4) Do not write useless comments. 5) For deployment use the Jenkins script (retired in March). 6) Answer in English. 7) Always answer in English. Answer only with the list.</span></div>

<p class="below">CLAUDE.md is loaded at every session: every old rule costs tokens and can confuse the model. Review it from time to time.</p>

<!-- tags: all -->

---

## A real .claude folder

<div class="cols cl">
<div><pre class="skill tree"><code class="nohighlight" data-noescape>.claude/
├── <span class="b">settings.json</span>         <span class="cm"># permissions and hooks, shared in the repo</span>
├── <span class="gone">settings.local.json</span> <span class="cross">✗</span>  <span class="cm"># personal preferences, outside git</span>
├── agents/               <span class="cm"># specialized sub-agents</span>
│   └── <span class="o">rytmo-reviewer.md</span>
├── hooks/
│   └── <span class="b">notify.py</span>
├── plans/
│   └── <span class="o">README.md</span>
└── rules/                <span class="cm"># rules, also per path</span>
    ├── <span class="o">ambiente-locale.md</span>
    ├── <span class="o">architettura.md</span>
    ├── <span class="o">csharp.md</span>
    ├── <span class="o">docs.md</span>
    ├── <span class="o">harness.md</span>
    └── <span class="o">host-gateway.md</span></code></pre></div>
<div><pre class="skill tree"><code class="nohighlight" data-noescape>skills/  <span class="cm"># procedures, launched with /name</span>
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

<span class="muted">The same folders exist in `~/.claude/` for personal settings.</span>

<!-- tags: all -->

---

## Sharing is caring

<img class="conv-img" src="img/team.jpg" alt="Four developers, two women and two men, around a round table with laptops and an open book in the middle; one passes a sheet to a colleague">

<!-- tags: all -->

---

## And what about managing the life of the software?

<!-- tags: all -->

---

## The prompt: a US on Azure DevOps

<div class="azb">
  <div class="azb-bar"><b>Boards</b> <span>›</span> Stories <span class="azb-proj">Demo project</span></div>
  <div class="azb-cols">
    <div class="azb-col"><div class="azb-h">New <i>1</i></div>
      <div class="azb-card">Picking: order number taken from the scanned code<small>User Story · 1003</small></div>
    </div>
    <div class="azb-col"><div class="azb-h">Active <i>2</i></div>
      <div class="azb-card sel">Picking: mission selection by scanning the order number<small>User Story · <b>1000</b></small></div>
      <div class="azb-card">Picking: the mission taken over stays in the list for the other operators<small>Bug · 1004</small></div>
    </div>
    <div class="azb-col"><div class="azb-h">Resolved <i>1</i></div>
      <div class="azb-card">Picking: mission selection rules per process<small>User Story · 1002</small></div>
    </div>
    <div class="azb-col"><div class="azb-h">Closed <i>1</i></div>
      <div class="azb-card">Mobile: hidden input for the scanner in the handheld pages<small>User Story · 1005</small></div>
    </div>
  </div>
</div>

<p class="below">The prompt is not a sentence: it is a work item, with its ID.</p>

<!-- tags: all -->

---

## The user story: what it contains

<div class="azb azw">
  <div class="azw-head"><span class="azw-id">USER STORY 1000</span><b>Picking: mission selection by scanning the order number</b></div>
  <div class="azw-body">
    <div class="azw-main">
      <div class="azw-sec"><div class="azw-label">Description</div>
        <b>As</b> a warehouse operator<br><b>I want</b> to choose the mission by scanning the order number<br><b>so that</b> I do not have to look for it by hand
        <div class="azw-d"><b>Context</b> the list is long and the wrong mission gets started</div>
        <div class="azw-d"><b>Description</b> with <code>OrderScan</code> a scan field replaces the list</div>
        <div class="azw-d"><b>Decisions already made</b> it replaces, it does not sit alongside: they touched the row</div>
        <div class="azw-d"><b>Out of scope</b> composite barcode: US 1003</div></div>
      <div class="azw-sec ac"><div class="azw-label">Acceptance Criteria</div>
        <b>AC1 — Single mission</b><br>☐ scanning an order with a single mission, it is taken over and opens</div>
    </div>
    <div class="azw-side">
      <div class="azw-label">Fields</div>
      <div class="azw-f"><span>Value Area</span>Business</div>
      <div class="azw-f hl"><span>Priority</span>1</div>
      <div class="azw-f last"><span>Tag</span>mobile · api</div>
      <div class="azw-rel">
        <div class="azw-label">Related Work</div>
        <div class="azw-r"><b>Parent</b> Feature 1001<small>starting the mission from the handheld</small></div>
        <div class="azw-r"><b>Predecessor</b> US 1002<small>selection rules per process</small></div>
        <div class="azw-r"><b>Successor</b> US 1003<small>order number from scanned code</small></div>
        <div class="azw-r"><b>Related</b> Bug 1004<small>mission still in the list</small></div>
        <div class="azw-r"><b>Pull Request</b> PR 2000<small>selection by scan (draft)</small></div>
      </div>
    </div>
  </div>
</div>

<!-- tags: all -->

---

## An example: the azdo skill

<div class="pipe center narrow">
  <div class="pipe-step det"><b class="actor">azdo.py get</b><br><span class="muted">downloads the US</span><br><span class="tag">deterministic</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus"><b class="actor">Claude</b><br><span class="muted">reads the documents and writes the plan</span><br><span class="tag">stochastic</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step"><b class="actor">You</b><br><span class="muted">approve the plan</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus"><b class="actor">Claude</b><br><span class="muted">implements and does the review</span><br><span class="tag">stochastic</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step det"><b class="actor">azdo.py pr-open</b><br><span class="muted">opens the PR, the plan goes into the thread</span><br><span class="tag">deterministic</span></div>
</div>

The script refuses what the model must not do, even if the skill did not say so.

<!-- tags: all -->

---

## The skill: the text Claude reads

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

<p class="below">Reads are already authorized in <code>allowed-tools</code>, writes ask for confirmation. Everything else is text: Claude reads it and can get it wrong.</p>

<!-- tags: all -->

---

## The script: the code that is not up for debate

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

<p class="below">The rule “never complete a PR” is in the skill and also here. Here it does not depend on the model.</p>

<!-- tags: all -->

---

## Python: the checks before writing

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

<p class="below">Excerpt: the checks run before every write. The rules are not in the prompt.</p>

<!-- tags: all -->

---

## Python: released work is not rewritten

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

<p class="below">Simplified excerpt. Even the error message tells the model what to do instead.</p>

<!-- tags: all -->

---

## Exit codes written for the model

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

<p class="below">Whoever calls the script is a model: every code also tells it what to do next.</p>

<!-- tags: all -->

---

## Python: an error that instructs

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
<div><span class="tag sto">stochastic</span><br>Faced with an error the model retries. And retries. It does not know when to stop, with the risk of a duplicate.</div>
<div><span class="tag det">deterministic</span><br>The script fixes the rule: it exits at the first error (or after at most 3 attempts) and says what to do.</div>
</div>

<!-- tags: all -->

---

## Continuous feedback

Like the self-driving car, which drives only with continuous feedback, reliable code is born from iterations.

<img src="img/feedback-auto.jpg" alt="A car with arcs of sensors that touch the trees and the edge of the road" class="prob-img">

<!-- tags: all -->

---

## Confused ideas? Get interviewed

<div class="pipe">
  <div class="pipe-step">Brain dump<br><span class="muted">all over the place</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Questions<br><span class="muted">one at a time</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Brief<br><span class="muted">the four parts</span></div>
</div>

<div class="live" data-demo="8" data-out="150"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">I want a sales report for the director. Interview me one question at a time about anything ambiguous: ask only the first question.</span></div>

<p class="below">Often the limit is not what AI can do, but how well you explain what you want.</p>

<!-- tags: all -->

---

## Make the output visual

<div class="live" data-demo="4"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Compare REST and GraphQL: a three-row table, no other text.</span></div>

<p class="below">Try it yourself: change the prompt and ask for the same in prose. How long does it take you to read it?</p>

<!-- tags: all -->

---

## Ask for five options, not one

<div class="live" data-demo="5"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Give me five names for a service that syncs orders with the warehouse, one per line.</span></div>

<p class="below">Choosing costs less than correcting: with five options, one is closer to what you want.</p>

<!-- tags: all -->

---

## Rewind, don't correct

<div class="card solo">
  <div class="card-title">Extract the customers who cancelled <span class="muted">· indicative example</span></div>
  <div class="tok-pair"><span class="tok-who">Correct</span><div class="tok-chips"><span>prompt</span><span>error</span><span>correction</span><span>…</span></div></div>
  <div class="tok-pair"><span class="tok-who">Rewind</span><div class="tok-chips"><span>prompt + rule</span></div></div>
</div>

Every correction makes the chat longer and leaves the error in the context.

<p class="below">Example: the extraction also counts past subscriptions. You go back to the first prompt and add: “count only cancelled subscriptions”.</p>

<!-- tags: all -->

---

## How to rewind: /rewind

```text
/rewind        (alias: /undo)
Esc Esc        (on an empty prompt)
```

<div class="card solo">
  <div class="card-title">The menu <span class="muted">· checkpointing, from the documentation</span></div>
  <div class="tok-pair"><span class="tok-who">Code and chat</span><div class="tok-chips"><span>Restore code and conversation</span></div></div>
  <div class="tok-pair"><span class="tok-who">Chat only</span><div class="tok-chips"><span>Restore conversation</span></div></div>
  <div class="tok-pair"><span class="tok-who">Code only</span><div class="tok-chips"><span>Restore code</span></div></div>
</div>

<p class="below">The chosen prompt returns to the input box, to be edited and resent. It does not replace Git: changes made by bash commands are not tracked.</p>

<!-- tags: all -->

---

## Compact before the chat gets worse

```text
/context                          how much context is used
/compact focus on the auth bug    summarizes, keeping the focus
/autocompact 400k                 compacts by itself at that threshold
```

<p class="below">By default Claude compacts only when the context is almost full (about 967K tokens on a 1M window): before that, the chat may already get worse. To change tasks it is better to use <code>/clear</code>.</p>

<!-- tags: all -->

---

## Compacting is not compressing

<div class="card solo">
  <div class="card-title">Two ways to shorten <span class="muted">· indicative example</span></div>
  <div class="tok-pair"><span class="tok-who">Zip</span><div class="tok-chips"><span>same text, lossless</span></div></div>
  <div class="tok-pair"><span class="tok-who">/compact</span><div class="tok-chips"><span>a summary written by the model</span></div></div>
</div>

A summary chooses what to keep: a detail may disappear.

<p class="below">That is why <code>/compact</code> accepts instructions on what to keep. After compaction, <code>CLAUDE.md</code> is reloaded from disk: whatever must always stay goes there.</p>

<!-- tags: all -->

---

## Warm chat, cold chat

<div class="card solo">
  <div class="card-title">How long the cache lasts <span class="muted">· Claude Code</span></div>
  <div class="tok-pair"><span class="tok-who">Subscription</span><div class="tok-chips"><span>1 hour</span></div></div>
  <div class="tok-pair"><span class="tok-who">API key</span><div class="tok-chips"><span>5 minutes</span></div></div>
  <div class="card-title sep">Warm or cold</div>
  <div class="tok-pair"><span class="tok-who">Warm</span><div class="tok-chips"><span>reads the copy, 1/20 of the price</span></div></div>
  <div class="tok-pair"><span class="tok-who">Cold</span><div class="tok-chips"><span>reprocesses the whole chat</span></div></div>
</div>

<p class="below">You come back after a long pause: the first message is slower and more expensive. <code>/usage</code> tells you whether the cache is warm or cold. The 1/20 applies to Opus 5.5.</p>

<!-- tags: all -->

---

## An aside: /btw

```text
/btw what was the configuration file called?
```

<div class="card solo">
  <div class="card-title">What it does <span class="muted">· from the documentation</span></div>
  <div class="tok-pair"><span class="tok-who">Sees</span><div class="tok-chips"><span>the whole conversation</span></div></div>
  <div class="tok-pair"><span class="tok-who">Tools</span><div class="tok-chips"><span>none</span></div></div>
  <div class="tok-pair"><span class="tok-who">History</span><div class="tok-chips"><span>the answer does not enter it</span></div></div>
</div>

<p class="below">Use it while Claude is working, without interrupting it. To find out something new you need a sub-agent instead. On desktop: Ctrl+; (Cmd+; on Mac).</p>

<!-- tags: all -->

---

## A skill: .claude/skills/release-notes/SKILL.md

```markdown
---
name: release-notes
description: Writes the release notes from the commits since the last tag
disable-model-invocation: true
---

1. List the commits since the last tag with `git log`.
2. Group them into: New, Fixes, Breaking changes.
3. One line per item, with the ticket reference.
```

Launch it with `/release-notes`.<br>
<span class="muted">`disable-model-invocation: true`: it starts only when we call it.</span>

<!-- tags: all -->

---

## A skill from real work

<div class="live" data-demo="6"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Here are three release notes I liked. 1) New: date filter in orders (#412). Fixes: VAT rounded wrongly (#398). 2) New: customer CSV export (#420). Breaking change: removed /v1/orders (#431). 3) Fixes: login timeout (#405). New: dark theme (#415). Derive the SKILL.md file of a skill (frontmatter with name and description, then the instructions) that produces similar ones from commits. Answer only with the content of the file, without saving it.</span></div>

<p class="below">The best skills come from work already done: from examples you liked, or after doing the job together with Claude. In Cowork on Mac you can also record one (“Record a skill”).</p>

<!-- tags: all -->

---

## The same rule, three bars

<div class="card solo">
  <div class="card-title">“Never complete a PR” <span class="muted">· indicative example</span></div>
  <div class="tok-pair"><span class="tok-who">Skill</span><div class="tok-chips"><span>text: the rule</span></div></div>
  <div class="tok-pair"><span class="tok-who">Script</span><div class="tok-chips"><span>code: refuses</span></div></div>
  <div class="tok-pair"><span class="tok-who">Permissions</span><div class="tok-chips"><span>deny: blocked</span></div></div>
</div>

<p class="below">A rule written in a skill is just text, and the model can get it wrong. The script and the permissions are code: they always respect it.</p>

<!-- tags: all -->

---

## Jailing and harness

<div class="card solo">
  <div class="card-title">They are not the same thing <span class="muted">· indicative example</span></div>
  <div class="tok-pair"><span class="tok-who">Jailing only</span><div class="tok-chips"><span>OCR library</span><span>tests</span></div></div>
  <div class="tok-pair"><span class="tok-who">Both</span><div class="tok-chips"><span>script</span><span>hook</span><span>deny</span></div></div>
  <div class="tok-pair"><span class="tok-who">Harness only</span><div class="tok-chips"><span>CLAUDE.md</span><span>rules</span></div></div>
</div>

<p class="below">Harness: what governs Claude in <code>.claude/</code>. Jailing: what is deterministic. The text of the rules is harness, but it is not jailing.</p>

<!-- tags: all -->

---

## A sub-agent: .claude/agents/code-reviewer.md

```markdown
---
name: code-reviewer
description: Reviews the code for quality and best practices
tools: Read, Glob, Grep
model: sonnet
---

You are a code reviewer. Analyze the code and give precise
and concrete feedback on quality, security and best practices.
```

It works in a separate context, with its own tools: here read-only.

<!-- tags: all -->

---

## More sub-agents, clean context

<div class="pipe">
  <div class="pipe-step">Main chat<br><span class="muted">stays clean</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step focus">Sub-agents<br><span class="muted">read a lot</span></div>
  <div class="pipe-arrow">→</div>
  <div class="pipe-step">Summary<br><span class="muted">only that</span></div>
</div>

```text
model: haiku      # in .claude/agents/<name>.md
```

<p class="below">Each sub-agent has its own context and returns only the final summary. For reading and searching, cheap models are enough: if you do not write it, it uses the same model as the conversation. Example prompt: “analyze the 500 proposals with 100 sub-agents of five each”.</p>

<!-- tags: all -->

---

## Projects: one coordinator, many threads

<div class="card solo">
  <div class="card-title">A project coordinates <span class="muted">· indicative example</span></div>
  <div class="tok-pair"><span class="tok-who">You</span><div class="tok-chips"><span>migrate the orders module</span></div></div>
  <div class="tok-pair"><span class="tok-who">Thread</span><div class="tok-chips"><span>endpoint</span><span>tests</span><span>documentation</span></div></div>
</div>

<p class="below">The project starts a thread for each task. Threads run in parallel and share repository, instructions and memory. Public beta on Pro, Max and Ultra (not on Team and Enterprise).</p>

<!-- tags: all -->

---

## Permissions

The agent asks before taking important actions.

We decide what it can do on its own.

<span class="muted">In the demos: `--tools Read,Glob,Grep --allowedTools "Read(./**)"`</span>

<!-- tags: all -->

---

## Permissions: .claude/settings.json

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

`allow`: without asking · `ask`: always asks · `deny`: never.

<!-- tags: all -->

---

## Hooks: actions that always happen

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

After every change to a file, Claude Code runs the formatter.<br>
<span class="muted">The model does not decide: the program guarantees it.</span>

<!-- tags: all -->

---

# Live demo

<span class="muted">make demo1 · make demo2 · make demo3</span>

<!-- tags: all -->

---

## Demo 1 — a single call

<div class="live" data-demo="1"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Explain in three short points what the context window of an LLM is.</span></div>

A prompt goes in, an answer comes out. **No tools, no loop.**

<!-- tags: all -->

---

## Demo 2 — using a tool

<div class="live" data-demo="2"><code class="live-cmd-src">cd demo/store &amp;&amp; claude -p "…" --tools Read --allowedTools "Read(./**)"</code><span class="live-prompt-src">Good morning, I'm Mr. Rossi. Where are my orders and when will they arrive? The orders database is orders.json.</span></div>

Claude **asks for** the `Read` tool, the program **runs** it and gives the result back to it.

<!-- tags: all -->

---

## Behind the scenes — the loop in the code

```python
while True:
    response = client.messages.create(..., tools=TOOLS, messages=messages)
    tool_calls = [b for b in response.content if b.type == "tool_use"]
    if not tool_calls:
        break                                   # final answer
    messages.append({"role": "assistant", "content": response.content})
    messages.append({"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": c.id, "content": run(c)}
        for c in tool_calls
    ]})
```

This is what Claude Code (or the SDK's tool runner) does for us.

<!-- tags: all -->

---

## Demo 3 — an autonomous agent

<div class="live" data-demo="3"><code class="live-cmd-src">cd demo/workspace &amp;&amp; claude -p "…" --tools Read,Glob,Grep --allowedTools "Read(./**)" Glob Grep</code><span class="live-prompt-src">Look in this folder for a request from the sales director and carry it out.</span></div>

<span class="muted">Read-only: `report.md` is saved only if a person approves.</span>

<!-- tags: all -->

---

## Comments without US numbers

<div class="cols">
<div><span class="tag">Before</span>
<pre class="skill"><code class="nohighlight" data-noescape><span class="d">/// Bug #8109 (US-TECH-CLASSRULE):
/// applies the class rule.</span>
public bool Apply(Document doc)</code></pre></div>
<div><span class="tag ok">After</span>
<pre class="skill"><code class="nohighlight" data-noescape><span class="d">/// Applies the class rule
/// to the receipt document.</span>
public bool Apply(Document doc)</code></pre></div>
</div>

<div class="agent-tools doc3 tight">
<div><span class="tag">Rule</span><div class="dc-t">in <code>.claude/rules/</code>, read by Claude</div><div class="dc-ex">the comment says what it does, not which US it comes from</div></div>
<div><span class="tag">The work item goes in the commit</span><div class="dc-t">and in the PR</div><div class="dc-ex"><code>fix(picking): corrected the class rule (#8109)</code></div></div>
</div>

<!-- tags: all -->

---

# 4. The pitfalls

### The agent uses heuristics too

<div class="path">
  <div><b>1</b>What is it<span class="rng">4-37</span></div>
  <div><b>2</b>How it works<span class="rng">38-75</span></div>
  <div><b>3</b>Governance<span class="rng">76-150</span></div>
  <div class="here"><b>4</b>The pitfalls<span class="rng">151-170</span></div>
</div>

<!-- tags: all -->

---

## Confabulations <span class="muted">(they call them hallucinations)</span>

A convincing but false answer.

```csharp
if (string.IsNullOrBlank(nome)) return;   // does not exist in .NET
```

<span class="muted">Example: the real method is `string.IsNullOrWhiteSpace`. The invented name is plausible, so it convinces.</span>

<!-- tags: all -->

---

## Why it happens

The model completes with what is probable,

instead of saying “I don't know”.

<span class="muted">That is why: verify.</span>

<!-- tags: all -->

---

## The longer the chat, the worse it gets

<div class="ctx">
  <div class="ctx-outside">…</div>
  <div class="ctx-window">
    <div class="fade">instructions</div>
    <div class="fade">old messages</div>
    <div>recent messages</div>
    <div>answer</div>
  </div>
</div>

The model loses details and mixes things up.

<p class="below">Example: after hours of work, a rule given at the start is no longer followed. Compacting = summarizing the old parts to carry on.</p>

<!-- tags: all -->

---

## Bounded rationality

We cannot process all the information.

We cannot predict all the outcomes.

<span class="muted">Herbert Simon – Nobel Prize in Economics 1978</span>

<!-- tags: all -->

---

## How do we design an AI system?

<div class="cols">
<div><span class="tag">Scarce resources</span><br>An AI system almost always works with limited data. It does not see everything that happens.</div>
<div><span class="tag">Heuristics</span><br>Rules of thumb to decide without knowing everything.</div>
<div><span class="tag">Satisficing</span><br>A sufficient solution instead of the best one.</div>
</div>

<!-- tags: all -->

---

## Bug Fix

A variant of anchoring: the anchor is our opinion.

> "I think the problem in my code is in the login function, can you check?"

The model risks focusing there and finding "confirmations", even if the bug is elsewhere.

<!-- tags: all -->

---

## Where the model looks

```mermaid
flowchart LR
    P["Prompt:<br/>'the problem is in the login'"] --> G[The model looks<br/>only at the login]
    G --> C[Finds 'confirmations']
    B[The real bug: elsewhere,<br/>never checked]
```

<!-- tags: all -->

---

## Anchoring + sycophancy

<div class="cols">
<div><span class="tag">Anchoring</span><br>starts from your hypothesis</div>
<div><span class="tag">Sycophancy</span><br>tends to agree with you</div>
</div>

An answer that confirms what you already thought.

<!-- tags: all -->

---

## The dangerous anchor is not the absurd one, which the model exposes.

It is the credible one, which shifts the answer without anyone noticing.

<!-- tags: all -->

---

## Fishbone (Ishikawa)

Kaoru Ishikawa, quality control, 1960s: first all the possible causes, then you verify.

<svg class="fishbone" viewBox="0 0 1100 400" role="img" aria-label="Fishbone: six causes lead to the effect">
  <defs><marker id="fb-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path class="arrowhead" d="M0,0 L10,5 L0,10 z"/></marker></defs>
  <path class="tail" d="M20,140 L80,200 L20,260 z"/>
  <line class="spine" x1="80" y1="200" x2="835" y2="200" marker-end="url(#fb-arrow)"/>
  <line class="bone" x1="185" y1="70" x2="280" y2="200"/>
  <g class="cause"><rect x="125" y="20" width="120" height="50" rx="10"/><text x="185" y="54" text-anchor="middle">Code</text></g>
  <line class="bone" x1="185" y1="330" x2="280" y2="200"/>
  <g class="cause"><rect x="140" y="330" width="90" height="50" rx="10"/><text x="185" y="364" text-anchor="middle">Data</text></g>
  <line class="bone" x1="425" y1="70" x2="520" y2="200"/>
  <g class="cause"><rect x="305" y="20" width="240" height="50" rx="10"/><text x="425" y="54" text-anchor="middle">Configuration</text></g>
  <line class="bone" x1="425" y1="330" x2="520" y2="200"/>
  <g class="cause"><rect x="330" y="330" width="190" height="50" rx="10"/><text x="425" y="364" text-anchor="middle">Environment</text></g>
  <line class="bone" x1="665" y1="70" x2="760" y2="200"/>
  <g class="cause"><rect x="555" y="20" width="220" height="50" rx="10"/><text x="665" y="54" text-anchor="middle">Dependencies</text></g>
  <line class="bone" x1="665" y1="330" x2="760" y2="200"/>
  <g class="cause"><rect x="538" y="330" width="255" height="50" rx="10"/><text x="665" y="364" text-anchor="middle">External services</text></g>
  <g class="head"><rect x="845" y="140" width="240" height="120" rx="16"/><text x="965" y="192" text-anchor="middle">Effect:</text><text x="965" y="230" text-anchor="middle">login fails</text></g>
</svg>

Our hypothesis becomes one bone among others, not the answer.

<!-- tags: all -->

---

## Step 1 – Extraction

<div class="prompt">

From the following ticket, separate:

- OBSERVED FACTS (what happened, when, to whom, error messages)
- HYPOTHESES OR JUDGMENTS of whoever wrote the ticket

Do not propose causes or solutions yet.

[ticket text]

</div>

<!-- tags: all -->

---

## Step 2 – Diagnosis

<div class="prompt">

Starting only from the observed facts below, list at least 4 possible causes, independent of each other. For each one, indicate which concrete check (log, query, test) would confirm or rule it out.
Only at the end compare the causes with the service desk's hypothesis.

[extracted facts]<br>
[log / stack trace / diff of the last deploy]

</div>

<!-- tags: all -->

---

## Familiarity heuristic

> "I've heard of it before, so it's better."

<div class="cols">
<div>

Prompt: "Serialize the order to JSON."

```csharp
using Newtonsoft.Json;
JsonConvert.SerializeObject(ordine);
```

✓ The most seen in training

</div>
<div>

We choose what we recognize.

In code: the model proposes the library it has seen most often, not the project's one.

The repo already uses System.Text.Json: now there are two libraries for the same thing.

</div>
</div>

<!-- tags: all -->

---

## Satisficing

> "Good enough."

<div class="cols">
<div>

✗ Red test<br>
NullReferenceException in CalcolaGiacenza

```csharp
try { CalcolaGiacenza(udc); }
catch { }
```

✓ Green build: good enough

</div>
<div>

A sufficient solution instead of the best one.

In code: the test turns green, the cause remains.

The best solution, never sought: why is udc null? The cause is in the query that loads it.

</div>
</div>

<!-- tags: all -->

---

## AI uses heuristics too

It decides with rules of thumb, like us.

And like us it inherits biases from the data.

<!-- tags: all -->

---

## Risks and guardrails

| Risk | Mitigation |
|---|---|
| Wrong or destructive actions | Least-privilege tools, sandbox, approvals |
| Prompt injection from data | Treat tool output as data, not instructions |
| Costs and endless loops | Turn limits, budget, "effort" level |
| Invented numbers | Deterministic tools for exact calculations |
| Data leaving the company | Choose what goes into the context, clear policies |
| Hard to understand what happened | Trace every tool call, evaluations (evals) |

<!-- tags: all -->

---

## The limits

It makes mistakes, sometimes confidently.

It costs: every token is paid for.

The data we give it leaves the company.

<!-- tags: all -->

---

## What not to delegate

Decisions and responsibility.

Releases without review.

Customer data without verification.

<!-- tags: all -->

---

## Responsibility stays with us

The agent proposes, the person decides.

<!-- tags: all -->

---

# Thank you

### Questions?

<span class="muted">Code and slides: github.com/janmaru/ai-agentic</span>

<!-- tags: all -->

---

## The prompt: claude -p

<div class="live" data-demo="1" data-tokens="1" data-out="170"><code class="live-cmd-src">claude -p "…" --tools ""</code><span class="live-prompt-src">Let there be light.</span></div>

`claude -p` (print): **non-interactive** mode. It runs the prompt, prints the answer and exits. With `--continue` it resumes the conversation.

<!-- tags: all -->
