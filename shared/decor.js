/* Decorazioni delle slide: sulla copertina due disegni grandi; su ogni slide successiva due disegni in fil di ferro
   (uno in alto a destra, uno in basso a sinistra, lontano dalle frecce), ricolorati con una tinta blu della palette.
   Stessa dimensione per tutti; abbinamenti mescolati ma fissi tra un caricamento e l'altro.
   Ogni disegno si rimpicciolisce quanto basta per non toccare il contenuto della slide (testo, immagini,
   riquadri), con un margine; se lo spazio è troppo poco non compare. Vale per ogni deck e ogni slide.
   I disegni sono del deck: immagini e ritagli in img/sprite/decor.json (decks/NOME/img/sprite/).
   Un deck senza decor.json non ha decorazioni. */
window.Decor = {
  id: 'decor',
  async init(deck) {
    // Ritagli del deck: immagine, dimensioni dell'immagine, zona [x, y, larghezza, altezza] del disegno
    // e, per i pezzi tagliati dal bordo dell'immagine, l'angolo da cui vengono ('tl', 'tr', 'bl', 'br').
    // reveal.js aspetta questa promessa prima di 'ready'.
    let conf;
    try {
      const res = await fetch(`img/sprite/decor.json?v=${Date.now()}`);
      if (!res.ok) return;  // il deck non ha decorazioni
      conf = await res.json();
    } catch (e) {
      return;
    }
    const SPRITES = conf.sprites.map((sp) => ({ ...sp, src: `img/sprite/${sp.file}`, cut: sp.cut || null }));
    const COVER_TR = conf.cover['top-right'], COVER_BR = conf.cover['bottom-left'];
    // Un pezzo tagliato in alto va solo in alto, uno tagliato in basso solo in basso.
    const POOL = {
      'top-right': SPRITES.map((sp, i) => i).filter((i) => !SPRITES[i].cut || SPRITES[i].cut[0] === 't'),
      'bottom-left': SPRITES.map((sp, i) => i).filter((i) => !SPRITES[i].cut || SPRITES[i].cut[0] === 'b'),
    };
    // Stessa area per tutti i disegni (in vw²), così nessuno risulta più piccolo degli altri: è la grandezza massima,
    // ridotta poi sulla slide se il disegno toccherebbe il contenuto.
    const AREA = 160, MAX_SIDE = 15;
    // Scala del deck (decor.json, "scale"): 0.5 = disegni grandi la metà, in copertina e nelle pagine. Senza, 1.
    const SCALE = typeof conf.scale === 'number' ? conf.scale : 1;
    // Distanza minima dal contenuto (in px dello schermo) e riduzione massima: sotto MIN_FIT il disegno non compare.
    const GAP = 12, MIN_FIT = 0.4;
    // Disegni sulle pagine (decor.json, "pages"): false = solo in copertina (scelta dell'autore per ai-afraid-to-ask, 17/12/2026). Senza, true.
    const PAGES = conf.pages !== false;

    // Tinte lette dalla palette in theme.css (testo, accento tecnico, grigio-blu).
    const css = getComputedStyle(document.documentElement);
    const TINTS = ['--text', '--accent-2', '--muted'].map((v) => css.getPropertyValue(v).trim());

    const NS = 'http://www.w3.org/2000/svg';
    const svgEl = (tag, attrs) => {
      const node = document.createElementNS(NS, tag);
      Object.entries(attrs).forEach(([k, v]) => node.setAttribute(k, v));
      return node;
    };

    // Filtri: il fondo quasi bianco delle immagini diventa bianco puro (LIFT)
    // e le linee scure prendono la tinta.
    const LIFT = 1.06;
    const defs = svgEl('svg', { width: 0, height: 0, style: 'position:absolute' });
    TINTS.forEach((hex, i) => {
      const [r, g, b] = [1, 3, 5].map((o) => parseInt(hex.slice(o, o + 2), 16) / 255);
      const row = (c) => [0.2126, 0.7152, 0.0722].map((k) => (1 - c) * k * LIFT).join(' ') + ` 0 ${c}`;
      const filter = svgEl('filter', { id: `decor-tint-${i}`, 'color-interpolation-filters': 'sRGB' });
      filter.append(svgEl('feColorMatrix', { type: 'matrix', values: `${row(r)} ${row(g)} ${row(b)} 0 0 0 1 0` }));
      defs.append(filter);
    });
    document.body.append(defs);

    // Generatore pseudo-casuale con seme fisso: stesso mescolamento a ogni caricamento.
    let seed = 7;
    const rand = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    const shuffled = (n) => {
      const a = [...Array(n).keys()];
      for (let i = n - 1; i > 0; i--) {
        const j = Math.floor(rand() * (i + 1));
        [a[i], a[j]] = [a[j], a[i]];
      }
      return a;
    };

    const corner = (sprite, tint, place, scale = 1) => {
      const [x, y, w, h] = sprite.box;
      let width = Math.sqrt(AREA * w / h), height = Math.sqrt(AREA * h / w);
      const fit = Math.min(1, MAX_SIDE / Math.max(width, height));
      width *= fit * scale * SCALE;
      height *= fit * scale * SCALE;
      // Il bordo tagliato del pezzo deve combaciare con il bordo della slide: un pezzo
      // dal lato sinistro dell'immagine va riflesso quando sta a destra, e viceversa.
      const side = sprite.cut ? sprite.cut[1] : null;
      const mirror = (place === 'top-right' && side === 'l') || (place === 'bottom-left' && side === 'r');
      const svg = svgEl('svg', { class: `decor decor-${place}`, viewBox: `${x} ${y} ${w} ${h}`,
                                 'data-w': width.toFixed(2), 'data-h': height.toFixed(2),
                                 preserveAspectRatio: 'none', 'aria-hidden': 'true',
                                 style: `width:${width.toFixed(2)}vw;height:${height.toFixed(2)}vw;`
                                   + (mirror ? 'transform:scaleX(-1);' : '')
                                   // pezzi tagliati: attaccati al bordo, senza margine
                                   + (sprite.cut ? (place === 'top-right' ? 'top:0;right:0;' : 'bottom:0;left:0;') : '') });
      const image = svgEl('image', { href: sprite.src, width: sprite.w, height: sprite.h });
      image.setAttribute('filter', `url(#decor-tint-${tint})`);
      svg.append(image);
      return svg;
    };

    deck.on('ready', () => {
      const backgrounds = document.querySelectorAll('.reveal .backgrounds > .slide-background');
      const slides = deck.getSlides();
      const queues = { 'top-right': [], 'bottom-left': [] };
      const next = (place, avoid) => {
        const q = queues[place];
        if (q.length < 2) shuffled(POOL[place].length).forEach((k) => q.push(POOL[place][k]));
        const k = q[0] === avoid ? 1 : 0;
        return q.splice(k, 1)[0];
      };
      backgrounds.forEach((bg, i) => {
        const content = bg.querySelector('.slide-background-content') || bg;
        if (i === 0) {
          // Copertina: i due disegni scelti in decor.json, più grandi, nella tinta del testo.
          content.append(corner(SPRITES[COVER_TR], 0, 'top-right', 1.7),
                         corner(SPRITES[COVER_BR], 0, 'bottom-left', 1.7));
          return;
        }
        const top = next('top-right', -1);
        const bottom = next('bottom-left', top);
        // Le due tinte si estraggono sempre, nello stesso ordine di prima: rand() ha il seme fisso,
        // quindi saltarne una sposterebbe le decorazioni di tutte le slide successive.
        const topTint = Math.floor(rand() * TINTS.length);
        const bottomTint = Math.floor(rand() * TINTS.length);
        // Una slide con la classe no-decor-top (<!-- .slide: class="no-decor-top" -->) non ha il disegno in alto a
        // destra: serve quando lì c'è altro (oggi nessun deck la usa). Il disegno si estrae comunque, così le
        // decorazioni delle slide successive non cambiano.
        if (PAGES && (!slides[i] || !slides[i].classList.contains('no-decor-top'))) {
          content.append(corner(SPRITES[top], topTint, 'top-right'));
        }
        // Un elemento con la classe pin-bg passa dalla slide al suo sfondo: resta nello stesso punto in ogni pagina
        // (la posizione la dà il CSS del deck), mentre il contenuto della slide si centra in verticale
        // (in ai-afraid-to-ask, la mappa «sei qui» delle ellissi, in alto a sinistra).
        const pin = slides[i] && slides[i].querySelector('.pin-bg');
        if (pin) content.append(pin);
        // Una slide con la classe no-decor-bottom (<!-- .slide: class="no-decor-bottom" -->) non ha il disegno
        // in basso a sinistra: serve quando il contenuto arriva fin lì.
        if (PAGES && (!slides[i] || !slides[i].classList.contains('no-decor-bottom'))) {
          content.append(corner(SPRITES[bottom], bottomTint, 'bottom-left'));
        }
      });
      fitSoon();
    });

    // Rettangoli occupati dal contenuto della slide: il testo con i suoi rettangoli stretti (un titolo centrato
    // non occupa tutta la riga), immagini, SVG, codice, tabelle e i riquadri con bordo, fondo od ombra.
    // I fragment ancora nascosti contano: il disegno non deve toccare la slide completa.
    const ATOMIC = 'img, svg, pre, table, canvas, video, iframe, .live';
    const obstacles = (slide) => {
      const rects = [];
      const add = (r) => { if (r.width > 0 && r.height > 0) rects.push(r); };
      slide.querySelectorAll(ATOMIC).forEach((el) => {
        if (!el.closest('aside.notes') && !el.parentElement.closest(ATOMIC)) add(el.getBoundingClientRect());
      });
      slide.querySelectorAll('*').forEach((el) => {
        if (el.closest('aside.notes') || el.closest(ATOMIC)) return;
        const st = getComputedStyle(el);
        const boxed = parseFloat(st.borderTopWidth) > 0 || parseFloat(st.borderLeftWidth) > 0
          || (st.backgroundColor !== 'rgba(0, 0, 0, 0)' && st.backgroundColor !== 'transparent') || st.boxShadow !== 'none';
        if (boxed) add(el.getBoundingClientRect());
      });
      const walker = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
      const range = document.createRange();
      for (let node = walker.nextNode(); node; node = walker.nextNode()) {
        if (!node.textContent.trim() || node.parentElement.closest('aside.notes') || node.parentElement.closest(ATOMIC)) continue;
        range.selectNodeContents(node);
        [...range.getClientRects()].forEach(add);
      }
      return rects;
    };

    // Il fattore (fino a 1) per cui il disegno, ancorato al suo angolo, non tocca nessun rettangolo del contenuto.
    const fitFactor = (svg, rects) => {
      const top = svg.classList.contains('decor-top-right');
      const b = svg.getBoundingClientRect();
      const w = b.width, h = b.height;
      if (!w || !h) return 1;
      let f = 1;
      rects.forEach((r) => {
        const o = { left: r.left - GAP, right: r.right + GAP, top: r.top - GAP, bottom: r.bottom + GAP };
        let fx, fy;
        if (top) {  // angolo fisso: in alto a destra
          if (o.left >= b.right || o.bottom <= b.top) return;
          fx = (b.right - o.right) / w;
          fy = (o.top - b.top) / h;
        } else {    // angolo fisso: in basso a sinistra
          if (o.right <= b.left || o.top >= b.bottom) return;
          fx = (o.left - b.left) / w;
          fy = (b.bottom - o.bottom) / h;
        }
        f = Math.min(f, Math.max(fx, fy, 0));
      });
      return f;
    };

    // Adatta i disegni della slide corrente: si riparte sempre dalla grandezza massima, così un disegno
    // ricresce se il contenuto si sposta (immagini caricate, diagrammi disegnati, finestra ridimensionata).
    const fit = () => {
      const i = deck.getIndices().h;
      const bg = document.querySelectorAll('.reveal .backgrounds > .slide-background')[i];
      const slide = deck.getCurrentSlide();
      if (!bg || !slide) return;
      const svgs = [...bg.querySelectorAll('svg.decor')];
      svgs.forEach((svg) => {
        svg.style.width = `${svg.dataset.w}vw`;
        svg.style.height = `${svg.dataset.h}vw`;
        svg.style.visibility = '';
      });
      const rects = obstacles(slide);
      svgs.forEach((svg) => {
        const f = fitFactor(svg, rects);
        if (f < MIN_FIT) {
          svg.style.visibility = 'hidden';
          return;
        }
        svg.style.width = `${(svg.dataset.w * f).toFixed(2)}vw`;
        svg.style.height = `${(svg.dataset.h * f).toFixed(2)}vw`;
      });
    };
    // Subito, al fotogramma dopo e poco più tardi: font, immagini e diagrammi possono spostare il contenuto.
    // A metà transizione la misura è provvisoria; 'slidetransitionend' la rifà a slide ferma.
    const fitSoon = () => {
      fit();
      requestAnimationFrame(fit);
      setTimeout(fit, 250);
    };
    deck.on('slidechanged', fitSoon);
    // Durante la transizione la slide scorre (transform): la misura giusta è quella a slide ferma.
    deck.on('slidetransitionend', fitSoon);
    deck.on('resize', fitSoon);
    deck.on('fragmentshown', fit);
    window.addEventListener('load', fitSoon);
    if (document.fonts) document.fonts.ready.then(fitSoon);
  },
};
