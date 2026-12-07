#!/usr/bin/env python3
"""Audit ciblé des exercices d'échelle et de similitude — V15.56.0."""
from pathlib import Path
import json, math, re, sys
ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/"index.html").read_text(encoding="utf-8")
start=src.index("const DATA=")+len("const DATA=")
depth=0; instr=False; esc=False
for i,ch in enumerate(src[start:],start):
    if instr:
        if esc: esc=False
        elif ch=="\\": esc=True
        elif ch=='"': instr=False
    else:
        if ch=='"': instr=True
        elif ch in "{[": depth+=1
        elif ch in "}]":
            depth-=1
            if depth==0:
                data=json.loads(src[start:i+1]); break
chapter=next(c for c in data["math"]["chapters"] if c.get("id")=="proportion")
qs=chapter["questions"]
targets={q["id"]:q for q in qs if q.get("id","").startswith(("math-echelle-","math-agrandissement-","math-reduction-"))}
expected={
"math-echelle-carte-001":3,
"math-echelle-distance-002":3,
"math-agrandissement-aire-001":4,
"math-reduction-perimetre-aire-001":5,
"math-echelle-itineraire-003":4,
"math-echelle-comparer-plans-004":4,
"math-agrandissement-perimetre-002":4,
"math-reduction-echelle-plan-002":5}
errors=[]
for qid,pts in expected.items():
    q=targets.get(qid)
    if not q: errors.append(f"{qid}: absent"); continue
    if q.get("points")!=pts: errors.append(f"{qid}: points incorrects")
    if sum(x.get("points",0) for x in q.get("rubric",[]))!=pts: errors.append(f"{qid}: somme du barème incorrecte")
    if q.get("type")!="written": errors.append(f"{qid}: type non rédigé")
    if q.get("taxonomy",{}).get("examEligibility")!="practice-only": errors.append(f"{qid}: statut examen inattendu")
    if not q.get("inputLabel"): errors.append(f"{qid}: inputLabel absent")
# Independent numeric assertions.
checks={
"itinéraire_m":(3.2+2.5)*200,
"distance_plan_A_cm":2.4*25000,
"échelle_B":60000/1.5,
"agrandissement_périmètre_cm":2*(3.5*2+5*2),
"plan_jardin_largeur_cm":1800/300,
"plan_jardin_longueur_cm":1200/300,
"plan_jardin_périmètre_cm":2*(6+4)}
values={
"itinéraire_m":1140,"distance_plan_A_cm":60000,"échelle_B":40000,
"agrandissement_périmètre_cm":34,"plan_jardin_largeur_cm":6,
"plan_jardin_longueur_cm":4,"plan_jardin_périmètre_cm":20}
for k,v in values.items():
    if not math.isclose(checks[k],v,rel_tol=0,abs_tol=1e-9): errors.append(f"{k}: calcul indépendant incorrect")
print(f"Questions ciblées : {len(targets)} (attendu : 8)")
print(f"Nouvelles questions V15.56.0 : {sum(qid in targets for qid in ('math-echelle-itineraire-003','math-echelle-comparer-plans-004','math-agrandissement-perimetre-002','math-reduction-echelle-plan-002'))}")
print(f"Contrôles structurels et numériques : {len(expected)+len(values)}")
print("Résultat :", "PASS" if not errors else "FAIL")
for e in errors: print(" -",e)
sys.exit(bool(errors))
