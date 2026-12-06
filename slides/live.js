/* Finestra demo live: un <div class="live" data-demo="N"> con <code class="live-cmd-src"> e
   <span class="live-prompt-src"> nelle slide
   diventa un riquadro con prompt modificabile, pulsante Esegui e output di `claude -p`
   in tempo reale, servito da demo/live_server.py (make serve). */
window.LiveDemo = {
  id: 'live-demo',
  init(deck) {
    const SERVER = 'http://127.0.0.1:8765';
    const md = deck.getPlugin && deck.getPlugin('markdown');
    const toHtml = (text) => {
      const safe = text.replace(/&/g, '&amp;').replace(/</g, '&lt;');  // niente HTML dal modello
      try {
        return md.marked.parse(safe);  // istanza Marked del plugin markdown di reveal.js
      } catch {
        return safe.replace(/\n/g, '<br>');
      }
    };
    const el = (tag, cls, text) => {
      const node = document.createElement(tag);
      if (cls) node.className = cls;
      if (text !== undefined) node.textContent = text;
      return node;
    };

    // Lingua del deck: DECK_LANG (lang.js) o, se non è ancora impostata, il commento «lang: en» nella prima slide
    const isEn = () => (window.DECK_LANG
      || (/<!--\s*lang:\s*en\s*-->/.test(document.querySelector('.reveal .slides section')?.innerHTML || '') ? 'en' : 'it')) === 'en';
    const tr = (it, en) => (isEn() ? en : it);  // testi della finestra nelle due lingue

    // data-tokens: sotto il prompt e sotto ogni risposta, nello stesso riquadro e separati da una
    // linea, i token che il modello riceve o produce (pezzi e ID di un tokenizer di esempio: quello di
    // Claude non è pubblico). Server: /tokens.
    const MAX_CHIPS = 80;  // risposte lunghe: si mostrano i primi token e quanti ne restano
    const tokenPanel = () => {
      const panel = el('div', 'live-tokens');
      const chips = el('div', 'tok-chips tok-ids');
      const note = el('div', 'live-tokens-note');
      panel.append(chips, note);
      const render = (data) => {
        const shown = data.tokens.slice(0, MAX_CHIPS).map((t) => {
          const chip = el('span');
          chip.append(el('b', '', t.text.replace(/\n/g, '\\n')), el('i', '', String(t.id)));
          return chip;
        });
        if (data.tokens.length > MAX_CHIPS) shown.push(el('span', 'more', `+${data.tokens.length - MAX_CHIPS}`));
        chips.replaceChildren(...shown);
        note.textContent = isEn()
          ? `${data.tokens.length} tokens with an example tokenizer (${data.encoding}); Claude uses its own`
          : `${data.tokens.length} token con un tokenizer di esempio (${data.encoding}); Claude usa il suo`;
      };
      panel.show = (text) => {
        fetch(`${SERVER}/tokens?text=${encodeURIComponent(text)}`)
          .then((r) => r.json())
          .then(render)
          .catch(() => { note.textContent = isEn() ? 'Demo server not reachable: start `make serve`.' : 'Server demo non raggiungibile: avvia `make serve`.'; });
      };
      return panel;
    };
    // Token del prompt, aggiornati mentre si scrive (casella vuota dopo l'invio: restano gli ultimi)
    const promptTokens = (input) => {
      const panel = tokenPanel();
      let last = '';
      let timer = null;
      const update = () => {
        const text = input.value.trim();
        if (!text || text === last) return;
        last = text;
        panel.show(text);
      };
      input.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(update, 400); });
      update();
      return panel;
    };

    document.querySelectorAll('.reveal .live').forEach((box) => {
      const demo = box.dataset.demo;
      const cmd = box.querySelector('.live-cmd-src').textContent.trim();
      const prompt = box.querySelector('.live-prompt-src').textContent.trim();
      box.textContent = '';

      const head = el('div', 'live-head');
      head.append(el('span', 'live-dots', '● ● ●'), el('code', 'live-cmd', '$ ' + cmd));
      const input = el('textarea', 'live-prompt');
      input.value = prompt;
      input.rows = 2;
      const fit = () => {  // la casella cresce col testo (fino a un massimo), così il prompt si legge tutto
        if (input.offsetParent === null) return;  // slide non visibile: niente misure
        input.style.height = 'auto';
        const twoRows = input.offsetHeight;  // altezza di partenza: rows = 2
        const height = Math.max(twoRows, Math.min(input.scrollHeight + 2, 190));
        input.style.height = height + 'px';
        // se il prompt è lungo, l'area di output si accorcia: la finestra resta della stessa altezza
        const base = parseInt(box.dataset.out, 10) || 260;  // data-out: altezza dell'output nelle slide con altro sopra
        out.style.height = Math.max(120, base - (height - twoRows)) + 'px';
      };
      input.addEventListener('input', fit);
      const run = el('button', 'live-run', tr('▶ Esegui', '▶ Run'));
      const reset = el('button', 'live-reset', tr('Nuova', 'New'));
      reset.hidden = true;
      const save = el('button', 'live-save', tr('Salva report', 'Save report'));
      save.hidden = true;
      const status = el('span', 'live-status');
      const actions = el('div', 'live-actions');
      actions.append(run, reset, save, status);
      const out = el('div', 'live-out');
      const tokens = Boolean(box.dataset.tokens);
      if (tokens) {  // prompt e suoi token nello stesso riquadro, separati da una linea
        const area = el('div', 'live-in');
        area.append(input, promptTokens(input));
        box.append(head, area, actions, out);
      } else {
        box.append(head, input, actions, out);
      }
      fit();
      deck.on('slidechanged', fit);
      deck.on('ready', fit);

      let source = null;
      let inConversation = false;  // dopo la prima risposta le domande riprendono la stessa sessione
      const line = (cls, text) => {
        const node = el('div', cls, text);
        out.append(node);
        out.scrollTop = out.scrollHeight;
        return node;
      };
      let ticker = null;  // secondi trascorsi accanto a «Claude sta lavorando…»: si vede che la demo è viva
      const stop = () => {
        if (source) source.close();
        source = null;
        clearInterval(ticker);
        run.disabled = false;
      };

      reset.addEventListener('click', () => {
        stop();
        inConversation = false;
        out.textContent = '';
        input.value = prompt;
        fit();
        run.textContent = tr('▶ Esegui', '▶ Run');
        reset.hidden = save.hidden = true;
        status.textContent = '';
      });

      run.addEventListener('click', () => {
        const question = input.value.trim();
        if (inConversation && !question) {
          status.textContent = tr('Scrivi la domanda successiva nella casella, poi premi Continua.', 'Write the next question in the box, then press Continue.');
          input.focus();
          return;
        }
        stop();
        if (!inConversation) out.textContent = '';
        line('live-user', '› ' + (question || prompt));
        input.value = '';
        fit();  // casella vuota: l'output torna alto per la risposta
        save.hidden = true;
        run.disabled = true;
        const started = Date.now();
        status.textContent = tr('Claude sta lavorando…', 'Claude is working…');
        clearInterval(ticker);
        ticker = setInterval(() => {
          status.textContent = `${tr('Claude sta lavorando…', 'Claude is working…')} ${Math.round((Date.now() - started) / 1000)}s`;
        }, 1000);
        let pending = [];  // il commento si mostra solo se segue uno strumento; l'ultimo testo è la risposta
        const url = `${SERVER}/run?demo=${demo}&continue=${inConversation ? 1 : 0}`
          + `&prompt=${encodeURIComponent(question)}`;
        source = new EventSource(url);
        source.onmessage = (msg) => {
          const step = JSON.parse(msg.data);
          if (step.kind === 'text') {
            pending.push(step.text);
          } else if (step.kind === 'tool') {
            pending.forEach((t) => line('live-think', t));
            pending = [];
            line('live-tool', `→ ${step.name} ${JSON.stringify(step.input)}`);
          } else if (step.kind === 'tool_result') {
            line(step.error ? 'live-error' : 'live-result',
                 `← ${step.text.slice(0, 160).replace(/\n/g, ' ')}…`);
          } else if (step.kind === 'done') {
            clearInterval(ticker);
            const answer = el('div', 'live-answer');
            answer.innerHTML = toHtml(step.result);
            if (tokens) {  // token della risposta nel suo riquadro, sotto una linea
              const panel = tokenPanel();
              answer.append(panel);
              panel.show(step.result);
            }
            out.append(answer);
            out.scrollTop = out.scrollHeight;
            status.textContent = `${tr('turni', 'turns')}: ${step.turns} · ${step.seconds}s · stop: ${step.stop}`;
            save.hidden = !step.can_save;
            inConversation = true;
            run.textContent = tr('▶ Continua', '▶ Continue');
            reset.hidden = false;
            input.placeholder = tr('Inserisci domanda successiva', 'Enter the next question');
          } else if (step.kind === 'error') {
            clearInterval(ticker);
            line('live-error', step.text);
            status.textContent = '';
          } else if (step.kind === 'end') {
            stop();
          }
        };
        source.onerror = () => {
          if (!source) return;
          line('live-error', tr('Server demo non raggiungibile: avvia `make serve`.', 'Demo server not reachable: start `make serve`.'));
          status.textContent = '';
          stop();
        };
      });

      save.addEventListener('click', async () => {
        save.disabled = true;
        try {
          const res = await fetch(`${SERVER}/save-report`, { method: 'POST' });
          const body = await res.json();
          status.textContent = res.ok ? `${tr('Salvato', 'Saved')} ${body.saved}` : body.error;
          save.hidden = res.ok;
        } catch {
          status.textContent = tr('Server demo non raggiungibile.', 'Demo server not reachable.');
        } finally {
          save.disabled = false;
        }
      });
    });
  },
};
