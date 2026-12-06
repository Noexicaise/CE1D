#!/usr/bin/env python3
"""Audit statique ciblé de la précision des barèmes de production orale néerlandaise."""
from pathlib import Path
import json, re
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/"index.html").read_text(encoding="utf-8")
FIXTURE=ROOT/"fixtures/ai-grading-reference-cases-v15.38.0.json"

def extract():
    marker="const DATA="
    start=HTML.index(marker)+len(marker)
    depth=0; ins=False; esc=False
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

data=extract()
expected={
"spreken-q011":"prénom ou ton nom",
"spreken-q012":"ville ou le lieu",
"spreken-q013":"activité",
"spreken-q014":"moyen de transport",
"spreken-q015":"matière scolaire",
"spreken-q016":"passé",
"spreken-q017":"futur",
"spreken-q018":"heure",
"spreken-q019":"aliment ou un plat",
"spreken-q020":"avec qui",
"spreken-q021":"temps qu'il fait",
"spreken-q022":"genre musical",
"spreken-q023":"fréquence",
"spreken-q024":"métier",
"spreken-q025":"raison simple",
}
found={}
for chapter in data["nl"].get("chapters",[]):
    for q in chapter.get("questions",[]):
        qid=q.get("taxonomy",{}).get("id")
        if qid in expected: found[qid]=q
checks=[]
for qid, phrase in expected.items():
    q=found.get(qid)
    checks.append((qid+" présent",q is not None))
    checks.append((qid+" barème ciblé",bool(q and len(q.get("rubric",[]))==1 and phrase.lower() in q["rubric"][0].get("criterion","").lower())))
    checks.append((qid+" total 1 point",bool(q and sum(x.get("points",0) for x in q.get("rubric",[]))==q.get("points")==1)))
    checks.append((qid+" tolérance aux formulations équivalentes",bool(q and re.search(r"équivalent|toute réponse|toute formulation|toute matière|toute description|toute raison|toute activité",q["rubric"][0]["criterion"],re.I))))
fixture=json.loads(FIXTURE.read_text(encoding="utf-8"))
checks.append(("corpus 14 cas",len(fixture.get("cases",[]))==14))
checks.append(("corpus non validé explicitement",fixture.get("status")=="annotations_proposees_non_validees_par_un_enseignant"))
for label,ok in checks: print(("OK   " if ok else "FAIL ")+label)
print(f"Contrôles réussis : {sum(ok for _,ok in checks)}/{len(checks)}")
raise SystemExit(0 if all(ok for _,ok in checks) else 1)
