#!/usr/bin/env python3
import json,re,csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text(encoding='utf-8'); m='const DATA='; i=s.index(m)+len(m); depth=0; q=False; esc=False
for j in range(i,len(s)):
 c=s[j]
 if q:
  if esc: esc=False
  elif c=='\\\\': esc=True
  elif c=='\"': q=False
 else:
  if c=='\"': q=True
  elif c in '[{': depth+=1
  elif c in ']}':
   depth-=1
   if depth==0: break
data=json.loads(s[i:j+1]); red=next(c for c in data['fr']['chapters'] if c['id']=='redaction'); ids=[x.get('taxonomy',{}).get('id') for x in red['questions']]
assert len(ids)==len(set(ids)); assert len(red['questions'])==44
byid={x.get('taxonomy',{}).get('id'):x for x in red['questions']}
q=byid['fr-redaction-q044']; assert q['type']=='written' and q['points']==15 and sum(x['points'] for x in q['rubric'])==15
for phrase in ['première personne','six informations','150 mots']: assert phrase in q['prompt']
assert "fr-redaction-q044" in s and "longWritingIds" in s
assert '16.21.0' in (root/'VERSION.txt').read_text()
assert json.loads((root/'manifest.webmanifest').read_text())['version']=='16.21.0'
assert 'cap-ce1d-2027-v16-21-0' in (root/'service-worker.js').read_text()
with (root/'MATRICE_CONFRONTATION_FRANCAIS_2025_V16.21.0.csv').open(encoding='utf-8-sig') as f: assert len(list(csv.DictReader(f,delimiter=';')))==10
print('PASS: DATA JSON, 44 rédactions, identifiants uniques, q044 /15, exigences 2025, inclusion générateur, version et matrice')
