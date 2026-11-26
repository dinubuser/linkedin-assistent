import io
import json
import urllib.parse

import pytest

import apify_lauf as al


class Antwort(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def mit_ordner(tmp_path, monkeypatch, token="geheim123"):
    monkeypatch.setenv("LINKEDIN_HOME", str(tmp_path))
    if token is not None:
        (tmp_path / ".env").write_text(f"APIFY_TOKEN={token}\n")


def test_kosten_schaetzung_autoren():
    e = al.baue_eingabe(["https://www.linkedin.com/in/a", "https://www.linkedin.com/in/b"], None, 10, "month")
    assert e["authorUrls"] and e["profileScraperMode"] == "main"
    assert al.schaetze_kosten(e) == pytest.approx(2 * 10 * (0.002 + 0.002))


def test_kosten_schaetzung_suche():
    e = al.baue_eingabe(None, ["pflege ki"], 20, "month")
    assert e["sortBy"] == "relevance" and e["profileScraperMode"] == "short"
    assert al.schaetze_kosten(e) == pytest.approx(20 * 0.002)


def test_hoechstens_zehn_autoren():
    e = al.baue_eingabe([f"https://www.linkedin.com/in/{i}" for i in range(15)], None, 5, "week")
    assert len(e["authorUrls"]) == 10


def test_lauf_schreibt_datei_und_zeigt_schluessel_nie(tmp_path, monkeypatch, capsys):
    mit_ordner(tmp_path, monkeypatch)
    gesehen = {}

    def oeffne(req, timeout=None):
        gesehen["url"] = req.full_url
        gesehen["auth"] = req.get_header("Authorization")
        return Antwort(json.dumps([{"linkedinUrl": "u1"}, {"linkedinUrl": "u2"}]).encode())

    monkeypatch.setattr(al, "oeffne", oeffne)
    rc = al.main(["--suche", "pflege ki", "--max-posts", "5", "--obergrenze", "0.05", "--art", "test"])
    assert rc == 0
    q = urllib.parse.parse_qs(urllib.parse.urlparse(gesehen["url"]).query)
    assert q["maxTotalChargeUsd"] == ["0.05"]
    assert "token" not in q
    assert gesehen["auth"] == "Bearer geheim123"
    dateien = list((tmp_path / "daten").glob("scrape-test-*.json"))
    assert len(dateien) == 1 and len(json.loads(dateien[0].read_text())) == 2
    assert "geheim123" not in capsys.readouterr().out


def test_zu_teuer_bricht_ab(tmp_path, monkeypatch):
    mit_ordner(tmp_path, monkeypatch)
    monkeypatch.setattr(al, "oeffne", lambda *a, **k: pytest.fail("darf nicht laufen"))
    with pytest.raises(SystemExit):
        al.main(["--suche", "x", "--max-posts", "100", "--obergrenze", "0.01"])


def test_nur_schaetzen_braucht_keinen_schluessel(tmp_path, monkeypatch, capsys):
    mit_ordner(tmp_path, monkeypatch, token=None)
    assert al.main(["--suche", "x", "--obergrenze", "0.1", "--nur-schaetzen"]) == 0
    assert "Geschätzte Kosten" in capsys.readouterr().out


def test_fehlender_schluessel(tmp_path, monkeypatch):
    mit_ordner(tmp_path, monkeypatch, token=None)
    with pytest.raises(SystemExit):
        al.main(["--suche", "x", "--obergrenze", "0.1"])


def test_schluessel_pruefen_zeigt_nur_namen(tmp_path, monkeypatch, capsys):
    mit_ordner(tmp_path, monkeypatch)
    monkeypatch.setattr(al, "oeffne", lambda req, timeout=None: Antwort(
        json.dumps({"data": {"username": "anna", "plan": {"id": "FREE"}}}).encode()))
    assert al.main(["--schluessel-pruefen"]) == 0
    out = capsys.readouterr().out
    assert "anna" in out and "geheim123" not in out


def test_nur_schaetzen_ohne_obergrenze(tmp_path, monkeypatch, capsys):
    mit_ordner(tmp_path, monkeypatch, token=None)
    assert al.main(["--suche", "x", "--nur-schaetzen"]) == 0
    assert "Geschätzte Kosten" in capsys.readouterr().out


def test_lauf_ohne_obergrenze_ist_fehler(tmp_path, monkeypatch):
    mit_ordner(tmp_path, monkeypatch)
    monkeypatch.setattr(al, "oeffne", lambda *a, **k: pytest.fail("darf nicht laufen"))
    with pytest.raises(SystemExit):
        al.main(["--suche", "x"])


@pytest.mark.parametrize("code,hinweis", [(401, "Schlüssel prüfen"), (402, "Kostenlimit"), (408, "300 Sekunden"), (429, "später")])
def test_http_fehler_ohne_schluessel(tmp_path, monkeypatch, code, hinweis):
    import urllib.error
    mit_ordner(tmp_path, monkeypatch)

    def oeffne(req, timeout=None):
        raise urllib.error.HTTPError(req.full_url, code, "x", {"Authorization": "Bearer geheim123"}, None)

    monkeypatch.setattr(al, "oeffne", oeffne)
    with pytest.raises(SystemExit) as e:
        al.main(["--suche", "x", "--obergrenze", "0.1"])
    msg = str(e.value)
    assert f"HTTP {code}" in msg and hinweis in msg and "geheim123" not in msg


def test_keine_verbindung(tmp_path, monkeypatch):
    import urllib.error
    mit_ordner(tmp_path, monkeypatch)

    def oeffne(req, timeout=None):
        raise urllib.error.URLError("weg")

    monkeypatch.setattr(al, "oeffne", oeffne)
    with pytest.raises(SystemExit) as e:
        al.main(["--suche", "x", "--obergrenze", "0.1"])
    assert "Keine Verbindung zu Apify" in str(e.value)


def test_argumentfehler():
    with pytest.raises(SystemExit):
        al.main(["--autor", *[f"https://www.linkedin.com/in/{i}" for i in range(11)], "--nur-schaetzen"])
    with pytest.raises(SystemExit):
        al.main(["--autor", "https://www.linkedin.com/in/a", "--suche", "x", "--nur-schaetzen"])
    with pytest.raises(SystemExit):
        al.main(["--suche", "x", "--max-posts", "0", "--nur-schaetzen"])


def test_dateiname_mit_uhrzeit(tmp_path, monkeypatch):
    import re
    mit_ordner(tmp_path, monkeypatch)
    monkeypatch.setattr(al, "oeffne", lambda req, timeout=None: Antwort(b"[]"))
    al.main(["--suche", "x", "--obergrenze", "0.1", "--art", "test"])
    name = next((tmp_path / "daten").glob("scrape-test-*.json")).name
    assert re.fullmatch(r"scrape-test-\d{4}-\d{2}-\d{2}-\d{4}\.json", name)


def test_zertifikatfehler_gibt_hinweis(tmp_path, monkeypatch):
    import urllib.error
    mit_ordner(tmp_path, monkeypatch)

    def oeffne(req, timeout=None):
        raise urllib.error.URLError("[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed")

    monkeypatch.setattr(al, "oeffne", oeffne)
    with pytest.raises(SystemExit) as e:
        al.main(["--suche", "x", "--obergrenze", "0.1"])
    assert "Install Certificates.command" in str(e.value)
