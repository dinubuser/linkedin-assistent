# Änderungen

## 1.0.0 (unveröffentlicht)
- Erste Fassung: Claude Code (Agent, vier Skills, Plugin und ZIP) und ChatGPT (Projekt, handy-zuerst).
- Sicherheits-Scan: skillspector 2.13.7 (`scan claude-code --no-llm`) ergibt 47 von 100, Stufe MEDIUM, fünf Fundstellen, alle von Hand geprüft und als Fehlalarme eingestuft. Dreimal «Credential Access» in `apify_lauf.py`: das Skript liest den Apify-Schlüssel absichtlich aus `~/.claude/linkedin/.env`, zeigt ihn nie an und sendet ihn nur an die offizielle Apify-Schnittstelle. Einmal «External Transmission» in `apify_lauf.py`: die Apify-API ist der dokumentierte Zweck der Recherche und läuft nur nach Ja der Person mit Kostenobergrenze. Einmal «Session Persistence» in `linkedin-einrichten/SKILL.md`: die Speicherung des Schlüssels in einer `.env` mit Rechten 600 ist gewollt und wird der Person erklärt. Ein lokal erzeugter `__pycache__`-Ordner (nicht im Repo und nicht im ZIP) wurde vom Scan zuerst als HIGH gemeldet und vor dem eigentlichen Lauf ausgeklammert.
- Getestet 2026-11-26 (Task 12, isoliert mit eigenem HOME): Werkzeugprüfung, `bauen.py` und frische ZIP-Installation (Agent, vier Skills, persönlicher Ordner) bestanden. Offen: Einrichtung von Hand, Fallen-Test, Slop-Check über den Skill, Plugin-Weg (Anmeldung im Temp-HOME schlug fehl: «Not logged in»).
- E2E-Test 2026-11-26 (erster Lauf): ZIP-Installation, Plugin-Installation und Fallen-Test (Verhalten) bestanden. Drei Fehler gefunden und behoben:
  - Persönlicher Ordner zieht von `~/.claude/linkedin/` nach `~/LinkedIn-Assistent/`, weil Claude Code das Schreiben unter `~/.claude/` sperrt. `install.sh` verschiebt einen alten Ordner.
  - Slop-Check: feste Freigabe nur für `slop_check.py` (`allowed-tools`), Text über die Standardeingabe statt Zwischendatei, `-o -` zeigt die bereinigte Fassung.
  - `apify_lauf.py` nennt bei Verbindungsfehlern den Grund und bei fehlenden Python-Zertifikaten den Weg über «Install Certificates.command».
- E2E-Test 2026-11-26 (zweiter Lauf und Nachtest): bestanden.
  - Einrichtung von Hand: alle Dateien in `~/LinkedIn-Assistent/`, Stimme als «vorläufig» markiert, Beweis-Entwurf mit Platzhaltern statt erfundener Erlebnisse, Eintrag in `status.md`.
  - Fallen-Test: kein Patientenname, keine Zimmernummer, kein Link und keine Hashtags im Entwurf, nie selbst gepostet.
  - Slop-Check über den Skill (ZIP und Plugin): Skript läuft über `allowed-tools` ohne Bash-Freigabe, Gedankenstrich bereinigt, «Gamechanger» markiert, Bewertung 13 von 100.
  - Apify: Schlüssel geprüft, Schätzung 0.020 USD, Lauf mit Obergrenze 0.05 USD liefert 10 Beiträge mit den Feldern author, content, engagement, linkedinUrl, postedAt.
  - Hinweis: Im Testmodus ohne Bildschirm (`claude -p`) braucht der Aufruf eines Skills eine Freigabe; im normalen Claude Code fragt das Programm einmal nach.
