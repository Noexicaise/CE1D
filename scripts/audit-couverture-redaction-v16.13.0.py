#!/usr/bin/env python3
import json,re,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text(encoding='utf-8')
a=s.index('const DATA=')+len('const DATA='); quoted=False; esc=False; depth=0
for j in range(a,len(s)):
 c=s[j]
 if quoted:
  if esc: esc=False
  elif c=='\\\\': esc=True
  elif c=='"': quoted=False
 else:
  if c=='"': quoted=True
  elif c in '[{': depth+=1
  elif c in ']}':
   depth-=1
   if depth==0: break
data=json.loads(s[a:j+1]); ch=next(x for x in data['fr']['chapters'] if x['id']=='redaction')
ids=[q.get('taxonomy',{}).get('id') for q in ch['questions']]
assert len(ids)==len(set(ids)), 'Identifiants de question dupliqués'
assert len(ch['questions'])==40, f"Attendu 40 questions, trouvé {len(ch['questions'])}"
for cid,qids in {'fr_redaction_planifier':['fr-redaction-q036','fr-redaction-q039'],'fr_redaction_coherer':['fr-redaction-q038','fr-redaction-q040']}.items():
 qs=[q for q in ch['questions'] if q.get('competencyId')==cid]
 assert len(qs)==2, f'{cid}: {len(qs)} questions'
 assert {q.get('taxonomy',{}).get('id') for q in qs}==set(qids), f'{cid}: mauvais ensemble d’IDs'
 for q in qs:
  assert q.get('type')=='written' and q.get('points')==4 and len(q.get('rubric',[]))==4, f"Barème/type invalide: {q.get('taxonomy',{}).get('id')}"
  assert sum(float(r.get('points',0)) for r in q['rubric'])==4, f"Total du barème invalide: {q.get('taxonomy',{}).get('id')}"
assert (root/'VERSION.txt').read_text().strip()=='16.13.0'
assert '16.13.0' in (root/'manifest.webmanifest').read_text()
assert 'v16-13-0' in (root/'service-worker.js').read_text()
assert 'Version <strong>16.13.0</strong>' in s
print('PASS: 40 questions rédaction, deux compétences à 2 questions distinctes, barèmes à 4 points, versions synchronisées.')
