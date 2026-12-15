/* Finestra «ricerca semantica»: un <div class="sem" data-repo="repo Hugging Face" data-dtype="q8" data-mb="118"
   data-name="Nome del modello"> con una <span class="sem-q"> (la query predefinita) e più <span class="sem-doc">
   (le frasi del testo in cui cercare) nelle slide diventa un riquadro come le finestre «modello locale»
   (shared/gen.js), con la stessa struttura: in alto il nome del modello (nello stesso riquadro del menu dei modelli,
   senza menu), sotto la query modificabile, poi «Scarica modello» e «Cerca» e, a destra, il parametro «Ricerca»
   (semantico | LIKE / CONTAINS, «semantico» scelto all'apertura), come la temperatura. Sotto due colonne: a sinistra il testo, sempre visibile, con
   le frasi trovate evidenziate; a destra il risultato, con la query SQL (le frasi su una riga sola, così la finestra
   non cresce). Per parola (SELECT … WHERE frase LIKE '%query%': solo le frasi
   che contengono quelle lettere; non serve il modello). Per significato (bisogna prima scaricare il modello): un modello di embedding già
   addestrato (Transformers.js, WASM, nel browser) trasforma ogni frase e la query in un vettore, e le frasi si
   ordinano per vicinanza (similarità del coseno), con una barra e il valore: le cinque più vicine. Il modello si scarica solo col primo pulsante e resta nella cache
   del browser («transformers-cache»): screenshot ed export non lo caricano. */
window.SemSearch = {
  id: 'sem-search',
  init(deck) {
    const LIB = 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';
    const el = (tag, cls, text) => {
      const node = document.createElement(tag);
      if (cls) node.className = cls;
      if (text !== undefined) node.textContent = text;
      return node;
    };
    const isEn = () => (window.DECK_LANG
      || (/<!--\s*lang:\s*en\s*-->/.test(document.querySelector('.reveal .slides section')?.innerHTML || '') ? 'en' : 'it')) === 'en';
    const tr = (it, en) => (isEn() ? en : it);
    const num = (x) => x.toLocaleString(isEn() ? 'en' : 'it', { minimumFractionDigits: 2, maximumFractionDigits: 2 });

    const loaded = {};
    const ready = {};
    const fileOf = (dtype) => (dtype === 'q8' ? 'model_quantized' : dtype === 'fp32' ? 'model' : `model_${dtype}`);
    const cached = async (repo, dtype) => {
      if (ready[repo]) return true;
      try {
        const cache = await caches.open('transformers-cache');
        return !!(await cache.match(`https://huggingface.co/${repo}/resolve/main/onnx/${fileOf(dtype)}.onnx`));
      } catch (e) { return false; }
    };
    const load = (repo, dtype, onProgress) => {
      if (!loaded[repo]) {
        loaded[repo] = (async () => {
          const lib = await import(LIB);
          const files = {};
          const progress_callback = (e) => {
            if (e.status === 'progress' && e.total) {
              files[e.file] = [e.loaded, e.total];
              const all = Object.values(files);
              onProgress(all.reduce((s, f) => s + f[0], 0), all.reduce((s, f) => s + f[1], 0));
            }
          };
          const extractor = await lib.pipeline('feature-extraction', repo, { dtype, device: 'wasm', progress_callback });
          ready[repo] = true;
          return extractor;
        })();
        loaded[repo].catch(() => { delete loaded[repo]; });
      }
      return loaded[repo];
    };
    const norm = (s) => s.toLocaleLowerCase(isEn() ? 'en' : 'it').normalize('NFD').replace(/[̀-ͯ]/g, '');

    document.querySelectorAll('.reveal .sem').forEach((box) => {
      const repo = box.dataset.repo;
      const dtype = box.dataset.dtype || 'q8';
      const mb = box.dataset.mb || '';
      const name = box.dataset.name || repo.split('/').pop();
      const query = box.querySelector('.sem-q').textContent.trim();
      const docs = [...box.querySelectorAll('.sem-doc')].map((d) => d.textContent.trim());
      box.textContent = '';

      const head = el('div', 'live-head');
      head.append(el('span', 'live-dots', '● ● ●'), el('span', 'gen-trigger sem-name', name), el('code', 'live-cmd', tr('nel browser, senza server', 'in the browser, no server')));
      const input = el('textarea', 'live-prompt sem-input');
      input.value = query;
      input.rows = 1;
      input.spellcheck = false;
      const qrow = el('label', 'sem-qrow');
      qrow.append(el('span', 'sem-qlab', 'query'), input);
      input.addEventListener('keydown', (e) => {
        e.stopPropagation();
        if (e.key === 'Enter') { e.preventDefault(); if (!run.disabled) search(); }
      });
      const get = el('button', 'live-run gen-get');
      const run = el('button', 'live-run', tr('▶ Cerca', '▶ Search'));
      const status = el('span', 'live-status');
      // selezione del tipo di ricerca: per parola (SQL LIKE, senza modello) o per significato (embedding)
      // «semantico» prima e scelto all'apertura (richiesta dell'autore): «Scarica modello» è acceso da subito
      let mode = 'meaning';
      const seg = el('span', 'gen-seg sem-seg');
      const btnW = el('button', '', 'LIKE / CONTAINS');
      const btnM = el('button', 'on', tr('semantico', 'semantic'));
      [btnM, btnW].forEach((b) => { b.type = 'button'; seg.append(b); });
      const lab = el('span', 'gen-temp', tr('Ricerca', 'Search'));
      lab.append(seg);
      const actions = el('div', 'live-actions');
      actions.append(get, run, lab, status);

      // sotto, due colonne: a sinistra il testo (sempre visibile, le frasi trovate evidenziate), a destra il risultato
      const textCol = el('div', 'sem-col');
      const textList = el('div', 'sem-list');
      textCol.append(el('div', 'sem-cap', tr('il testo', 'the text')), textList);
      const outCol = el('div', 'sem-col');
      const resH = el('div', 'sem-h');
      const sqlE = el('code', 'sem-sql');
      const list = el('div', 'sem-list');
      outCol.append(resH, sqlE, list);
      const res = el('div', 'sem-res');
      res.append(textCol, outCol);
      box.append(head, qrow, actions, res);
      const showText = (marks = new Set()) => {
        textList.replaceChildren(...docs.map((d) => {
          return el('div', `sem-row ${marks.has(d) ? 'hit' : 'dim'}`, d);
        }));
      };

      const F = tr('frase', 'sentence'), A = tr('articolo', 'article');
      const sqlW = (q) => `SELECT ${F} FROM ${A} WHERE ${F} LIKE '%${q}%'`;
      const sqlM = (q) => `SELECT ${F} FROM ${A} ORDER BY ${tr('vicinanza', 'closeness')}(${F}, '${q}') DESC LIMIT 5`;
      const showSql = () => {
        const q = input.value.trim();
        resH.textContent = mode === 'word' ? tr('LIKE / CONTAINS: le frasi che contengono queste lettere', 'LIKE / CONTAINS: the sentences containing these letters')
          : tr('semantico: un vettore per testo, anche per la query', 'semantic: one vector per text, the query too');
        resH.classList.toggle('vec', mode === 'meaning');
        sqlE.textContent = mode === 'word' ? sqlW(q) : sqlM(q);
      };
      const idle = () => {
        showSql();
        showText();
        list.replaceChildren();
      };
      input.addEventListener('input', showSql);

      let busy = false;
      let docVecs = null;
      let inCache = false;  // modello già nella cache del browser: pronto, come nelle finestre «modello locale»
      const setReady = (yes) => {
        yes = yes || inCache;  // già nel browser: «Cerca» lo carica da solo («Carico il modello…»), come «Rispondi» in gen.js
        get.disabled = yes || busy;
        get.classList.toggle('done', yes);
        get.textContent = yes ? tr('✓ Modello pronto', '✓ Model ready')
          : `${tr('⤓ Scarica modello', '⤓ Download model')}${mb ? ` · ${mb} MB` : ''}`;
        if (mode === 'word' && !yes) get.disabled = true;  // per parola il modello non serve: il pulsante resta, spento
        run.disabled = busy || (mode === 'meaning' && !yes);
      };
      const setMode = (m) => {
        mode = m;
        btnW.classList.toggle('on', m === 'word'); btnM.classList.toggle('on', m === 'meaning');
        setReady(!!docVecs);
        idle();
      };
      btnW.addEventListener('click', () => setMode('word'));
      btnM.addEventListener('click', () => setMode('meaning'));
      const prepare = async () => {
        const t0 = Date.now();
        busy = true; setReady(false);
        status.textContent = inCache ? tr('Carico il modello…', 'Loading the model…') : tr('Scarico il modello…', 'Downloading the model…');
        try {
          const ex = await load(repo, dtype, (got, tot) => {
            const s = Math.round((Date.now() - t0) / 1000);
            status.textContent = `${inCache ? tr('Carico il modello', 'Loading the model') : tr('Scarico il modello', 'Downloading the model')}: ${Math.round(got / 1e6)} / ${mb || Math.round(tot / 1e6)} MB · ${s}s`;
          });
          status.textContent = tr('Calcolo i vettori delle frasi…', 'Computing the sentence vectors…');
          docVecs = (await ex(docs, { pooling: 'mean', normalize: true })).tolist();
          status.textContent = tr(`${docs.length} frasi, un vettore di ${docVecs[0].length} numeri ciascuna`, `${docs.length} sentences, a vector of ${docVecs[0].length} numbers each`);
          busy = false; setReady(true);
        } catch (e) {
          inCache = false;  // il caricamento è fallito: non è «pronto», anche se la cache diceva di sì
          busy = false; setReady(false);
          status.textContent = tr('Errore: ', 'Error: ') + (e.message || e);
        }
      };
      const search = async () => {
        const q = input.value.trim();
        if (!q) return;
        showSql();
        if (mode === 'word') {
          const hits = docs.filter((d) => norm(d).includes(norm(q)));
          showText(new Set(hits));
          list.replaceChildren(...(hits.length ? hits.map((d) => el('div', 'sem-row hit', d))
            : [el('div', 'sem-empty', tr(`nessuna frase contiene «${q}»`, `no sentence contains “${q}”`))]));
          return;
        }
        if (!docVecs) await prepare();  // modello già nel browser: si carica qui, al primo «Cerca»
        if (!docVecs) return;
        busy = true; run.disabled = true;
        let qv;
        try {
          const ex = await load(repo, dtype, () => {});
          qv = (await ex([q], { pooling: 'mean', normalize: true })).tolist()[0];
        } catch (e) {
          busy = false; run.disabled = false;
          status.textContent = tr('Errore: ', 'Error: ') + (e.message || e);
          return;
        }
        const scored = docs.map((d, i) => [d, docVecs[i].reduce((s, x, k) => s + x * qv[k], 0)]).sort((a, b) => b[1] - a[1]);
        const max = scored[0][1];
        showText(new Set(scored.slice(0, 5).map(([d]) => d)));
        list.replaceChildren(...scored.slice(0, 5).map(([d, s], i) => {
          const row = el('div', `sem-row${i === 0 ? ' top' : ''}`);
          const bar = el('span', 'sem-bar');
          bar.style.setProperty('--p', Math.max(0, s / max).toFixed(3));
          row.append(el('span', 'sem-txt', d), bar, el('b', 'sem-score', num(s)));
          return row;
        }));
        busy = false; run.disabled = false;
      };
      get.addEventListener('click', prepare);
      run.addEventListener('click', search);
      setMode('meaning');
      cached(repo, dtype).then((yes) => { inCache = yes; if (!docVecs) setReady(false); });
    });
  },
};
