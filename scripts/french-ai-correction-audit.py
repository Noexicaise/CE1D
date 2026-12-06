#!/usr/bin/env python3
"""Audit statique du contrat de correction IA en français — V15.42.0."""
import json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
src=(ROOT/"supabase/functions/correct-writing/index.ts").read_text(encoding="utf-8")
html=(ROOT/"index.html").read_text(encoding="utf-8")
checks={
 "guardrail anti double pénalisation":"Double pénalisation interdite" in src,
 "séparation contenu / langue":"Sépare le contenu attendu" in src,
 "protection du contenu malgré faute linguistique":"conserve les points de contenu" in src,
 "formulations alternatives":"Accepte les formulations, exemples et interprétations différents" in src,
 "longueur non notée sans critère":"Une longueur demandée dans la consigne ne constitue pas" in src,
 "pas de pénalités cumulatives non annoncées":"pénalités cumulatives non annoncées" in src,
 "règles limitées au mode rubric français":'mode === "rubric" && language === "fr"' in src,
 "critères inconnus ignorés":"if (byId.has(id) && !received.has(id))" in src,
 "critères dupliqués non comptés deux fois":"!received.has(id)" in src,
 "points bornés au maximum du critère":"Math.min(source.points, Number(c.suggested_points) || 0)" in src,
 "critères omis ramenés à zéro":"suggested_points: 0" in src,
 "score global recalculé depuis les critères":"feedback.criteria.reduce((sum: number, c: any) => sum + c.suggested_points, 0)" in src,
 "score IA obligatoire en examen écrit":"examAiScores[questionIndex]=earned" in html and "L’analyse IA est obligatoire pour valider cette réponse construite." in html,
 "auto-évaluation informative uniquement":"La grille d’auto-évaluation reste informative et n’influence pas les points." in html
}
for name,ok in checks.items(): print(("OK   " if ok else "ECHEC ")+name)
fixture=json.loads((ROOT/"fixtures"/"french-ai-correction-scenarios-v15.42.0.json").read_text(encoding="utf-8"))
assert len(fixture["cases"])==6
assert fixture["status"]=="scenarios_de_reference_non_executes_sur_le_modele"
# Pure local tests of the server-side normalization contract; no network/API call.
rubric=[{"criterion_id":"a","criterion":"Contenu","points":2},{"criterion_id":"b","criterion":"Langue","points":1}]
model=[{"criterion_id":"a","suggested_points":4},{"criterion_id":"a","suggested_points":1},{"criterion_id":"unknown","suggested_points":9}]
by_id={r["criterion_id"]:r for r in rubric}; received={}
for c in model:
    cid=c["criterion_id"]
    if cid in by_id and cid not in received: received[cid]=c
normalized=[]
for r in rubric:
    c=received.get(r["criterion_id"])
    normalized.append(max(0,min(r["points"],float(c["suggested_points"]))) if c else 0)
assert normalized==[2,0] and sum(normalized)==2
print("OK   simulation locale : doublons, identifiants inconnus, plafonds, critère omis")
print(f"Scénarios documentés : {len(fixture['cases'])} (non exécutés sur le modèle)")
print(f"Contrôles réussis : {sum(checks.values())}/{len(checks)}")
if not all(checks.values()): raise SystemExit(1)
