import pathlib
import subprocess
import sys
import zipfile

import bauen

REPO = pathlib.Path(__file__).resolve().parents[1]


def test_erzeugen_und_pruefen():
    bauen.erzeuge(REPO)
    assert bauen.pruefe(REPO) == []
    agent = (REPO / "claude-code/agents/linkedin-assistent.md").read_text(encoding="utf-8")
    assert agent.startswith("---\nname: linkedin-assistent")
    assert "# Arbeitsregeln" in agent and "# Die 21 Hook-Formeln" in agent
    wissen = (REPO / "chatgpt/wissen.md").read_text(encoding="utf-8")
    assert "# Kommentare und Antworten" in wissen and "# Mein Profil" in wissen


def test_pruefen_findet_abweichung():
    bauen.erzeuge(REPO)
    ziel = REPO / "claude-code/skills/linkedin-kommentare/kommentare.md"
    alt = ziel.read_text(encoding="utf-8")
    try:
        ziel.write_text(alt + "\nvon Hand geändert\n", encoding="utf-8")
        assert any("kommentare.md" in f for f in bauen.pruefe(REPO))
    finally:
        ziel.write_text(alt, encoding="utf-8")


def test_zips(tmp_path):
    bauen.erzeuge(REPO)
    zips = bauen.baue_zips(REPO, tmp_path)
    namen = {p.name for p in zips}
    assert any("claude-code" in n for n in namen) and any("chatgpt" in n for n in namen)
    with zipfile.ZipFile([p for p in zips if "claude-code" in p.name][0]) as z:
        inhalt = z.namelist()
        assert any(n.endswith("install.sh") for n in inhalt)
        assert any(n.endswith("LICENSE") for n in inhalt)
        assert not any("/quellen/" in n for n in inhalt)


def test_kommandozeile_pruefen():
    bauen.erzeuge(REPO)
    r = subprocess.run([sys.executable, str(REPO / "werkzeuge/bauen.py"), "--pruefen"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
