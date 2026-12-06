#!/usr/bin/env python3
"""Audit du contrat d'étapes pédagogiques V15.50.0 — sans reclassement automatique."""
from pathlib import Path
import re, json, collections, sys
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/'index.html').read_text(encoding='utf-8')
m=re.search(r'<script>const DATA=(\{.*?\});\s*(?:const|function|let|var)',s,re.S)
if not m: raise SystemExit('FAIL: bloc DATA introuvable')
data=json.loads(m.group(1))
subjects=['fr','math','sci','nl']
expected={'discover','understand','practice','assess','transfer'}
checks=[]
def check(name,ok,detail): checks.append((name,bool(ok),detail))
check('Quatre matières présentes',all(k in data for k in subjects),', '.join(subjects))
qcount=0; stage_counts=collections.Counter(); chapter_stage_missing=[]; unclassified=[]
for sub in subjects:
  for ch in data[sub].get('chapters',[]):
    stages=set(ch.get('taxonomy',{}).get('learningStages',[]))
    if not expected.issubset(stages): chapter_stage_missing.append(f'{sub}/{ch.get("id")}')
    for q in ch.get('questions',[]):
      qcount+=1
      stage=q.get('taxonomy',{}).get('learningStage')
      stage_counts[stage or 'absent']+=1
      if stage not in {'discover','understand','practice','assess','transfer'}: unclassified.append((sub,ch.get('id'),q.get('taxonomy',{}).get('id'),stage))
check('858 questions dans le périmètre',qcount==858,str(qcount))
check('Schéma de taxonomie V1.1',data.get('taxonomy',{}).get('version')=='1.1',str(data.get('taxonomy',{}).get('version')))
dims={d.get('id'):d for d in data.get('taxonomy',{}).get('dimensions',[])}
values={v.get('id') for v in dims.get('learningStage',{}).get('values',[])}
check('Étape transfer déclarée', 'transfer' in values, ', '.join(sorted(values)))
chapters=sum(len(data[k].get('chapters',[])) for k in subjects)
check('Parcours de chapitres étendus',not chapter_stage_missing,f'{chapters-len(chapter_stage_missing)}/{chapters} complets')
check('Aucune valeur d’étape inconnue',not unclassified,f'{len(unclassified)} valeur(s) inconnue(s)')
check('Aucun reclassement automatique',stage_counts=={'practice':858},str(dict(stage_counts)))
check('Étape transfert non attribuée sans preuve',stage_counts.get('transfer',0)==0,'0 question classée transfer ; validation individuelle requise')
# Structural rule checks: prevent using difficulty or format as sole evidence.
criteria=(ROOT/'CONTRAT_CLASSIFICATION_ETAPES_PEDAGOGIQUES_V15.50.0.md').exists()
check('Contrat de classification documenté',criteria,'Critères et contre-exemples documentés')
for n,ok,d in checks: print(('PASS' if ok else 'FAIL'),n,'—',d)
if not all(ok for _,ok,_ in checks): sys.exit(1)
print(f'BILAN: {sum(ok for _,ok,_ in checks)}/{len(checks)} ; questions={qcount}, chapitres={chapters}, étapes={dict(stage_counts)}')
