import os
import pathlib
import subprocess

CC = pathlib.Path(__file__).resolve().parents[1] / "claude-code"
SKILLS = ["linkedin-einrichten", "linkedin-recherche", "linkedin-kommentare", "linkedin-slop-check"]


def installiere(home):
    return subprocess.run(["bash", str(CC / "install.sh")], env=dict(os.environ, HOME=str(home)),
                          capture_output=True, text=True)


def test_frische_installation(tmp_path):
    r = installiere(tmp_path)
    assert r.returncode == 0, r.stderr
    c = tmp_path / ".claude"
    assert (c / "agents/linkedin-assistent.md").is_file()
    for s in SKILLS:
        assert (c / "skills" / s / "SKILL.md").is_file(), s
    assert (c / "skills/linkedin-slop-check/slop_check.py").is_file()
    l = tmp_path / "LinkedIn-Assistent"
    assert (l / "entwuerfe").is_dir() and (l / "daten").is_dir()
    assert oct(l.stat().st_mode)[-3:] == "700"


def test_persoenlicher_ordner_bleibt(tmp_path):
    installiere(tmp_path)
    profil = tmp_path / "LinkedIn-Assistent/profil.md"
    profil.write_text("MEIN PROFIL\n")
    r = installiere(tmp_path)
    assert r.returncode == 0
    assert profil.read_text() == "MEIN PROFIL\n"


def test_zweite_installation_sichert_und_archiviert(tmp_path):
    installiere(tmp_path)
    assert not (tmp_path / ".claude/linkedin-archiv").exists()
    installiere(tmp_path)
    c = tmp_path / ".claude"
    assert len(list((c / "agents").glob("linkedin-assistent.md.bak-*"))) == 1
    direkt = sorted(p.name for p in (c / "skills").iterdir())
    assert direkt == sorted(SKILLS)
    assert len(list((c / "linkedin-archiv").iterdir())) == 4


def test_datei_statt_ordner_bricht_ab(tmp_path):
    (tmp_path / "LinkedIn-Assistent").write_text("x")
    r = installiere(tmp_path)
    assert r.returncode == 1
    assert "ist eine Datei" in r.stderr
    assert not (tmp_path / ".claude/agents").exists()


def test_alter_ordner_wird_verschoben(tmp_path):
    alt = tmp_path / ".claude/linkedin"
    alt.mkdir(parents=True)
    (alt / "profil.md").write_text("ALT\n")
    r = installiere(tmp_path)
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "LinkedIn-Assistent/profil.md").read_text() == "ALT\n"
    assert not alt.exists()
