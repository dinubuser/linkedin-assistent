import os
import pathlib
import subprocess

REPO = pathlib.Path(__file__).resolve().parents[1]
SCAN = REPO / "werkzeuge" / "datenschutz-scan.sh"


def git(cwd, *args, email="1+test@users.noreply.github.com", name="T"):
    env = dict(os.environ, GIT_AUTHOR_NAME=name, GIT_AUTHOR_EMAIL=email,
               GIT_COMMITTER_NAME=name, GIT_COMMITTER_EMAIL=email)
    subprocess.run(["git", *args], cwd=cwd, check=True, env=env, capture_output=True)


def setup(tmp_path, begriffe="Geheimwort\n\n"):
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    liste = tmp_path / "begriffe.txt"
    liste.write_text(begriffe, encoding="utf-8")
    return repo, liste


def scan(repo, liste):
    env = dict(os.environ, DATENSCHUTZ_BEGRIFFE=str(liste))
    return subprocess.run(["bash", str(SCAN), str(repo)], env=env, capture_output=True, text=True)


def test_sauber(tmp_path):
    repo, liste = setup(tmp_path)
    (repo / "a.md").write_text("harmlos\n")
    git(repo, "add", "."); git(repo, "commit", "-qm", "x")
    assert scan(repo, liste).returncode == 0


def test_treffer_im_arbeitsordner(tmp_path):
    repo, liste = setup(tmp_path)
    (repo / "a.md").write_text("hier steht geheimwort\n")
    assert scan(repo, liste).returncode == 1


def test_treffer_nur_in_geschichte(tmp_path):
    repo, liste = setup(tmp_path)
    (repo / "a.md").write_text("Geheimwort\n")
    git(repo, "add", "."); git(repo, "commit", "-qm", "x")
    (repo / "a.md").write_text("weg\n")
    git(repo, "commit", "-qam", "y")
    assert scan(repo, liste).returncode == 1


def test_lizenz_ist_ausgenommen(tmp_path):
    repo, liste = setup(tmp_path)
    (repo / "LICENSE").write_text("Copyright Geheimwort\n")
    git(repo, "add", "."); git(repo, "commit", "-qm", "x")
    assert scan(repo, liste).returncode == 0


def test_autorenname_ist_kein_treffer(tmp_path):
    repo, liste = setup(tmp_path)
    (repo / "a.md").write_text("harmlos\n")
    git(repo, "add", "."); git(repo, "commit", "-qm", "x", name="Geheimwort Person")
    assert scan(repo, liste).returncode == 0


def test_autor_ohne_noreply(tmp_path):
    repo, liste = setup(tmp_path)
    (repo / "a.md").write_text("harmlos\n")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "x", email="ich@meinrechner.home")
    assert scan(repo, liste).returncode == 1


def test_nur_ganze_woerter(tmp_path):
    repo, liste = setup(tmp_path, begriffe="Geheimwort\n")
    (repo / "a.md").write_text("github.com/xgeheimwort/repo\n")
    assert scan(repo, liste).returncode == 0


def test_fehlende_liste(tmp_path):
    repo, _ = setup(tmp_path)
    assert scan(repo, tmp_path / "gibt-es-nicht.txt").returncode == 2


def test_leerzeilen_matchen_nicht_alles(tmp_path):
    repo, liste = setup(tmp_path, begriffe="\n\nGeheimwort\n\n")
    (repo / "a.md").write_text("harmlos\n")
    git(repo, "add", "."); git(repo, "commit", "-qm", "x")
    assert scan(repo, liste).returncode == 0


def test_claude_und_venv_ausgenommen(tmp_path):
    repo, liste = setup(tmp_path)
    (repo / ".claude").mkdir()
    (repo / ".claude" / "settings.json").write_text("Geheimwort\n")
    (repo / ".venv").mkdir()
    (repo / ".venv" / "x.txt").write_text("Geheimwort\n")
    assert scan(repo, liste).returncode == 0


def test_treffer_im_dateinamen(tmp_path):
    repo, liste = setup(tmp_path)
    (repo / "Geheimwort-notiz.md").write_text("harmlos\n")
    assert scan(repo, liste).returncode == 1
