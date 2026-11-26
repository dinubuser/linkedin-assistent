#!/usr/bin/env bash
# Datenschutz-Scan: sucht Begriffe (ganze Wörter) aus einer privaten Liste im Arbeitsordner
# und in der ganzen Git-Geschichte (Inhalte und Nachrichten) und prüft die Autorenadressen.
# Exit 0 = sauber, 1 = Treffer, 2 = Liste fehlt.
set -uo pipefail
export LC_ALL=en_US.UTF-8

REPO="${1:-$(git rev-parse --show-toplevel)}"
BEGRIFFE="${DATENSCHUTZ_BEGRIFFE:-$HOME/.config/linkedin-assistent/datenschutz-begriffe.txt}"

if [ ! -s "$BEGRIFFE" ]; then
  echo "FEHLER: Begriffsliste fehlt oder ist leer: $BEGRIFFE"
  exit 2
fi

LISTE="$(mktemp)"
trap 'rm -f "$LISTE"' EXIT
grep -v '^[[:space:]]*$' "$BEGRIFFE" > "$LISTE"

cd "$REPO" || exit 2
treffer=0

echo "== Arbeitsordner"
if grep -rniwF -f "$LISTE" . \
     --exclude-dir=.git --exclude-dir=dist --exclude-dir=__pycache__ --exclude-dir=.pytest_cache \
     --exclude-dir=graphify-out --exclude-dir=.claude --exclude-dir=.venv \
     --exclude=LICENSE --exclude=plugin.json --exclude=marketplace.json; then
  treffer=1
fi

echo "== Dateinamen"
if find . \( -path ./.git -o -path ./.venv -o -path ./.claude -o -path ./dist -o -path ./graphify-out \) -prune -o -type f -print \
     | grep -iwF -f "$LISTE"; then
  treffer=1
fi

if git rev-parse --verify HEAD >/dev/null 2>&1; then
  echo "== Git-Geschichte (Inhalte und Nachrichten)"
  if git log -p --text --all --format='commit %h%n%B' -- . \
       ':(exclude)LICENSE' ':(exclude)**/plugin.json' ':(exclude)**/marketplace.json' \
       | grep -niwF -f "$LISTE"; then
    treffer=1
  fi
  echo "== Autoren"
  if git log --all --format='%ae' | sort -u | grep -v 'users.noreply.github.com$'; then
    echo "Autor ohne GitHub-Noreply-Adresse gefunden"
    treffer=1
  fi
fi

if [ "$treffer" -eq 0 ]; then
  echo "SAUBER"
else
  echo "TREFFER: nicht veröffentlichen"
fi
exit "$treffer"
