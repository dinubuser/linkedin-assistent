---
name: linkedin-recherche
description: "Holt öffentliche LinkedIn-Beiträge aus der eigenen Nische (Apify oder von Hand) und frischt den Format-Katalog auf. Verwenden bei \"LinkedIn Refresh\", \"was läuft gerade auf LinkedIn\", \"LinkedIn-Vorbilder auswerten\", \"LinkedIn-Beiträge von Hand eintragen\"."
---

# LinkedIn-Recherche

Das Skript `apify_lauf.py` liegt im Ordner dieses Skills. Den Schlüssel liest es selbst aus `~/LinkedIn-Assistent/.env`. Du siehst ihn nie.

## Kosten vor jedem Lauf

1. Zuerst mit `--nur-schaetzen` laufen lassen, ohne `--obergrenze`. Die Zahl nennen.
2. Auf ein Ja warten.
3. Dann mit `--obergrenze` laufen lassen: die Schätzung aufgerundet, höchstens das 1,5-Fache.

Rufe das Skript mit vollem Pfad über den Basisordner dieses Skills auf (er steht beim Laden des Skills), nicht mit `cd`.

```bash
# Vorbilder (bis 10 Profile)
python3 <Basisordner>/apify_lauf.py --autor <Profil-URL> --autor <Profil-URL> --zeitraum month --art vorbilder --nur-schaetzen
python3 <Basisordner>/apify_lauf.py --autor <Profil-URL> --zeitraum month --art vorbilder --obergrenze 1.0

# Suche (englisch-lastig, für deutschsprachige Nischen besser Vorbilder)
python3 <Basisordner>/apify_lauf.py --suche "<Begriff>" --art suche --obergrenze 1.0
```

`--autor` und `--suche` nicht mischen.

## Eingabe von Hand

Datei `~/LinkedIn-Assistent/daten/hand-JJJJ-MM-TT.md`, je Beitrag:

```markdown
## Beitrag
- Account: (Name oder URL)
- Follower: (falls bekannt)
- Datum: JJJJ-MM-TT
- Likes: 0
- Kommentare: 0
- Medium: Bild, Video, Dokument, Artikel oder nur Text
- Text:
(Volltext)
```

## Auswertung

1. Duplikate über `linkedinUrl` entfernen.
2. Median pro Account bilden. Overperformer sind Beiträge weit über dem Median ihres eigenen Accounts.
3. Netzwerk-Check: wortgleiche Beiträge über mehrere Profile sind kein Zufall.
4. Serien mit dem Stichwort-Gate zusammenfassen.
5. Volltexte der besten Beiträge lesen.
6. Bilder der besten sofort sichern: Download mit Browser-User-Agent nach `~/LinkedIn-Assistent/daten/bilder/`. Die Links laufen nach etwa zwei Wochen ab.
7. `katalog.md` mit Datum aktualisieren.

## Datenfallen

- Grosse Ergebnisse mit `jq` lesen, nicht ganz ausgeben.
- `postImages` ist eine Liste.
- Felder: `content`, `engagement.likes`, `engagement.comments`, `engagement.shares`, `postedAt.date`, `linkedinUrl`.
- `author.followerCount` gibt es nur bei `profileScraperMode: main`.
