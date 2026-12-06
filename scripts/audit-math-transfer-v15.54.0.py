#!/usr/bin/env python3
"""Audit mathématique et éditorial des neuf défis de transfert V15.54.0."""
from pathlib import Path
import json, math, re, sys
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/'index.html').read_text(encoding='utf-8')
start=s.index('const MATH_TRANSFER_ACTIVITIES=')+len('const MATH_TRANSFER_ACTIVITIES=')
end=s.index(';\nfunction mathLearningRouteHTML', start)
data=json.loads(s[start:end])
ids=['nombres','calcul','algebre','geometrie','solides','proportion','fractions','donnees','probabilites']
checks=[]
def check(label, condition):
    checks.append((label,bool(condition)))
check('Neuf défis distincts présents', set(data)==set(ids) and len(data)==9)
check('Chaque défi possède scénario, corrigé, consignes calculatrice et quatre critères', all(all(k in data[i] for k in ('title','scenario','solution','calculatorNote','criteria')) and len(data[i]['criteria'])>=4 for i in ids))
check('Solides : capacité 24 et 30, formulation sans réponse implicite', 4*3*2==24 and 5*3*2==30 and 'Les deux cartons peuvent-ils' in data['solides']['scenario'] and 'six emplacements' in data['solides']['solution'])
check('Nombres : PGCD et contenus des sachets', math.gcd(168,120)==24 and (168//24,120//24)==(7,5))
check('Calcul : seuil strict à 38 élèves', 185+12*37==17*37 and 185+12*38<17*38)
check('Algèbre : deux organisations dans les intervalles', sorted([(a,b) for a in range(8,21) for b in range(10,21) if a*b==156])==[(12,13),(13,12)])
length=math.sqrt(3.6**2+0.9**2)
check('Géométrie : longueur supérieure à 3,7 m', length>3.7 and '3,71 m' in data['geometrie']['solution'])
check('Proportion : quantité, achat et total', 300*7/4==525 and math.ceil(525/500)==2 and abs((2*1.8+7*.6)-7.8)<1e-9)
check('Fractions : complément et comparaison', abs((1-(3/8+1/3))-7/24)<1e-9 and 7/24<1/3)
check('Données : moyenne 55 et médiane 48', sum([42,48,48,82])/4==55 and sorted([42,48,48,82])[1:3]==[48,48])
check('Probabilités : gain moyen 2 points et valeur 1 €', (4/10*2+3/10*4+3/10*0)==2 and 2*.5==1)
check('Interface affiche la consigne calculatrice par défi', 'Calculatrice :</strong> ${escapeHtml(a.calculatorNote' in s)
check('Défis hors notation', 'Cette correction sert à t’auto-vérifier. Elle ne constitue pas une note' in s and 'addPoints' not in s[s.index('function mathTransferPanelHTML'):s.index('function bindMathLearningRoute')])
check('Version footer et manifeste cohérents', 'Version <strong>15.54.0</strong>' in s and '"version": "15.54.0"' in (ROOT/'manifest.webmanifest').read_text())
for label,ok in checks: print(('PASS' if ok else 'FAIL')+' — '+label)
print(f'BILAN : {sum(ok for _,ok in checks)}/{len(checks)} contrôles réussis')
sys.exit(0 if all(ok for _,ok in checks) else 1)
