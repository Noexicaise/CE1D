#!/usr/bin/env python3
import json,re,pathlib,csv
ROOT=pathlib.Path(__file__).resolve().parents[1]
s=(ROOT/"index.html").read_text()
i=s.index("const DATA=")+len("const DATA=")
while s[i].isspace(): i+=1
d=0; instr=False; esc=False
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
data=json.loads(s[i:end])
ch=next(x for x in data["fr"]["chapters"] if x["id"]=="redaction")
qs=[q for q in ch["questions"] if q.get("taxonomy",{}).get("id")=="fr-redaction-q046"]
assert len(qs)==1
q=qs[0]
assert q["points"]==15 and sum(x["points"] for x in q["rubric"])==15
assert "180 mots" in q["prompt"] and "site internet de ton école" in q["prompt"]
assert "courriel" not in q["prompt"].lower()
assert "fr-redaction-q046" in s[s.index("const longWritingIds="):s.index("const block2Writing=")]
assert len({x.get("taxonomy",{}).get("id") for x in ch["questions"]})==len(ch["questions"])
for name,needle in [("VERSION.txt","16.23.0"),("manifest.webmanifest","16.23.0"),("service-worker.js","v16-23-0"),("README.md","16.23.0"),("CHANGELOG.md","16.23.0"),("AUDIT_CONFRONTATION_DETAILLEE_FRANCAIS_2023_V16.23.0.md","180 mots")]: assert needle in (ROOT/name).read_text(), name
print("PASS — q046 unique, rubrique 15/15, 180 mots, format site web sans courriel, générateur et versions synchronisés")
