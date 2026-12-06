#!/usr/bin/env python3
"""Audit statique des barèmes français — Cap-CE1D V15.41.0."""
import json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/"index.html").read_text(encoding="utf-8")
m=re.search(r"const DATA\s*=\s*",html)
if not m: raise SystemExit("ERREUR: DATA introuvable")
i=m.end()
while i<len(html) and html[i].isspace(): i+=1
op=html[i]; cl="}" if op=="{" else "]"
depth=0; quoted=False; escaped=False; end=None
for j in range(i,len(html)):
    c=html[j]
    if quoted:
        if escaped: escaped=False
        elif c=="\\\\": escaped=True
        elif c=='"': quoted=False
    else:
        if c=='"': quoted=True
        elif c==op: depth+=1
        elif c==cl:
            depth-=1
            if depth==0: end=j+1; break
data=json.loads(html[i:end])
fr=data["fr"]; rows=[]
for chapter in fr["chapters"]:
    for q in chapter.get("questions",[]):
        if q.get("rubric"):
            rows.append((chapter["title"],q))
assert len(rows)==24, f"24 questions attendues, trouvé {len(rows)}"
criteria=sum(len(q["rubric"]) for _,q in rows)
assert criteria==106, f"106 critères attendus, trouvé {criteria}"
errors=[]
for chapter,q in rows:
    pts=sum(float(x.get("points",0)) for x in q["rubric"])
    if abs(pts-float(q.get("points",0)))>1e-8:
        errors.append((q.get("taxonomy",{}).get("id"),"total points",pts,q.get("points")))
    for c in q["rubric"]:
        if not str(c.get("criterion","")).strip() or float(c.get("points",0))<=0:
            errors.append((q.get("taxonomy",{}).get("id"),"critère vide ou points non positifs"))
assert len(fr["chapters"][0]["questions"])==35
print(f"24 questions, {criteria} critères, 35 exercices de compréhension : OK")
if errors:
    print(errors); raise SystemExit(1)
print("Sommes des barèmes et présence des critères : 0 anomalie")
