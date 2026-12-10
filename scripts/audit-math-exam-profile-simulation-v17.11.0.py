import re,json,random,collections,statistics
s=open('index.html').read(); d=json.loads(re.search(r'const DATA=(\{.*?\});const PROGRESS_KEY=',s,re.S).group(1))
W={'Nombres':53/130,'Solides et figures':39/130,'Grandeurs':18/130,'Traitement de données':20/130}; TW={'resources':75/130,'simple':27/130,'complex':14/130,'justification':14/130}
def dom(q,ch):
 direct=q.get('taxonomy',{}).get('socleDomain')
 if direct in W:return direct
 raw=q.get('soclesDomain') or q.get('soclesDomains') or direct or ''
 lab=' '.join(raw if isinstance(raw,list) else [raw]).lower()
 if 'nombre' in lab:return 'Nombres'
 if any(x in lab for x in ['solide','figure','géométr']):return 'Solides et figures'
 if any(x in lab for x in ['grandeur','proportion']):return 'Grandeurs'
 if any(x in lab for x in ['donnée','donnee','probabil']):return 'Traitement de données'
 return {'nombres':'Nombres','calcul':'Nombres','algebre':'Nombres','fractions':'Nombres','geometrie':'Solides et figures','solides':'Solides et figures','proportion':'Grandeurs','grandeurs':'Grandeurs','donnees':'Traitement de données','statistiques':'Traitement de données','probabilites':'Traitement de données'}.get(ch,'Non classé')
def prio(q):
 t=q.get('taxonomy',{}); id=t.get('id',q.get('id','')); st=t.get('sourceType',''); off=st.startswith('official-') or bool(q.get('officialSource')) or bool(re.match(r'^official-math-202[2-6]-',id,re.I))
 if not off:return 0
 y=(q.get('officialSource') or {}).get('year') or t.get('sourceYear') or (int(re.match(r'^official-math-(202[2-6])-',id,re.I).group(1)) if re.match(r'^official-math-(202[2-6])-',id,re.I) else 0)
 return {2022:1,2023:2,2024:3,2025:4,2026:5}.get(int(y or 0),0)
def task(q):
 p=q.get('taxonomy',{}).get('ce1dTaskProfile',{}); pts=q.get('points') or 1
 p={k:float(p.get(k) or 0) for k in TW}
 return p if abs(sum(p.values())-pts)<.001 else dict(resources=pts,simple=0,complex=0,justification=0)
def key(q):return re.sub(r'[^a-z#]+',' ',re.sub(r'\d+(?:[.,]\d+)?','#',q.get('prompt','').lower())).strip()
all=[]
for ch in d['math']['chapters']:
 for q in ch.get('questions',[]):
  if q.get('taxonomy',{}).get('examEligibility')=='practice-only':continue
  all.append({**q,'chapterId':ch['id'],'mathDomain':dom(q,ch['id']),'taskProfile':task(q),'templateKey':key(q),'questionId':q.get('taxonomy',{}).get('id') or q.get('id')})
def choose(cands,n,pbd,tot,templates,tp,sc,rng):
 sel=[]; pbd=pbd.copy();tp=tp.copy();sc=sc.copy(); pool=[q for q in cands if q['mathDomain'] in W]; avg=statistics.mean((q.get('points') or 1) for q in pool); proj=tot+n*avg
 targets={k:v*proj for k,v in W.items()}; ttargets={k:v*proj for k,v in TW.items()}; starget={0:21,1:1,2:3,3:4,4:5,5:7}; used=set(templates)
 while len(sel)<n and pool:
  ranked=[]
  for i,q in enumerate(pool):
   dom=q['mathDomain']; pts=q.get('points') or 1; rem=max(0,targets[dom]-pbd.get(dom,0)); nd=rem/max(1,proj); cov=.035 if any(x['mathDomain']==dom for x in sel) else .11; over=max(0,pts-rem)/max(1,proj); rep=sum(x['chapterId']==q['chapterId'] for x in sel)*.012
   rank=prio(q); sr=max(0,starget.get(rank,0)-sc.get(rank,0)-sum(prio(x)==rank for x in sel)); sb=sr/max(1,starget.get(rank,1))*.22-(.12 if sr==0 else 0); fresh=rank*.035 if rank else .015; tr=.4 if q['templateKey'] in used or any(x['templateKey']==q['templateKey'] for x in sel) else 0
   prof=q['taskProfile']; tb=sum(((ttargets[k]-tp.get(k,0))/max(1,proj))*(prof[k]/max(1,pts)) for k in TW)
   score=.4*(nd+cov-over-rep)+.6*tb+fresh+sb-tr+rng.random()*.015
   ranked.append((score,i))
  _,i=max(ranked); q=pool.pop(i);sel.append(q);pbd[q['mathDomain']]=pbd.get(q['mathDomain'],0)+(q.get('points') or 1)
  for k,v in q['taskProfile'].items():tp[k]=tp.get(k,0)+v
 return sel
res=[]; firststats=[]; failure=0
for seed in range(40):
 rng=random.Random(seed); source=all[:]; rng.shuffle(source)
 avg=statistics.mean(q.get('points') or 1 for q in source); maxp=min(19.5,avg*41*.15)
 nc=[q for q in source if q['mathDomain']=='Nombres' and q['chapterId'] in ['nombres','calcul','algebre']]
 rng.shuffle(nc); first=[]; p=0; chapters=set()
 while len(first)<5:
  rem=[q for q in nc if q not in first and q['templateKey'] not in [x['templateKey'] for x in first] and p+(q.get('points') or 1)<=maxp]
  if not rem:break
  rem.sort(key=lambda q:(q['chapterId'] in chapters,q.get('points') or 1,-prio(q),rng.random()))
  q=rem[0];first.append(q);p+=q.get('points') or 1;chapters.add(q['chapterId'])
 if len(first)<5:failure+=1
 used={q['questionId'] for q in first}; pool=[q for q in source if q['questionId'] not in used]
 pbd=collections.Counter();tp=collections.Counter();sc=collections.Counter()
 for q in first:pbd[q['mathDomain']]+=q.get('points') or 1;tp.update(q['taskProfile']);sc[prio(q)]+=1
 rest=choose(pool,36,pbd,p,[q['templateKey'] for q in first],tp,sc,rng)
 exam=first+rest; total=sum(q.get('points') or 1 for q in exam); counts=collections.Counter()
 for q in exam:counts.update(q['taskProfile'])
 res.append({k:counts[k]/total*100 for k in TW}|{'total':total,'firstPoints':p,'firstPct':p/total*100,'domains':{k:sum((q.get('points') or 1) for q in exam if q['mathDomain']==k)/total*100 for k in W}})
 firststats.append((len(first),p,total))
for k in TW: print(k,round(statistics.mean(x[k] for x in res),2),'range',round(min(x[k] for x in res),1),round(max(x[k] for x in res),1),'target',round(TW[k]*100,1))
print('total pts avg',statistics.mean(x['total'] for x in res),'first failed',failure,'first pts avg',statistics.mean(x[1] for x in firststats),'first % avg',statistics.mean(x['firstPct'] for x in res))
for k in W: print(k,round(statistics.mean(x['domains'][k] for x in res),2),'target',round(W[k]*100,1))
