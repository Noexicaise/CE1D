#!/usr/bin/env python3
from pathlib import Path
root=Path(__file__).resolve().parents[1]
page=(root/'atelier-raisonnement-geometrie.html').read_text()
idx=(root/'index.html').read_text()
sw=(root/'service-worker.js').read_text()
checks={
'4 activités présentes': all(x in page for x in ['ACTIVITÉ 1','ACTIVITÉ 2','ACTIVITÉ 3','ACTIVITÉ 4']),
'Angles du triangle isocèle': all(x in page for x in ['40°','70°','180°']),
'Réciproque des diagonales': 'se coupent en leur milieu' in page and 'réciproque' in page,
'Enchaînement rectangle': all(x in page for x in ['perpendiculaires à une même droite','parallélogramme','rectangle']),
'Vrai/faux avec contre-exemple': 'contre-exemple' in page and 'losange' in page,
'Barème total 20 points': 'Total indicatif : 20 points' in page,
'Calculatrice non nécessaire': 'Calculatrice non nécessaire' in page,
'Lien du chapitre': 'atelier-raisonnement-geometrie.html' in idx,
'Cache offline': 'atelier-raisonnement-geometrie.html' in sw,
'Version homogène': (root/'VERSION.txt').read_text().strip()=='15.58.0' and '15.58.0' in (root/'manifest.webmanifest').read_text() and 'Version <strong>15.58.0</strong>' in idx and 'v15-58-0' in sw,
'Pas de question ajoutée à la banque': 'math-geometrie-raisonnement-' not in idx,
}
for k,v in checks.items(): print(('PASS' if v else 'FAIL')+' — '+k)
print(f"\n{sum(checks.values())}/{len(checks)} contrôles réussis")
raise SystemExit(0 if all(checks.values()) else 1)
