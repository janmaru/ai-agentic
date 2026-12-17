PY := .venv/bin/python
BIN := .venv/bin

# Deck di default di serve, serve-tag ed export; build senza DECK genera tutti i deck
DECK ?= agentic-ai
DECKS = $(shell $(PY) scripts/deck.py list)

.PHONY: setup serve serve-tag live build new-deck test export demo1 demo2 demo3 api-demo1 api-demo2 api-demo3 clean

setup:
	python3 -m venv .venv
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -r requirements.txt
	@test -f .env || cp .env.example .env

serve:            ## live-reload di un deck: make serve [DECK=nome] (italiano :8000, inglese :8001) + demo live su :8765; sostituisce il serve precedente
	$(PY) scripts/deck.py serve $(DECK)

serve-tag:        ## solo le slide con un flag: make serve-tag [DECK=nome] TAG=nome (all = tutte)
	$(PY) scripts/deck.py serve $(DECK) $(TAG)

live:             ## only the live demo server (for slides already served elsewhere)
	$(PY) demo/live_server.py

build:            ## HTML statico in site/NOME (italiano) e site/NOME/en (inglese): tutti i deck, o solo DECK=nome
	@for d in $(if $(filter command line environment,$(origin DECK)),$(DECK),$(DECKS)); do $(PY) scripts/deck.py build $$d || exit 1; done

release:          ## versione da pubblicare come artefatto: make release DECK=nome (tag NOME-vN sul commit pushato, push del tag, build)
	@test -n "$(DECK)" || { echo "Manca DECK: il deck da rilasciare (es. make release DECK=ai-afraid-to-ask)" >&2; exit 1; }
	scripts/release.sh $(DECK)

new-deck:         ## crea un deck vuoto e bilingue: make new-deck NAME=nome
	@test -n "$(NAME)" || { echo "Manca NAME: il nome del deck (es. make new-deck NAME=claude-code-101)" >&2; exit 1; }
	$(PY) scripts/deck.py new $(NAME)

export:           ## export a deck: make export [DECK=nome] FORMAT=pdf|zip DEST=folder [LINGUA=it|en] [PAGINE=1-10|1,3,4] [PASSI=tutti] (pdf = one file, zip = numbered PNG snapshots; PAGINE: pages to export, default all; slides with class steps come out one page per step, PASSI=tutti does it for every slide)
	@test -n "$(DEST)" || { echo "Manca DEST: la cartella dove scrivere l'export (es. make export FORMAT=pdf DEST=../export)" >&2; exit 1; }
	PASSI=$(PASSI) $(PY) scripts/export.py $(FORMAT) "$(DEST)" $(or $(LINGUA),it) $(DECK) $(PAGINE)

test:             ## offline tests: demo tools + build e coerenza di tutti i deck
	$(PY) -m pytest -q tests

# Live demos via Claude Code headless (`claude -p`): uses your Claude Code login
demo1:
	$(PY) demo/cli_01_simple_call.py

demo2:
	$(PY) demo/cli_02_tool_use.py

demo3:
	$(PY) demo/cli_03_agent.py

# Same demos via the Anthropic API (needs ANTHROPIC_API_KEY and API credit)
api-demo1:
	$(PY) demo/01_simple_llm_call.py

api-demo2:
	$(PY) demo/02_tool_use.py

api-demo3:
	$(PY) demo/03_agent_loop.py

clean:
	rm -rf site .tmp-decks demo/workspace/report.md
