#!/usr/bin/env bash
# Installiert den LinkedIn Assistent für Claude Code (ZIP-Weg).
# Sichert Vorhandenes mit Zeitstempel. Der persönliche Ordner ~/LinkedIn-Assistent wird nie überschrieben.
# Er liegt bewusst ausserhalb von ~/.claude, weil Claude Code dort das Schreiben sperrt.
set -euo pipefail

QUELLE="$(cd "$(dirname "$0")" && pwd)"
ZIEL="$HOME/.claude"
TS="$(date +%Y%m%d-%H%M%S)"

echo "==> LinkedIn Assistent installieren"
P="$HOME/LinkedIn-Assistent"
ALT="$ZIEL/linkedin"
if [ -e "$P" ] && [ ! -d "$P" ]; then
  echo "Fehler: $P ist eine Datei. Bitte umbenennen oder entfernen, dann erneut starten." >&2
  exit 1
fi
mkdir -p "$ZIEL/agents" "$ZIEL/skills"

if [ -e "$ZIEL/agents/linkedin-assistent.md" ]; then
  mv "$ZIEL/agents/linkedin-assistent.md" "$ZIEL/agents/linkedin-assistent.md.bak-$TS"
  echo "  gesichert: agents/linkedin-assistent.md.bak-$TS"
fi
cp "$QUELLE/agents/linkedin-assistent.md" "$ZIEL/agents/"
echo "✓ Agent"

for s in "$QUELLE"/skills/*/; do
  name="$(basename "$s")"
  if [ -e "$ZIEL/skills/$name" ]; then
    mkdir -p "$ZIEL/linkedin-archiv"
    mv "$ZIEL/skills/$name" "$ZIEL/linkedin-archiv/$name.bak-$TS"
    echo "  archiviert: linkedin-archiv/$name.bak-$TS"
  fi
  cp -R "$s" "$ZIEL/skills/$name"
  echo "✓ Skill $name"
done

if [ ! -e "$P" ] && [ -d "$ALT" ]; then
  mv "$ALT" "$P"
  echo "✓ Persönlicher Ordner verschoben: $ALT -> $P"
elif [ -d "$P" ]; then
  echo "✓ Persönlicher Ordner vorhanden, bleibt unverändert: $P"
else
  mkdir -p "$P/entwuerfe" "$P/daten"
  echo "✓ Persönlicher Ordner angelegt: $P"
fi
chmod 700 "$P"

echo ""
echo "Fertig. Claude Code neu starten und dann tippen: LinkedIn Assistent einrichten"
