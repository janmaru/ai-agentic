#!/usr/bin/env bash
# Versione di un deck da pubblicare come artefatto (regola dell'autore, 17/12/2026):
# mette sul commit pushato il tag incrementale NOME-vN, lo pusha e rigenera site/NOME.
# Uso: scripts/release.sh NOME   (oppure make release DECK=NOME)
set -euo pipefail
deck=${1:?manca il nome del deck}
cd "$(dirname "$0")/.."
[ -d "decks/$deck" ] || { echo "Deck inesistente: decks/$deck" >&2; exit 1; }
if git status --porcelain -- decks shared | grep -q .; then
  echo "Modifiche alle slide non committate: prima commit e push." >&2; exit 1
fi
git fetch -q --tags
if [ "$(git rev-list --count '@{u}..HEAD')" != "0" ]; then
  echo "Ci sono commit non pushati: prima il push." >&2; exit 1
fi
if tag=$(git describe --exact-match --tags --match "$deck-v*" HEAD 2>/dev/null); then
  echo "Il commit ha già la versione $tag."
else
  n=$(git tag -l "$deck-v*" | sed "s/^$deck-v//" | grep -E '^[0-9]+$' | sort -n | tail -1 || true)
  tag="$deck-v$(( ${n:-0} + 1 ))"
  git tag -a "$tag" -m "$deck $tag" HEAD
  git push -q origin "$tag"
  echo "Nuova versione: $tag"
fi
.venv/bin/python scripts/deck.py build "$deck" >/dev/null
# la versione nel titolo della pagina (diventa il titolo dell'artefatto) e in un meta, in tutte e due le lingue
short=$(git rev-parse --short HEAD)
for f in "site/$deck/index.html" "site/$deck/en/index.html"; do
  [ -f "$f" ] && TAG="$tag" SHORT="$short" python3 - "$f" <<'PY'
import os, re, sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
v = f"{os.environ['TAG']} ({os.environ['SHORT']})"
s = re.sub(r"<title>(.*?)</title>", lambda m: f"<title>{m.group(1)} · {v}</title>", s, count=1, flags=re.S)
s = s.replace("<head>", f'<head>\n<meta name="version" content="{v}">', 1)
open(p, "w", encoding="utf-8").write(s)
PY
done
echo "Commit $(git rev-parse --short HEAD), build in site/$deck: pubblicare site/$deck/index.html come artefatto nuovo, con $tag nella descrizione."
