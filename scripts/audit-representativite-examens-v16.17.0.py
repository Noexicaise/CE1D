#!/usr/bin/env python3
import json,re,csv,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text(encoding='utf-8')
pos=s.index('const DATA=')+len('const DATA='); start=s.index('{',pos); depth=0; quoted=False; esc=False
for i in range(start,len(s)):
 c=s[i]
 if quoted:
  if esc: esc=False
  elif c=='\\\\': esc=True
  elif c=='\"': quoted=False
 else:
  if c=='\"': quoted=True
  elif c=='{': depth+=1
  elif c=='}':
   depth-=1
   if depth==0: end=i+1; break
data=json.loads(s[start:end])
checks=[]
def check(name,ok): checks.append((name,bool(ok)))
for sub in ('fr','math','sci','nl'):
 qs=[q for ch in data[sub]['chapters'] for q in ch.get('questions',[])]
 ids=[q.get('taxonomy',{}).get('id') or q.get('id') for q in qs]
 check(f'{sub}: identifiants présents et uniques',all(ids) and len(ids)==len(set(ids)))
check('générateur équilibré filtre practice-only en amont','q?.taxonomy?.examEligibility!==\"practice-only\"&&!excluded.has(examQuestionId(q))' in s)
check('pool complément équilibré filtre practice-only','filter(q=>q?.taxonomy?.examEligibility!==\"practice-only\").map((q,index)' in s)
check('long français filtre practice-only','flatMap(c=>(c.questions||[]).filter(q=>q?.taxonomy?.examEligibility!==\"practice-only\")' in s)
check('long sciences filtre aussi le fallback','pool=(chapter?.questions||[]).filter(q=>q?.taxonomy?.examEligibility!==\"practice-only\")' in s)
check('long néerlandais filtre practice-only','(ch?.questions||[]).filter(q=>q?.taxonomy?.examEligibility!==\"practice-only\").filter(filter)' in s)
check('long mathématiques filtre practice-only',"filter(q=>q?.taxonomy?.examEligibility!=='practice-only')" in s)
check('métadonnées version synchronisées',(root/'VERSION.txt').read_text().strip()=='16.17.0' and json.loads((root/'manifest.webmanifest').read_text())['version']=='16.17.0' and 'v16-17-0' in (root/'service-worker.js').read_text() and 'Version <strong>16.17.0</strong>' in s)
for name,ok in checks: print(('PASS' if ok else 'FAIL')+' '+name)
print(f'Résultat: {sum(ok for _,ok in checks)}/{len(checks)}')
sys.exit(0 if all(ok for _,ok in checks) else 1)
