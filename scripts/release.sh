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
# la versione nel titolo della pagina (diventa il titolo dell'artefatto) e in un meta, in tutte e due le lingue:
# il titolo è la prima riga «# …» del deck (senza l'asterisco), nell'<head>
short=$(git rev-parse --short HEAD)
for lang in it en; do
  f="site/$deck/index.html"; [ "$lang" = en ] && f="site/$deck/en/index.html"
  [ -f "$f" ] && TAG="$tag" SHORT="$short" python3 - "$f" "decks/$deck/$lang.md" <<'PY'
import html, os, re, sys
p, md = sys.argv[1], sys.argv[2]
s = open(p, encoding="utf-8").read()
name = next(l[2:].strip().rstrip("*") for l in open(md, encoding="utf-8") if l.startswith("# "))
t = f"<title>{html.escape(name)} · {os.environ['TAG']} ({os.environ['SHORT']})</title>"
head, rest = s.split("</head>", 1)
head = re.sub(r"<title>.*?</title>", "", head, flags=re.S)
v = f"{os.environ['TAG']} ({os.environ['SHORT']})"
open(p, "w", encoding="utf-8").write(f'{head}<meta name="version" content="{v}">\n{t}\n</head>{rest}')
PY
done
echo "Commit $(git rev-parse --short HEAD), build in site/$deck: pubblicare site/$deck/index.html come artefatto nuovo, con $tag nella descrizione."
