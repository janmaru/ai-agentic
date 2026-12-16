/* Selettore di lingua IT | EN in alto a destra (al centro copriva i titoli delle slide dense).
   La lingua del deck è dichiarata nella prima slide dal commento `<!-- lang: en -->` (senza
   commento è italiano). Cambiando lingua si va allo stesso deck nell'altra lingua, sulla stessa
   slide (`#/N/F`): in sviluppo italiano su :8000 e inglese su :8001, nella build `site/` e
   `site/en/`. Il testo delle etichette sta in `window.I18N`, usato anche da pagenum.js. */
window.I18N = {
  it: { page: 'pag.', thanks: /^(Grazie|Fine)$/ },
  en: { page: 'p.', thanks: /^(Thank you|The end)$/ },
};

window.Lang = {
  id: 'lang',
  init(deck) {
    const declared = (slide) => {
      const w = document.createTreeWalker(slide, NodeFilter.SHOW_COMMENT);
      for (let n = w.nextNode(); n; n = w.nextNode()) {
        const m = n.nodeValue.match(/^\s*lang:\s*(\w+)\s*$/);
        if (m) return m[1];
      }
      return 'it';
    };
    const lang = declared(deck.getSlides()[0]);
    window.DECK_LANG = lang;
    document.documentElement.lang = lang;

    const dev = { '8000': '8001', '8001': '8000' }[location.port];
    const urlOf = (target) => {
      if (dev) return `${location.protocol}//${location.hostname}:${dev}/`;
      return target === 'en' ? 'en/index.html' : '../index.html';
    };

    const box = document.createElement('div');
    box.className = 'langsel';
    ['it', 'en'].forEach((code, i) => {
      if (i) box.append(document.createTextNode(' | '));
      const a = document.createElement('a');
      a.textContent = code.toUpperCase();
      a.lang = code;
      if (code === lang) {
        a.className = 'cur';
        a.setAttribute('aria-current', 'true');
      } else {
        a.href = urlOf(code);
        a.addEventListener('click', (e) => {
          e.preventDefault();
          location.href = urlOf(code) + location.hash;
        });
      }
      box.append(a);
    });
    document.querySelector('.reveal').append(box);
  },
};
