#!/usr/bin/env bash
# Hook PreToolUse su `git commit`: se un deck è cambiato rispetto a HEAD
# e non ha superato slide-reviewer, blocca il commit (exit 2, motivo su stderr).
# Il filtro `if` di settings.json non basta: si controlla anche qui che il comando sia un `git commit`.
grep -q 'git commit' || exit 0
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0
scripts/review-hash.sh --changed | grep -q . || exit 0
if [ "$(cat .claude/review/ok 2>/dev/null)" = "$(scripts/review-hash.sh)" ]; then
  exit 0
fi
echo "Slide modificate senza revisione: delega a slide-reviewer prima di committare." >&2
exit 2
