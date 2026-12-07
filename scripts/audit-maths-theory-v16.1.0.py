import re,json,sys
p='/mnt/data/work1601/index.html'; s=open(p,encoding='utf-8').read(); m=re.search(r'const DATA=(\{.*?\});const PROGRESS_KEY',s,re.S); assert m
d=json.loads(m.group(1)); cs={c['id']:c for c in d['math']['chapters']}
assert len(cs)==9
expected={'nombres':6,'calcul':6,'algebre':6,'geometrie':7,'solides':7,'proportion':6,'fractions':8,'donnees':7,'probabilites':5}
for k,n in expected.items():
 c=cs[k]; assert len(c['lessonSections'])==n,(k,len(c['lessonSections']),n)
 for x in c['lessonSections']:
  assert x.get('taxonomy',{}).get('theoryType') and x.get('taxonomy',{}).get('learningStage'),(k,x.get('title'))
assert len(cs['nombres']['questions'])==24 and len(cs['calcul']['questions'])==25
assert len(cs['algebre']['questions'])==28 and len(cs['geometrie']['questions'])==51
assert len(cs['solides']['questions'])==34 and len(cs['proportion']['questions'])==38
assert len(cs['fractions']['questions'])==24 and len(cs['donnees']['questions'])==40
assert len(cs['probabilites']['questions'])==21
print('PASS: 9 chapitres, sections enrichies, taxonomies complètes, 285 questions conservées')
