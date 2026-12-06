#!/usr/bin/env python3
"""Audit de correspondance des compétences de français — V15.46.0."""
import re, json, csv, collections, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
html = (root / "index.html").read_text(encoding="utf-8")
m = re.search(r'<script>const DATA=(\{.*?\});\s*(?:const|function|let|var)', html, re.S)
if not m:
    raise SystemExit("FAIL: bloc DATA introuvable")
data = json.loads(m.group(1))
counts = collections.Counter()
for chapter in data["fr"]["chapters"]:
    for q in chapter.get("questions", []):
        cid = q.get("competencyId") or q.get("taxonomy", {}).get("competency") or "non_classee"
        counts[cid] += 1
csv_path = root / "validation" / "correspondance-competences-francais-v15.46.0.csv"
with csv_path.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f, delimiter=";"))
mapped = {r["competency_id"] for r in rows}
missing = sorted(set(counts) - mapped)
extra = sorted(mapped - set(counts))
singletons = sorted(k for k,v in counts.items() if v == 1)
print(f"Questions: {sum(counts.values())}; compétences: {len(counts)}; singletons: {len(singletons)}")
if missing or extra or singletons:
    print("Missing:", missing, "Extra:", extra, "Singletons:", singletons)
    raise SystemExit(1)
print("PASS: correspondance complète, aucun singleton.")
