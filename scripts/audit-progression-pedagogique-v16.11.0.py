#!/usr/bin/env python3
import json,re,sys,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/"index.html").read_text(encoding="utf-8")
a=s.index("const DATA=")+len("const DATA=")
depth=0; instr=False; esc=False
for j,c in enumerate(s[a:],a):
    if instr:
        if esc: esc=False
        elif c=="\\": esc=True
        elif c=="\"": instr=False
    else:
        if c=="\"": instr=True
        elif c in "{[": depth+=1
        elif c in "}]":
            depth-=1
            if depth==0: end=j+1; break
data=json.loads(s[a:end])
expected={"fr":8,"math":9,"sci":8,"nl":10}
for subject,count in expected.items():
    chapters=data[subject]["chapters"]
    assert len(chapters)==count,(subject,len(chapters),count)
    ids=[c["id"] for c in chapters]
    assert len(ids)==len(set(ids)),f"IDs dupliqués: {subject}"
    for c in chapters:
        assert c.get("lessonSections"),f"Cours sans section: {subject}/{c['id']}"
        assert all(x.get("title") and x.get("body") for x in c["lessonSections"]),f"Section incomplète: {subject}/{c['id']}"
rows=list(csv.DictReader(open(ROOT/"MATRICE_PRE-REQUIS_PROGRESSIONS_V16.11.0.csv",encoding="utf-8-sig"),delimiter=";"))
assert len(rows)==35,len(rows)
assert {r["Matiere"] for r in rows}==set(expected)
print("PASS: structure, identifiants, sections pédagogiques et matrice (35 chapitres).")
