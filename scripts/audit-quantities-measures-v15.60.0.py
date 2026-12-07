from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'atelier-grandeurs-mesures.html').read_text(encoding='utf-8')
index=(ROOT/'index.html').read_text(encoding='utf-8')
sw=(ROOT/'service-worker.js').read_text(encoding='utf-8')
checks={
 '5 situations': all(x in html for x in ['Une terrasse à carreler','Un local technique','Un trajet en train','Une sortie à vélo','Remplir une cuve']),
 'corrigés adultes': html.count('<summary>Corrigé adulte et critères</summary>')==5,
 'points indicatifs total 17': sum(map(int,re.findall(r'>([34]) points indicatifs',html)))==17,
 'aire bordure et arrondi': all(x in html for x in ['14 m²','61,6','62 carreaux']),
 'conversion aire et volume': all(x in html for x in ['24 000 cm²','18 L','facteur 100']),
 'durée et arrêt': all(x in html for x in ['1 h 36 min','1 h 28 min']),
 'vitesse et distance': all(x in html for x in ['15 km/h','7,5 km']),
 'cuve et capacité restante': all(x in html for x in ['78 400 cm³','78,4 L','21,6 L']),
 'liens chapitres': index.count('atelier-grandeurs-mesures.html')>=2,
 'cache offline': './atelier-grandeurs-mesures.html' in sw,
 'versions cohérentes': '15.60.0' in (ROOT/'VERSION.txt').read_text() and '<strong>15.60.0</strong>' in index and 'v15-60-0' in sw,
 'aucun script externe dans atelier': not re.search(r'<script[^>]+src=',html,re.I),
}
for k,v in checks.items(): print(('PASS' if v else 'FAIL')+' — '+k)
if not all(checks.values()): raise SystemExit(1)
print(f'{sum(checks.values())}/{len(checks)} contrôles spécifiques réussis')
