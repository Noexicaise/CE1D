from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text()
start=s.find('const DATA=')
if start<0: raise SystemExit('DATA missing')
data,_=json.JSONDecoder().raw_decode(s[start+len('const DATA='):])
chapter=next(c for c in data['fr']['chapters'] if c.get('id')=='grammaire')
qs=chapter['questions']; byid={q.get('taxonomy',{}).get('id'):q for q in qs}
checks={
 'exactly 23 grammar questions':len(qs)==23,
 'unique question identifiers':len(byid)==23,
 'q004 tests manner function': 'quelle fonction' in byid['grammaire-q004']['prompt'] and byid['grammaire-q004']['answer']==1 and 'complément circonstanciel de manière' in byid['grammaire-q004']['explanation'],
 'q005 tests adjective epithet function': 'quelle fonction' in byid['grammaire-q005']['prompt'] and byid['grammaire-q005']['answer']==1 and 'épithète' in byid['grammaire-q005']['explanation'],
 'q019 tests COD': 'leurs cahiers' in byid['fr-grammaire-q019']['prompt'] and byid['fr-grammaire-q019']['answer']==0 and 'COD' in byid['fr-grammaire-q019']['explanation'],
 'difficulty and taxonomy synchronized':all(q.get('difficulty')==q.get('taxonomy',{}).get('level') for q in qs if q.get('taxonomy',{}).get('level') is not None),
 'q016 remains relative pronoun COD': 'que tu as rencontrés' in byid['fr-grammaire-q016']['prompt'] and byid['fr-grammaire-q016']['answer']==1,
 'constructed response q020 retained':byid['fr-grammaire-q020'].get('type')=='text',
 'written rubric q022 retained':byid['fr-grammaire-q022'].get('type')=='written' and sum(x['points'] for x in byid['fr-grammaire-q022']['rubric'])==3,
 'footer version': 'Version <strong>15.95.0</strong>' in s,
 'README history preserved': '## V15.94.0' in (root/'README.md').read_text() and 'Nouveautés V15.95.0' in (root/'README.md').read_text(),
}
for name,ok in checks.items(): print(('PASS' if ok else 'FAIL')+' — '+name)
print(f'\n{sum(checks.values())}/{len(checks)} checks passed')
if not all(checks.values()): raise SystemExit(1)
