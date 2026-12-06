#!/usr/bin/env python3
"""Contrôle de cohérence de l'audit pédagogique des mathématiques V15.51.0."""
from pathlib import Path
import re,json,csv,collections,sys
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/"index.html").read_text(encoding="utf-8")
m=re.search(r"<script>const DATA=(\{.*?\});\s*(?:const|function|let|var)",s,re.S)
if not m: raise SystemExit("FAIL: DATA absent")
d=json.loads(m.group(1)); qs=[q for ch in d["math"]["chapters"] for q in ch.get("questions",[])]
with (ROOT/"validation/classification-pedagogique-maths-v15.51.0.csv").open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f,delimiter=";"))
checks=[("281 questions mathématiques",len(qs)==281,str(len(qs))), ("CSV exhaustif",len(rows)==len(qs),str(len(rows))), ("Identifiants uniques",len({r["question_id"] for r in rows})==len(rows),"doublons absents"), ("Toutes les questions restent practice",all(q.get("taxonomy",{}).get("learningStage")=="practice" for q in qs),"aucun reclassement arbitraire"), ("Rapport présent",(ROOT/"AUDIT_CLASSIFICATION_PEDAGOGIQUE_MATHS_V15.51.0.md").exists(),"rapport détaillé")]
for n,ok,detail in checks: print(("PASS" if ok else "FAIL"),n,"—",detail)
if not all(x[1] for x in checks): sys.exit(1)
print(f"BILAN: {sum(x[1] for x in checks)}/{len(checks)}")
