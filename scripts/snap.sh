#!/usr/bin/env bash
# Screenshot della pagina N (= #/N, l'URL conta da 1) dal server di `make serve`. Uso: scripts/snap.sh N [it|en]
# it = :8000 (default), en = :8001, del deck servito da `make serve DECK=…` (scritto in .tmp-decks/serving).
# Stampa il deck e il percorso del PNG (in .claude/review/shots/, fuori da git).
set -euo pipefail
n="${1:?uso: scripts/snap.sh N [it|en]}"
lang="${2:-it}"
case "$lang" in
  it) port=8000; suffix="" ;;
  en) port=8001; suffix="-en" ;;
  *) echo "Lingua sconosciuta: $lang (it o en)" >&2; exit 1 ;;
esac
root="$(cd "$(dirname "$0")/.." && pwd)"
out_dir="$root/.claude/review/shots"
mkdir -p "$out_dir"
curl -sf "http://localhost:$port/" >/dev/null || { echo "Server non attivo su :$port: lancia make serve" >&2; exit 1; }
# Browser predefinito di sistema (x-www-browser, deve essere basato su Chromium), o $BROWSER_BIN.
browser="${BROWSER_BIN:-$(command -v x-www-browser || true)}"
[ -n "$browser" ] || { echo "Nessun browser predefinito (x-www-browser): imposta BROWSER_BIN" >&2; exit 1; }
# Un browser installato come snap può scrivere solo nella home: si passa da lì.
tmp="$HOME/slide-shots"
mkdir -p "$tmp"
# Profilo e cache del browser in una cartella temporanea, cancellata all'uscita anche se qualcosa fallisce:
# senza, Chrome headless lascia in ~/.cache/google-chrome-headless ~12 MB a ogni avvio (regola: la cache si cancella).
profile="$(mktemp -d "$tmp/profile-XXXXXX")"
trap 'rm -rf "$profile"' EXIT
export XDG_CACHE_HOME="$profile/cache"
# Il browser lanciato due volte di fila a volte produce un'immagine bianca (pochi KB): si riprova.
for _ in 1 2 3; do
  rm -f "$tmp/review-$n$suffix.png"
  timeout 60 "$browser" --headless=new --user-data-dir="$profile" --window-size=1280,720 --virtual-time-budget=10000 \
    --screenshot="$tmp/review-$n$suffix.png" "http://localhost:$port/?v=$(date +%s)#/$n" >/dev/null 2>&1 || true
  [ "$(stat -c %s "$tmp/review-$n$suffix.png" 2>/dev/null || echo 0)" -gt 10000 ] && break
  sleep 2
done
[ -s "$tmp/review-$n$suffix.png" ] || { echo "Screenshot non riuscito per la slide $n ($lang)" >&2; exit 1; }
mv "$tmp/review-$n$suffix.png" "$out_dir/slide-$n$suffix.png"
echo "deck: $(cat "$root/.tmp-decks/serving" 2>/dev/null || echo '?')" >&2
echo "$out_dir/slide-$n$suffix.png"
