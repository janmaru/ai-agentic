"""Genera i due notebook del lab da un'unica sorgente, così esercizio e soluzioni non divergono.

    python genera.py   →   shakespeare-gpt.ipynb            (esercizio: celle # TODO, soluzione in un blocco chiuso)
                           shakespeare-gpt-soluzioni.ipynb  (tutto completo, da eseguire prima della sessione)

Serve solo la libreria standard. I notebook escono senza output: quello delle soluzioni si esegue a parte
(per esempio `jupyter nbconvert --to notebook --execute --inplace shakespeare-gpt-soluzioni.ipynb`).
"""
import json
from pathlib import Path

HERE = Path(__file__).parent


def md(text):
    return {"kind": "md", "src": text.strip("\n")}


def code(text, hidden=False):
    return {"kind": "code", "src": text.strip("\n"), "hidden": hidden}


def todo(exercise, solution):
    """Cella da completare: nell'esercizio il codice con i # TODO e, sotto, la soluzione in un blocco chiuso."""
    return {"kind": "todo", "ex": exercise.strip("\n"), "sol": solution.strip("\n")}


CELLS = [
    md(r"""
# Shakespeare GPT: un piccolo modello linguistico

Lab della sessione *«Tutto quello che avreste voluto sapere sull'AI»*.

In questo notebook costruiamo e addestriamo da zero un piccolo **modello linguistico** sulle opere complete di Shakespeare. È lo stesso meccanismo degli LLM visti nelle slide (prevedere il token successivo, un token alla volta), in scala ridotta: circa un milione di parametri invece di centinaia di miliardi.

Il codice segue *nanoGPT* e il video *«Let's build GPT: from scratch, in code, spelled out»* di Andrej Karpathy (licenza MIT), semplificato e commentato in italiano.

**Come si usa**
- Funziona su **Google Colab** (*File → Carica blocco note*) e sul **portatile** (Python 3.10 o successivo, con Jupyter o VS Code).
- Le celle si eseguono in ordine, dall'alto in basso.
- Le celle con **`# TODO`** sono da completare: sotto ognuna c'è la soluzione, in un blocco chiuso. Provate prima da soli.
- Senza GPU l'addestramento dura qualche minuto; con la GPU (su Colab: *Runtime → Cambia tipo di runtime → GPU*) il notebook usa un modello più grande.
"""),
    md(r"""
# 0. Installazione delle librerie

Su Colab sono già installate; sul portatile la cella le installa nell'ambiente del notebook.

Utilizzeremo:
- **PyTorch** per il modello e l'addestramento.
- **NumPy** e **Matplotlib** per i grafici.
"""),
    code(r"""
%pip install -q torch numpy matplotlib
"""),
    md(r"""
# 1. Importazione delle librerie

Oltre alle librerie, scegliamo dove fare i calcoli: la GPU (`cuda`) se c'è, altrimenti la CPU. Il *seed* fisso rende i risultati ripetibili.
"""),
    code(r"""
import time
import urllib.request
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
from torch.nn import functional as F

device = 'cuda' if torch.cuda.is_available() else 'cpu'
torch.manual_seed(1337)

print(f"PyTorch {torch.__version__} · calcoli su: {device}")
"""),
    md(r"""
# 2. Caricamento dei dati

Scarichiamo le **opere complete di Shakespeare** dal Project Gutenberg (circa 5 MB di testo, 37 opere più i sonetti) e togliamo l'intestazione e la licenza in fondo, che non sono di Shakespeare.

Se Gutenberg non risponde, la cella usa il *«tiny Shakespeare»* di Karpathy (circa 1 MB, una parte delle opere).

**Obiettivo:** avere tutto il testo di addestramento in una sola stringa.
"""),
    code(r"""
# Download (una volta sola: il file resta nella cartella del notebook)
URL = 'https://www.gutenberg.org/cache/epub/100/pg100.txt'
URL_RISERVA = 'https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt'
file = Path('shakespeare.txt')

if not file.exists():
    try:
        urllib.request.urlretrieve(URL, file)
    except Exception as errore:
        print(f"Gutenberg non risponde ({errore}): uso il tiny Shakespeare")
        urllib.request.urlretrieve(URL_RISERVA, file)

text = file.read_text(encoding='utf-8-sig')

# Solo il testo delle opere, senza intestazione e licenza di Gutenberg
if '*** START OF' in text:
    inizio = text.index('\n', text.index('*** START OF'))
    fine = text.index('*** END OF')
    text = text[inizio:fine].strip()

print(f"{len(text):,} caratteri")
print(text[200_000:200_500])
"""),
    md(r"""
# 3. Tokenizzazione

Il modello non legge lettere: legge **numeri**. Trasformiamo il testo in una sequenza di numeri, uno per **carattere**: il nostro vocabolario sono i caratteri diversi che compaiono nel testo (circa 100).

Gli LLM veri usano token più grandi, pezzi di parola, con vocabolari di circa 200.000 token (domanda 4 delle slide). Qui scegliamo i caratteri perché il vocabolario è piccolo e il modello si addestra in pochi minuti.

**Obiettivo:** scrivere `encode` (testo → numeri) e `decode` (numeri → testo).
"""),
    todo(
        r"""
chars = sorted(set(text))
vocab_size = len(chars)
print(f"Vocabolario: {vocab_size} caratteri")
print(''.join(chars))

stoi = {ch: i for i, ch in enumerate(chars)}   # carattere → numero
itos = {i: ch for i, ch in enumerate(chars)}   # numero → carattere

def encode(s):
    # TODO: restituire la lista dei numeri dei caratteri di s (usare stoi)
    ...

def decode(ids):
    # TODO: restituire la stringa dei caratteri dei numeri in ids (usare itos)
    ...

print(encode('To be, or not to be'))
print(decode(encode('To be, or not to be')))
""",
        r"""
chars = sorted(set(text))
vocab_size = len(chars)
print(f"Vocabolario: {vocab_size} caratteri")
print(''.join(chars))

stoi = {ch: i for i, ch in enumerate(chars)}   # carattere → numero
itos = {i: ch for i, ch in enumerate(chars)}   # numero → carattere

def encode(s):
    return [stoi[c] for c in s]

def decode(ids):
    return ''.join(itos[i] for i in ids)

print(encode('To be, or not to be'))
print(decode(encode('To be, or not to be')))
""",
    ),
    md(r"""
# 4. Suddivisione tra training e validazione

Dividiamo il testo in due parti:

- **Training (90%):** il testo su cui il modello impara.
- **Validazione (10%):** testo che il modello non vede mai durante l'addestramento, per controllare che impari a scrivere e non a ricordare a memoria.

**Obiettivo:** misurare l'errore anche su testo nuovo.
"""),
    code(r"""
data = torch.tensor(encode(text), dtype=torch.long)

n = int(0.9 * len(data))
train_data = data[:n]
val_data = data[n:]

print(f"Training: {len(train_data):,} token")
print(f"Validazione: {len(val_data):,} token")
"""),
    md(r"""
# 5. Iperparametri

Le dimensioni del modello e dell'addestramento. Senza GPU usiamo un modello piccolo, che si addestra in pochi minuti; con la GPU uno più grande, che scrive meglio.

- **block_size:** quanti caratteri il modello vede al massimo: la sua *context window*.
- **n_embd:** quanti numeri ha il vettore di ogni token.
- **n_head**, **n_layer:** teste di attenzione e blocchi del transformer.
- **max_iters:** passi di addestramento; a ogni passo il modello prevede, misura l'errore e corregge i pesi.
"""),
    code(r"""
batch_size = 32       # quante sequenze per passo
block_size = 64       # context window, in caratteri
n_embd = 128          # dimensione dei vettori
n_head = 4            # teste di attenzione
n_layer = 4           # blocchi del transformer
dropout = 0.1
learning_rate = 1e-3
max_iters = 2000
eval_interval = 200
eval_iters = 50

if device == 'cuda':  # con la GPU, un modello più grande
    batch_size, block_size, n_embd, n_head, n_layer = 64, 128, 256, 8, 6
    learning_rate, max_iters, dropout = 5e-4, 3000, 0.2
"""),
    md(r"""
# 6. Funzioni di supporto

Definiamo le funzioni che useremo per tutti i modelli:

- **get_batch:** prende a caso dei pezzi di testo; l'obiettivo di ogni carattere è il carattere successivo.
- **stima_loss:** misura l'errore medio (*loss*) su training e validazione.
- **addestra:** il ciclo di addestramento: prevede, misura l'errore, corregge i pesi.
- **genera:** scrive testo nuovo, un carattere alla volta.
- **grafico_loss:** disegna come scende l'errore durante l'addestramento.

All'inizio la loss vale circa ln(vocab_size) ≈ 4,6: il modello tira a indovinare tra circa 100 caratteri.
"""),
    code(r"""
# @title Funzioni di supporto
def get_batch(split):
    d = train_data if split == 'train' else val_data
    ix = torch.randint(len(d) - block_size, (batch_size,))
    x = torch.stack([d[i:i + block_size] for i in ix])
    y = torch.stack([d[i + 1:i + block_size + 1] for i in ix])   # il carattere successivo
    return x.to(device), y.to(device)


@torch.no_grad()
def stima_loss(model):
    model.eval()
    out = {}
    for split in ['train', 'val']:
        losses = torch.zeros(eval_iters)
        for k in range(eval_iters):
            X, Y = get_batch(split)
            _, loss = model(X, Y)
            losses[k] = loss.item()
        out[split] = losses.mean().item()
    model.train()
    return out


def addestra(model, max_iters, learning_rate):
    optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate)
    storia = []
    t0 = time.time()
    for it in range(max_iters + 1):
        if it % eval_interval == 0:
            l = stima_loss(model)
            storia.append((it, l['train'], l['val']))
            print(f"passo {it:5d} · loss train {l['train']:.3f} · val {l['val']:.3f} · {time.time() - t0:.0f} s")
        if it == max_iters:
            break
        xb, yb = get_batch('train')
        _, loss = model(xb, yb)                 # prevede e misura l'errore
        optimizer.zero_grad(set_to_none=True)
        loss.backward()                         # calcola come correggere ogni peso
        optimizer.step()                        # corregge i pesi
    return storia


@torch.no_grad()
def genera(model, max_new_tokens, prompt='\n'):
    model.eval()
    idx = torch.tensor([encode(prompt)], dtype=torch.long, device=device)
    for _ in range(max_new_tokens):
        logits, _ = model(idx[:, -block_size:])        # al massimo block_size caratteri
        probs = F.softmax(logits[:, -1, :], dim=-1)    # probabilità del carattere successivo
        nuovo = torch.multinomial(probs, num_samples=1)
        idx = torch.cat((idx, nuovo), dim=1)           # si aggiunge al testo, e si ricomincia
    model.train()
    return decode(idx[0].tolist())


def grafico_loss(storie):
    plt.figure(figsize=(10, 4))
    for nome, storia in storie.items():
        passi = [s[0] for s in storia]
        plt.plot(passi, [s[2] for s in storia], label=f'{nome} (validazione)')
    plt.xlabel('Passo di addestramento')
    plt.ylabel('Loss')
    plt.title('Come scende l\'errore')
    plt.legend()
    plt.grid(alpha=0.2)
    plt.show()
""", hidden=True),
    md(r"""
# 7.1 Modello bigram

Il modello più semplice possibile: prevede il carattere successivo guardando **solo l'ultimo carattere**. È una tabella di `vocab_size × vocab_size` numeri: per ogni carattere, i punteggi di tutti i successivi.

Non ha attenzione né contesto: è la nostra **baseline**, il punto di partenza da battere.
"""),
    code(r"""
class BigramLanguageModel(nn.Module):

    def __init__(self):
        super().__init__()
        self.token_embedding_table = nn.Embedding(vocab_size, vocab_size)

    def forward(self, idx, targets=None):
        logits = self.token_embedding_table(idx)    # (B, T, vocab_size): punteggi del carattere successivo
        if targets is None:
            return logits, None
        B, T, C = logits.shape
        loss = F.cross_entropy(logits.view(B * T, C), targets.view(B * T))
        return logits, loss


bigram = BigramLanguageModel().to(device)
storia_bigram = addestra(bigram, max_iters=2000, learning_rate=1e-2)

print(genera(bigram, 300))
"""),
    md(r"""
# 7.2 Una testa di attenzione

Il bigram guarda un carattere solo. Con l'**attenzione** ogni carattere guarda tutti quelli prima di lui e decide quanto pesa ognuno (slide «Transformer» e «Query, Key, Value»):

- **Query:** cosa cerco?
- **Key:** cosa offro?
- **Value:** cosa passo?

I passi:
1. **Punteggi:** `q @ kᵀ`, divisi per √(head_size) perché non diventino troppo grandi.
2. **Maschera causale:** i punteggi dei caratteri *dopo* diventano `-inf`: un carattere non vede il futuro.
3. **Softmax per riga:** i punteggi diventano pesi che sommano a 1 (la matrice di attenzione).
4. **Uscita:** la somma dei Value, pesata con questi pesi.

**Obiettivo:** scrivere i quattro passi nel metodo `forward`.
"""),
    todo(
        r"""
class Head(nn.Module):
    # Una testa di attenzione

    def __init__(self, head_size):
        super().__init__()
        self.key = nn.Linear(n_embd, head_size, bias=False)
        self.query = nn.Linear(n_embd, head_size, bias=False)
        self.value = nn.Linear(n_embd, head_size, bias=False)
        self.register_buffer('tril', torch.tril(torch.ones(block_size, block_size)))   # la maschera
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        B, T, C = x.shape
        k = self.key(x)     # (B, T, head_size)
        q = self.query(x)   # (B, T, head_size)
        v = self.value(x)   # (B, T, head_size)

        # TODO 1: punteggi = q @ kᵀ, diviso per la radice di head_size  (k.transpose(-2, -1), k.shape[-1] ** -0.5)
        wei = ...
        # TODO 2: maschera causale, dove self.tril[:T, :T] == 0 il punteggio diventa float('-inf')  (wei.masked_fill)
        wei = ...
        # TODO 3: softmax per riga  (F.softmax, dim=-1)
        wei = ...

        self.ultimi_pesi = wei.detach()   # la matrice di attenzione, per guardarla alla fine
        wei = self.dropout(wei)
        # TODO 4: uscita = pesi @ v
        out = ...
        return out
""",
        r"""
class Head(nn.Module):
    # Una testa di attenzione

    def __init__(self, head_size):
        super().__init__()
        self.key = nn.Linear(n_embd, head_size, bias=False)
        self.query = nn.Linear(n_embd, head_size, bias=False)
        self.value = nn.Linear(n_embd, head_size, bias=False)
        self.register_buffer('tril', torch.tril(torch.ones(block_size, block_size)))   # la maschera
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        B, T, C = x.shape
        k = self.key(x)     # (B, T, head_size)
        q = self.query(x)   # (B, T, head_size)
        v = self.value(x)   # (B, T, head_size)

        wei = q @ k.transpose(-2, -1) * k.shape[-1] ** -0.5
        wei = wei.masked_fill(self.tril[:T, :T] == 0, float('-inf'))
        wei = F.softmax(wei, dim=-1)

        self.ultimi_pesi = wei.detach()   # la matrice di attenzione, per guardarla alla fine
        wei = self.dropout(wei)
        out = wei @ v
        return out
""",
    ),
    md(r"""
Verifichiamo la testa su dati a caso: ogni riga dei pesi deve sommare a 1 e sopra la diagonale deve esserci solo 0 (il futuro non si vede).
"""),
    code(r"""
# Verifica della testa di attenzione
testa = Head(16).to(device).eval()
uscita = testa(torch.randn(1, 8, n_embd, device=device))
pesi = testa.ultimi_pesi[0]

print('Forma dell\'uscita:', tuple(uscita.shape), '(atteso: (1, 8, 16))')
print('Righe che sommano a 1:', torch.allclose(pesi.sum(dim=-1), torch.ones(8, device=device)))
print('Futuro nascosto:', bool((pesi.triu(1) == 0).all()))
print(pesi.cpu().numpy().round(2))
"""),
    md(r"""
# 7.3 Un piccolo GPT

Ora mettiamo insieme i pezzi del transformer:

- **Più teste di attenzione** in parallelo, ognuna con i suoi pesi (*multi-head attention*).
- Una piccola rete (**feed forward**) dopo l'attenzione, che elabora ogni token.
- **Blocchi** ripetuti `n_layer` volte, con le connessioni residue e la normalizzazione.
- All'ingresso, il vettore di ogni carattere più il vettore della sua **posizione**; all'uscita, i punteggi dei `vocab_size` caratteri successivi.

È la stessa architettura di GPT, in piccolo.
"""),
    code(r"""
class MultiHeadAttention(nn.Module):
    # Più teste in parallelo; le uscite si affiancano

    def __init__(self, num_heads, head_size):
        super().__init__()
        self.heads = nn.ModuleList([Head(head_size) for _ in range(num_heads)])
        self.proj = nn.Linear(head_size * num_heads, n_embd)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        out = torch.cat([h(x) for h in self.heads], dim=-1)
        return self.dropout(self.proj(out))


class FeedForward(nn.Module):

    def __init__(self, n_embd):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd),
            nn.ReLU(),
            nn.Linear(4 * n_embd, n_embd),
            nn.Dropout(dropout),
        )

    def forward(self, x):
        return self.net(x)


class Block(nn.Module):
    # Un blocco del transformer: attenzione (comunicazione tra token), poi feed forward (calcolo su ogni token)

    def __init__(self, n_embd, n_head):
        super().__init__()
        self.sa = MultiHeadAttention(n_head, n_embd // n_head)
        self.ffwd = FeedForward(n_embd)
        self.ln1 = nn.LayerNorm(n_embd)
        self.ln2 = nn.LayerNorm(n_embd)

    def forward(self, x):
        x = x + self.sa(self.ln1(x))     # connessione residua
        x = x + self.ffwd(self.ln2(x))
        return x


class GPTLanguageModel(nn.Module):

    def __init__(self):
        super().__init__()
        self.token_embedding_table = nn.Embedding(vocab_size, n_embd)       # il vettore di ogni carattere
        self.position_embedding_table = nn.Embedding(block_size, n_embd)    # il vettore di ogni posizione
        self.blocks = nn.Sequential(*[Block(n_embd, n_head) for _ in range(n_layer)])
        self.ln_f = nn.LayerNorm(n_embd)
        self.lm_head = nn.Linear(n_embd, vocab_size)                        # punteggi del carattere successivo

    def forward(self, idx, targets=None):
        B, T = idx.shape
        tok_emb = self.token_embedding_table(idx)
        pos_emb = self.position_embedding_table(torch.arange(T, device=idx.device))
        x = tok_emb + pos_emb
        x = self.blocks(x)
        logits = self.lm_head(self.ln_f(x))
        if targets is None:
            return logits, None
        B, T, C = logits.shape
        loss = F.cross_entropy(logits.view(B * T, C), targets.view(B * T))
        return logits, loss


gpt = GPTLanguageModel().to(device)
print(f"{sum(p.numel() for p in gpt.parameters()) / 1e6:.2f} milioni di parametri")
"""),
    md(r"""
# 8. Addestramento

Addestriamo il GPT. A ogni passo: prende dei pezzi di testo, prevede il carattere successivo in ogni posizione, misura l'errore e corregge tutti i pesi (slide «Addestramento»).

Senza GPU servono alcuni minuti: intanto guardate la loss scendere. Alla fine confrontiamo le curve del bigram e del GPT.

**Obiettivo:** portare la loss di validazione sotto quella del bigram.
"""),
    code(r"""
storia_gpt = addestra(gpt, max_iters=max_iters, learning_rate=learning_rate)

grafico_loss({'Bigram': storia_bigram, 'GPT': storia_gpt})
"""),
    md(r"""
# 9. Generazione e temperatura

Il modello dà le probabilità di tutti i caratteri successivi; il carattere si **estrae a sorte**, pesando le probabilità (domanda 6 delle slide).

La **temperatura** cambia queste probabilità prima dell'estrazione: si dividono i punteggi (*logits*) per la temperatura, poi si fa la softmax.
- **Temperatura bassa (0,5):** vince quasi sempre il carattere più probabile; testo più regolare e ripetitivo.
- **Temperatura 1:** le probabilità del modello, così come sono.
- **Temperatura alta (1,5):** anche i caratteri improbabili escono spesso; testo più vario, fino al rumore.

**Obiettivo:** completare la funzione e confrontare tre temperature.
"""),
    todo(
        r"""
@torch.no_grad()
def genera_con_temperatura(model, max_new_tokens, temperature=1.0, prompt='\n'):
    model.eval()
    idx = torch.tensor([encode(prompt)], dtype=torch.long, device=device)
    for _ in range(max_new_tokens):
        logits, _ = model(idx[:, -block_size:])
        logits = logits[:, -1, :]
        # TODO: dividere i logits per la temperatura, poi softmax (F.softmax, dim=-1)
        probs = ...
        nuovo = torch.multinomial(probs, num_samples=1)
        idx = torch.cat((idx, nuovo), dim=1)
    model.train()
    return decode(idx[0].tolist())


for t in [0.5, 1.0, 1.5]:
    print(f"===== temperatura {t} =====")
    print(genera_con_temperatura(gpt, 300, temperature=t, prompt='ROMEO:\n'))
    print()
""",
        r"""
@torch.no_grad()
def genera_con_temperatura(model, max_new_tokens, temperature=1.0, prompt='\n'):
    model.eval()
    idx = torch.tensor([encode(prompt)], dtype=torch.long, device=device)
    for _ in range(max_new_tokens):
        logits, _ = model(idx[:, -block_size:])
        logits = logits[:, -1, :]
        probs = F.softmax(logits / temperature, dim=-1)
        nuovo = torch.multinomial(probs, num_samples=1)
        idx = torch.cat((idx, nuovo), dim=1)
    model.train()
    return decode(idx[0].tolist())


for t in [0.5, 1.0, 1.5]:
    print(f"===== temperatura {t} =====")
    print(genera_con_temperatura(gpt, 300, temperature=t, prompt='ROMEO:\n'))
    print()
""",
    ),
    md(r"""
# 10. Dentro il modello: la matrice di attenzione

Diamo al GPT addestrato una frase e guardiamo i pesi di una testa di attenzione dell'ultimo blocco: ogni riga è un carattere che «guarda», ogni colonna un carattere già letto. Sopra la diagonale è vuota: il futuro non si vede (slide «Transformer»).

Ogni testa impara a guardare cose diverse: provate a cambiare `blocco` (da 0 a n_layer − 1; −1 è l'ultimo) e `testa` (da 0 a n_head − 1).
"""),
    code(r"""
frase = 'To be, or not to be'
blocco, testa = -1, 0

gpt.eval()
with torch.no_grad():
    gpt(torch.tensor([encode(frase)], device=device))
pesi = gpt.blocks[blocco].sa.heads[testa].ultimi_pesi[0].cpu().numpy()

plt.figure(figsize=(7, 6))
plt.imshow(pesi, cmap='Blues')
etichette = [c if c != ' ' else '␣' for c in frase]   # ␣ = spazio
plt.xticks(range(len(frase)), etichette)
plt.yticks(range(len(frase)), etichette)
plt.xlabel('carattere già letto (key)')
plt.ylabel('carattere che guarda (query)')
nome_blocco = 'ultimo blocco' if blocco == -1 else f'blocco {blocco}'
plt.title(f'Attenzione · {nome_blocco}, testa {testa}')
plt.colorbar()
plt.show()
"""),
    md(r"""
# 11. Confronto dei modelli

Raccogliamo i risultati: la loss di validazione finale e un pezzo di testo generato da ognuno.

Più bassa è la loss, più il modello è sicuro del carattere giusto. Il GPT non «conosce» Shakespeare: ha imparato le probabilità del carattere successivo, e con quelle scrive testo che *sembra* Shakespeare, con nomi, battute e versi, ma senza senso.

È la stessa cosa che fa un LLM, con token più grandi, molti più parametri e molto più testo.
"""),
    code(r"""
risultati = {
    'Bigram': (storia_bigram[-1][2], genera(bigram, 200)),
    'GPT': (storia_gpt[-1][2], genera(gpt, 200)),
}

for nome, (loss, testo) in risultati.items():
    print(f"===== {nome} · loss di validazione {loss:.3f} =====")
    print(testo)
    print()
"""),
]


def nb_cell(kind, src, hidden=False):
    lines = src.splitlines(keepends=True)
    if kind == "md":
        return {"cell_type": "markdown", "metadata": {}, "source": lines}
    meta = {"jupyter": {"source_hidden": True}, "cellView": "form"} if hidden else {}
    return {"cell_type": "code", "execution_count": None, "metadata": meta, "outputs": [], "source": lines}


def build(solutions):
    cells = []
    for c in CELLS:
        if c["kind"] == "todo":
            if solutions:
                cells.append(nb_cell("code", c["sol"]))
            else:
                cells.append(nb_cell("code", c["ex"]))
                cells.append(nb_cell("md", "<details>\n<summary><b>Soluzione</b> (provate prima da soli)</summary>\n\n```python\n" + c["sol"] + "\n```\n\n</details>"))
        else:
            cells.append(nb_cell(c["kind"], c["src"], c.get("hidden", False)))
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
            "accelerator": "GPU",
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def write(name, nb):
    for i, cell in enumerate(nb["cells"]):
        cell["id"] = f"c{i:02d}"
    (HERE / name).write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write("shakespeare-gpt.ipynb", build(solutions=False))
    write("shakespeare-gpt-soluzioni.ipynb", build(solutions=True))
    print("Scritti shakespeare-gpt.ipynb e shakespeare-gpt-soluzioni.ipynb")
