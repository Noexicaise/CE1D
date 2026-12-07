from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text(); start=s.find('const DATA=')
if start<0: raise SystemExit('DATA missing')
data,_=json.JSONDecoder().raw_decode(s[start+len('const DATA='):])
chapter=next(c for c in data['fr']['chapters'] if c.get('id')=='orthographe')
qs=chapter['questions']; byid={q.get('taxonomy',{}).get('id'):q for q in qs}
q=byid['orthographe-q004']
checks={
 'exactly 23 orthography questions':len(qs)==23,
 'unique question identifiers':len(byid)==23,
 'q004 new sentence has unique correct answer':q['answer']==1 and q['choices'][1]=='Chaque élève a rangé ses affaires.',
 'q004 checks three distinct agreements':'Chaque' in q['explanation'] and 'verbe' in q['explanation'] and 'pluriel' in q['explanation'],
 'q004 difficulty and taxonomy synchronized':q['difficulty']==2 and q['taxonomy']['level']==2,
 'q016 past participle agreement retained':byid['fr-orthographe-q016']['answer']==1 and 'prises' in byid['fr-orthographe-q016']['choices'][1],
 'q019 pronominal verb agreement retained':byid['fr-orthographe-q019']['answer']==1 and 'téléphoné' in byid['fr-orthographe-q019']['choices'][1],
 'q021 constructed answer retained':byid['fr-orthographe-q021']['type']=='text',
 'q022 written rubric retained':byid['fr-orthographe-q022']['type']=='written' and len(byid['fr-orthographe-q022']['rubric'])>0,
 'difficulty and taxonomy synchronized':all(x.get('difficulty')==x.get('taxonomy',{}).get('level') for x in qs if x.get('taxonomy',{}).get('level') is not None),
 'footer version': 'Version <strong>15.97.0</strong>' in s,
 'README full history and new entry': '## Nouveautés V15.97.0' in (root/'README.md').read_text() and '## Nouveautés V15.96.0' in (root/'README.md').read_text(),
}
for name,ok in checks.items(): print(('PASS' if ok else 'FAIL')+' — '+name)
print(f'\n{sum(checks.values())}/{len(checks)} checks passed')
if not all(checks.values()): raise SystemExit(1)
