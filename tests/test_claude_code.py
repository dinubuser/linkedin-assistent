import json
import pathlib
import re

import yaml

CC = pathlib.Path(__file__).resolve().parents[1] / "claude-code"
REPO = CC.parent


def frontmatter(p):
    t = p.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    assert m, p
    return m.group(1), t


def test_agent_kopf():
    fm, t = frontmatter(CC / "quellen" / "agent-kopf.md")
    assert "name: linkedin-assistent" in fm and "description:" in fm
    for muss in ["Schritt 0", "~/LinkedIn-Assistent/profil.md", "meine-regeln.md", "linkedin-einrichten",
                 "linkedin-recherche", "linkedin-slop-check", "linkedin-kommentare", "nie selbst"]:
        assert muss in t, muss


def test_skills_haben_frontmatter():
    for name in ["linkedin-einrichten", "linkedin-recherche", "linkedin-kommentare", "linkedin-slop-check"]:
        fm, _ = frontmatter(CC / "skills" / name / "SKILL.md")
        assert f"name: {name}" in fm and "description:" in fm


def test_einrichten_apify_helfer():
    _, t = frontmatter(CC / "skills" / "linkedin-einrichten" / "SKILL.md")
    for muss in ["stty -echo", "umask 077", "Terminal", "--schluessel-pruefen", "von Hand", "nie im Chat"]:
        assert muss in t, muss


def test_plugin_json():
    p = json.loads((CC / ".claude-plugin" / "plugin.json").read_text())
    assert p["name"] == "linkedin-assistent" and p["license"] == "MIT" and re.match(r"\d+\.\d+\.\d+", p["version"])
    m = json.loads((REPO / ".claude-plugin" / "marketplace.json").read_text())
    assert m["plugins"][0]["source"] == "./claude-code"


def test_keine_gedankenstriche():
    for p in list((CC / "skills").rglob("SKILL.md")) + [CC / "quellen" / "agent-kopf.md"]:
        assert not re.search("[–—]", p.read_text(encoding="utf-8")), p


def test_frontmatter_ist_gueltiges_yaml():
    dateien = list((CC / "skills").rglob("SKILL.md")) + [CC / "quellen" / "agent-kopf.md"]
    assert len(dateien) == 5
    for p in dateien:
        fm, _ = frontmatter(p)
        d = yaml.safe_load(fm)
        assert d["name"] and d["description"], p


def test_skripte_mit_vollem_pfad():
    for name in ["linkedin-einrichten", "linkedin-recherche", "linkedin-slop-check"]:
        t = (CC / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert "Basisordner dieses Skills" in t and "nicht mit `cd`" in t, name
