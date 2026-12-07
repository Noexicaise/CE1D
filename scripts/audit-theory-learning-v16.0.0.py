#!/usr/bin/env python3
import re,json,sys,html,collections
p='index.html';s=open(p,encoding='utf-8').read();m=re.search(r'const DATA=(\{.*?\});const PROGRESS_KEY=',s,re.S)
assert m,'DATA non trouvé';d=json.loads(m.group(1))
expected={'fr':(8,202),'math':(9,285),'sci':(8,152),'nl':(10,226)}
checks=[]
for sub,(nchap,nq) in expected.items():
 v=d[sub];assert len(v['chapters'])==nchap; qs=sum(len(c.get('questions',[])) for c in v['chapters']);assert qs==nq
 for c in v['chapters']:
  for field in ['objective','skills','lessonLead','lessonExample','lessonMistake','lessonMethod','lessonCheck']:
   assert c.get(field),f"{sub}/{c['id']} : {field} absent"
  assert len(c.get('lessonSections') or [])>=5,f"{sub}/{c['id']} : moins de 5 sections"
  for q in c.get('questions',[]):
   assert q.get('taxonomy',{}).get('learningStage')=='practice',f"Question reclassée sans audit : {sub}/{c['id']}"
 checks.append(f'{sub}: {nchap} chapitres, {nq} questions et guidage complet')
assert sum(len(v['chapters']) for v in d.values() if isinstance(v,dict) and 'chapters' in v)==35
assert 'Version <strong>16.0.0</strong>' in s
print('\n'.join(checks));print('PASS: 35 chapitres, 865 questions, structure du guidage vérifiée.')
