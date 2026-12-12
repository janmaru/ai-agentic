PY := .venv/bin/python
BIN := .venv/bin

.PHONY: setup serve serve-tag live build test export demo1 demo2 demo3 api-demo1 api-demo2 api-demo3 clean

setup:
	python3 -m venv .venv
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -r requirements.txt
	@test -f .env || cp .env.example .env

serve:            ## live-reload slides at http://localhost:8000 (it) and :8001 (en) + live demo server on :8765
	trap 'kill 0' EXIT; $(PY) demo/live_server.py & $(PY) scripts/serve_lang.py en 8001 & $(PY) scripts/mkslides_v.py serve slides

serve-tag:        ## solo le slide con un flag: make serve-tag TAG=nome (all = tutte); l'italiano richiede di rilanciare dopo una modifica
	$(PY) scripts/filter_slides.py $(TAG) .tmp-slides
	trap 'kill 0' EXIT; $(PY) demo/live_server.py & $(PY) scripts/serve_lang.py en 8001 $(TAG) & $(PY) scripts/mkslides_v.py serve .tmp-slides -f mkslides.yml

live:             ## only the live demo server (for slides already served elsewhere)
	$(PY) demo/live_server.py

build:            ## static HTML into ./site (it) and ./site/en (en)
	$(PY) scripts/mkslides_v.py build slides
	$(PY) scripts/filter_slides.py all .tmp-slides-en en
	$(PY) scripts/mkslides_v.py build .tmp-slides-en -f mkslides.yml -d site/en

export:           ## export the deck: make export FORMAT=pdf|zip DEST=folder [LINGUA=it|en] (pdf = one file, zip = numbered PNG snapshots)
	@test -n "$(DEST)" || { echo "Manca DEST: la cartella dove scrivere l'export (es. make export FORMAT=pdf DEST=../export)" >&2; exit 1; }
	$(PY) scripts/export.py $(FORMAT) "$(DEST)" $(or $(LINGUA),it)

test:             ## offline tests: demo tools + slide build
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
	rm -rf site demo/workspace/report.md
