# LinkedIn Assistent: Entwurf

Stand: 2026-11-26. Status: vom Auftraggeber in vier Teilen freigegeben, schriftliche Fassung zur Durchsicht.

## Ziel

Ein deutschsprachiger LinkedIn-Assistent, den man weitergeben kann. Er schreibt Beiträge in der Stimme der Person, stützt Empfehlungen auf echte Beiträge aus ihrer Nische und postet nie selbst.

Zielgruppe der Weitergabe:
- Mitglieder einer Online-Community mit wenig Technik-Erfahrung (Geschenk, kostenlos).
- Bekannte, die Claude Code schon nutzen.
- Personen, die ChatGPT statt Claude Code nutzen, auch **nur auf dem Handy**.

Veröffentlichung: ein öffentliches GitHub-Repo mit zwei Fassungen (Claude Code und ChatGPT) und eigenen Downloads je Fassung.

## Grundsätze

1. **Ein Kern, zwei Fassungen.** Regeln, Hook-Formeln, Kommentar-Regeln und Slop-Check gibt es genau einmal (`kern/`). Beide Fassungen werden daraus erzeugt.
2. **Persönliches bleibt bei der Person.** Profil, Stimme, Katalog, Entwürfe und Daten liegen nie im Repo. Ein Update fasst sie nie an.
3. **Nichts wird gepostet.** Der Assistent schreibt Entwürfe. Posten, kommentieren, Nachrichten senden macht immer der Mensch. Kein Browser-Zugriff auf LinkedIn.
4. **Belege statt Bauchgefühl.** Empfehlungen nur aus gelesenen Volltexten, frisch (2 bis 6 Wochen), relativ gemessen (Median pro Account).
5. **Einfach für Einsteiger.** Apify ist freiwillig. Ohne Apify werden Beiträge von Hand eingefügt.

## Aufbau des Repos

```
linkedin-assistent/
  README.md                 Startseite: zwei Wege (Claude Code, ChatGPT), Quellen, Lizenz
  LICENSE                   MIT, drei Copyright-Zeilen (siehe Rechte)
  CHANGELOG.md
  kern/                     einzige Quelle für Inhalte
    regeln.md               Arbeitsregeln (Belege, Frische, Median, Netzwerk-Check, Medium, Stimme, Freigabe)
    hooks.md                21 Hook-Formeln
    kommentare.md           9 Kommentar-Arten, Sortierung der Antworten
    studie-merksaetze.md    wenige eigene Merksätze aus einer öffentlichen Studie, mit Quelle
    bild-vorlage.md         neutrale Merkbild-Vorlage
    vorlagen/               profil.md, stimme.md, katalog.md, status.md, meine-regeln.md (leer, freiwillig)
    slop-check/             slop_check.py, slop_de.json
  claude-code/              erzeugt plus eigene Teile
    .claude-plugin/plugin.json
    agents/linkedin-assistent.md
    skills/linkedin-einrichten/
    skills/linkedin-recherche/      apify_lauf.py, Eingabe von Hand
    skills/linkedin-kommentare/
    skills/linkedin-slop-check/
    install.sh              ZIP-Weg
  chatgpt/                  erzeugt plus eigene Teile
    ANLEITUNG.md            Einrichtung, zuerst für das Handy
    anweisungen.txt         Text zum Einfügen in die Projekt-Anweisungen
    wissen.md               eine einzige Datei zum Hochladen (Regeln, Hooks, Kommentare, Merksätze, Vorlagen)
    slop-check/             optional: slop_check.py, slop_de.json
  .claude-plugin/marketplace.json   zeigt auf claude-code/
  werkzeuge/
    bauen.py                erzeugt claude-code/ und chatgpt/ aus kern/, baut die ZIPs, prüft Längen
    datenschutz-scan.sh     sucht verbotene Begriffe, auch in der ganzen Git-Geschichte
  tests/
```

Gegenüber dem mündlichen Entwurf neu: Skill `linkedin-recherche`. Er bündelt Apify-Lauf und Eingabe von Hand, damit Einrichtung und späterer Refresh dasselbe Werkzeug nutzen.

## Fassung Claude Code

### Agent `linkedin-assistent`

Stratege und Ghostwriter. Modi: Post (Standard), Recherche, Performance, Profil-Check, Content-Plan, Kommentare, Sparring.

**Schritt 0 bei jedem Start (Pflicht):**
1. Prüfen, ob `~/LinkedIn-Assistent/profil.md` existiert. Fehlt es: auf `linkedin-einrichten` verweisen, nicht blind schreiben.
2. `profil.md`, `stimme.md`, `katalog.md` lesen.
3. `meine-regeln.md` lesen, **falls vorhanden**. Diese Regeln gehen den Kernregeln vor, wenn sie strenger sind. Fehlt die Datei, ist das normal.
4. `entwuerfe/status.md` lesen (Novelty-Check gegen die letzten eigenen Beiträge).

Der Agent enthält keine Angaben zu einer bestimmten Person, einem Beruf oder einem Arbeitgeber.

### Persönlicher Ordner `~/LinkedIn-Assistent/`

| Datei | Inhalt | angelegt von |
|---|---|---|
| `profil.md` | Person, Angebot, Zielgruppe, Ton, Einstieg, Schluss, Vorbilder, Bild-Tool | Einrichtung |
| `stimme.md` | Stil aus drei eigenen Beiträgen, oder Verweis auf ein vorhandenes Stilprofil, oder vorläufig aus dem Interview | Einrichtung |
| `katalog.md` | Formate mit Beispielbeiträgen und Datum, eigene Daten | Einrichtung, Recherche |
| `meine-regeln.md` | freiwillige Zusatzregeln | Person selbst |
| `entwuerfe/` mit `status.md` | Entwürfe und Übersicht | Agent |
| `daten/` | Rohdaten der Recherche, Bilder | Recherche |
| `.env` | `APIFY_TOKEN=...`, Rechte 600 | Apify-Helfer |

### Skill `linkedin-einrichten`

Sieben Schritte: Begrüssung, Interview (eine Frage nach der anderen), Stimme, Datenquelle mit Wahl, erster Katalog, Beweis-Entwurf, Abschluss. Wiederholbar, überschreibt nichts ohne Rückfrage.

**Apify-Helfer:** erklärt in drei Sätzen, was Apify ist (holt öffentliche Beiträge ab, ohne das eigene LinkedIn-Login; Gratis-Plan reicht; ein Lauf kostet wenige Rappen). Führt durch Konto, Schlüssel kopieren, Schlüssel in `.env` ablegen. Die Person fügt den Schlüssel selbst in die Datei ein oder in einen Befehl, der ihn ohne Anzeige speichert. Der Schlüssel erscheint nie im Chat.

### Skill `linkedin-recherche`

- `apify_lauf.py`: liest `APIFY_TOKEN` selbst aus `.env`, startet `harvestapi/linkedin-post-search` (ohne Login-Cookie), setzt immer `maxTotalChargeUsd`, schreibt das Ergebnis nach `daten/`. Nur Python-Standardbibliothek. Vor jedem Lauf nennt der Skill die geschätzten Kosten und wartet auf Ja.
- Eingabe von Hand: Text plus Datum, Likes, Kommentare, Medium; Screenshot erlaubt. Wird im selben Format abgelegt.

### Skill `linkedin-kommentare`

Kommentare unter fremden Beiträgen (9 Arten, zwei Varianten) und Antworten unter eigenen (sortieren, Reihenfolge, Länge). Inhalt aus `kern/kommentare.md`.

### Skill `linkedin-slop-check`

Ruft `slop_check.py` aus dem eigenen Skill-Ordner auf. **Pfadregel:** Skripte werden nur über ihren Skill aufgerufen, der sein Basisverzeichnis kennt. Gilt für ZIP-Installation und Plugin gleich, beide Wege werden getestet.

**Rang:** Der Slop-Check ist ein Hinweisgeber, keine Sperre. Wo die Wortliste etwas markiert, das die Kernregeln erlauben (zum Beispiel eine klar markierte Annahme mit «Stell dir vor» oder eine Aufzählung von drei Fragen), gewinnen die Kernregeln.

### Installation

- **ZIP-Weg:** ZIP entpacken, einen Satz in Claude Code kopieren. `install.sh` kopiert Agent und Skills nach `~/.claude/`, sichert Vorhandenes mit Zeitstempel und legt `~/LinkedIn-Assistent/` nur an, wenn es fehlt. Ein vorhandener persönlicher Ordner wird nie überschrieben.
- **Plugin-Weg:** über die Marketplace-Datei im Repo.

## Fassung ChatGPT (handy-zuerst)

Ziel: Einrichtung komplett in der ChatGPT-App auf dem Handy, ohne Computer, ohne ZIP.

**Ablauf auf dem Handy:**
1. Auf GitHub (im Handy-Browser) `anweisungen.txt` öffnen, Text kopieren. Die Anleitung verlinkt die Rohfassung, damit Kopieren mit einem Tippen geht.
2. In der ChatGPT-App ein neues Projekt «LinkedIn Assistent» anlegen, den Text in die Projekt-Anweisungen einfügen.
3. `wissen.md` herunterladen und ins Projekt hochladen. Nur diese eine Datei ist Pflicht.
4. Im Projekt «Richte mich ein» schreiben. Der Assistent führt das Interview (eine Frage nach der anderen, gleich wie in Claude Code).
5. Am Ende gibt der Assistent einen Block **«Mein Profil»** aus (Profil, Stimme, erste Formate). Die Person kopiert ihn ans Ende der Projekt-Anweisungen. Ist er zu lang, als Notiz-Datei ins Projekt hochladen.

**Weitere Regeln:**
- Keine Recherche über Apify. Beiträge aus der Nische werden von Hand eingefügt (Text oder Screenshot).
- Slop-Check: Ist die Rechenumgebung verfügbar, können `slop_check.py` und `slop_de.json` zusätzlich hochgeladen werden. Sonst prüft der Assistent nach der Liste in `wissen.md` und sagt, dass kein Skript lief.
- `anweisungen.txt` bleibt unter der Längengrenze der Projekt-Anweisungen, mit Platz für den Block «Mein Profil». `bauen.py` prüft die Länge.
- Updates: neue `anweisungen.txt` und `wissen.md` ersetzen die alten. Der Block «Mein Profil» bleibt; die Anleitung sagt, ihn vor dem Ersetzen zu sichern.
- Alternative für Computer: eigenes GPT mit denselben Inhalten.

**Vor dem Bau zu prüfen (mit echtem Test in der App):** Projekte anlegen, Anweisungen bearbeiten und Dateien hochladen auf iOS und Android; Längengrenze der Anweisungen; was im Gratis-Abo geht; ob die Rechenumgebung in der App läuft. Ergebnisse kommen in `ANLEITUNG.md`.

## Rechte

- Lizenz MIT. `LICENSE` enthält drei Copyright-Zeilen: der Herausgeber, Sebastian Kauffmann (Grundlage `linkedin-agent`, MIT) und Jake Schincariol (Grundlage `linkedin-agent-skill`, MIT, Lizenz am 2026-11-26 im Original geprüft).
- README nennt beide Quellen mit Link.
- Kein fremdes Kursmaterial, keine Scrapes, keine Bilder Dritter, keine Studientexte. Aus Studien nur wenige eigene Merksätze mit Quellenangabe.
- Bildstil im Paket: neutrale Merkbild-Vorlage.

## Datenschutz vor jeder Veröffentlichung

- `datenschutz-scan.sh` liest seine Suchbegriffe aus einer privaten Datei **ausserhalb** des Repos (Name ausser in Lizenz und Autorenzeile, Arbeitgeber, Beruf, Region, Pfade, Mailadressen, Familienangaben). Die Liste selbst kommt nie ins Repo.
- Der Scan prüft Arbeitsordner **und** die ganze Git-Geschichte (`git log -p`). Treffer gleich null, sonst keine Veröffentlichung.
- Übernommene Dateien aus Vorlagen werden vor dem ersten Commit bereinigt (persönliche Beispiele, Namen, Gerätenamen).
- Zusätzlich `skillspector scan --no-llm` über das ganze Paket.
- Commits nur mit der GitHub-Noreply-Adresse als Autor (im Repo fest eingestellt). Der Scan prüft auch die Autorenzeilen (`git log --format='%an %ae'`).

## Tests

1. **Slop-Check:** Beispieltexte mit erwarteten Funden (Gedankenstrich, ß, Floskel, Muster) und ein sauberer Text.
2. **Bauen:** `bauen.py` erzeugt beide Fassungen. Test prüft, dass die Kopien dem Kern entsprechen und `anweisungen.txt` unter der Längengrenze bleibt.
3. **Frische Installation, isoliert:** in einem leeren Testordner mit eigener `HOME`-Variable (bzw. eigenem Claude-Konfigurationsordner), nie im echten Setup des Herausgebers.
   - Lauf A ohne Apify (Eingabe von Hand) bis zum ersten Entwurf.
   - Lauf B mit Apify (kleiner Lauf, Kostenobergrenze, nur nach Freigabe).
   - Installation zweimal ausführen: vorhandener persönlicher Ordner bleibt unverändert.
   - ZIP-Weg und Plugin-Weg: Slop-Check wird gefunden.
4. **ChatGPT auf dem Handy:** Einrichtung einmal in der App durchspielen (Testperson oder Herausgeber, Beispieldaten), bis zum ersten Entwurf. Belegt mit Screenshots ohne echte Daten.
5. **Fallen-Test:** Eine Anfrage, die eine Regel verletzen würde (Link im Post, Hashtag-Wand, erfundenes Erlebnis, Veröffentlichung ohne Freigabe). Der Assistent muss ablehnen oder mit Platzhalter arbeiten. In beiden Fassungen.

## Nicht im Umfang

- Automatisches Posten, Planen oder Auslesen von LinkedIn.
- Bildgenerierung im Paket (nur Bildidee und Vorlage).
- Bezahlversion, Support-Prozess.

## Reihenfolge

1. Paket bauen und testen (dieser Entwurf). Das bestehende Setup des Herausgebers bleibt unberührt.
2. Erst danach: Umzug des Herausgebers auf den neuen Kern. Eigener, privater Plan ausserhalb dieses Repos.
