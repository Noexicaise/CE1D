#!/usr/bin/env python3
import json,re,csv,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text(encoding='utf-8')
m='const DATA='; i=s.index(m)+len(m); depth=0; q=False; esc=False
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
data=json.loads(s[i:j+1])
red=next(c for c in data['fr']['chapters'] if c['id']=='redaction')
ids=[q.get('taxonomy',{}).get('id') for q in red['questions']]
assert len(ids)==len(set(ids)), 'duplicate French writing question IDs'
assert len(red['questions'])==43, 'unexpected writing chapter size'
byid={q.get('taxonomy',{}).get('id'):q for q in red['questions']}
for qid in ('fr-redaction-q041','fr-redaction-q042','fr-redaction-q043'):
 q=byid[qid]; assert q['type']=='written'; assert sum(x['points'] for x in q['rubric'])==q['points']==15
 assert '150 et 200 mots' in q['prompt']
assert 'fr-redaction-q041' in s and 'fr-redaction-q042' in s and 'fr-redaction-q043' in s
assert "['fr_ecoute_prelever',4],['fr_ecoute_inferer',2],['fr_ecoute_global',2],['fr_ecoute_strategie',2]]" in s
assert "['fr_lecture_prelever',1],['fr_lecture_inferer',1],['fr_lecture_coherence',1],['fr_lecture_justifier',1]" in s
assert "['fr_vocabulaire_sens',1],['fr_organisation_cohesion',1],['fr_organisation_liens',1],['fr_vocabulaire_intention',1]" in s
assert 'lecture vocale du script sur l’appareil' in s
with (root/'MATRICE_CONFRONTATION_FRANCAIS_2026_V16.20.0.csv').open(encoding='utf-8-sig') as f:
 import csv
 matrix=list(csv.DictReader(f,delimiter=';'))
assert len(matrix)==31, 'matrix must contain 29 official numbered items plus writing and 2025 reference'
assert (root/'VERSION.txt').read_text().strip()=='16.20.0'
assert json.loads((root/'manifest.webmanifest').read_text())['version']=='16.20.0'
assert 'cap-ce1d-2027-v16-20-0' in (root/'service-worker.js').read_text()
print('PASS: DATA JSON, unique IDs, 3 rubrics /15, writing length, competency quotas, TTS notice, version metadata')
