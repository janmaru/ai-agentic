/* Finestra «modello locale»: un <div class="gen"> con <span class="gen-prompt-src"> (il prompt) e uno o più
   <span class="gen-model" data-repo="repo Hugging Face" data-dtype="q4f16" data-size="0,5 B" data-mb="483"
   data-think="0">Nome</span> (il primo è quello predefinito; data-think="0" spegne il ragionamento dei modelli
   che lo hanno) nelle slide diventa un riquadro con un menu dei modelli in alto, prompt modificabile e due
   pulsanti: «Scarica modello» e, quando il modello è pronto, «Rispondi». Un piccolo LLM gira nel browser
   (Transformers.js, WASM), la risposta compare un token alla volta e un clic su un token mostra i cinque
   candidati più probabili a quel passo.
   Il modello si scarica solo col primo pulsante (poi resta nella cache del browser, e all'apertura la finestra
   se ne accorge): screenshot ed export non lo caricano. Scelta deterministica: sempre il token più probabile,
   stessa risposta a ogni prova. */
window.LocalGen = {
  id: 'local-gen',
  init(deck) {
    const LIB = 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';
    const MAX_NEW = 40;
    const TOP = 5;
    const el = (tag, cls, text) => {
      const node = document.createElement(tag);
      if (cls) node.className = cls;
      if (text !== undefined) node.textContent = text;
      return node;
    };
    const isEn = () => (window.DECK_LANG
      || (/<!--\s*lang:\s*en\s*-->/.test(document.querySelector('.reveal .slides section')?.innerHTML || '') ? 'en' : 'it')) === 'en';
    const tr = (it, en) => (isEn() ? en : it);
    const show = (piece) => piece.replace(/\n/g, '\\n').replace(/ /g, '␣');  // spazi visibili, come nei chip delle slide
    const pct = (p) => (p * 100).toLocaleString(isEn() ? 'en' : 'it', { maximumFractionDigits: 1, minimumFractionDigits: 1 }) + '%';

    const loaded = {};  // un modello per repo, condiviso tra le finestre
    const ready = {};   // repo già caricati in questa pagina
    // Il modello è già nella cache del browser? (Transformers.js salva i file in «transformers-cache»)
    const cached = async (m) => {
      if (ready[m.repo]) return true;
      try {
        const cache = await caches.open('transformers-cache');
        return !!(await cache.match(`https://huggingface.co/${m.repo}/resolve/main/onnx/model_${m.dtype}.onnx`));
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
              onProgress(all.reduce((s, f) => s + f[0], 0), all.reduce((s, f) => s + f[1], 0));  // byte scaricati, byte dei file già avviati
            }
          };
          const tokenizer = await lib.AutoTokenizer.from_pretrained(repo);
          const model = await lib.AutoModelForCausalLM.from_pretrained(repo, { dtype, device: 'wasm', progress_callback });
          ready[repo] = true;
          return { lib, tokenizer, model };
        })();
        loaded[repo].catch(() => { delete loaded[repo]; });
      }
      return loaded[repo];
    };

    // Probabilità dei TOP token più probabili: softmax sui punteggi dell'ultimo passo
    const topK = (logits) => {
      const d = logits.data;
      let max = -Infinity;
      for (let i = 0; i < d.length; i++) if (d[i] > max) max = d[i];
      let sum = 0;
      for (let i = 0; i < d.length; i++) sum += Math.exp(d[i] - max);
      const best = [];
      for (let i = 0; i < d.length; i++) {
        if (best.length < TOP || d[i] > best[best.length - 1][1]) {
          best.push([i, d[i]]);
          best.sort((a, b) => b[1] - a[1]);
          if (best.length > TOP) best.pop();
        }
      }
      return best.map(([id, v]) => [id, Math.exp(v - max) / sum]);
    };

    document.querySelectorAll('.reveal .gen').forEach((box) => {
      const models = [...box.querySelectorAll('.gen-model')].map((m) => ({
        repo: m.dataset.repo, dtype: m.dataset.dtype || 'q4f16', name: m.textContent.trim(),
        size: m.dataset.size || '', mb: m.dataset.mb || '', think: m.dataset.think,
      }));
      const prompt = box.querySelector('.gen-prompt-src').textContent.trim();
      box.textContent = '';
      let cur = models[0];

      // Menu dei modelli: un pulsante col nome, al clic l'elenco con nome, parametri e peso
      const pick = el('span', 'gen-pick');
      const trigger = el('button', 'gen-trigger');
      trigger.type = 'button';
      const pop = el('div', 'gen-pop');
      pop.hidden = true;
      pick.append(trigger, pop);
      const head = el('div', 'live-head');
      head.append(el('span', 'live-dots', '● ● ●'), pick, el('code', 'live-cmd', tr('nel browser, senza server', 'in the browser, no server')));
      const input = el('textarea', 'live-prompt');
      input.value = prompt;
      input.rows = 1;
      const get = el('button', 'live-run gen-get');
      const run = el('button', 'live-run', tr('▶ Rispondi', '▶ Answer'));
      const status = el('span', 'live-status');
      const actions = el('div', 'live-actions');
      actions.append(get, run, status);
      const answer = el('div', 'tok-chips tok-ids gen-out');
      const cands = el('div', 'gen-cands');
      const out = el('div', 'gen-body');
      out.append(answer, cands);
      box.append(head, input, actions, out);

      let hi = 0;  // riga evidenziata nel menu
      const rows = models.map((m, k) => {
        const row = el('div', 'gen-row');
        row.append(el('span', 'gen-dot'), el('span', 'gen-name', m.name), el('span', 'gen-size', m.size), el('span', 'gen-mb', m.mb ? `${m.mb} MB` : ''));
        row.addEventListener('mousemove', () => mark(k));
        row.addEventListener('click', (e) => { e.stopPropagation(); choose(k); });
        return row;
      });
      pop.append(...rows, el('div', 'gen-foot', tr('Al primo uso si scarica, poi resta nel browser · ↑↓ ↵', 'Downloaded on first use, then kept in the browser · ↑↓ ↵')));
      const mark = (k) => { hi = k; rows.forEach((r, j) => r.classList.toggle('hi', j === k)); };
      const close = () => { pop.hidden = true; trigger.focus(); };
      const open = () => {
        rows.forEach((r, j) => { r.classList.toggle('now', models[j] === cur); r.firstChild.textContent = models[j] === cur ? '●' : ''; });
        mark(models.indexOf(cur));
        pop.hidden = false;
        pop.focus();
      };
      pop.tabIndex = -1;
      trigger.addEventListener('click', (e) => { e.stopPropagation(); pop.hidden ? open() : close(); });
      document.addEventListener('pointerdown', (e) => { if (!pick.contains(e.target)) pop.hidden = true; });
      pop.addEventListener('keydown', (e) => {
        e.stopPropagation();  // le frecce scorrono il menu, non le slide
        if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); mark((hi + (e.key === 'ArrowDown' ? 1 : -1) + rows.length) % rows.length); }
        else if (e.key === 'Enter') { e.preventDefault(); choose(hi); }
        else if (e.key === 'Escape') close();
      });

      let busy = false;
      // Pulsanti secondo lo stato del modello: da scaricare, in download, pronto
      const setReady = (yes) => {
        get.disabled = yes || busy;
        get.classList.toggle('done', yes);
        get.textContent = yes ? tr('✓ Modello pronto', '✓ Model ready')
          : `${tr('⤓ Scarica modello', '⤓ Download model')}${cur.mb ? ` · ${cur.mb} MB` : ''}`;
        run.disabled = !yes || busy;
      };
      const choose = async (k) => {
        const changed = models[k] !== cur;
        cur = models[k];
        trigger.replaceChildren(el('span', 'gen-tname', cur.name), el('span', 'gen-caret', '▾'));
        close();
        if (changed) { answer.textContent = ''; cands.textContent = ''; steps = []; status.textContent = ''; }
        setReady(false);
        setReady(await cached(cur));
      };
      trigger.replaceChildren(el('span', 'gen-tname', cur.name), el('span', 'gen-caret', '▾'));
      setReady(false);
      cached(cur).then(setReady);

      get.addEventListener('click', async () => {
        const m = cur;
        busy = true;
        get.disabled = true;
        trigger.disabled = true;
        try {
          // Contatore dal clic: MB scaricati sul peso totale noto (data-mb), non sui soli file già avviati,
          // che all'inizio sono quelli piccoli del tokenizer e darebbero subito 100%
          const started = Date.now();
          let done = 0;
          const total = +cur.mb || 0;
          const tick = () => {
            const mb = Math.round(done / 1e6);
            status.textContent = `${tr('Scarico il modello', 'Downloading the model')}: ${mb}${total ? ` / ${total}` : ''} MB · ${Math.round((Date.now() - started) / 1000)}s`;
          };
          tick();
          const timer = setInterval(tick, 500);
          try {
            await load(m.repo, m.dtype, (loaded) => { done = Math.max(done, loaded); tick(); });
          } finally {
            clearInterval(timer);
          }
          status.textContent = tr('Modello pronto: premi Rispondi', 'Model ready: press Answer');
          busy = false;
          setReady(true);
        } catch (e) {
          busy = false;
          status.textContent = `${tr('Errore', 'Error')}: ${e.message || e}`;
          setReady(false);
        } finally {
          trigger.disabled = false;
        }
      });

      let steps = [];  // per ogni token generato: i candidati [testo, probabilità]
      const select = (k) => {
        answer.querySelectorAll('span').forEach((c, j) => c.classList.toggle('on', j === k));
        const lines = steps[k].map(([text, p], j) => {
          const row = el('div', j === 0 ? 'gen-c top' : 'gen-c');
          const bar = el('span', 'gen-bar');
          bar.style.width = `${Math.max(p * 100, 0.5)}%`;
          row.append(el('code', 'gen-t', show(text)), el('span', 'gen-track'), el('span', 'gen-p', pct(p)));
          row.children[1].append(bar);
          return row;
        });
        cands.replaceChildren(el('div', 'gen-ch', tr(`Passo ${k + 1}: i candidati`, `Step ${k + 1}: the candidates`)), ...lines);
      };

      run.addEventListener('click', async () => {
        const m = cur;
        busy = true;
        run.disabled = true;
        trigger.disabled = true;
        answer.textContent = '';
        cands.textContent = '';
        steps = [];
        try {
          status.textContent = tr('Carico il modello…', 'Loading the model…');
          const { lib, tokenizer, model } = await load(m.repo, m.dtype, () => {});
          const opts = { tokenize: false, add_generation_prompt: true };
          if (m.think !== undefined) opts.enable_thinking = m.think === '1';
          const text = tokenizer.apply_chat_template([{ role: 'user', content: input.value.trim() }], opts);
          const enc = tokenizer(text);
          const started = Date.now();
          class Capture extends lib.LogitsProcessor {
            _call(ids, logits) {
              const best = topK(logits);
              steps.push(best.map(([id, p]) => [tokenizer.decode([id]), p]));
              const k = steps.length - 1;
              const chip = el('span', (tokenizer.all_special_ids || []).includes(best[0][0]) ? 'end' : '');  // fine risposta: chip tratteggiato
              chip.append(el('b', '', show(steps[k][0][0])), el('i', '', String(best[0][0])));
              chip.addEventListener('click', () => select(k));
              answer.append(chip);
              select(k);
              status.textContent = `${tr('token', 'token')} ${steps.length} · ${Math.round((Date.now() - started) / 1000)}s`;
              return logits;
            }
          }
          await new Promise((r) => setTimeout(r, 30));  // lascia disegnare lo stato prima del calcolo
          await model.generate({ ...enc, max_new_tokens: MAX_NEW, do_sample: false, logits_processor: [new Capture()] });
          status.textContent = `${steps.length} token · ${Math.round((Date.now() - started) / 1000)}s · ${tr('clic su un token per i candidati', 'click a token for its candidates')}`;
        } catch (e) {
          status.textContent = `${tr('Errore', 'Error')}: ${e.message || e}`;
        } finally {
          busy = false;
          setReady(!!ready[m.repo]);  // «Rispondi» resta attivo solo se il modello è caricato
          trigger.disabled = false;
        }
      });
    });
  },
};
