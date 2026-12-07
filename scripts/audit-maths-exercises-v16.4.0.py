#!/usr/bin/env python3
"""Contrôles structurels de la banque maths Cap-CE1D V16.4.0."""
import json, re, sys
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"index.html"
s=p.read_text()
m=re.search(r'<script[^>]*>(const DATA=.*?)</script>',s,re.S)
assert m, "DATA absent"
data=json.JSONDecoder().raw_decode(m.group(1)[len('const DATA='):])[0]
chapters=data["math"]["chapters"]
questions=[(c,q) for c in chapters for q in c["questions"]]
errors=[]
for chapter,q in questions:
 tid=q.get("taxonomy",{}).get("id","?"); typ=q.get("taxonomy",{}).get("exerciseType")
 if not q.get("prompt","").strip() or not q.get("explanation","").strip(): errors.append(f"{tid}: prompt/explication absent")
 if q.get("difficulty") not in (1,2,3): errors.append(f"{tid}: difficulté invalide")
 choices=q.get("choices")
 if isinstance(choices,list):
  ans=q.get("answer")
  if typ=="multi":
   if not isinstance(ans,list) or not ans or any(not isinstance(i,int) or i<0 or i>=len(choices) for i in ans) or len(set(ans))!=len(ans): errors.append(f"{tid}: réponses multiples invalides")
  elif typ=="choice":
   if not isinstance(ans,int) or ans<0 or ans>=len(choices): errors.append(f"{tid}: index QCM invalide")
  if len(set(map(str,choices)))!=len(choices): errors.append(f"{tid}: propositions dupliquées")
assert len(chapters)==9 and len(questions)==285, (len(chapters),len(questions))
if errors:
 print("FAIL",*errors,sep="\n"); sys.exit(1)
print(f"PASS: {len(chapters)} chapitres, {len(questions)} exercices ; consignes/explications, difficultés, QCM, réponses multiples et propositions vérifiés.")
