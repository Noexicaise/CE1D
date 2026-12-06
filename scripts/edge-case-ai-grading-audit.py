#!/usr/bin/env python3
"""Audit statique des garde-fous de notation IA, sans appel réseau ni API."""
from pathlib import Path
import json, re, sys

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
SRC = (ROOT / "supabase/functions/correct-writing/index.ts").read_text(encoding="utf-8")

def extract_data():
    marker = "const DATA="
    start = HTML.index(marker) + len(marker)
    depth = 0; in_string = False; escaped = False
    for i in range(start, len(HTML)):
        c = HTML[i]
        if in_string:
            if escaped: escaped = False
            elif c == "\\": escaped = True
            elif c == '"': in_string = False
        else:
            if c == '"': in_string = True
            elif c in "{[": depth += 1
            elif c in "}]":
                depth -= 1
                if depth == 0:
                    return json.loads(HTML[start:i+1])
    raise AssertionError("DATA embarquée non terminée")

data = extract_data()
checks = []
def check(name, condition, detail=""):
    checks.append((name, bool(condition), detail))

# 1. Les garde-fous sémantiques doivent être présents dans le prompt rubric.
for phrase, label in [
    ("Crédit partiel", "Crédit partiel explicite"),
    ("Méthodes et formulations alternatives", "Méthodes alternatives"),
    ("Équivalence", "Équivalences mathématiques"),
    ("Erreur en cascade", "Non double-pénalisation en cascade"),
    ("Résultat et démarche", "Distinction résultat/démarche"),
    ("Unités et précision", "Unités conditionnelles"),
    ("Sciences", "Évaluation conceptuelle en sciences"),
    ("Preuves", "Preuves observables"),
    ("Barème", "Respect des maxima"),
]:
    check(label, phrase in SRC, phrase)

# 2. Contrôle du post-traitement serveur : plafonds, identifiants, critères omis.
check("Plafond individuel appliqué", "Math.min(source.points, Number(c.suggested_points)" in SRC)
check("Critères absents remis à zéro", "Ce critère n’a pas été évalué explicitement" in SRC)
check("Identifiants inconnus ignorés", "if (byId.has(id) && !received.has(id))" in SRC)
check("Doublons ignorés après la première occurrence", "!received.has(id)" in SRC)
check("Score recalculé depuis les critères", "feedback.criteria.reduce((sum: number, c: any) => sum + c.suggested_points, 0)" in SRC)
check("Plafond global appliqué", "Math.min(points, feedback.criteria.reduce" in SRC)

# 3. Scénarios fictifs ancrés dans deux vrais barèmes de la banque.
def all_questions(subject):
    for chapter in data[subject].get("chapters", []):
        for q in chapter.get("questions", []):
            yield chapter, q

pgcd = next(( (ch,q) for ch,q in all_questions("math") if "84 crayons" in q.get("prompt","") and q.get("rubric")), None)
science = next(( (ch,q) for ch,q in all_questions("sci") if "manchon en laine" in q.get("prompt","") and q.get("rubric")), None)
check("Barème réel mathématique PGCD disponible", pgcd is not None)
check("Barème réel scientifique protocole isolant disponible", science is not None)

def server_sanitize(rubric, raw, max_points):
    by_id = {r["criterion_id"]: r for r in rubric}
    received = {}
    for c in raw:
        cid = str(c.get("criterion_id") or "")
        if cid in by_id and cid not in received:
            received[cid] = c
    result = []
    for source in rubric:
        c = received.get(source["criterion_id"])
        value = max(0, min(source["points"], float(c.get("suggested_points") or 0))) if c else 0
        result.append((source["criterion_id"], value))
    return min(max_points, sum(v for _,v in result)), result

def make_rubric(q):
    return [{"criterion_id":f"crit-{i+1}","criterion":r["criterion"],"points":r["points"]} for i,r in enumerate(q["rubric"])]

# PGCD partial: method + correct gcd, missing per-bag quantities.
if pgcd:
    ch,q = pgcd; rubric = make_rubric(q)
    score, detail = server_sanitize(rubric, [
        {"criterion_id":"crit-1","suggested_points":1},
        {"criterion_id":"crit-2","suggested_points":1},
    ], q["points"])
    check("Cas PGCD partiel : critères démontrés conservés, critère absent à zéro",
          score == 2 and [v for _,v in detail] == [1,1,0], str((score,detail)))

# Over-credit, negative score, unknown and duplicate IDs cannot inflate points.
if pgcd:
    ch,q = pgcd; rubric = make_rubric(q)
    score, detail = server_sanitize(rubric, [
        {"criterion_id":"crit-1","suggested_points":99},
        {"criterion_id":"crit-1","suggested_points":1},
        {"criterion_id":"crit-2","suggested_points":-5},
        {"criterion_id":"alien","suggested_points":100},
        {"criterion_id":"crit-3","suggested_points":1},
    ], q["points"])
    check("Cas anti-surinflation : dépassement, doublon et ID inconnu neutralisés",
          score == 2 and [v for _,v in detail] == [1,0,1], str((score,detail)))

# Science partial: preserve evidenced criteria while leaving absent parts at zero.
if science:
    ch,q = science; rubric = make_rubric(q)
    score, detail = server_sanitize(rubric, [
        {"criterion_id":"crit-1","suggested_points":1},
        {"criterion_id":"crit-2","suggested_points":0.5},
        {"criterion_id":"crit-3","suggested_points":1},
        {"criterion_id":"crit-4","suggested_points":1},
    ], q["points"])
    check("Cas sciences partiel : sous-points permis et critères non démontrés à zéro",
          score == 3.5 and [v for _,v in detail] == [1,.5,1,1,0,0], str((score,detail)))

# 4. Check bank integrity relevant to written-answer assessment.
written = []
for subject in ("fr","math","sci","nl"):
    for ch,q in all_questions(subject):
        if q.get("type") == "written":
            written.append((subject,q))
missing = [(s,q) for s,q in written if not q.get("rubric")]
bad_sums = [(s,q) for s,q in written if q.get("rubric") and sum(float(r.get("points",0)) for r in q["rubric"]) != float(q.get("points",0))]
check("Réponses construites : barèmes présents", len(missing) == 0, f"{len(written)} réponses construites; {len(missing)} sans barème")
check("Réponses construites : somme des critères conforme", len(bad_sums) == 0, f"{len(bad_sums)} écart(s)")

failed = [x for x in checks if not x[1]]
report = [
    "# Audit des cas limites de notation IA — V15.33.0",
    "",
    "Audit local et statique. Aucun appel réseau, Supabase ou OpenAI n'a été effectué.",
    "Les cas fictifs vérifient le post-traitement déterministe du backend, pas la qualité sémantique réelle du modèle.",
    "",
    f"- Contrôles réussis : {len(checks)-len(failed)}/{len(checks)}",
    f"- Réponses construites examinées : {len(written)}",
    f"- Barèmes absents : {len(missing)}",
    f"- Écarts entre somme des critères et maximum : {len(bad_sums)}",
    "",
    "## Résultats",
    "",
]
for name, ok, detail in checks:
    report.append(f"- [{'x' if ok else ' '}] **{name}**" + (f" — {detail}" if detail else ""))
report += [
    "",
    "## Limites pédagogiques",
    "",
    "- Le serveur borne les points et neutralise les identifiants inconnus, les doublons et les critères omis.",
    "- Ces garde-fous ne prouvent pas qu'un modèle reconnaîtra correctement une méthode alternative ou une erreur en cascade.",
    "- La validation sémantique nécessite des réponses de référence annotées par des enseignants. Elle n'a pas été simulée par un appel API afin de préserver le quota.",
    "- Les scénarios PGCD et sciences sont des réponses fictives construites à partir des critères réels de la banque.",
    "",
]
(ROOT / "AUDIT_CAS_LIMITES_NOTATION_IA_V15.33.0.md").write_text("\n".join(report), encoding="utf-8")
print("\\n".join(report))
sys.exit(1 if failed else 0)
