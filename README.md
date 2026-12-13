# Slide decks — presentations + live demo

Several bilingual slide decks sharing one engine. The first deck, **Agentic AI**, is a talk on agentic AI:
what an agent is, how the agent loop works, design patterns, risks — plus three live demos built on Claude.

- **Decks (Italian and English):** Markdown rendered with reveal.js via [MkSlides](https://github.com/MartenBE/mkslides), diagrams in Mermaid.
  Each deck lives in its own folder, `decks/NAME/`; every slide exists in both languages, at the same position
  (mandatory for every deck); an IT | EN switch sits in the top right corner.
- **Shared engine:** one style, scripts and configuration in `shared/`; a deck can override the palette
  (`deck.css`) and the configuration (`deck.yml`).
- **Demos:** run Claude Code headless (`claude -p`) with your Claude Code login — no API credit needed.
  The same demos also exist on the [`anthropic`](https://github.com/anthropics/anthropic-sdk-python) Python SDK.

## Requirements

- Python 3.12+ and `make`
- [Claude Code](https://code.claude.com) installed and logged in (`claude` on the PATH) for the live demos
- Optional: an Anthropic API key with credit, only for the `api-demo*` variants
- Internet access while presenting (the Mermaid plugin loads from a CDN)
- Any Chromium-based browser (Chrome, Edge, Opera...) to present; for screenshots and export, a Chromium-based browser
  on the PATH as `x-www-browser`, or set `BROWSER_BIN` to its executable

## Setup

```bash
git clone https://github.com/janmaru/ai-agentic.git
cd ai-agentic
make setup                 # creates .venv, installs requirements, copies .env.example -> .env
```

For the API variants only, put your key in `.env`:

```
ANTHROPIC_API_KEY=sk-ant-...
ANTHROPIC_WORKSPACE_ID=      # only if the key is not scoped to a workspace
```

## Slides

```bash
make serve [DECK=name]             # live-reload one deck: Italian at http://localhost:8000, English at :8001, live demo server on :8765
make serve-tag [DECK=name] TAG=tag # only the deck's slides with a tag (TAG=all for every slide)
make build [DECK=name]             # static HTML: Italian in ./site/NAME, English in ./site/NAME/en (every deck without DECK)
make new-deck NAME=name            # a new empty bilingual deck in decks/NAME/ (README.md as draft), plus its rules file
```

`DECK` defaults to `agentic-ai`. One deck is served at a time, always on the same ports: a new `make serve` stops the previous one.

| Key | Action |
|---|---|
| `→` / `←` | Next / previous slide |
| `S` | Speaker notes window |
| `F` | Fullscreen |
| `Esc` | Slide overview |

- **Content:** `decks/NAME/it.md` (Italian) and `decks/NAME/en.md` (English) — `---` with a blank line above
  and below separates slides, `Note:` starts speaker notes. The deck's images are in `decks/NAME/img/`,
  shared by both languages.
- **Pages:** URLs count from 1 like the label in the top left corner: `#/6` is page 6.
- **Tags:** each slide ends with `<!-- tags: all -->`; `make serve-tag` filters on them.
- **Diagrams:** fenced ```` ```mermaid ```` blocks.
- **Styling:** `shared/theme.css` on top of the reveal.js `white` theme, for every deck; `decks/NAME/deck.css`
  (optional, loaded after it) overrides the palette variables for one deck. Settings in `shared/mkslides.yml`,
  extended by `decks/NAME/deck.yml`; Mermaid colours are written there as `var(--name)` and follow the deck's palette.
- **How it is assembled:** `scripts/deck.py` composes, for each language, a folder in `.tmp-decks/` with `shared/`,
  the deck's images and `deck.css` and its slides, keeps it in sync while serving and deletes it on exit.
- **Screenshot of one page:** `scripts/snap.sh N [it|en]` (needs `make serve`, prints the deck being served),
  saved in `.claude/review/shots/`.

## Export

```bash
make export FORMAT=pdf DEST=folder                        # one PDF, one page per slide (Italian, default deck)
make export DECK=name FORMAT=zip DEST=folder LINGUA=en    # one numbered PNG per page (pag-001.png, ...), English
make export DECK=name FORMAT=pdf DEST=folder PAGINE=1-10  # only pages 1 to 10; PAGINE=1,3,4 only pages 1, 3 and 4
```

- `DEST` is required: there is no fixed output path, since it changes from machine to machine.
- `LINGUA` is `it` (default) or `en` (not `LANG`, which `make` takes from the system locale).
- `PAGINE` picks the pages, numbered like the URL: `1-10` (a range), `1,3,4` (single pages), or both (`1-3,7`).
  Without it, every page.
- The result is `NAME-LANG.pdf` or `NAME-LANG.zip`.
- `scripts/export.py` builds the deck, serves it locally and drives one headless Chrome through
  [Playwright](https://playwright.dev/python/) with four tabs in parallel: each page is captured at 1280×720
  with all its fragments shown, without controls, progress bar or transitions. About 40 seconds per language.
- Temporary files and the browser cache live inside `DEST` and are deleted at the end.
- The live demo windows are empty in the export: they need the demo server and `claude -p`.
- PPTX and a packaged static site are not available yet.

## Live demos

**In the slides.** The three demo slides contain a live window: edit the prompt, press **▶ Esegui** and
the agent's steps stream in as Claude Code works. `make serve` starts the small server behind them
(`demo/live_server.py`, `127.0.0.1:8765`).

- The server runs only the three predefined demos, with their folder, tools and permissions: the slide
  can change the prompt, not the command.
- It answers only pages from `http://localhost:8000` and runs one demo at a time.
- In demo 3, **Salva report** writes `report.md` — only the report the agent just produced.

**In the terminal.**

| Command | What it shows |
|---|---|
| `make demo1` | A single LLM call: no tools, no loop |
| `make demo2` | Tool use: Claude reads `orders.json` to answer a customer |
| `make demo3` | An autonomous agent: finds the brief, reads `sales.csv`, drafts `report.md`, saved only after you approve |

Each step of the agent (tool calls and results) is printed live from Claude Code's `stream-json` output.

- The agent is read-only and restricted to its folder (`--allowedTools "Read(./**)"`); writing is done by our code after approval.
- `make clean` removes the generated report so demo 3 can be run again.
- `DEMO_CLI_MODEL=...` picks a model; otherwise your Claude Code default is used.
- Run all three demos once before the talk: answers vary between runs.

**API variants** — `make api-demo1`, `api-demo2`, `api-demo3` do the same through the Anthropic API with
custom tools (needs a key and API credit). The model defaults to `claude-opus-5-5`; override with `DEMO_MODEL=...`.

## Tests

```bash
make test
```

Runs offline, with no API key and no cost:

- the demo tools (exact CSV totals, sandbox path checks, approval on writes, order lookup)
- the `claude -p` stream renderer, with a fake CLI process
- the live demo server (streaming, origin check, saving the report), with the same fake process
- for every deck: a full build in both languages, with the Mermaid palette resolved
- for every deck: the two languages match (slide count, tags, covers, images, live windows, fragments)
- for every deck with a navigator: the page ranges in the navigator and section covers match the real sections
- for every deck: each slide tag has its colour (in `shared/theme.css` or the deck's `deck.css`)
- for every deck that uses `data-section`: every question opens and closes, with the right "Question N" / "Answer N" bands

The Claude calls themselves are not tested automatically — they need a key, cost money and
their answers change between runs. Do a manual run of the demos before presenting.

## Project structure

```
├── decks/
│   └── agentic-ai/
│       ├── it.md          Italian slides: content and speaker notes
│       ├── en.md          English slides, same structure as the Italian ones
│       ├── img/           the deck's images, shared by both languages; img/sprite/ + decor.json: its corner drawings
│       ├── deck.yml       overrides of shared/mkslides.yml (title); deck.css for the palette, optional
│       └── README.md, STATO.md, NARRAZIONE.md   what the deck contains; where it stands; audience and story
├── shared/
│   ├── theme.css          style for every deck
│   ├── mkslides.yml       reveal.js + plugin settings for every deck
│   ├── live.js            live demo windows in the slides
│   ├── lang.js            IT | EN switch
│   ├── pagenum.js         section and page label, top left
│   ├── decor.js           corner drawings (each deck lists its own; none without decor.json)
│   └── codecolors.js      IDE-like code colours
├── scripts/
│   ├── deck.py            assemble, serve, build and create decks (make serve, build, new-deck)
│   ├── export.py          PDF / PNG zip export (make export)
│   ├── snap.sh            screenshot of one page
│   └── mkslides_v.py, review-*.sh
├── demo/
│   ├── claude_cli.py      runs `claude -p` and renders the agent loop live
│   ├── live_server.py     server behind the live demo windows
│   ├── cli_01_simple_call.py, cli_02_tool_use.py, cli_03_agent.py
│   ├── common.py          API client and request defaults (API variants)
│   ├── 01_simple_llm_call.py, 02_tool_use.py, 03_agent_loop.py
│   ├── store/             orders.json for demo 2
│   └── workspace/         files the demo-3 agent works on
├── tests/                 offline tests (pytest)
├── docs/                  STATO.md (where the shared engine stands), NARRAZIONE.md (way of working on every deck)
├── .claude/               rules for all decks and per deck, demos, the slide-reviewer agent, skills, the pre-commit hook
├── CLAUDE.md              project rules for Claude Code
├── Makefile
└── requirements.txt
```

## Project rules

The detailed rules live next to the code and apply to anyone (or any agent) working on the decks:

- `CLAUDE.md` — build and tests before every commit, review before every commit, docs updated in the same commit,
  caches and temporary files always deleted.
- `.claude/rules/slides.md` — for every deck: decks and engine, style overrides, writing, bilingual decks, palette, generated images, fragments, page ranges, export.
- `.claude/rules/decks/NAME.md` — one deck's own rules (content, colour meanings, the two colours of its images).
- `.claude/rules/demo.md` — the live demos.
- `.claude/agents/slide-reviewer.md` — the review of changed slides; a hook blocks `git commit` until it passes.
