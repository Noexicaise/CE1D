import json,re
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'index.html'
s=p.read_text(encoding='utf-8')
m=re.search(r'const DATA=(\{.*?\});const PROGRESS_KEY',s,re.S)
assert m, 'Objet DATA introuvable'
d=json.loads(m.group(1)); chapters={c['id']:c for c in d['math']['chapters']}
assert len(chapters)==9
expected={'nombres':24,'calcul':25,'algebre':28,'geometrie':51,'solides':34,'proportion':38,'fractions':24,'donnees':40,'probabilites':21}
assert {k:len(v['questions']) for k,v in chapters.items()}==expected
visual=re.search(r'function lessonDiagramHTML\(subject,chapter\)\s*\{(.*?)\n\}',s,re.S).group(1)
for cid in chapters:
    assert re.search(rf'\b{cid}:`<div class="lesson-diagram"',visual),f'Schéma dédié manquant : {cid}'
assert 'Médiane, hauteur, bissectrice et médiatrice' in s
assert '5⁴ ÷ 5² = 5² = 25' in s
assert '5⁽⁴⁻²⁾' not in s
assert sum(expected.values())==285
print('PASS: 9 chapitres, 9 schémas SVG dédiés, 285 questions conservées, corrections de notation présentes.')
