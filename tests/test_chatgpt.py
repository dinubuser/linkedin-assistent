import pathlib
import re

G = pathlib.Path(__file__).resolve().parents[1] / "chatgpt"
GRENZE = 6500  # Platz für die Blöcke «Meine Regeln» und «Mein Profil» bis zur Anweisungsgrenze


def test_anweisungen_laenge_und_inhalt():
    t = (G / "anweisungen.txt").read_text(encoding="utf-8")
    assert len(t) <= GRENZE, len(t)
    for muss in ["wissen.md", "Richte mich ein", "Mein Profil", "Meine Regeln", "nie", "Platzhalter"]:
        assert muss in t, muss
    assert not re.search("[–—]", t)


def test_anleitung_abschnitte():
    t = (G / "ANLEITUNG.md").read_text(encoding="utf-8")
    for muss in ["Handy", "iPhone", "Android", "Vorhandenes Projekt aktualisieren", "Update", "Mein Profil",
                 "Stand der Prüfung"]:
        assert muss in t, muss
