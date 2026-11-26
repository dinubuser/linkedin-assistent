#!/usr/bin/env python3
"""Slop-Check fuer deutsche Texte. Teil von LinkedIn Assistent (MIT).
Idee nach linkedin-agent-skill von Jake Schincariol (MIT).

Bereinigt automatisch nur, was sicher ist (unsichtbare Zeichen, Gedankenstriche,
scharfes S (nur mit --schweiz), Aufzaehlungszeichen, Auslassungszeichen). Floskeln und Muster werden
nur markiert, weil deutsche Woerter gebeugt werden und ein automatischer
Austausch den Satz kaputt machen kann.

Laeuft lokal, ohne Internet, ohne Zusatzpakete.

  python3 slop_check.py entwurf.txt                 Bericht + Bewertung
  python3 slop_check.py entwurf.txt -o sauber.txt   zusaetzlich bereinigte Fassung speichern
  echo "Text" | python3 slop_check.py -             Text ueber Standardeingabe
"""
import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))

SPACES = {" ", " ", " ", " ", " ", " ", " "}


def load_lexicon(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def count_fingerprint(text, schweiz=False):
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    spaces = sum(1 for c in text if c in SPACES)
    dashes = text.count("—") + text.count("–")
    eszett = text.count("ß") if schweiz else 0
    curly = sum(text.count(c) for c in "“”„‘’")
    return {"unsichtbar": invisible, "sonderleerzeichen": spaces,
            "gedankenstriche": dashes, "scharfes_s": eszett, "typo_anfuehrung": curly}


def clean(text, schweiz=False):
    changes = []
    out = []
    for c in text:
        if unicodedata.category(c) == "Cf":
            continue
        out.append(" " if c in SPACES else c)
    new = "".join(out)
    if new != text:
        changes.append("unsichtbare Zeichen / Sonderleerzeichen entfernt")
    text = new

    n = len(re.findall("[—–]", text))
    if n:
        # Gedankenstrich zwischen Woertern -> Komma, Zahlenbereich -> Bindestrich
        text = re.sub(r"(\d)\s*[–—]\s*(\d)", r"\1-\2", text)
        text = re.sub(r"\s*[—–]\s*", ", ", text)
        text = re.sub(r",\s*([,.!?:;])", r"\1", text)
        text = re.sub(r"(^|\n),\s*", r"\1", text)
        changes.append(f"{n} Gedankenstrich(e) ersetzt")

    if schweiz:
        n = text.count("ß")
        if n:
            text = text.replace("ß", "ss")
            changes.append(f"{n}x ß -> ss")

    n = text.count("•")
    if n:
        text = text.replace("•", "-")
        changes.append(f"{n} Aufzaehlungszeichen -> -")

    n = text.count("…")
    if n:
        text = text.replace("…", "...")
        changes.append(f"{n} Auslassungszeichen -> ...")

    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    return text, changes


def find_slop(text, lex):
    low = text.lower()
    hits = []
    for w in lex["words"]:
        f = w["find"].lower()
        for m in re.finditer(r"\b" + re.escape(f), low):
            hits.append(("Floskel", text[m.start():m.start() + len(f)], w["hint"]))
    for p in lex["phrases"]:
        if p in low:
            hits.append(("Floskel-Satz", p, "streichen oder konkret umschreiben"))
    for h in lex["hype"]:
        if re.search(r"(?<!\w)" + re.escape(h) + r"(?!\w)", low):
            hits.append(("Hype-Wort", h, "nie verwenden"))
    return hits


def find_structures(text, lex):
    flags = []
    for s in lex["structures"]:
        for m in re.finditer(s["regex"], text):
            snippet = m.group(0).strip().replace("\n", " ")
            flags.append((s["name"], snippet[:70], s["fix"]))
    return flags


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p for p in parts if len(p.split()) >= 1 and re.search(r"\w", p)]


def clamp(x):
    return max(0, min(100, round(x)))


def score(raw, cleaned, slop, flags, schweiz=False):
    words = re.findall(r"\w+", cleaned)
    nw = max(1, len(words))
    lens = [len(s.split()) for s in sentences(cleaned)]

    # Rhythmus: Streuung der Satzlaengen
    if len(lens) >= 3 and statistics.mean(lens) > 0:
        cv = statistics.pstdev(lens) / statistics.mean(lens)
        rhythm = clamp(cv * 160)
    else:
        rhythm = 60

    # Konkretheit: Zahlen, Waehrungen, Prozent, Zitate, Platzhalter zaehlen nicht
    concrete = len(re.findall(r"\d", re.sub(r"\{\{[^}]*\}\}", "", cleaned)))
    concrete += len(re.findall(r"(?i)\b(chf|eur|fr\.|%|uhr|minuten|stunden|tage|wochen|jahre)\b", cleaned))
    concrete += cleaned.count('"') // 2
    spec = clamp(concrete / nw * 100 * 12)

    # Floskeln pro 100 Woerter
    density = len(slop) / nw * 100
    slop_score = clamp(100 - density * 35)

    # Fingerabdruck im Rohtext pro 1000 Zeichen
    fp = count_fingerprint(raw, schweiz)
    marks = sum(fp.values())
    fp_score = clamp(100 - marks / max(1, len(raw)) * 1000 * 15)

    # Stimme: Ich/du/wir vorhanden, Muster ziehen ab
    personal = len(re.findall(r"(?i)\b(ich|mir|mich|mein\w*|du|dir|dich|dein\w*|wir|uns)\b", cleaned))
    voice = clamp(min(100, 50 + personal / nw * 100 * 6) - len(flags) * 12)

    checks = {"Rhythmus": rhythm, "Konkretheit": spec, "Floskeln": slop_score,
              "Fingerabdruck": fp_score, "Stimme": voice}
    overall = round(0.6 * statistics.mean(checks.values()) + 0.4 * min(checks.values()))
    verdict = "KLINGT MENSCHLICH" if overall >= 70 and min(checks.values()) >= 55 else "UEBERARBEITEN"
    return checks, overall, verdict, fp


def main():
    ap = argparse.ArgumentParser(description="Slop-Check fuer deutsche Texte")
    ap.add_argument("input", help="Textdatei oder - fuer Standardeingabe")
    ap.add_argument("-o", "--out", help="bereinigte Fassung hierhin schreiben (- = auf den Bildschirm)")
    ap.add_argument("--lexicon", default=os.path.join(HERE, "slop_de.json"))
    ap.add_argument("--json", action="store_true", help="Ergebnis als JSON")
    ap.add_argument("--schweiz", action="store_true", help="ß durch ss ersetzen (Schweizer Schreibweise)")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    lex = load_lexicon(args.lexicon)
    cleaned, changes = clean(raw, schweiz=args.schweiz)
    slop = find_slop(cleaned, lex)
    flags = find_structures(cleaned, lex)
    checks, overall, verdict, fp = score(raw, cleaned, slop, flags, schweiz=args.schweiz)

    if args.out == "-":
        print("BEREINIGTER TEXT")
        print(cleaned)
        print()
    elif args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(cleaned)

    if args.json:
        print(json.dumps({"changes": changes, "slop": slop, "structures": flags,
                          "checks": checks, "overall": overall, "verdict": verdict,
                          "fingerprint": fp}, ensure_ascii=False, indent=2))
        return

    print("SLOP-CHECK")
    print("Automatisch bereinigt:", "; ".join(changes) if changes else "nichts")
    print(f"\nFloskeln ({len(slop)}):")
    for kind, found, hint in slop:
        print(f"  - [{kind}] \"{found}\" -> {hint}")
    print(f"\nMuster zum Umschreiben ({len(flags)}):")
    for name, snip, fix in flags:
        print(f"  - {name}: \"{snip}\" -> {fix}")
    print("\nBewertung (0-100, hoeher = menschlicher):")
    for k, v in checks.items():
        print(f"  {k:<14}{v:>4}")
    print(f"  {'GESAMT':<14}{overall:>4}   {verdict}")
    print("\nHinweis: eigene Heuristik, kein GPTZero o.ae. Garantiert nichts.")


if __name__ == "__main__":
    main()
