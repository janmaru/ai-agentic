"""Local server behind the live demo windows in the slides.

The slide sends a prompt; this server runs `claude -p` for one of the three
predefined demos (same folder, tools and permissions as `make demo1/2/3`) and
streams each step back as Server-Sent Events. The slide can change the prompt,
never the command, the tools or the folder. Follow-up questions in the same
window resume the same Claude Code session (`--resume`), so it remembers.

Only listens on 127.0.0.1 and only answers pages served by `make serve`.
"""

import json
import os
import tempfile
import threading
from contextlib import closing
from functools import cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import cli_01_simple_call as demo1
import cli_02_tool_use as demo2
import cli_03_agent as demo3
import tokens
from claude_cli import ClaudeNotFound, stream_claude

PORT = int(os.getenv("LIVE_DEMO_PORT", "8765"))
ALLOWED_ORIGINS = {f"http://{h}:{p}" for h in ("localhost", "127.0.0.1") for p in (8000, 8001)}  # 8001: seconda copia delle slide (set internal)
MAX_PROMPT = 2000
# Un `claude -p` che resta muto per RUN_TIMEOUT secondi viene fermato: la demo non resta bloccata.
# Capita, raramente, su una domanda di continuazione (--resume): il processo resta vivo senza scrivere nulla.
RUN_TIMEOUT = float(os.getenv("LIVE_DEMO_TIMEOUT", "90"))
# Ogni HEARTBEAT secondi senza novità si scrive un commento SSE: se la pagina è stata chiusa o
# ricaricata la scrittura fallisce subito e Claude Code viene fermato, invece di tenere occupata la demo.
HEARTBEAT = 5.0


@cache
def empty_folder() -> Path:
    # Demo 1: cartella vuota, Claude Code non vede il nostro repository.
    # Resta la stessa finché il server è acceso, così la conversazione si può riprendere.
    return Path(tempfile.mkdtemp(prefix="demo1-"))


DEMOS = {
    "1": {"prompt": demo1.PROMPT, "folder": empty_folder, "tools": [""], "allowed": None, "system": None},
    "2": {"prompt": demo2.PROMPT, "folder": lambda: demo2.STORE,
          "tools": demo2.TOOLS, "allowed": demo2.ALLOWED, "system": None},
    # Demo 4: slide "Rendi ogni output visivo", stessa configurazione della demo 1 (nessuno strumento).
    "4": {"prompt": "Confronta REST e GraphQL: una tabella di tre righe, niente altro testo.",
          "folder": empty_folder, "tools": [""], "allowed": None, "system": None},
    # Demo 5: slide "Chiedi cinque opzioni", stessa configurazione della demo 1 (nessuno strumento).
    "5": {"prompt": "Dammi cinque nomi per un servizio che sincronizza gli ordini con il magazzino, uno per riga.",
          "folder": empty_folder, "tools": [""], "allowed": None, "system": None},
    # Demo 6: slide "Una skill dal lavoro reale", stessa configurazione della demo 1 (nessuno strumento).
    "6": {"prompt": "Ecco tre note di rilascio che mi sono piaciute. 1) Novità: filtro per data negli ordini (#412). Correzioni: IVA arrotondata male (#398). 2) Novità: export CSV dei clienti (#420). Breaking change: rimosso /v1/orders (#431). 3) Correzioni: timeout sul login (#405). Novità: tema scuro (#415). Ricava il file SKILL.md di una skill (frontmatter con name e description, poi le istruzioni) che ne produca di simili dai commit. Rispondi solo con il contenuto del file, senza salvarlo.",
          "folder": empty_folder, "tools": [""], "allowed": None, "system": None},
    # Demo 7: slide "Tieni la configurazione essenziale", stessa configurazione della demo 1 (nessuno strumento).
    "7": {"prompt": "Rivedi questo CLAUDE.md e dimmi cosa è obsoleto, doppio o contraddittorio, una riga per voce. 1) Usa .NET 6. 2) Il progetto usa .NET 10. 3) Scrivi commenti ovunque. 4) Non scrivere commenti inutili. 5) Per il deploy usa lo script Jenkins (dismesso a marzo). 6) Rispondi in italiano. 7) Rispondi sempre in italiano. Rispondi solo con l'elenco.",
          "folder": empty_folder, "tools": [""], "allowed": None, "system": None},
    # Demo 8: slide "Idee confuse? Fatti intervistare", stessa configurazione della demo 1 (nessuno strumento).
    "8": {"prompt": "Voglio un report sulle vendite per il direttore. Intervistami una domanda alla volta su qualsiasi cosa sia ambigua: fai solo la prima domanda.",
          "folder": empty_folder, "tools": [""], "allowed": None, "system": None},
    "3": {"prompt": demo3.GOAL, "folder": lambda: demo3.WORKSPACE,
          "tools": demo3.TOOLS, "allowed": demo3.ALLOWED, "system": demo3.SYSTEM},
}

run_lock = threading.Lock()   # una demo alla volta
sessions: dict[str, str] = {}     # sessione Claude Code di ogni finestra, per le domande successive
last_report: dict[str, str] = {}  # ultimo report della demo 3, in attesa di approvazione


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # niente log rumorosi durante la presentazione
        pass

    def _origin_ok(self) -> bool:
        host = self.headers.get("Host", "")
        return host in (f"localhost:{PORT}", f"127.0.0.1:{PORT}") and self.headers.get("Origin") in ALLOWED_ORIGINS

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", self.headers.get("Origin", ""))
        self.send_header("Vary", "Origin")

    def _json(self, status: int, body: dict):
        data = json.dumps(body).encode()
        self.send_response(status)
        self._cors()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/tokens":
            return self._tokens(url)
        if url.path != "/run":
            return self._json(404, {"error": "not found"})
        if not self._origin_ok():
            return self._json(403, {"error": "origin not allowed"})
        query = parse_qs(url.query)
        key = query.get("demo", [""])[0]
        demo = DEMOS.get(key)
        if demo is None:
            return self._json(400, {"error": "demo sconosciuta"})
        prompt = (query.get("prompt", [""])[0].strip() or demo["prompt"])[:MAX_PROMPT]
        # continue=1: stessa conversazione della finestra; altrimenti si riparte da zero.
        resume = sessions.get(key) if query.get("continue", ["0"])[0] == "1" else None

        self.send_response(200)
        self._cors()
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()

        def send(step: dict):
            self.wfile.write(f"data: {json.dumps(step)}\n\n".encode())
            self.wfile.flush()

        if not run_lock.acquire(blocking=False):
            send({"kind": "error", "text": "C'è già una demo in esecuzione: aspetta che finisca o riprova tra qualche secondo."})
            return send({"kind": "end"})
        try:
            steps = stream_claude(prompt, demo["folder"](), demo["tools"], demo["allowed"],
                                  demo["system"], resume, timeout=RUN_TIMEOUT, heartbeat=HEARTBEAT)
            with closing(steps):  # pagina chiusa: il generatore si chiude subito e ferma Claude Code
                for step in steps:
                    if step["kind"] == "ping":  # commento SSE: il browser lo ignora, ma una pagina chiusa fa fallire la scrittura
                        self.wfile.write(b": ping\n\n")
                        self.wfile.flush()
                        continue
                    if step["kind"] == "done":
                        if step.get("session"):
                            sessions[key] = step["session"]
                        if key == "3":
                            last_report["text"] = demo3.clean_report(step["result"])
                            step["result"] = last_report["text"]
                            step["can_save"] = True
                    send(step)
            send({"kind": "end"})
        except ClaudeNotFound as exc:
            send({"kind": "error", "text": str(exc)})
            send({"kind": "end"})
        except (BrokenPipeError, ConnectionResetError):
            pass  # la slide si è chiusa: closing() ha già fermato Claude Code
        finally:
            run_lock.release()

    def _tokens(self, url):
        # Token del prompt per la finestra live: pezzi e ID del tokenizer di esempio, conteggio esatto di Claude.
        if not self._origin_ok():
            return self._json(403, {"error": "origin not allowed"})
        text = parse_qs(url.query).get("text", [""])[0][:MAX_PROMPT]
        if not text:
            return self._json(200, {"tokens": [], "claude": None, "encoding": tokens.ENCODING})
        self._json(200, {"tokens": tokens.example_tokens(text), "claude": tokens.claude_count(text),
                         "encoding": tokens.ENCODING})

    def do_OPTIONS(self):
        if not self._origin_ok():
            return self._json(403, {"error": "origin not allowed"})
        self.send_response(204)
        self._cors()
        self.send_header("Access-Control-Allow-Methods", "POST")
        self.end_headers()

    def do_POST(self):
        if urlparse(self.path).path != "/save-report":
            return self._json(404, {"error": "not found"})
        if not self._origin_ok():
            return self._json(403, {"error": "origin not allowed"})
        report = last_report.pop("text", None)
        if report is None:
            return self._json(409, {"error": "Nessun report da salvare: esegui prima la demo 3."})
        # Si salva solo il report prodotto dall'agente, mai testo inviato dal browser.
        (demo3.WORKSPACE / "report.md").write_text(report, encoding="utf-8")
        self._json(200, {"saved": "demo/workspace/report.md"})


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Demo live su http://127.0.0.1:{PORT} (Ctrl+C per fermare)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
