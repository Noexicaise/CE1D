#!/usr/bin/env python3
import json,pathlib,re
ROOT=pathlib.Path(__file__).resolve().parents[1]
s=(ROOT/"index.html").read_text(); i=s.index("const DATA=")+len("const DATA="); d=0; instr=False; esc=False
for j in range(i,len(s)):
 c=s[j]
 if instr:
  if esc: esc=False
  elif c=="\\": esc=True
  elif c==chr(34): instr=False
 else:
  if c==chr(34): instr=True
  elif c in "[{": d+=1
  elif c in "]}":
   d-=1
   if d==0: end=j+1; break
data=json.loads(s[i:end]); ch=next(x for x in data["fr"]["chapters"] if x["id"]=="redaction")
q=[x for x in ch["questions"] if x.get("taxonomy",{}).get("id")=="fr-redaction-q047"]; assert len(q)==1
q=q[0]; assert q["points"]==15 and sum(x["points"] for x in q["rubric"])==15
assert "20 et 25 lignes" in q["prompt"] and "narrateur" in q["prompt"] and "temps" in q["prompt"]
assert "fr-redaction-q047" in s[s.index("const longWritingIds="):s.index("const block2Writing=")]
assert "fr-redaction-q047" in s[s.index("const block2Writing="):s.index("return [...block1")]
for name,needle in [("VERSION.txt","16.24.0"),("manifest.webmanifest","16.24.0"),("service-worker.js","v16-24-0"),("README.md","16.24.0"),("CHANGELOG.md","16.24.0"),("AUDIT_CONFRONTATION_DETAILLEE_FRANCAIS_2022_V16.24.0.md","20 à 25 lignes")]: assert needle in (ROOT/name).read_text(),name
print("PASS — q047 unique, rubrique 15/15, consigne 20–25 lignes, générateur et versions synchronisés")
