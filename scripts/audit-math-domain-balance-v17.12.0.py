# Reproduction de la simulation de sélection V17.12.0. Exécuter depuis le dossier racine de l’application.
exec(open('/mnt/data/cap_ce1d_v1710/scripts/audit-math-exam-profile-simulation-v17.11.0.py').read().split('res=[]; firststats=[]; failure=0')[0])
# Actual calculator policy eligibility
all=[q for q in all if q.get('calculatorPolicy',q.get('taxonomy',{}).get('calculatorPolicy')) in ['mental','forbidden','not-authorized'] or True] # retain all for remainder

def sim(dw,tw, runs=40):
 out=[]
 for seed in range(runs):
  rng=random.Random(seed); source=all[:]; rng.shuffle(source)
  avg=statistics.mean(q.get('points') or 1 for q in source); maxp=min(19.5,avg*41*.15)
  nc=[q for q in source if q['mathDomain']=='Nombres' and q['chapterId'] in ['nombres','calcul','algebre'] and str(q.get('calculatorPolicy',q.get('taxonomy',{}).get('calculatorPolicy',''))).lower() in ['mental','forbidden','not-authorized']]
  rng.shuffle(nc); first=[]; p=0; chapters=set()
  while len(first)<5:
   rem=[q for q in nc if q not in first and q['templateKey'] not in [x['templateKey'] for x in first] and p+(q.get('points') or 1)<=maxp]
   if not rem:break
   rem.sort(key=lambda q:(q['chapterId'] in chapters,q.get('points') or 1,-prio(q),rng.random()))
   q=rem[0];first.append(q);p+=q.get('points') or 1;chapters.add(q['chapterId'])
  used={q['questionId'] for q in first}; pool=[q for q in source if q['questionId'] not in used]
  sel=[];pbd=collections.Counter();tp=collections.Counter();sc=collections.Counter()
  for q in first:pbd[q['mathDomain']]+=q.get('points') or 1;tp.update(q['taskProfile']);sc[prio(q)]+=1
  avg2=statistics.mean(q.get('points') or 1 for q in pool); proj=p+36*avg2; targets={k:v*proj for k,v in W.items()}; ttargets={k:v*proj for k,v in TW.items()}; starget={0:21,1:1,2:3,3:4,4:5,5:7}; templates={q['templateKey'] for q in first}
  while len(sel)<36 and pool:
   scores=[]
   for i,q in enumerate(pool):
    if q['mathDomain'] not in W: continue
    dom=q['mathDomain'];pts=q.get('points') or 1;rem=targets[dom]-pbd.get(dom,0);nd=rem/max(1,proj);cov=.035 if any(x['mathDomain']==dom for x in sel) else .11;over=max(0,pts-rem)/max(1,proj);rep=sum(x['chapterId']==q['chapterId'] for x in sel)*.012
    rank=prio(q);sr=max(0,starget.get(rank,0)-sc.get(rank,0)-sum(prio(x)==rank for x in sel));sb=sr/max(1,starget.get(rank,1))*.22-(.12 if sr==0 else 0);fresh=rank*.035 if rank else .015;tr=.4 if q['templateKey'] in templates or any(x['templateKey']==q['templateKey'] for x in sel) else 0
    prof=q['taskProfile'];tb=sum(((ttargets[k]-tp.get(k,0))/max(1,proj))*(prof[k]/max(1,pts)) for k in TW)
    score=dw*(nd+cov-over-rep)+tw*tb+fresh+sb-tr+rng.random()*.015;scores.append((score,i))
   if not scores:break
   _,i=max(scores);q=pool.pop(i);sel.append(q);pbd[q['mathDomain']]+=q.get('points') or 1;tp.update(q['taskProfile'])
  exam=first+sel; total=sum(q.get('points') or 1 for q in exam);counts=collections.Counter()
  for q in exam:counts.update(q['taskProfile'])
  out.append(([sum((q.get('points') or 1) for q in exam if q['mathDomain']==k)/total*100 for k in W], [counts[k]/total*100 for k in TW],len(first)))
 return [statistics.mean(x[0][i] for x in out) for i in range(4)], [statistics.mean(x[1][i] for x in out) for i in range(4)],statistics.mean(x[2] for x in out)
a,b,c=sim(.55,.45);print('domain',list(map(lambda x:round(x,2),a)),'task',list(map(lambda x:round(x,2),b)),'first',c)
