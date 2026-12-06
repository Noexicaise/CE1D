#!/usr/bin/env python3
"""Audit statique ciblé des barèmes de mathématiques."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/"index.html").read_text(encoding="utf-8")
def data():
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
bank=data()
qs={}
for chapter in bank["math"].get("chapters",[]):
    for q in chapter.get("questions",[]):
        if q.get("rubric"): qs[q.get("taxonomy",{}).get("id")]=q
checks=[
("44 questions à réponse construite",len(qs)==44),
("156 critères",sum(len(q["rubric"]) for q in qs.values())==156),
("tous les totaux de barème conformes",all(sum(r.get("points",0) for r in q["rubric"])==q.get("points") for q in qs.values())),
("rapport sirop/eau contrôlé", "rapport sirop/eau est bien 3/8" in qs["math-proportion-multi-001"]["rubric"][-1]["criterion"]),
("somme totale 2,2 L contrôlée", "totalisent 2,2 L" in qs["math-proportion-multi-001"]["rubric"][-1]["criterion"]),
("interprétation statistique explicite", "1,8 livre en moyenne par élève" in qs["math-donnees-multi-001"]["rubric"][-1]["criterion"]),
("population de 20 élèves explicitée", "65 % des 20 élèves" in qs["math-donnees-multi-001"]["rubric"][-1]["criterion"]),
]
for name,ok in checks: print(("OK   " if ok else "FAIL ")+name)
print(f"Contrôles réussis : {sum(ok for _,ok in checks)}/{len(checks)}")
raise SystemExit(0 if all(ok for _,ok in checks) else 1)
