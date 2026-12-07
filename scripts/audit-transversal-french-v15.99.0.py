#!/usr/bin/env python3
import json, re
from collections import Counter
from pathlib import Path
s=Path('index.html').read_text(encoding='utf-8')
marker='const DATA='; i=s.index(marker)+len(marker); depth=0; quoted=False; escaped=False
for j in range(i,len(s)):
    c=s[j]
    if quoted:
        if escaped: escaped=False
        elif c=='\\': escaped=True
        elif c=='"': quoted=False
    else:
        if c=='"': quoted=True
        elif c=='{': depth+=1
        elif c=='}':
            depth-=1
            if depth==0: break
D=json.loads(s[i:j+1]); chapters=D['fr']['chapters']
expected={'lecture':35,'grammaire':23,'conjugaison':23,'orthographe':23,'redaction':38,'ecoute':30,'organisation':15,'vocabulaire':15}
assert {c['id']:len(c['questions']) for c in chapters}==expected
ids=[]; totals=Counter(); points=0
for ch in chapters:
    assert ch.get('theory')
    for q in ch['questions']:
        ids.append(q['taxonomy']['id']); level=q.get('difficulty',q['taxonomy'].get('level'))
        assert level==q['taxonomy']['level'],(ch['id'],q['taxonomy']['id'],'level mismatch')
        totals[level]+=1; points+=q.get('points',1)
        if q.get('type')=='written': assert sum(r['points'] for r in q.get('rubric',[]))==q['points'],q['taxonomy']['id']
        if q.get('type')=='choice': assert 0<=q['answer']<len(q['choices'])
assert len(ids)==202 and len(set(ids))==202
assert totals==Counter({1:54,2:101,3:47}),totals
assert points==340,points
assert Path('VERSION.txt').read_text().strip()=='15.99.0'
assert '15.99.0' in Path('index.html').read_text()
assert '15.99.0' in Path('manifest.webmanifest').read_text()
assert 'v15-99-0' in Path('service-worker.js').read_text()
print('V15.99.0 : 202 questions, 8 domaines, 54/101/47 niveaux, 340 points ; IDs uniques ; taxonomies et barèmes cohérents.')
