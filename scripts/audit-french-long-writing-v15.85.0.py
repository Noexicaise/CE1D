#!/usr/bin/env python3
from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
h=(root/'index.html').read_text()
m=re.search(r'const DATA=(\{.*?\});\s*(?:let|const|function)',h,re.S)
assert m, 'DATA JSON introuvable'
d=json.loads(m.group(1))
ch=next(c for c in d['fr']['chapters'] if c['id']=='redaction')
long=[q for q in ch['questions'] if q.get('type')=='written' and q.get('points',0)>=4]
ids={q.get('taxonomy',{}).get('id'):q for q in long}
checks={
 '14 productions longues recensées':len(long)==14,
 'toutes les productions ont une grille':all(q.get('rubric') for q in long),
 'q021 longueur intégrée au critère':any('120 à 150 mots' in r['criterion'] for r in ids['fr-redaction-q021']['rubric']),
 'q022 longueur intégrée au critère':any('100 à 130 mots' in r['criterion'] for r in ids['fr-redaction-q022']['rubric']),
 'q029 longueur intégrée au critère':any('100 à 130 mots' in r['criterion'] for r in ids['fr-redaction-q029']['rubric']),
 'q034 attend les trois corrections':all(x in ids['fr-redaction-q034']['answer'] for x in ['elle','pourtant','sont']),
 'q035 synthèse n’ajoute pas de nouvel argument':'sans ajouter d’information nouvelle' in ids['fr-redaction-q035']['prompt'],
 'tous les barèmes totalisent le maximum':all(abs(sum(float(r['points']) for r in q['rubric'])-float(q['points']))<0.001 for q in long),
 'version pied de page synchronisée':'Version <strong>15.86.0</strong>' in h,
 'correction IA obligatoire conservée':'Analyser ma réponse avec l’IA (obligatoire)' in h,
}
for k,v in checks.items(): print(('OK ' if v else 'FAIL ')+k)
if not all(checks.values()): raise SystemExit(1)
print('Long productions:',len(long),'rubric criteria:',sum(len(q['rubric']) for q in long))
