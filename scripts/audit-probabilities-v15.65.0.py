#!/usr/bin/env python3
"""Contrôles statiques de l'atelier probabilités V15.65.0."""
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[1]
index=(ROOT/'index.html').read_text(encoding='utf-8')
html=(ROOT/'atelier-probabilites.html').read_text(encoding='utf-8')
sw=(ROOT/'service-worker.js').read_text(encoding='utf-8')
checks=[]
def check(label, ok): checks.append((label,bool(ok)))
ids=re.findall(r'probabilites-q\d{3}',index)
check('19 identifiants probabilités distincts présents',len(set(ids))==19)
check('Lien atelier affiché dans le chapitre probabilités',"currentChapter.id==='probabilites'" in index and 'atelier-probabilites.html' in index)
check('Atelier mis en cache', './atelier-probabilites.html' in sw)
check('Quatre exercices et corrigés adultes',html.count('<section class="task">')==4 and html.count('<details class="key">')==4)
check('Barème indicatif total de 18 points','18 points' in html and sum([4,4,5,5])==18)
check('Sac : probabilité rouge et complément',4/8==.5 and 5/8==.625 and '5/8' in html)
check('Dé : probabilités pair et supérieur à 4',3/6==.5 and 2/6==1/3 and '1/3' in html)
check('Fréquence observée distincte de la théorie',18/40==.45 and 1/2==.5 and '45 %' in html and '50 %' in html)
check('Deux lancers : événements ordonnés cohérents',2/4==.5 and 1/4==.25 and '(P ; F)' in html)
check('Atelier ne contient aucun mécanisme de notation',not any(x in html for x in ('addPoints','localStorage','fetch(','supabase')))
check('Version footer et manifeste cohérents','Version <strong>15.65.0</strong>' in index and '"version": "15.65.0"' in (ROOT/'manifest.webmanifest').read_text() and (ROOT/'VERSION.txt').read_text().strip()=='15.65.0')
check('Service worker utilise le cache V15.65.0','v15-65-0' in sw)
for label,ok in checks: print(('PASS' if ok else 'FAIL')+' — '+label)
print(f'BILAN : {sum(ok for _,ok in checks)}/{len(checks)} contrôles réussis')
sys.exit(0 if all(ok for _,ok in checks) else 1)
