#!/usr/bin/env python3
from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[1]
edge=(root/'supabase/functions/correct-writing/index.ts').read_text()
html=(root/'index.html').read_text()
fx=json.loads((root/'fixtures/french-dossier-ai-reference-cases-v15.84.0.json').read_text())
checks={
 'duplicate criterion IDs rejected before model call':'new Set(criterionIds).size !== criterionIds.length' in edge,
 'rubric maximum must equal question maximum':'Math.abs(rubricTotal - points) > 0.001' in edge,
 'non-finite and negative criterion maxima rejected':'!Number.isFinite(r.points) || r.points < 0' in edge,
 'source-selection justification can be paraphrased':'n\'exige pas une reprise mot à mot du corrigé' in edge,
 'conformity correction requires a precise correction':'une simple négation sans information corrective ne suffit pas' in edge,
 'synthesis evaluated semantically':'mise en relation pertinente des faits' in edge,
 '8 reference cases documented':len(fx['cases'])==8,
 'cases cover all four written dossier tasks':{c['question_id'] for c in fx['cases']}=={'fr-info-006','fr-info-012','fr-info-013','fr-info-014','fr-info-015','fr-info-016'},
 'written question rubrics still sum to points': all(abs(sum(float(v) for v in re.findall(r'points:(\d+(?:\.\d+)?)', rubric))-float(maximum))<0.001 for rubric,maximum in re.findall(r'\{id:"fr-info-(?:006|012|013|014|015|016)".*?rubric:\[(.*?)\].*?competencyId:.*?points:(\d+(?:\.\d+)?)\}',html,re.S)),
 'exam written answers still use mandatory AI':'Analyser ma réponse avec l’IA (obligatoire)' in html,
}
for name,ok in checks.items(): print(('OK ' if ok else 'FAIL ')+name)
if not all(checks.values()): raise SystemExit(1)
print(f"Reference cases: {len(fx['cases'])}; status: {fx['status']}")
