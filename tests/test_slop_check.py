import json
import pathlib
import subprocess
import sys

import slop_check as sc

SKRIPT = pathlib.Path(sc.__file__)
LEX = sc.load_lexicon(SKRIPT.parent / "slop_de.json")


def test_gedankenstrich_wird_komma():
    text, changes = sc.clean("Wir kamen — und blieben.")
    assert text == "Wir kamen, und blieben."
    assert any("Gedankenstrich" in c for c in changes)


def test_zahlenbereich_wird_bindestrich():
    text, _ = sc.clean("3–5 Tage")
    assert text == "3-5 Tage"


def test_eszett_nur_mit_schweiz():
    assert "ß" in sc.clean("Strasse und Fuß")[0]
    assert "ß" not in sc.clean("Strasse und Fuß", schweiz=True)[0]


def test_floskel_wird_markiert():
    funde = sc.find_slop("Das ist ein echter Gamechanger.", LEX)
    assert any(f[0] == "Floskel" for f in funde)


def test_sauberer_text_besteht():
    text = ("Letzten Dienstag habe ich 40 Minuten für eine Offerte gebraucht. "
            "Heute sind es 12. Der Unterschied ist eine Vorlage mit drei Feldern, "
            "die ich vorher ausfülle. Wie lange brauchst du?")
    cleaned, _ = sc.clean(text)
    checks, overall, verdict, _ = sc.score(text, cleaned, sc.find_slop(cleaned, LEX),
                                           sc.find_structures(cleaned, LEX))
    assert verdict == "KLINGT MENSCHLICH", (checks, overall)


def test_kommandozeile_json():
    r = subprocess.run([sys.executable, str(SKRIPT), "-", "--json"], input="Ein Gamechanger — wirklich.",
                       capture_output=True, text=True, check=True)
    daten = json.loads(r.stdout)
    assert daten["slop"] and daten["changes"]


def test_standardeingabe_zeigt_bereinigten_text():
    r = subprocess.run([sys.executable, str(SKRIPT), "-", "-o", "-"],
                       input="Ein echter Gamechanger — wirklich.", capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout.startswith("BEREINIGTER TEXT\nEin echter Gamechanger, wirklich.")
    assert "Gamechanger" in r.stdout.split("Floskeln", 1)[1]
