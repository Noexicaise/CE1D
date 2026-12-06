#!/usr/bin/env python3
"""Valide la structure d'un jeu de réponses de référence, sans appeler l'IA."""
from pathlib import Path
import json, sys

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
FIXTURE = ROOT / "fixtures/ai-grading-reference-cases-v15.38.0.json"

def extract_data():
    marker = "const DATA="
    start = HTML.index(marker) + len(marker)
    depth = 0
    in_string = escaped = False
    for i in range(start, len(HTML)):
        c = HTML[i]
        if in_string:
            if escaped: escaped = False
            elif c == "\\\\": escaped = True
            elif c == '"': in_string = False
        else:
            if c == '"': in_string = True
            elif c in "{[": depth += 1
            elif c in "}]":
                depth -= 1
                if depth == 0:
                    return json.loads(HTML[start:i+1])
    raise AssertionError("DATA embarquée illisible")

def questions(data, subject):
    for chapter in data[subject].get("chapters", []):
        for question in chapter.get("questions", []):
            yield question

data = extract_data()
fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
checks = []
def check(label, ok, detail=""):
    checks.append((label, bool(ok), detail))

check("Version du jeu de référence", fixture.get("version") == "15.38.0")
check("Statut de validation humaine explicite",
      fixture.get("status") == "annotations_proposees_non_validees_par_un_enseignant")

check("Présence des quatre matières", {c.get("source_subject") for c in fixture.get("cases", [])} >= {"fr", "math", "sci", "nl"})
seen = set()
for case in fixture.get("cases", []):
    cid = case.get("id", "")
    check(f"{cid}: identifiant unique", bool(cid) and cid not in seen)
    seen.add(cid)
    subject = case.get("source_subject")
    matches = [q for q in questions(data, subject)
               if case.get("source_prompt_contains", "") in q.get("prompt", "")
               and q.get("rubric")]
    check(f"{cid}: question source trouvée", len(matches) == 1, f"{len(matches)} correspondance(s)")
    if len(matches) != 1:
        continue
    rubric = matches[0].get("rubric", [])
    source_criteria = [r.get("criterion") for r in rubric]
    points = case.get("criterion_points", [])
    check(f"{cid}: nombre de critères aligné", len(points) == len(rubric))
    check(f"{cid}: barème source inchangé",
          all(isinstance(r.get("points"), (int, float)) and r["points"] > 0 for r in rubric))
    check(f"{cid}: points dans les maxima",
          len(points) == len(rubric) and all(
              isinstance(v, (int, float)) and 0 <= v <= rubric[i]["points"]
              for i, v in enumerate(points)
          ))
    check(f"{cid}: total conforme",
          len(points) == len(rubric) and
          sum(points) <= float(matches[0].get("points", 0)) and
          abs(sum(r["points"] for r in rubric) - float(matches[0].get("points", 0))) < 1e-9)
    check(f"{cid}: réponse et justification présentes",
          bool(case.get("student_answer")) and bool(case.get("teacher_rationale")))
    check(f"{cid}: validation humaine requise", case.get("review_required") is True)

failed = [c for c in checks if not c[1]]
print("AUDIT DU JEU DE RÉFÉRENCE — SANS APPEL API")
for label, ok, detail in checks:
    print(("OK   " if ok else "ÉCHEC ") + label + (f" — {detail}" if detail else ""))
print(f"Contrôles réussis : {len(checks)-len(failed)}/{len(checks)}")
print(f"Cas de référence : {len(fixture.get('cases', []))}")
print("ATTENTION : annotations proposées, non validées par un enseignant.")
sys.exit(1 if failed else 0)
