#!/usr/bin/env python3
import json,re,sys
from pathlib import Path
s=(Path(__file__).resolve().parents[1]/"index.html").read_text()
m=re.search(r'<script[^>]*>(const DATA=.*?)</script>',s,re.S); assert m
d=json.JSONDecoder().raw_decode(m.group(1)[len('const DATA='):])[0]
qs=[q for c in d["math"]["chapters"] for q in c["questions"]]
oldh="Repère les données utiles et applique la méthode du cours."; oldr="Reprends la méthode expliquée dans le cours, puis refais un exercice du même type."
assert len(d["math"]["chapters"])==9 and len(qs)==285
assert all(q.get("hint","").strip() and q.get("remediation","").strip() for q in qs)
assert not any(q.get("hint")==oldh or q.get("remediation")==oldr for q in qs)
assert all(q["hint"]!=q["remediation"] for q in qs)
print(f"PASS: {len(qs)} exercices ; indices/remédiations présents et contextualisés ; aucun texte générique initial restant.")
