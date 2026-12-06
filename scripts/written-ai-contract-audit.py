#!/usr/bin/env python3
"""Contrôle du contrat entre les parcours d'écriture et la fonction correct-writing."""
from pathlib import Path
import json, re, collections, sys

ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/"index.html").read_text(encoding="utf-8")
edge=(ROOT/"supabase/functions/correct-writing/index.ts").read_text(encoding="utf-8")

# Extraire le DATA JSON embarqué sans évaluer le JavaScript.
start=src.index("const DATA=")+len("const DATA=")
depth=0; instr=False; esc=False
for i in range(start,len(src)):
    c=src[i]
    if instr:
        if esc: esc=False
        elif c=="\\\\": esc=True
        elif c=='"': instr=False
    else:
        if c=='"': instr=True
        elif c in "{[": depth+=1
        elif c in "}]":
            depth-=1
            if depth==0:
                data=json.loads(src[start:i+1]); break
else:
    raise SystemExit("DATA introuvable")

errors=[]
written=0
for subject in ("fr","math","sci","nl"):
    for chapter in data[subject]["chapters"]:
        for q in chapter.get("questions",[]):
            if q.get("type")!="written": continue
            written+=1
            rubric=q.get("rubric") or []
            def make_id(r, i):
                explicit=r.get("criterion_id") or r.get("criterionId") or r.get("id")
                if explicit: return str(explicit)[:120]
                criterion=str(r.get("criterion") or "")[:300]
                import unicodedata
                slug=unicodedata.normalize("NFD",criterion.lower())
                slug="".join(ch for ch in slug if not unicodedata.combining(ch))
                slug=re.sub(r"[^a-z0-9]+","-",slug).strip("-")[:60]
                return f"criterion-{i+1}-{slug}"[:120]
            ids=[make_id(r,i) for i,r in enumerate(rubric)]
            if len(ids)!=len(set(ids)): errors.append(f"{subject}/{q.get('taxonomy',{}).get('id')}: identifiants générés dupliqués")


# Contrat du parcours d'examen long : doit transmettre le corrigé, l'explication,
# la matière, la langue et le barème en mode critère.
exam_pos=src.find("functions.invoke('correct-writing',{body:{mode:'rubric',prompt:q.prompt,answer:String(examAnswers[i]||'')")
exam_call=src[exam_pos:exam_pos+650] if exam_pos>=0 else ""

required=("mode:'rubric'","prompt:q.prompt","answer:String(examAnswers[i]||'')",
          "rubric:q.rubric||[]","points:q.points","subject:","expectedAnswer:String(q.answer??'')",
          "explanation:String(q.explanation||'')","language:(q.subject||currentSubject)==='nl'?'nl':'fr'")
for token in required:
    if token not in exam_call: errors.append(f"appel examen : champ manquant {token}")

# Les parcours d'entraînement doivent continuer à envoyer les mêmes références pédagogiques.
for token in ("expectedAnswer:String(q.answer??'')","explanation:String(q.explanation||'')",
              "language:currentSubject==='nl'?'nl':'fr'"):
    if token not in src: errors.append(f"parcours entraînement : champ manquant {token}")

# Le backend doit exploiter les champs transmis et préserver les plafonds.
for token in ("body.expectedAnswer","body.explanation","body.language",
              "Math.min(source.points, Number(c.suggested_points) || 0)",
              "feedback.criteria = rubric.map"):
    if token not in edge: errors.append(f"backend : contrat ou garde-fou absent ({token})")

print(f"Questions à réponse construite examinées : {written}")
print("Contrat examen : mode rubric, consigne, réponse, barème, corrigé, explication, matière et langue")
print("Contrat entraînement : corrigé, explication et langue")
print("Backend : champs consommés et plafonnement des critères vérifiés")
print("Identifiants de critères : identifiants explicites ou générés uniques au sein de chaque question")
print("ANOMALIES :",len(errors))
for e in errors: print(" -",e)
if errors: sys.exit(1)
