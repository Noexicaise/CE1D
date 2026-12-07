#!/usr/bin/env python3
import json,re,pathlib,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
s=(ROOT/'index.html').read_text(encoding='utf-8')
m=re.search(r'<script>const DATA=(\{.*?\});\s*const',s,re.S)
assert m, 'DATA introuvable'
data=json.loads(m.group(1))
chapter=next(c for c in data['math']['chapters'] if c['id']=='solides')
assert len(chapter['questions'])==34, len(chapter['questions'])
ids={q.get('id') or q.get('taxonomy',{}).get('id') for q in chapter['questions']}
assert 'solides-q029' in ids and 'solides-q033-v2' in ids and 'math-solides-multi-001' in ids
work=(ROOT/'atelier-solides-espace.html').read_text(encoding='utf-8')
checks={
 'prisme triangulaire et volume': all(x in work for x in ['60 cm³','3 × 4','aire de la base']),
 'solide composé': all(x in work for x in ['128 cm³','96 + 32','hauteurs différentes']),
 'trois vues orthogonales': all(x in work for x in ['6 × 3 cm','6 × 4 cm','4 × 3 cm']),
 'patron latéral cylindre': all(x in work for x in ['6π cm','48π cm²','périmètre du disque']),
 'corrigé adulte séparé': 'Corrigé adulte · séparé' in work,
 'absence de notation automatique': 'aucune notation automatique' in work,
 'intégration chapitre solides': 'atelier-solides-espace.html' in s,
 'banque inchangée': len(chapter['questions'])==34,
}
for k,v in checks.items(): print(('PASS' if v else 'FAIL')+' — '+k)
assert all(checks.values())
print(f'OK — {len(checks)}/{len(checks)} contrôles')
