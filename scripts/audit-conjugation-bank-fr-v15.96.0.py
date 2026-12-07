from pathlib import Path
import re,json
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text(); start=s.find('const DATA=')
if start<0: raise SystemExit('DATA missing')
data,_=json.JSONDecoder().raw_decode(s[start+len('const DATA='):])
chapter=next(c for c in data['fr']['chapters'] if c.get('id')=='conjugaison')
qs=chapter['questions']; byid={q.get('taxonomy',{}).get('id'):q for q in qs}
checks={
 'exactly 23 conjugation questions':len(qs)==23,
 'unique question identifiers':len(byid)==23,
 'q008 tests inverted subject agreement':'plusieurs maisons anciennes' in byid['conjugaison-q008']['prompt'] and byid['conjugaison-q008']['answer']==1 and 'placé après le verbe' in byid['conjugaison-q008']['explanation'],
 'q008 difficulty and taxonomy synchronized':byid['conjugaison-q008']['difficulty']==2 and byid['conjugaison-q008']['taxonomy']['level']==2,
 'q004 basic tense identification rated discovery':byid['conjugaison-q004']['difficulty']==1 and byid['conjugaison-q004']['taxonomy']['level']==1,
 'q011 infinitive recognition rated discovery':byid['conjugaison-q011']['difficulty']==1 and byid['conjugaison-q011']['taxonomy']['level']==1,
 'past participle agreement q007 retained':byid['conjugaison-q007']['answer']==1 and 'COD placé avant' in byid['conjugaison-q007']['choices'][1],
 'past participle agreement q018 retained':byid['fr-conjugaison-q018']['answer']==1 and 'écrites' in byid['fr-conjugaison-q018']['choices'][1],
 'constructed response q021 retained':byid['fr-conjugaison-q021']['type']=='text',
 'AI-rubric written response q022 retained':byid['fr-conjugaison-q022']['type']=='written' and len(byid['fr-conjugaison-q022']['rubric'])>0,
 'difficulty and taxonomy synchronized across bank':all(q.get('difficulty')==q.get('taxonomy',{}).get('level') for q in qs if q.get('taxonomy',{}).get('level') is not None),
 'footer version': 'Version <strong>15.96.0</strong>' in s,
 'README retains full history and new entry':'## Nouveautés V15.95.0' in (root/'README.md').read_text() and '## Nouveautés V15.96.0' in (root/'README.md').read_text(),
}
for name,ok in checks.items(): print(('PASS' if ok else 'FAIL')+' — '+name)
print(f'\n{sum(checks.values())}/{len(checks)} checks passed')
if not all(checks.values()): raise SystemExit(1)
