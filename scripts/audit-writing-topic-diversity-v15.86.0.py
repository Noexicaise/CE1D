#!/usr/bin/env python3
from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
h=(root/'index.html').read_text()
m=re.search(r'const DATA=(\{.*?\});\s*(?:let|const|function)',h,re.S)
assert m, 'DATA JSON introuvable'
d=json.loads(m.group(1))
ch=next(c for c in d['fr']['chapters'] if c['id']=='redaction')
qs={q.get('taxonomy',{}).get('id'):q for q in ch['questions']}
expected={
'fr-redaction-q025':'atelier de réparation partagé',
'fr-redaction-q027':'stationnement sécurisé pour les vélos',
'fr-redaction-q032':'espaces verts publics',
'fr-redaction-q033':'sortie scolaire à la journée',
}
checks={}
for qid, phrase in expected.items():
 q=qs[qid]; checks[f'{qid} nouveau contexte présent']=phrase in q['prompt'].lower()
 checks[f'{qid} réponse adaptée']=len(q.get('answer',''))>40
 checks[f'{qid} barème conservé']=abs(sum(float(r['points']) for r in q['rubric'])-float(q['points']))<0.001
checks['version footer']='Version <strong>15.86.0</strong>' in h
checks['version manifest']='15.86.0' in (root/'manifest.webmanifest').read_text()
checks['version cache']='cap-ce1d-2027-v15-86-0' in (root/'service-worker.js').read_text()
for k,v in checks.items(): print(('OK ' if v else 'FAIL ')+k)
if not all(checks.values()): raise SystemExit(1)
print('Targeted topic diversity checks:',sum(checks.values()),'/',len(checks))
