/* Etichetta in alto a sinistra: sezione e numero di pagina della slide.
   Numerazione unica da 1 per tutto il deck, uguale all'URL (hashOneBasedIndex in shared/mkslides.yml):
   la copertina è «pag. 1» e #/1. La sezione è quella della copertina «N. Titolo» più vicina prima della
   slide, oppure quella di una slide con data-section="N · Titolo" (<!-- .slide: data-section="…" -->), che vale
   fino alla slide con data-section-end compresa; un titolo lungo si taglia con i puntini.
   Copertina, «Chi sono», agenda e slide finale mostrano solo la pagina. */
window.PageNum = {
  id: 'pagenum',
  init(deck) {
    const label = document.createElement('div');
    label.className = 'pagenum';
    document.querySelector('.reveal').append(label);

    // Testi della lingua del deck (window.I18N e window.DECK_LANG li fornisce lang.js, caricato prima)
    const text = () => window.I18N[window.DECK_LANG || 'it'];

    // Incipit: al massimo MAX caratteri, tagliato all'ultima parola intera, con i puntini
    const MAX = 32;
    const short = (t) => {
      if (t.length <= MAX) return t;
      const cut = t.slice(0, MAX);
      return cut.slice(0, cut.lastIndexOf(' ') > MAX / 2 ? cut.lastIndexOf(' ') : MAX).replace(/[\s,.;:]+$/, '') + '…';
    };
    const sectionOf = (slides, index) => {
      for (let i = index; i >= 0; i--) {
        const ds = slides[i].dataset;
        if (ds.sectionEnd !== undefined && i < index) return null;   // dopo la chiusura di una sezione
        if (ds.section) return short(ds.section);
        const h1 = slides[i].querySelector('h1');
        const t = h1 ? h1.textContent.trim() : '';
        if (text().thanks.test(t) && i === index) return null;
        const m = t.match(/^(\d+)\.\s*(.+)$/);
        if (m) return `${m[1]} · ${m[2]}`;
      }
      return null;   // slide prima della prima sezione: solo la pagina
    };

    const update = () => {
      const slides = deck.getSlides();
      const index = deck.getIndices().h;
      const sec = sectionOf(slides, index);
      // «pag. 4» oppure «1 · Che cos'è un agente? · pag. 4»
      label.textContent = (sec ? `${sec} · ` : '') + `${text().page} ${index + 1}`;
    };
    // Flag della slide in basso a sinistra, dal commento `<!-- tags: all -->`: «all» (più flag: «all>nome»)
    const flags = document.createElement('div');
    flags.className = 'slidetags';
    document.querySelector('.reveal').append(flags);
    const tagsOf = (slide) => {
      const w = document.createTreeWalker(slide, NodeFilter.SHOW_COMMENT);
      for (let n = w.nextNode(); n; n = w.nextNode()) {
        const m = n.nodeValue.match(/^\s*tags:\s*(.*?)\s*$/);
        if (m) return m[1].split(',').map((t) => t.trim()).filter(Boolean);
      }
      return [];
    };
    const updateFlags = () => {
      flags.replaceChildren();
      tagsOf(deck.getCurrentSlide()).forEach((t, i) => {
        if (i) flags.append('>');
        const span = document.createElement('span');
        span.className = `t-${t}`;
        span.textContent = t;
        flags.append(span);
      });
    };
    deck.on('ready', updateFlags);
    deck.on('slidechanged', updateFlags);
    deck.on('ready', update);
    deck.on('slidechanged', update);

    // Maniglia della barra di avanzamento (richiesta dell'autore, 17/12/2026): un pallino alla fine della parte piena
    // che si prende e si trascina avanti e indietro; mentre si trascina la slide cambia, al rilascio resta lì.
    // reveal.js da solo accetta solo il clic sulla barra.
    const knob = document.createElement('div');
    knob.className = 'progress-knob';
    knob.setAttribute('role', 'slider');
    knob.setAttribute('aria-label', (window.DECK_LANG || 'it') === 'en' ? 'Progress' : 'Avanzamento');
    const placeKnob = () => { knob.style.left = `${deck.getProgress() * 100}%`; };
    deck.on('ready', () => {
      const bar = document.querySelector('.reveal .progress');
      if (!bar) return;
      bar.append(knob);
      placeKnob();
      const total = () => deck.getHorizontalSlides().length;
      const goTo = (e) => {
        const r = bar.getBoundingClientRect();
        const f = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width));
        const i = Math.round(f * (total() - 1));
        if (i !== deck.getIndices().h) deck.slide(i);
      };
      let dragging = false;
      knob.addEventListener('pointerdown', (e) => {
        dragging = true;
        knob.setPointerCapture(e.pointerId);
        knob.classList.add('drag');
        e.preventDefault();
        e.stopPropagation();
      });
      knob.addEventListener('pointermove', (e) => { if (dragging) goTo(e); });
      const stop = () => { dragging = false; knob.classList.remove('drag'); placeKnob(); };
      knob.addEventListener('pointerup', stop);
      knob.addEventListener('pointercancel', stop);
      knob.addEventListener('click', (e) => e.stopPropagation());
    });
    deck.on('slidechanged', placeKnob);
  },
};
