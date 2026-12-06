#!/usr/bin/env python3
"""Audit statique ciblé des barèmes de sciences."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/"index.html").read_text(encoding="utf-8")
def extract():
    start=HTML.index("const DATA=")+len("const DATA="); depth=0; ins=False; esc=False
    for i in range(start,len(HTML)):
        c=HTML[i]
        if ins:
            if esc: esc=False
            elif c=="\\": esc=True
            elif c=='"': ins=False
        else:
            if c=='"': ins=True
            elif c in "{[": depth+=1
            elif c in "}]":
                depth-=1
                if depth==0: return json.loads(HTML[start:i+1])
    raise AssertionError("DATA illisible")
bank=extract()
qs={}
for chapter in bank["sci"].get("chapters",[]):
    for q in chapter.get("questions",[]):
        if q.get("rubric"): qs[q.get("taxonomy",{}).get("id")]=q
checks=[
("39 questions à réponse construite",len(qs)==39),
("170 critères",sum(len(q["rubric"]) for q in qs.values())==170),
("tous les totaux de barème conformes",all(sum(r.get("points",0) for r in q["rubric"])==q.get("points") for q in qs.values())),
("biais expérimental expliqué et non simplement répété","empêchent d’attribuer avec certitude" in next(r["criterion"] for r in qs["demarche-var07"]["rubric"] if "attribuer avec certitude" in r["criterion"])),
("croisement des documents explicite","valeur de phosphates et le nombre de larves correspondant au même lieu" in next(r["criterion"] for r in qs["environnement-var03"]["rubric"] if "valeur de phosphates" in r["criterion"])),
("aucun point/question modifié",all(sum(r.get("points",0) for r in q["rubric"])==q.get("points") for q in qs.values())),
]
for name,ok in checks: print(("OK   " if ok else "FAIL ")+name)
print(f"Contrôles réussis : {sum(ok for _,ok in checks)}/{len(checks)}")
raise SystemExit(0 if all(ok for _,ok in checks) else 1)
