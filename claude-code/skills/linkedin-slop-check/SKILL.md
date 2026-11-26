---
name: linkedin-slop-check
description: "Prüft deutsche Texte auf KI-Spuren (Gedankenstriche, Floskeln, typische Muster, unsichtbare Zeichen) mit einem lokalen Skript, bereinigt sie und bewertet sie. Verwenden bei \"klingt das nach KI\", Slop-Check, entslopen, und vor jedem LinkedIn-Post, Kommentar oder jeder Nachricht."
allowed-tools: "Bash(python3 *slop_check.py*)"
---

# Slop-Check (Deutsch)

Entfernt den Maschinen-Fingerabdruck aus deutschen Texten. Nach linkedin-agent-skill von Jake Schincariol (MIT), mit eigenem deutschem Skript und eigener Wortliste.

## Werkzeug

Im Ordner dieses Skills liegen `slop_check.py` (keine Zusatzpakete, kein Internet) und `slop_de.json` (Wortliste, frei bearbeitbar). Das Skript liegt im Ordner dieses Skills. Rufe das Skript mit vollem Pfad über den Basisordner dieses Skills auf (er steht beim Laden des Skills), nicht mit `cd`. Gib den Text direkt über die Standardeingabe mit, lege keine Datei an:

```bash
python3 <Basisordner>/slop_check.py - -o - <<'TEXT'
Hier steht der zu prüfende Text.
TEXT
```

`-o -` zeigt zuerst die bereinigte Fassung, dann Bericht und Bewertung. Mit `--schweiz` ersetzt das Skript zusätzlich ß durch ss.

`--schweiz` nur verwenden, wenn `~/LinkedIn-Assistent/profil.md` die Schweizer Schreibweise nennt. Benutze das Skript, schätze nicht nach Augenmass.

## Rang

Hinweisgeber, keine Sperre. Erlauben die Regeln des Assistenten etwas, das die Liste markiert (zum Beispiel eine klar markierte Annahme mit «Stell dir vor» oder eine Aufzählung von drei Fragen), gelten die Regeln.

## Was das Skript automatisch korrigiert

- Unsichtbare Zeichen und Sonderleerzeichen
- Gedankenstriche zu Komma (Zahlenbereiche zu Bindestrich)
- Aufzählungszeichen und Auslassungspunkte in einfache Zeichen

## Was es nur markiert (du schreibst um)

Deutsche Wörter werden gebeugt, darum ersetzt das Skript Floskeln nicht. Es nennt jede Stelle mit Vorschlag:

- Floskeln wie nahtlos, Gamechanger, Mehrwert, ganzheitlich, eintauchen
- Floskel-Sätze wie «Stell dir vor», «Was denkt ihr?», «Lass das mal sacken»
- Hype-Wörter, die nie vorkommen dürfen
- Muster wie «Nicht nur X, sondern Y», «Das Ergebnis?», Dreierlisten, Emoji-Ketten, mehr als drei Hashtags, «Fazit:»

Jede Stelle so umschreiben, dass die Bedeutung bleibt. Dann erneut prüfen.

## Bewertung

Fünf Prüfpunkte, je 0 bis 100 (höher ist menschlicher): Rhythmus, Konkretheit, Floskeln, Fingerabdruck, Stimme. Gesamt = 60 % Durchschnitt plus 40 % schwächster Punkt. «KLINGT MENSCHLICH» ab 70, kein Punkt unter 55. Bei Nichtbestehen den schwächsten Punkt zuerst angehen. Braucht es mehr als vier Runden, lieber neu schreiben.

## Ehrlich bleiben

Eine eigene Heuristik, kein GPTZero, kein Originality. Nie behaupten, ein Text sei «nicht erkennbar».

## Ausgabe

Zuerst der bereinigte Text im Codeblock, dann die Zusammenfassung (was bereinigt, was umgeschrieben, Punktzahl). Nie nur die Punktzahl.
