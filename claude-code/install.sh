#!/usr/bin/env bash
# Installiert den LinkedIn Assistent für Claude Code (ZIP-Weg).
# Sichert Vorhandenes mit Zeitstempel. Der persönliche Ordner ~/.claude/linkedin wird nie überschrieben.
set -euo pipefail

QUELLE="$(cd "$(dirname "$0")" && pwd)"
ZIEL="$HOME/.claude"
TS="$(date +%Y%m%d-%H%M%S)"

echo "==> LinkedIn Assistent installieren"
mkdir -p "$ZIEL/agents" "$ZIEL/skills/_archiv"

if [ -e "$ZIEL/agents/linkedin-assistent.md" ]; then
  mv "$ZIEL/agents/linkedin-assistent.md" "$ZIEL/agents/linkedin-assistent.md.bak-$TS"
  echo "  gesichert: agents/linkedin-assistent.md.bak-$TS"
fi
cp "$QUELLE/agents/linkedin-assistent.md" "$ZIEL/agents/"
echo "✓ Agent"

for s in "$QUELLE"/skills/*/; do
  name="$(basename "$s")"
  if [ -e "$ZIEL/skills/$name" ]; then
    mv "$ZIEL/skills/$name" "$ZIEL/skills/_archiv/$name.bak-$TS"
    echo "  archiviert: skills/_archiv/$name.bak-$TS"
  fi
  cp -R "$s" "$ZIEL/skills/$name"
  echo "✓ Skill $name"
done

P="$ZIEL/linkedin"
if [ -d "$P" ]; then
  echo "✓ Persönlicher Ordner vorhanden, bleibt unverändert: $P"
else
  mkdir -p "$P/entwuerfe" "$P/daten"
  echo "✓ Persönlicher Ordner angelegt: $P"
fi
chmod 700 "$P"

echo ""
echo "Fertig. Claude Code neu starten und dann tippen: LinkedIn Assistent einrichten"
