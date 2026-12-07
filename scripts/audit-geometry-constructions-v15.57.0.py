#!/usr/bin/env python3
from pathlib import Path
import re, json
root=Path(__file__).resolve().parents[1]
checks=[]
def check(name, ok):
    checks.append((name,bool(ok)))
page=(root/'atelier-constructions-geometrie.html').read_text(encoding='utf-8')
index=(root/'index.html').read_text(encoding='utf-8')
sw=(root/'service-worker.js').read_text(encoding='utf-8')
check('Support A4 présent', '<title>Atelier de constructions géométriques' in page)
check('Construction médiatrice détaillée', all(x in page for x in ['centres A et B','intersection des arcs','perpendiculaire']))
check('Construction bissectrice détaillée', all(x in page for x in ['centres P et Q','à l’intérieur de l’angle','même amplitude']))
check('Triangle isocèle et données cohérentes', all(x in page for x in ['5 cm','80°','50°']))
check('Propriétés du parallélogramme présentes', 'diagonales se coupent en leur milieu' in page)
check('Barèmes indicatifs présents', all(x in page for x in ['4 points','3 points']))
check('Limite de correction humaine explicitée', 'correction humaine' in page and 'réponse textuelle seule' in page)
check('Lien intégré au chapitre Géométrie', 'atelier-constructions-geometrie.html' in index)
check('Nouveau document dans le cache offline', 'atelier-constructions-geometrie.html' in sw)
check('Cache SW versionné V15.58.0', 'v15-58-0' in sw)
check('Métadonnées de version cohérentes', (root/'VERSION.txt').read_text().strip()=='15.58.0' and '15.58.0' in (root/'manifest.webmanifest').read_text() and 'Version <strong>15.58.0</strong>' in index)
# The geometry release is a content/support-only change: no new question IDs or score mutations.
check('Banque inchangée : aucun nouvel identifiant de question', 'math-geometry-construction-' not in index and 'geometrie-construction-' not in index)
for name,ok in checks:
    print(('PASS' if ok else 'FAIL')+' — '+name)
print(f'\n{sum(ok for _,ok in checks)}/{len(checks)} contrôles réussis')
raise SystemExit(0 if all(ok for _,ok in checks) else 1)
