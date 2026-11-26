#!/usr/bin/env python3
"""Erzeugt claude-code/ und chatgpt/ aus kern/ und baut die ZIPs. Teil von LinkedIn Assistent (MIT).

  python3 werkzeuge/bauen.py            erzeugen
  python3 werkzeuge/bauen.py --pruefen  nur prüfen, ob alles aktuell ist (Exit 1 bei Abweichung)
  python3 werkzeuge/bauen.py --zip      erzeugen und ZIPs nach dist/ bauen
"""
import argparse
import json
import pathlib
import sys
import zipfile

KOPIEN = {
    "claude-code/skills/linkedin-slop-check/slop_check.py": "kern/slop-check/slop_check.py",
    "claude-code/skills/linkedin-slop-check/slop_de.json": "kern/slop-check/slop_de.json",
    "claude-code/skills/linkedin-kommentare/kommentare.md": "kern/kommentare.md",
    "claude-code/skills/linkedin-einrichten/vorlagen/profil.md": "kern/vorlagen/profil.md",
    "claude-code/skills/linkedin-einrichten/vorlagen/stimme.md": "kern/vorlagen/stimme.md",
    "claude-code/skills/linkedin-einrichten/vorlagen/katalog.md": "kern/vorlagen/katalog.md",
    "claude-code/skills/linkedin-einrichten/vorlagen/status.md": "kern/vorlagen/status.md",
    "claude-code/skills/linkedin-einrichten/vorlagen/meine-regeln.md": "kern/vorlagen/meine-regeln.md",
    "chatgpt/slop-check/slop_check.py": "kern/slop-check/slop_check.py",
    "chatgpt/slop-check/slop_de.json": "kern/slop-check/slop_de.json",
}

ZUSAMMEN = {
    "claude-code/agents/linkedin-assistent.md": [
        "claude-code/quellen/agent-kopf.md", "kern/regeln.md", "kern/hooks.md",
        "kern/studie-merksaetze.md", "kern/bild-vorlage.md"],
    "chatgpt/wissen.md": [
        "chatgpt/quellen/wissen-kopf.md", "kern/regeln.md", "kern/hooks.md", "kern/kommentare.md",
        "kern/studie-merksaetze.md", "kern/bild-vorlage.md", "kern/vorlagen/profil.md",
        "kern/vorlagen/stimme.md", "kern/vorlagen/katalog.md"],
}

GRENZE_ANWEISUNGEN = 6500
TRENNER = "\n\n---\n\n"


def soll(repo):
    """Liefert {Zielpfad: Inhalt} für alle erzeugten Dateien."""
    erg = {}
    for ziel, quelle in KOPIEN.items():
        erg[ziel] = (repo / quelle).read_bytes()
    for ziel, quellen in ZUSAMMEN.items():
        teile = [(repo / q).read_text(encoding="utf-8").strip() for q in quellen]
        erg[ziel] = (TRENNER.join(teile) + "\n").encode("utf-8")
    return erg


def erzeuge(repo):
    for ziel, inhalt in soll(repo).items():
        p = repo / ziel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(inhalt)
        if p.suffix == ".py":
            p.chmod(0o755)


def pruefe(repo):
    fehler = []
    for ziel, inhalt in soll(repo).items():
        p = repo / ziel
        if not p.is_file() or p.read_bytes() != inhalt:
            fehler.append(f"nicht aktuell: {ziel}")
    laenge = len((repo / "chatgpt/anweisungen.txt").read_text(encoding="utf-8"))
    if laenge > GRENZE_ANWEISUNGEN:
        fehler.append(f"chatgpt/anweisungen.txt zu lang: {laenge} > {GRENZE_ANWEISUNGEN}")
    return fehler


def version(repo):
    return json.loads((repo / "claude-code/.claude-plugin/plugin.json").read_text())["version"]


def baue_zips(repo, ziel_ordner):
    ziel_ordner = pathlib.Path(ziel_ordner)
    ziel_ordner.mkdir(parents=True, exist_ok=True)
    v = version(repo)
    ergebnis = []
    for fassung in ["claude-code", "chatgpt"]:
        zip_pfad = ziel_ordner / f"linkedin-assistent-{fassung}-{v}.zip"
        basis = f"linkedin-assistent-{fassung}"
        with zipfile.ZipFile(zip_pfad, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted((repo / fassung).rglob("*")):
                rel = p.relative_to(repo / fassung)
                if (p.is_dir() or rel.parts[0] == "quellen" or "__pycache__" in rel.parts
                        or ".venv" in rel.parts or ".pytest_cache" in rel.parts
                        or p.suffix == ".pyc" or p.name == ".DS_Store"):
                    continue
                info = zipfile.ZipInfo(f"{basis}/{rel.as_posix()}")
                info.external_attr = (0o755 if p.suffix in (".sh", ".py") else 0o644) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, p.read_bytes())
            z.write(repo / "LICENSE", f"{basis}/LICENSE")
        ergebnis.append(zip_pfad)
    return ergebnis


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--pruefen", action="store_true")
    ap.add_argument("--zip", action="store_true")
    a = ap.parse_args(argv)
    repo = pathlib.Path(__file__).resolve().parents[1]
    if a.pruefen:
        fehler = pruefe(repo)
        for f in fehler:
            print(f)
        print("AKTUELL" if not fehler else "NICHT AKTUELL: python3 werkzeuge/bauen.py ausführen")
        return 1 if fehler else 0
    erzeuge(repo)
    fehler = pruefe(repo)
    if fehler:
        for f in fehler:
            print(f)
        return 1
    print("Erzeugt.")
    if a.zip:
        for z in baue_zips(repo, repo / "dist"):
            print(f"ZIP: {z}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
