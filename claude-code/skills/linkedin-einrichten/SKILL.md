---
name: linkedin-einrichten
description: "Richtet den LinkedIn Assistent ein: Interview, Stimme, Datenquelle (Apify oder von Hand), erster Katalog, erster Entwurf. Verwenden bei \"LinkedIn Assistent einrichten\", \"Setup LinkedIn\", \"Apify einrichten\", \"Einrichtung wiederholen\"."
---

# LinkedIn Assistent einrichten

Sieben Schritte, eine Frage nach der anderen. Vorlagen liegen im Ordner `vorlagen/` dieses Skills. Kopiere sie nach `~/LinkedIn-Assistent/` und fülle sie. Vorhandene Dateien nie ohne Rückfrage überschreiben.

## 1. Interview

Stelle die Fragen aus `vorlagen/profil.md` einzeln. Halte die Antworten in `~/LinkedIn-Assistent/profil.md` fest.

## 2. Stimme

Frag, ob es schon ein Stilprofil gibt (Datei oder Skill). Dann verweise in `stimme.md` darauf. Sonst bitte um drei eigene Beiträge und leite die Stimme daraus ab. Hat die Person nichts, markiere `stimme.md` als «vorläufig».

## 3. Datenquelle

Erkläre Apify in drei Sätzen: ein Dienst, der öffentliche LinkedIn-Beiträge für dich abruft. Der Gratis-Plan reicht zum Start. Jeder Lauf kostet wenig, und der Assistent nennt den Preis vorher.

Hilf so:

1. Konto auf `https://apify.com` anlegen (Gratis-Plan).
2. In Apify: Settings, API & Integrations, Personal API token kopieren.
3. Die Person öffnet ein normales Terminal-Fenster (nicht den Chat, nicht mit `!`) und fügt diese Zeile ein. Sie funktioniert in bash und zsh:

```bash
mkdir -p ~/LinkedIn-Assistent && chmod 700 ~/LinkedIn-Assistent && printf 'Apify-Schlüssel einfügen, Enter: ' && stty -echo && IFS= read -r T; stty echo; echo; [ -n "$T" ] && (umask 077; printf 'APIFY_TOKEN=%s\n' "$T" > ~/LinkedIn-Assistent/.env) && unset T && echo gespeichert
```

   Erkläre dazu: Die Eingabe bleibt unsichtbar. Die Datei ist nur für die Person lesbar (Rechte 600). Der Schlüssel erscheint nie im Chat.
4. Prüfen: `python3 <Basisordner dieses Skills>/../linkedin-recherche/apify_lauf.py --schluessel-pruefen`. Rufe das Skript mit vollem Pfad über den Basisordner dieses Skills auf (er steht beim Laden des Skills), nicht mit `cd`.

Kein Apify gewünscht: Weg «von Hand». Die Person liefert 3 bis 5 Beiträge mit Datum, Likes, Kommentaren, Medium oder Screenshot. Das Format steht im Skill `linkedin-recherche`.

## 4. Erster Katalog

Hole oder sammle Beiträge mit dem Skill `linkedin-recherche`. Trage 2 bis 4 Formate in `katalog.md` ein. Bei wenigen Belegen schreib: «Wenig Belege, mit der Zeit nachschärfen.»

## 5. Beweis

Schreib einen ersten Entwurf nach den Regeln des Agenten `linkedin-assistent`. Zeig ihn und frag nach Korrekturen an der Stimme.

## 6. Eigene Regeln

Frag, ob es Regeln gibt, die strenger sind als die Standardregeln. Wenn ja, in `meine-regeln.md` eintragen. Wenn nein, die Vorlage leer lassen.

## 7. Abschluss

Sag kurz, was wo liegt. Nenne drei Beispielsätze:

- «LinkedIn-Post zu …»
- «Kommentier diesen Beitrag: …»
- «Was läuft gerade in meiner Nische?»

War das Paket frisch installiert, soll die Person Claude Code einmal neu starten.
