#!/usr/bin/env python3
"""Apify-Lauf für öffentliche LinkedIn-Beiträge. Teil von LinkedIn Assistent (MIT).

Liest den Schlüssel selbst aus ~/LinkedIn-Assistent/.env und zeigt ihn nie an.
Nutzt den Actor harvestapi/linkedin-post-search (ohne Login-Cookie).

  python3 apify_lauf.py --schluessel-pruefen
  python3 apify_lauf.py --suche "pflege ki" --max-posts 20 --nur-schaetzen
  python3 apify_lauf.py --autor https://www.linkedin.com/in/NAME --max-posts 15 --zeitraum month --obergrenze 0.20 --art vorbilder
"""
import argparse
import datetime
import json
import os
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request

ACTOR = "harvestapi~linkedin-post-search"
API = "https://api.apify.com/v2"
PREIS_POST = 0.002
PREIS_PROFIL_MAIN = 0.002
ZEITRAEUME = ["any", "24h", "week", "month", "3months", "6months", "year"]

HINWEISE = {
    401: "Schlüssel prüfen.",
    402: "Kostenlimit oder Guthaben prüfen.",
    408: "Lauf dauerte über 300 Sekunden. Er kann bei Apify weiterlaufen, Ergebnis in der Apify-Konsole unter Runs holen.",
    429: "Zu viele Anfragen, später erneut.",
}

oeffne = urllib.request.urlopen


def ordner():
    return pathlib.Path(os.environ.get("LINKEDIN_HOME") or pathlib.Path.home() / "LinkedIn-Assistent")


def lies_schluessel():
    env = ordner() / ".env"
    if not env.is_file():
        raise SystemExit(f"Kein Apify-Schlüssel: {env} fehlt. Zuerst den Apify-Helfer in «linkedin-einrichten» durchgehen.")
    for zeile in env.read_text(encoding="utf-8").splitlines():
        zeile = zeile.strip()
        if zeile.startswith("APIFY_TOKEN="):
            wert = zeile.split("=", 1)[1].strip().strip('"').strip("'")
            if wert:
                return wert
    raise SystemExit("In .env fehlt die Zeile APIFY_TOKEN=...")


def baue_eingabe(autoren, suchen, max_posts, zeitraum):
    if autoren:
        return {"authorUrls": autoren[:10], "sortBy": "date", "profileScraperMode": "main",
                "maxPosts": max_posts, "postedLimit": zeitraum,
                "scrapeReactions": False, "scrapeComments": False}
    return {"searchQueries": suchen, "sortBy": "relevance", "profileScraperMode": "short",
            "maxPosts": max_posts, "postedLimit": zeitraum,
            "scrapeReactions": False, "scrapeComments": False}


def schaetze_kosten(eingabe):
    gruppen = len(eingabe.get("authorUrls") or eingabe.get("searchQueries") or [])
    pro_post = PREIS_POST + (PREIS_PROFIL_MAIN if eingabe["profileScraperMode"] == "main" else 0)
    return round(gruppen * eingabe["maxPosts"] * pro_post, 4)


def anfrage(url, schluessel, daten=None):
    kopf = {"Authorization": f"Bearer {schluessel}"}
    if daten is not None:
        kopf["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=None if daten is None else json.dumps(daten).encode("utf-8"),
                                 headers=kopf, method="GET" if daten is None else "POST")
    try:
        with oeffne(req, timeout=330) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        hinweis = HINWEISE.get(e.code, "")
        raise SystemExit(f"Apify antwortet mit HTTP {e.code}. {hinweis}".strip())
    except urllib.error.URLError as e:
        grund = str(getattr(e, "reason", e))
        if "CERTIFICATE_VERIFY_FAILED" in grund:
            raise SystemExit("Keine Verbindung zu Apify: Python fehlen die Sicherheitszertifikate. "
                             "Mac: im Finder Programme, Ordner «Python 3.x», Doppelklick auf "
                             "«Install Certificates.command». Danach erneut versuchen.")
        raise SystemExit(f"Keine Verbindung zu Apify ({grund}). Internet prüfen und erneut versuchen.")
    except TimeoutError:
        raise SystemExit("Keine Verbindung zu Apify (Zeitüberschreitung). Später erneut versuchen.")


def schluessel_pruefen():
    info = anfrage(f"{API}/users/me", lies_schluessel()).get("data", {})
    plan = (info.get("plan") or {}).get("id", "?")
    print(f"Schlüssel funktioniert. Apify-Konto: {info.get('username', '?')}, Plan: {plan}")
    return 0


# API-Prüfung gegen die Apify-Doku, Stand 2026-11-26, ohne echten Lauf:
# 1. POST /v2/actors/:actorId/run-sync-get-dataset-items existiert, Query-Parameter
#    `timeout` (Sekunden) wird angenommen; ein Lauf über 300 s liefert HTTP 408.
#    Quelle: https://docs.apify.com/api/v2/actor-run-sync-get-dataset-items-post
#    (Die Doku nennt den Pfad `actors`, nicht `acts`; deshalb steht hier `actors`.)
# 2. Query-Parameter `maxTotalChargeUsd` ist auf diesem Endpunkt dokumentiert
#    («maximum total cost of the run», gilt für alle Preismodelle), gleiche Quelle.
#    Darum bleibt der synchrone Ablauf, keine Umstellung auf asynchron nötig.
# 3. `Authorization: Bearer <token>` ist erlaubt und empfohlen, `token` in der URL
#    ist die unsichere Alternative. Quelle: https://docs.apify.com/api/v2#authentication
# 4. GET /v2/users/me liefert `data.username` und `data.plan.id`.
#    Quelle: https://docs.apify.com/api/v2/users-me-get
def starte(eingabe, obergrenze):
    q = urllib.parse.urlencode({"maxTotalChargeUsd": obergrenze, "timeout": 300})
    return anfrage(f"{API}/actors/{ACTOR}/run-sync-get-dataset-items?{q}", lies_schluessel(), eingabe)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Apify-Lauf für öffentliche LinkedIn-Beiträge")
    ap.add_argument("--schluessel-pruefen", action="store_true")
    ap.add_argument("--autor", action="append", help="Profil-URL, mehrfach möglich, höchstens 10")
    ap.add_argument("--suche", action="append", help="Suchbegriff, mehrfach möglich")
    ap.add_argument("--max-posts", type=int, default=20, help="pro Autor oder Suchbegriff")
    ap.add_argument("--zeitraum", default="month", choices=ZEITRAEUME)
    ap.add_argument("--obergrenze", type=float, help="Kostenobergrenze in USD")
    ap.add_argument("--nur-schaetzen", action="store_true")
    ap.add_argument("--art", default="lauf", help="Teil des Dateinamens, zum Beispiel vorbilder")
    a = ap.parse_args(argv)

    if a.schluessel_pruefen:
        return schluessel_pruefen()
    if not (a.autor or a.suche):
        ap.error("--autor oder --suche angeben")
    if a.autor and a.suche:
        ap.error("--autor und --suche nicht zusammen verwenden")
    if a.autor and len(a.autor) > 10:
        ap.error("höchstens 10 --autor")
    if a.max_posts < 1:
        ap.error("--max-posts muss mindestens 1 sein")

    eingabe = baue_eingabe(a.autor, a.suche, a.max_posts, a.zeitraum)
    kosten = schaetze_kosten(eingabe)
    if a.nur_schaetzen:
        print(f"Geschätzte Kosten: {kosten:.3f} USD")
        return 0
    if a.obergrenze is None:
        ap.error("--obergrenze ist Pflicht, wenn gelaufen wird")
    print(f"Geschätzte Kosten: {kosten:.3f} USD (Obergrenze {a.obergrenze:.2f} USD)")
    if kosten > a.obergrenze:
        raise SystemExit("Abbruch: Schätzung liegt über der Obergrenze. Weniger Beiträge wählen oder Obergrenze bewusst erhöhen.")

    daten = starte(eingabe, a.obergrenze)
    ziel = ordner() / "daten" / f"scrape-{a.art}-{datetime.datetime.now().strftime('%Y-%m-%d-%H%M')}.json"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(json.dumps(daten, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(daten)} Beiträge gespeichert: {ziel}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
