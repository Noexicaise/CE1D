#!/usr/bin/env python3
"""Audit des barèmes des réponses construites Cap-CE1D."""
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
else:
    raise SystemExit("DATA introuvable ou JSON incomplet")

total_written=0
errors=[]
summary=[]
for subject in ("fr","math","sci","nl"):
    questions=[q for ch in data[subject]["chapters"] for q in ch.get("questions",[])]
    written=[q for q in questions if q.get("type")=="written"]
    total_written += len(written)
    criterion_count=0
    for index,q in enumerate(written,1):
        rubric=q.get("rubric") or []
        criterion_count += len(rubric)
        qid=q.get("taxonomy",{}).get("id") or f"{subject}:written-{index}"
        if not rubric:
            errors.append(f"{qid}: barème absent")
            continue
        points=float(q.get("points") or 0)
        rubric_total=sum(float(r.get("points") or 0) for r in rubric)
        if abs(points-rubric_total)>1e-8:
            errors.append(f"{qid}: total question={points}, somme critères={rubric_total}")
        for n,r in enumerate(rubric,1):
            if not str(r.get("criterion","")).strip():
                errors.append(f"{qid}: critère {n} sans description")
            if float(r.get("points") or 0)<0:
                errors.append(f"{qid}: critère {n} avec points négatifs")
    summary.append((subject,len(written),criterion_count))
print("Matière | réponses construites | critères")
for row in summary:
    print(f"{row[0]} | {row[1]} | {row[2]}")
print("TOTAL réponses construites:",total_written)
print("TOTAL critères:",sum(x[2] for x in summary))
print("ERREURS:",len(errors))
for e in errors: print(" -",e)
if errors: raise SystemExit(1)

# Guardrail: the long-exam route must pass the correct language to the evaluator.
exam_line=next((line for line in src.splitlines() if "aiBtn.onclick=async" in line), "")
if "language:(currentQuestion.subject||currentSubject)==='nl'?'nl':'fr'" not in exam_line:
    raise SystemExit("La correction IA des examens ne transmet pas la langue de la matière.")
print("Contrôle de routage linguistique examen: OK")
