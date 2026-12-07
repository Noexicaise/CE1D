#!/usr/bin/env python3
from pathlib import Path
import json, re, sys
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/'index.html').read_text(encoding='utf-8')
e=(ROOT/'supabase/functions/correct-writing/index.ts').read_text(encoding='utf-8')
start=s.index('const DATA=')+len('const DATA='); depth=0; ins=False; esc=False
for i in range(start,len(s)):
 c=s[i]
 if ins:
  if esc: esc=False
  elif c=='\\\\': esc=True
  elif c=='"': ins=False
 else:
  if c=='"': ins=True
  elif c in '[{': depth+=1
  elif c in ']}':
   depth-=1
   if depth==0: D=json.loads(s[start:i+1]); break
else: raise SystemExit('DATA illisible')
ch=next(x for x in D['fr']['chapters'] if x['id']=='redaction')
written=[q for q in ch['questions'] if q.get('type')=='written']
checks=[]
def ck(n,b): checks.append((n,bool(b)))
ck('toutes les réponses rédigées ont un corrigé indicatif',all(q.get('answer') for q in written))
ck('tous les barèmes rédigés totalisent le maximum',all(q.get('rubric') and abs(sum(r.get('points',0) for r in q['rubric'])-q.get('points',0))<0.001 for q in written))
q=next(q for q in written if q.get('taxonomy',{}).get('id')=='fr-redaction-q040')
ck('q040 conserve explicitement la classe et le choix des photos','en choisissant des photos anciennes' in q['answer'])
ck('q040 nomme explicitement l’exposition dans la reprise','L’exposition sera présentée' in q['answer'])
ck('q040 évite la reprise ambiguë','Elle la présentera' not in q['answer'])
for token in ('feedback.criteria = rubric.map','Math.min(source.points, Number(c.suggested_points) || 0)','new Set(criterionIds).size !== criterionIds.length','feedback.criteria.reduce((sum: number, c: any) => sum + c.suggested_points, 0)'):
 ck('garde-fou backend '+token,token in e)
for n,b in checks: print(('OK   ' if b else 'FAIL ')+n)
print(f'Résultat : {sum(b for _,b in checks)}/{len(checks)} ; {len(written)} réponses rédigées dans le chapitre')
sys.exit(0 if all(b for _,b in checks) else 1)
