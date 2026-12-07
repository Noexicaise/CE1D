#!/usr/bin/env python3
"""Audit statique du contenu français et du générateur d'examen — V15.74.0."""
from pathlib import Path
import json
import re
from collections import Counter

root = Path(__file__).resolve().parents[1]
html = (root / "index.html").read_text(encoding="utf-8")
start = html.find("const DATA=")
if start < 0:
    raise SystemExit("ÉCHEC : objet DATA introuvable")
data, _ = json.JSONDecoder().raw_decode(html[start + len("const DATA="):])
fr = data["fr"]
chapters = fr["chapters"]
counts = {c["id"]: len(c.get("questions", [])) for c in chapters}
total = sum(counts.values())
formats = Counter(q.get("type", "choice") for c in chapters for q in c.get("questions", []))
builder_match = re.search(r"function buildLongFrenchExam\(excludedIds=\[\]\)\{([\s\S]*?)\n\}", html)
if not builder_match:
    raise SystemExit("ÉCHEC : générateur long français introuvable")
builder = builder_match.group(1)

checks = {
    "8 chapitres français": len(chapters) == 8,
    "199 questions dans DATA.fr": total == 199,
    "168 choix/QCM": formats["choice"] == 168,
    "24 productions écrites": formats["written"] == 24,
    "générateur 10 écoutes": "choose(['ecoute'],10)" in builder,
    "générateur 10 lectures": "choose(['lecture'],10)" in builder,
    "lot 2 organisation/vocabulaire": "choose(['organisation','vocabulaire'],10)" in builder,
    "lot 2 rédaction": "choose(['redaction'],10)" in builder,
    "sélection depuis DATA.fr": "DATA.fr.chapters" in builder,
}
print("Inventaire :", counts)
print("Formats :", dict(formats))
for label, ok in checks.items():
    print(("OK" if ok else "ÉCHEC"), "-", label)
if not all(checks.values()):
    raise SystemExit(1)
print(f"Audit statique réussi : {sum(checks.values())}/{len(checks)} contrôles.")
