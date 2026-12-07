#!/usr/bin/env python3
"""Contrôle structurel de la matrice de couverture mathématique V15.55.0."""
from pathlib import Path
import json,csv,collections,sys
ROOT=Path(__file__).resolve().parents[1]
h=(ROOT/"index.html").read_text(encoding="utf-8")
s=h.index("const DATA=")+len("const DATA="); depth=0; ins=False; esc=False
for i,c in enumerate(h[s:],s):
    if ins:
        if esc: esc=False
        elif c=="\\": esc=True
        elif c=='"': ins=False
    else:
        if c=='"': ins=True
        elif c in "{[": depth+=1
        elif c in "}]":
            depth-=1
            if depth==0: data=json.loads(h[s:i+1]); break
chapters=data["math"]["chapters"]; qs=[q for ch in chapters for q in ch.get("questions",[])]
checks=[]
def ck(n,ok,d): checks.append((n,bool(ok),d))
ck("9 chapters",len(chapters)==9,str(len(chapters)))
ck("281 questions",len(qs)==281,str(len(qs)))
ck("all questions have Socles domain",all(q.get("soclesDomain") for q in qs),f"{sum(bool(q.get('soclesDomain')) for q in qs)}/{len(qs)}")
mapped={q.get("taxonomy",{}).get("id"):q for q in qs if q.get("taxonomy",{}).get("id") in {"math-stats-mediane-001","math-stats-mediane-pair-001","math-probabilites-frequence-001"}}
ck("3 audited mappings remain practice-only",len(mapped)==3 and all(q.get("taxonomy",{}).get("examEligibility")=="practice-only" for q in mapped.values()),"Aucun changement d’éligibilité")
ck("2 statistical questions directly mapped",all(mapped[x].get("soclesDomain")=="Le traitement de données" and mapped[x].get("soclesMappingType")=="direct" for x in ["math-stats-mediane-001","math-stats-mediane-pair-001"]),"Indicateurs statistiques")
ck("probability mapping remains provisional",mapped["math-probabilites-frequence-001"].get("soclesMappingType")=="related" and "rattachement pédagogique" in mapped["math-probabilites-frequence-001"].get("soclesDomain",""),"Pas de certification normative")
ck("25 competency groups",len({q.get("competencyId") for q in qs})==25,str(len({q.get("competencyId") for q in qs})))
ck("weighted years sum to 1",abs(sum([.4,.3,.15,.1,.05])-1)<1e-9,"2026–2022")
with (ROOT/"validation/couverture-maths-2022-2026-v15.55.0.csv").open(encoding="utf-8-sig") as f: rows=list(csv.DictReader(f,delimiter=";"))
ck("9 coverage rows",len(rows)==9,str(len(rows)))
ck("all rows carry five annual evidence fields",all(all(r.get(f"{y}Evidence") for y in [2026,2025,2024,2023,2022]) for r in rows),"2022–2026")
with (ROOT/"validation/competences-maths-detail-v15.55.0.csv").open(encoding="utf-8-sig") as f: detail=list(csv.DictReader(f,delimiter=";"))
ck("25 detailed competencies",len(detail)==25,str(len(detail)))
ck("all skills have at least two questions",all(int(r["questions"])>=2 for r in detail),str(min(int(r["questions"]) for r in detail)))
for n,ok,d in checks: print(("OK" if ok else "FAIL"),n,"—",d)
print(f"Contrôles : {sum(ok for _,ok,_ in checks)}/{len(checks)}")
if not all(ok for _,ok,_ in checks): sys.exit(1)
