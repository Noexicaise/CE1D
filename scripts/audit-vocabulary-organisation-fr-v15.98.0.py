#!/usr/bin/env python3
import json,re,sys
s=open("index.html",encoding="utf-8").read(); marker="const DATA="; i=s.index(marker)+len(marker); depth=0; q=False; esc=False
for j in range(i,len(s)):
 c=s[j]
 if q:
  if esc: esc=False
  elif c=="\\": esc=True
  elif c=="\"": q=False
 else:
  if c=="\"": q=True
  elif c=="{": depth+=1
  elif c=="}":
   depth-=1
   if depth==0: break
D=json.loads(s[i:j+1]); chapters={c["id"]:c for c in D["fr"]["chapters"]}
assert len(chapters["vocabulaire"]["questions"])==15
assert len(chapters["organisation"]["questions"])==15
v=chapters["vocabulaire"]["questions"]
assert v[3]["choices"][1]=="Effroi" and "champ lexical" in v[3]["explanation"]
assert "administration communale" in v[5]["prompt"] and "courant et soigné" in v[5]["choices"][1]
assert "ne garantit pas" in v[12]["explanation"]
for cid in ("vocabulaire","organisation"):
 for q in chapters[cid]["questions"]:
  assert q.get("prompt") and q.get("explanation") and q.get("points",0)>0
  if q["type"]=="choice": assert len(q["choices"])>=2 and 0<=q["answer"]<len(q["choices"])
  if q["type"]=="written": assert sum(r["points"] for r in q["rubric"])==q["points"]
print("V15.98.0 : 30 questions contrôlées ; 15 vocabulaire + 15 organisation ; 3 corrections ciblées ; barèmes cohérents.")
