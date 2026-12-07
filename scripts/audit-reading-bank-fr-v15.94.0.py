from pathlib import Path
import re, json
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text()
start=s.find('const DATA=')
if start<0: raise SystemExit('Embedded DATA not found')
data, _end=json.JSONDecoder().raw_decode(s[start+len('const DATA='):])
chapter=next(c for c in data['fr']['chapters'] if c.get('id')=='lecture')
qs=chapter['questions']
byid={q.get('taxonomy',{}).get('id'):q for q in qs}
checks={
 'exactly 35 reading questions': len(qs)==35,
 'unique question identifiers': len(byid)==35,
 'all choice answers in range': all(not q.get('choices') or isinstance(q.get('answer'),int) and 0<=q['answer']<len(q['choices']) for q in qs),
 'q002 uses cautious inference wording': 'peut suggérer' in byid['lecture-q002']['prompt'] and 'n’est pas explicitement confirmée' in byid['lecture-q002']['explanation'],
 'q004 difficulty and taxonomy synchronized': byid['lecture-q004']['difficulty']==1 and byid['lecture-q004']['taxonomy']['level']==1 and byid['lecture-q004']['taxonomy']['levelLabel']=='Découverte',
 'q013 is contextual evidence-selection task': 'Sami' in byid['lecture-q013']['prompt'] and byid['lecture-q013']['answer']==1 and byid['lecture-q013']['difficulty']==2,
 'q013 answer explanation matches two clues': 'course vers l’arrêt' in byid['lecture-q013']['explanation'] and 'signe' in byid['lecture-q013']['explanation'],
 'all difficulty labels synchronized': all(q.get('difficulty')==q.get('taxonomy',{}).get('level') for q in qs if q.get('taxonomy',{}).get('level') is not None),
 'multiline text answer control retained': "if(q.type==='text')return" in s and '<textarea id="freeAnswer" rows="4"' in s,
 'footer version': 'Version <strong>15.94.0</strong>' in s,
 'README history preserved': '## V15.93.0' in (root/'README.md').read_text() and '## V15.94.0' in (root/'README.md').read_text(),
}
for name,ok in checks.items(): print(('PASS' if ok else 'FAIL')+' — '+name)
print(f'\n{sum(checks.values())}/{len(checks)} checks passed')
if not all(checks.values()): raise SystemExit(1)
