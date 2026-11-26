# LinkedIn Assistent für ChatGPT

Der LinkedIn Assistent hilft dir, LinkedIn-Beiträge, Kommentare und Antworten zu schreiben. Er klingt wie du, weil du ihm einmal erzählst, wer du bist.
Er schreibt nur Entwürfe. Posten tust du immer selbst.

Diese Anleitung ist für alle, die ChatGPT nur auf dem Handy nutzen. Du brauchst keine Technik-Kenntnisse. Lies Schritt für Schritt, ein Schritt nach dem anderen.

Du brauchst zwei Dateien aus diesem Ordner:

- [anweisungen.txt](anweisungen.txt): das sind die Spielregeln für ChatGPT. Du kopierst den Text.
- [wissen.md](wissen.md): das ist das Wissen für ChatGPT. Du lädst die Datei hoch.

## Auf dem Handy einrichten (iPhone und Android)

Die Schritte sind auf iPhone und Android gleich. Die Knöpfe können je nach App-Version etwas anders heissen oder an einem anderen Ort sein. Dann such das Wort, das am ähnlichsten ist.

1. Öffne die ChatGPT-App. Such «Projekte» (bei neueren Versionen: unten auf «Explore» tippen, dann «Projects»). Tippe auf das Plus (+) und wähle «Neues Projekt». Nenne es «LinkedIn Assistent».
2. Öffne [anweisungen.txt](anweisungen.txt) im Handy-Browser. Auf GitHub tippst du auf «Raw». Drück dann lange auf den Text, wähle «Alles auswählen» und dann «Kopieren».
3. Geh zurück in dein Projekt. Tippe auf die drei Punkte (•••) und dann auf «Projekteinstellungen» (englisch «Project settings»). Füge den kopierten Text bei den Anweisungen ein (lange auf das Feld drücken, «Einfügen») und speichere.
4. Lade [wissen.md](wissen.md) auf dein Handy herunter. Geh dann im Projekt zu den Dateien und tippe auf «Dateien hinzufügen». Wähle die Datei aus.
5. Starte im Projekt einen neuen Chat und schreib: **Richte mich ein**. Der Assistent stellt dir Fragen, eine nach der anderen. Am Ende gibt er dir einen Textblock, der mit «### Mein Profil» beginnt.
6. Kopiere diesen Block. Öffne wieder die Projekteinstellungen und füge ihn ganz am Ende bei den Anweisungen ein, unter der Zeile «### Mein Profil». Die Zeile «(wird bei der Einrichtung ausgefüllt)» löschst du. Speichere.

Fertig. Ab jetzt schreibst du im Projekt zum Beispiel: «Schreib mir einen Beitrag über …»

## Am Computer

Die Schritte sind dieselben wie auf dem Handy. Du kannst die Dateien direkt herunterladen und hochladen, das ist etwas einfacher.
Statt eines Projekts kannst du auch ein eigenes GPT bauen. Das ist freiwillig. Die Anweisungen und die Datei wissen.md kommen dann an dieselben Orte.

## Vorhandenes Projekt aktualisieren

Dieser Teil ist für dich, wenn du schon ein ChatGPT-Projekt hast, mit einem eigenen Stilprofil und alten Vorlagen (Prompts).

1. **Alles sichern.** Öffne die Projekteinstellungen. Kopiere die bisherigen Anweisungen und schick sie dir selbst, zum Beispiel in eine Notiz. Dann kann nichts verloren gehen.
2. **Dein Stilprofil behalten.** Die Datei mit deinem Stilprofil bleibt im Projekt. Lösche sie nicht. Sag später bei der Einrichtung: «Nimm mein vorhandenes Stilprofil als Stimme.»
3. **Alte Vorlagen und alte Hook-Listen entfernen.** Lösche aus dem Projekt die alten Prompt-Vorlagen und alle alten Listen mit Einstiegs-Sätzen (Hooks). Sonst gibt es zwei Regelwerke, die sich widersprechen.
4. **Neue Anweisungen einfügen.** Öffne [anweisungen.txt](anweisungen.txt), kopiere den ganzen Text und ersetze damit die bisherigen Anweisungen im Projekt.
5. **Neue Datei hochladen.** Lade [wissen.md](wissen.md) ins Projekt.
6. **Eigene Regeln zurückholen.** Schau in deine gesicherte Notiz. Was dort als eigene Regel steht (zum Beispiel «nie Emojis» oder «nie Namen von Kunden»), schreibst du in den Block «Meine Regeln» am Ende der neuen Anweisungen.
7. **Einrichten.** Schreib in einem neuen Chat im Projekt: **Richte mich ein**. Sag dann: «Nimm mein vorhandenes Stilprofil als Stimme.» Den Block «Mein Profil», den du am Ende bekommst, fügst du ans Ende der Anweisungen ein.

## Update

Wenn es eine neue Version dieses Pakets gibt:

1. Öffne die Projekteinstellungen. Kopiere die Blöcke «Meine Regeln» und «Mein Profil» ganz am Ende der Anweisungen und sichere sie in einer Notiz.
2. Ersetze die Anweisungen durch den Text der neuen [anweisungen.txt](anweisungen.txt).
3. Füge deine gesicherten Blöcke «Meine Regeln» und «Mein Profil» wieder ganz am Ende ein, anstelle der leeren Blöcke.
4. Lösche im Projekt die alte wissen.md und lade die neue [wissen.md](wissen.md) hoch.

## Slop-Check (freiwillig)

Der Slop-Check sucht Wörter, die nach KI klingen. Er läuft nur, wenn dein ChatGPT-Abo Code ausführen kann. Wenn du das nicht weisst, lass ihn weg. Der Assistent prüft dann trotzdem nach der Liste in wissen.md.
Zum Einschalten lädst du die Dateien aus dem Ordner `slop-check/` ins Projekt hoch.

## Stand der Prüfung

Noch nicht getestet. Eine Testperson prüft die Schritte auf dem Handy. Bis dahin steht überall «ungeprüft».

| Was | iPhone | Android | Stand |
|---|---|---|---|
| Projekt anlegen in der App | ungeprüft | ungeprüft | 2026-11-26 |
| Anweisungen bearbeiten in der App | ungeprüft | ungeprüft | 2026-11-26 |
| Datei hochladen in der App | ungeprüft | ungeprüft | 2026-11-26 |
| Längengrenze der Anweisungen | ungeprüft | ungeprüft | 2026-11-26 |
| Code ausführen (Slop-Check) | ungeprüft | ungeprüft | 2026-11-26 |
| Gratis-Abo | ungeprüft | ungeprüft | 2026-11-26 |

## Quellen und Lizenz

Die Lizenz steht in [../LICENSE](../LICENSE).
