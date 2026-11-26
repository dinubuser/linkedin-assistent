import pathlib
import re

KERN = pathlib.Path(__file__).resolve().parents[1] / "kern"
DATEIEN = ["regeln.md", "hooks.md", "kommentare.md", "studie-merksaetze.md", "bild-vorlage.md",
           "vorlagen/profil.md", "vorlagen/stimme.md", "vorlagen/katalog.md", "vorlagen/status.md",
           "vorlagen/meine-regeln.md"]


def lies(name):
    return (KERN / name).read_text(encoding="utf-8")


def test_alle_dateien_da():
    for d in DATEIEN:
        assert (KERN / d).is_file(), d


def test_keine_gedankenstriche():
    for d in DATEIEN:
        assert not re.search("[–—]", lies(d)), d


def test_regeln_kernpunkte():
    t = lies("regeln.md")
    for muss in ["Volltext", "Median", "Frische", "Netzwerk", "Freigabe", "Platzhalter", "meine-regeln.md",
                 "Hashtag", "Link", "Bild"]:
        assert muss in t, muss


def test_hooks_21_und_quelle():
    t = lies("hooks.md")
    assert len(re.findall(r"(?m)^\d+\. \*\*", t)) == 21
    assert "Jake Schincariol" in t


def test_studie_mit_quelle():
    t = lies("studie-merksaetze.md")
    assert "Stanley" in t and "2026" in t


def test_kommentare_neun_arten():
    t = lies("kommentare.md")
    assert len(re.findall(r"(?m)^\| [1-9] \|", t)) == 9
