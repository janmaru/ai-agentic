/* Etichetta in alto a sinistra: sezione e numero di pagina della slide (copertina e navigator
   sono la sezione 0, «intro»).
   Il numero è l'indice usato nell'URL (#/N): la copertina è 0. La sezione è quella della
   copertina «N. Titolo» più vicina prima della slide (nessuna sezione per copertina,
   indice e slide finale). */
window.PageNum = {
  id: 'pagenum',
  init(deck) {
    const label = document.createElement('div');
    label.className = 'pagenum';
    document.querySelector('.reveal').append(label);

    // Testi della lingua del deck (window.I18N e window.DECK_LANG li fornisce lang.js, caricato prima)
    const text = () => window.I18N[window.DECK_LANG || 'it'];

    const sectionOf = (slides, index) => {
      for (let i = index; i >= 0; i--) {
        const h1 = slides[i].querySelector('h1');
        const t = h1 ? h1.textContent.trim() : '';
        if (text().thanks.test(t) && i === index) return null;
        const m = t.match(/^(\d)\.\s*(.+)$/);
        if (m) return `${m[1]} · ${m[2]}`;
      }
      return '0 · intro';   // copertina e navigator: sezione 0
    };

    const update = () => {
      const slides = deck.getSlides();
      const index = deck.getIndices().h;
      const sec = sectionOf(slides, index);
      // copertina e navigator: «intro-0», «intro-1»; le altre slide: sezione e pagina
      label.textContent = sec === '0 · intro' ? `intro-${index}` : (sec ? `${sec} · ` : '') + `${text().page} ${index}`;
    };
    // Flag della slide in basso a sinistra, dal commento `<!-- tags: all, internal -->`: «all>internal»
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
  },
};
