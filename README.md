# LinkedIn Assistent

Der LinkedIn Assistent hilft dir, LinkedIn-Beiträge, Kommentare und Antworten zu schreiben, die nach dir klingen. Er stützt sich auf Belege aus deiner Nische statt auf Bauchgefühl.

Er postet nie selbst. Du entscheidest und postest.

## Zwei Fassungen

| Fassung | Was du brauchst | Recherche | Anleitung |
|---|---|---|---|
| Claude Code | Claude Code auf dem Computer, Installation per ZIP oder Plugin | über Apify (freiwillig) oder von Hand | [claude-code/](claude-code/) |
| ChatGPT | ein ChatGPT-Konto, auch nur auf dem Handy möglich | von Hand | [chatgpt/ANLEITUNG.md](chatgpt/ANLEITUNG.md) |

## Claude Code installieren

Wähle einen der beiden Wege.

### Weg 1: ZIP

1. Lade bei den Releases dieses Projekts die Datei `linkedin-assistent-claude-code-1.0.0.zip` herunter.
2. Entpacke sie. Es entsteht der Ordner `linkedin-assistent-claude-code`. Er soll in `~/Downloads` liegen.
3. Öffne Claude Code und tippe:

```
Führe ~/Downloads/linkedin-assistent-claude-code/install.sh aus und erkläre mir jeden Schritt.
```

Das Skript sichert vorhandene Dateien mit Zeitstempel. Dein persönlicher Ordner `~/LinkedIn-Assistent/` wird nie überschrieben.

### Weg 2: Plugin

Zuerst den Marketplace hinzufügen, dann das Plugin installieren. Das geht in Claude Code als Slash-Befehl:

```
/plugin marketplace add dinubuser/linkedin-assistent
/plugin install linkedin-assistent@linkedin-assistent
```

Oder in einem normalen Terminal-Fenster mit der Kommandozeile:

```bash
claude plugin marketplace add dinubuser/linkedin-assistent
claude plugin install linkedin-assistent@linkedin-assistent
```

Starte Claude Code danach einmal neu.

## Danach

Tippe in Claude Code:

```
LinkedIn Assistent einrichten
```

Der Assistent stellt dir Fragen, eine nach der anderen: wer du bist, für wen du schreibst, wie du klingst und woher die Recherche kommt. Am Ende schreibt er einen ersten Entwurf.

Beispielsätze für den Alltag:

- «LinkedIn-Post zu …»
- «Kommentier diesen Beitrag: …»
- «Was läuft gerade in meiner Nische?»

## Was ist Apify?

Apify ist ein Dienst, der öffentliche LinkedIn-Beiträge für dich abruft, damit der Assistent sieht, was in deiner Nische funktioniert. Er ist freiwillig. Ohne Apify trägst du 3 bis 5 Beiträge von Hand ein. Ein Lauf kostet wenig, und der Assistent nennt dir den Preis vorher und startet erst nach deinem Ja. Es braucht kein LinkedIn-Login und kein Cookie.

Den Apify-Schlüssel speicherst du in einem normalen Terminal-Fenster, nie im Chat. Der Assistent zeigt dir bei der Einrichtung die Zeile dafür. Der Schlüssel liegt danach nur auf deinem Computer in `~/LinkedIn-Assistent/.env`, und der Assistent liest ihn nie.

## Deine Daten

Alles Persönliche liegt bei dir im Ordner `~/LinkedIn-Assistent/`: dein Profil, deine Stimme, der Format-Katalog, deine Entwürfe, die Rohdaten der Recherche und der Apify-Schlüssel. Nichts davon geht an den Herausgeber dieses Pakets. Bei ChatGPT bleiben deine Angaben in deinem eigenen Projekt.

## Grundlagen und Dank

- Sebastian Kauffmann: [linkedin-agent](https://github.com/sebaskauf/linkedin-agent), MIT-Lizenz
- Jake Schincariol: [linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill), MIT-Lizenz
- Die Merksätze zu Beiträgen folgen der Studie von Stanley for Business.

## Lizenz

MIT, siehe [LICENSE](LICENSE).
