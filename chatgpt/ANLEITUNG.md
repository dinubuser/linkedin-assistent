# LinkedIn Assistent für ChatGPT

Der LinkedIn Assistent hilft dir, LinkedIn-Beiträge, Kommentare und Antworten zu schreiben. Er klingt wie du, weil du ihm einmal erzählst, wer du bist.
Er schreibt nur Entwürfe. Posten tust du immer selbst.

Diese Anleitung ist für alle, die ChatGPT nur auf dem Handy nutzen. Du brauchst keine Technik-Kenntnisse. Lies Schritt für Schritt, ein Schritt nach dem anderen.

Du brauchst zwei Dateien aus diesem Ordner:

- [anweisungen.txt](anweisungen.txt): das sind die Spielregeln für ChatGPT. Du kopierst den Text.
- [wissen.md](wissen.md): das ist das Wissen für ChatGPT. Du lädst die Datei hoch.

## Auf dem Handy einrichten (iPhone und Android)

Die Schritte sind auf iPhone und Android gleich. Die Knöpfe können je nach App-Version etwas anders heissen oder an einem anderen Ort sein. Dann such das Wort, das am ähnlichsten ist.

Kurze Worterklärungen: Ein **Hook** ist der erste Satz, der zum Weiterlesen bringt. Ein **Block** ist ein zusammenhängender Textabschnitt. Der **Slop-Check** ist eine Prüfung auf typische KI-Floskeln.

1. **Den Text der Anweisungen kopieren.** Öffne diese Seite auf GitHub im Handy-Browser. Tippe auf anweisungen.txt. Oben rechts siehst du «Raw» oder ••• (dann «Raw»). Es öffnet sich nur Text. Drück lange darauf, wähle «Alles auswählen» und dann «Kopieren».
2. **Projekt anlegen.** Öffne die ChatGPT-App. Such «Projekte» (bei neueren Versionen: unten auf «Explore» tippen, dann «Projects»). Tippe auf das Plus (+) und wähle «Neues Projekt». Nenne es «LinkedIn Assistent».
3. **Anweisungen einfügen.** Tippe im Projekt auf die drei Punkte (•••) und dann auf «Projekteinstellungen» (englisch «Project settings»). Drück lange auf das Feld für die Anweisungen, wähle «Einfügen» und speichere.
4. **wissen.md herunterladen.** Öffne wissen.md auf GitHub. Tippe auf ••• und dann auf «Download». Oder: Raw öffnen, Teilen, «In Dateien sichern». Auf dem iPhone liegt die Datei danach in der App «Dateien», auf Android im Ordner «Downloads».
5. **wissen.md ins Projekt laden.** Tippe im Projekt auf «Dateien hinzufügen» und dann auf «Aus Dateien wählen». Wähle wissen.md. Klappt es nicht: Lade die Datei am Computer ins Projekt hoch (Notlösung).
6. **Einrichten.** Starte im Projekt einen neuen Chat und schreib: **Richte mich ein**. Der Assistent stellt dir Fragen, eine nach der anderen. Am Ende gibt er dir einen Textblock, der mit «### Mein Profil» beginnt.
7. **Profil einfügen.** Kopiere den ganzen Block. Öffne die Projekteinstellungen. Ganz am Ende der Anweisungen stehen zwei Zeilen: «### Mein Profil» und «(wird bei der Einrichtung ausgefüllt)». Ersetze diese zwei Zeilen durch den Block. Füge ihn nicht darunter ein. Speichere.

Fertig. Ab jetzt schreibst du im Projekt zum Beispiel: «Schreib mir einen Beitrag über …»

## Am Computer

Die Schritte sind dieselben wie auf dem Handy. Du kannst die Dateien direkt herunterladen und hochladen, das ist etwas einfacher.
Statt eines Projekts kannst du auch ein eigenes GPT bauen. Das ist freiwillig. Die Anweisungen und die Datei wissen.md kommen dann an dieselben Orte.

## Vorhandenes Projekt aktualisieren

Dieser Teil ist für dich, wenn du schon ein ChatGPT-Projekt hast, mit einem eigenen Stilprofil und alten Vorlagen (Prompts).

1. **Alles sichern.** Öffne die Projekteinstellungen. Kopiere die bisherigen Anweisungen und schick sie dir selbst, zum Beispiel in eine Notiz. Dann kann nichts verloren gehen.
2. **Dein Stilprofil behalten.** Liegt es als Datei im Projekt, lösche es nicht. Steht es nicht als Datei, sondern in den alten Anweisungen: Kopiere es vorher heraus, speichere es als Textdatei «stilprofil.txt» und lade sie ins Projekt.
3. **Alte Vorlagen entfernen.** Tippe im Projekt bei den Dateien auf alle mit Namen wie Vorlagen, Prompts oder Hooks und wähle «Entfernen». Sonst gibt es zwei Regelwerke, die sich widersprechen. Bist du unsicher: Stilprofil und wissen.md behalten, den Rest entfernen. Alte Chats im Projekt benutzt du nicht weiter. Starte einen neuen Chat.
4. **Neue Anweisungen einfügen.** Kopiere den Text von anweisungen.txt (wie in Schritt 1 oben) und ersetze damit die bisherigen Anweisungen im Projekt.
5. **Neue Datei hochladen.** Lade wissen.md ins Projekt (Schritte 4 und 5 oben).
6. **Eigene Regeln zurückholen.** Schau in deine gesicherte Notiz. Was dort als eigene Regel steht (zum Beispiel «nie Emojis» oder «nie Namen von Kunden»), schreibst du in den Block «Meine Regeln» am Ende der neuen Anweisungen.
7. **Einrichten.** Schreib in einem neuen Chat im Projekt in einer einzigen Nachricht: **Richte mich ein. Nimm mein vorhandenes Stilprofil als Stimme.** Den Block «Mein Profil», den du am Ende bekommst, setzt du wie in Schritt 7 oben ein. Er enthält den Verweis auf dein Stilprofil.

## Update

Wenn es eine neue Version dieses Pakets gibt:

1. Wichtig zuerst: Öffne die Projekteinstellungen. Kopiere die Blöcke «Meine Regeln» und «Mein Profil» ganz am Ende der Anweisungen und sichere sie in einer Notiz. Sonst werden sie beim Ersetzen überschrieben.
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
