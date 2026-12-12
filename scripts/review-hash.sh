#!/usr/bin/env bash
# Hash dei file che definiscono i deck: cambia a ogni modifica di slide, stile o config, in qualsiasi deck.
# Non contano STATO.md e NARRAZIONE.md dei deck, che non sono slide.
# Con --changed elenca invece quelli cambiati rispetto a HEAD (usato dall'hook di revisione).
set -euo pipefail
cd "$(dirname "$0")/.."
specs=(':(glob)decks/*/it.md' ':(glob)decks/*/en.md' ':(glob)decks/*/deck.*' ':(glob)decks/*/img/**' shared)
if [ "${1:-}" = "--changed" ]; then
  { git diff HEAD --name-only -- "${specs[@]}"; git ls-files --others --exclude-standard -- "${specs[@]}"; } | sort -u
  exit 0
fi
shopt -s nullglob
files=(decks/*/it.md decks/*/en.md decks/*/deck.css decks/*/deck.yml decks/*/img/sprite/decor.json shared/theme.css shared/mkslides.yml shared/decor.js)
printf '%s\n' "${files[@]}" | sort | xargs cat | sha256sum | cut -d' ' -f1
