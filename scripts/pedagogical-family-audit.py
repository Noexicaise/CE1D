#!/usr/bin/env python3
"""Audit de répétition des familles d'exercices Cap-CE1D."""
from pathlib import Path
import json, re, collections
ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/"index.html").read_text(encoding="utf-8")
start=src.index("const DATA=")+len("const DATA=")
depth=0; instr=False; esc=False
for i in range(start,len(src)):
    c=src[i]
    if instr:
        if esc: esc=False
        elif c=="\\": esc=True
        elif c=='"': instr=False
    else:
        if c=='"': instr=True
        elif c in "{[": depth+=1
        elif c in "}]":
            depth-=1
            if depth==0:
                data=json.loads(src[start:i+1]); break
def norm(s):
    s=re.sub(r"<[^>]+>"," ",s or "").lower()
    s=re.sub(r"\s+"," ",s).strip()
    return s
total=0
for subject in ("fr","math","sci","nl"):
    questions=[q for ch in data[subject]["chapters"] for q in ch.get("questions",[])]
    total+=len(questions)
    prompts=collections.defaultdict(list)
    families=collections.defaultdict(list)
    for q in questions:
        t=q.get("taxonomy",{})
        prompts[norm(q.get("prompt",""))].append(t.get("id","sans-id"))
        families[(t.get("competency"),t.get("exerciseType"),t.get("level"))].append(t.get("id","sans-id"))
    duplicate=[(p,ids) for p,ids in prompts.items() if p and len(ids)>1]
    repeated=[(k,v) for k,v in families.items() if len(v)>=4]
    print(f"{subject}: {len(questions)} questions; {len(families)} familles compétence/type/niveau; {len(repeated)} familles avec >=4 items; {len(duplicate)} formulations strictement identiques")
    for p,ids in duplicate:
        print("  FORMULATION IDENTIQUE:",p[:100],"|",", ".join(ids))
print("TOTAL:",total)
