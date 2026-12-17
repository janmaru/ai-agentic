#!/usr/bin/env bash
# Hook PreToolUse sul tool Artifact: un deck (site/) si pubblica come artefatto solo dopo il push,
# cioè con slide e motore senza modifiche da committare e nessun commit ancora da pushare
# (regola dell'autore, 16/12/2026) e con il commit marcato da una versione NOME-vN (make release, 17/12/2026).
# Altrimenti blocca (exit 2, motivo su stderr).
# Lettura, elenco e apertura degli artefatti passano sempre.
input=$(cat)
read -r action path < <(printf '%s' "$input" | python3 -c '
import json, sys
i = json.load(sys.stdin).get("tool_input", {})
print(i.get("action") or "publish", i.get("file_path") or "-")')
[ "$action" = "publish" ] || exit 0
case "$path" in */site/*|site/*) ;; *) exit 0 ;; esac
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
if git status --porcelain -- decks shared | grep -q .; then
  echo "Artefatto bloccato: ci sono modifiche alle slide non committate. Si pubblica solo dopo il push." >&2
  exit 2
fi
if [ "$(git rev-list --count '@{u}..HEAD' 2>/dev/null || echo 1)" != "0" ]; then
  echo "Artefatto bloccato: ci sono commit non ancora pushati. Si pubblica solo dopo il push." >&2
  exit 2
fi
if ! git describe --exact-match --tags --match '*-v*' HEAD >/dev/null 2>&1; then
  echo "Artefatto bloccato: il commit non ha una versione. Prima make release DECK=nome." >&2
  exit 2
fi
exit 0
