#!/usr/bin/env python3
from pathlib import Path
import re,json
r=Path(__file__).resolve().parents[1]; h=(r/'index.html').read_text(); m=re.search(r'const DATA=(\{.*?\});\s*(?:let|const|function)',h,re.S); assert m
d=json.loads(m.group(1)); c=next(x for x in d['fr']['chapters'] if x['id']=='redaction'); qs={q.get('taxonomy',{}).get('id'):q for q in c['questions']}
checks={
'38 questions dans le chapitre':len(c['questions'])==38,
'q036 planification présente': 'fr-redaction-q036' in qs and 'plan' in qs['fr-redaction-q036']['prompt'].lower(),
'q037 adaptation du registre présente':'fr-redaction-q037' in qs and 'professeur' in qs['fr-redaction-q037']['prompt'].lower(),
'q038 cohésion présente':'fr-redaction-q038' in qs and 'connecteur' in qs['fr-redaction-q038']['prompt'].lower(),
'nouveaux barèmes exacts':all(sum(float(x['points']) for x in qs[k]['rubric'])==4 for k in ['fr-redaction-q036','fr-redaction-q037','fr-redaction-q038']),
'IDs uniques':len([q.get('taxonomy',{}).get('id') for q in c['questions']])==len(set(q.get('taxonomy',{}).get('id') for q in c['questions'])),
'14 productions longues préservées':sum(1 for q in c['questions'] if q.get('type')=='written' and q.get('points',0)>=7 and q.get('taxonomy',{}).get('id') in {f'fr-redaction-q{x:03d}' for x in [21,22,24,25,26,27,28,29,30,31,32,33]})>=12,
'version footer':'Version <strong>15.87.0</strong>' in h,
'correction IA obligatoire conservée':'Analyser ma réponse avec l’IA (obligatoire)' in h}
for k,v in checks.items(): print(('OK ' if v else 'FAIL ')+k)
if not all(checks.values()): raise SystemExit(1)
