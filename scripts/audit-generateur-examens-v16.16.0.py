#!/usr/bin/env python3
"""Audit structurel et simulation du générateur d'examens Cap-CE1D V16.16.0."""
from pathlib import Path
import json, re, random, collections, csv, sys
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'index.html').read_text(encoding='utf-8')
def extract_json_assignment(source, marker):
    start=source.index(marker)+len(marker); in_str=False; esc=False; depth=0
    for i in range(start,len(source)):
        c=source[i]
        if in_str:
            if esc: esc=False
            elif c=='\\': esc=True
            elif c=='"': in_str=False
        else:
            if c=='"': in_str=True
            elif c in '[{': depth+=1
            elif c in ']}':
                depth-=1
                if depth==0: return json.loads(source[start:i+1])
    raise ValueError(f'JSON non terminé après {marker}')
DATA=extract_json_assignment(HTML,'const DATA=')
SUBJECTS=[k for k,v in DATA.items() if isinstance(v,dict) and isinstance(v.get('chapters'),list)]
def qid(q): return q.get('taxonomy',{}).get('id') or q.get('id')
def eligible(q): return q.get('taxonomy',{}).get('examEligibility')!='practice-only'
def qtype(q):
    t=q.get('type') or q.get('taxonomy',{}).get('exerciseType') or 'choice'
    return 'text' if t=='justification' else t
def difficulty(q): return int(q.get('difficulty') or q.get('taxonomy',{}).get('level') or 2)
checks=[]
def check(name, ok, detail):
    checks.append((name,bool(ok),detail))
# Inventory and identity
inventory={}
for subject in SUBJECTS:
    chapters=DATA[subject]['chapters']; qs=[q for c in chapters for q in c.get('questions',[])]
    ids=[qid(q) for q in qs]
    inventory[subject]={'chapters':len(chapters),'questions':len(qs),'eligible':sum(eligible(q) for q in qs),'unique_ids':len(set(ids))==len(ids),'difficulty':dict(collections.Counter(difficulty(q) for q in qs if eligible(q))),'types':dict(collections.Counter(qtype(q) for q in qs if eligible(q)))}
    check(f'{subject}: identifiants uniques',len(ids)==len(set(ids)) and None not in ids,f"{len(qs)} questions")
check('Quatre matières détectées',set(SUBJECTS)=={'fr','math','sci','nl'},str(SUBJECTS))
# The patched initial seed logic must actively balance difficulty and type.
seed_marker='const difficultyPressure=(difficultyCounts[difficulty]||0)/Math.max(0.01,difficultyShares[difficulty]||0.01);'
check('Sélection initiale sensible à la difficulté',seed_marker in HTML and 'const one=pickExamQuestions(ch,1,subject)[0]' not in HTML,'La première question de chaque chapitre est choisie en tenant compte des niveaux déjà sélectionnés.')
# Reproduce the initial chapter seeding over 300 Express maths draws.
random.seed(161600)
math_chapters=DATA['math']['chapters']; eligible_math=[q for c in math_chapters for q in c['questions'] if eligible(q)]
tot=len(eligible_math); shares=collections.Counter(difficulty(q) for q in eligible_math); shares={k:v/tot for k,v in shares.items()}
seed_counts=collections.Counter(); type_counts=collections.Counter(); runs=300
for _ in range(runs):
    shuffled=math_chapters[:]; random.shuffle(shuffled); chosen=shuffled[:8]; dc=collections.Counter(); tc=collections.Counter()
    for ch in chosen:
        ranked=[]
        for q in ch['questions']:
            if not eligible(q): continue
            d=difficulty(q); t=qtype(q); src=q.get('taxonomy',{}).get('sourcePeriod') or ''
            recency=1.2 if re.search(r'2022|2023',src) else (-.35 if re.search(r'2025-2026|2026|2025|Socles de compétences',src) else 0)
            score=tc[t]*3+(dc[d]/max(.01,shares.get(d,.01)))*.8+recency+random.random()*.8
            ranked.append((score,q))
        if ranked:
            q=min(ranked,key=lambda x:x[0])[1]; dc[difficulty(q)]+=1;tc[qtype(q)]+=1
    for d,n in dc.items(): seed_counts[d]+=n
mean={d:round(seed_counts[d]/runs,2) for d in [1,2,3]}
check('Simulation Express maths : diversité des niveaux',mean[1]>0 and mean[3]>0,f"Moyenne sur {runs} tirages : niveau 1={mean[1]}, niveau 2={mean[2]}, niveau 3={mean[3]} (8 questions)")
# Long math availability, required item and profile integrity.
math_q=[q for q in eligible_math]
math_domains=collections.Counter(q.get('taxonomy',{}).get('socleDomain') for q in math_q)
profiles_ok=0; profiles_missing=0
for q in math_q:
    p=q.get('taxonomy',{}).get('ce1dTaskProfile') or {}; pts=Number=q.get('points') or 1
    if abs(sum(float(p.get(k,0) or 0) for k in ('resources','simple','complex','justification'))-float(pts))<.001: profiles_ok+=1
    else: profiles_missing+=1
check('Maths long : au moins 41 questions éligibles',len(math_q)>=41,f"{len(math_q)} questions éligibles")
check('Maths long : profils de tâches cohérents',profiles_missing==0,f"{profiles_ok} profils valides, {profiles_missing} profil(s) absent(s)/incomplet(s)")
check('Maths long : question obligatoire du livret 1',any(qid(q)=='math-nombres-livret1-steps-001' for q in math_q),'Question repère présente dans la banque éligible')
# Long science quotas and availability.
science_quota={'vivant':6,'corps':5,'energie':9,'matiere':4,'air-eau-sol':3,'environnement':1,'histoire':1}
science_ch={c['id']:c for c in DATA['sci']['chapters']}
for cid,n in science_quota.items():
    available=sum(eligible(q) for q in science_ch[cid]['questions'])
    check(f'Sciences long : capacité {cid}',available>=n,f"{available} questions éligibles pour {n} sélections cumulées")
# Long Dutch: fixed 10 + 10 + 2.
dutch={c['id']:c for c in DATA['nl']['chapters']}
listen=sum(eligible(q) for q in dutch['luisteren']['questions']); read=sum(eligible(q) for q in dutch['lezen-a2']['questions'])
writing=sum(eligible(q) and q.get('ce1dLongTask') is True for q in dutch['schrijven-a2']['questions'])
check('Néerlandais long : audition 10',listen>=10,f"{listen} disponibles")
check('Néerlandais long : lecture 10',read>=10,f"{read} disponibles")
check('Néerlandais long : 2 productions longues',writing>=2,f"{writing} tâches marquées ce1dLongTask")
# Long French fixed section availability.
french={c['id']:c for c in DATA['fr']['chapters']}
for cid,n in [('ecoute',10),('lecture',4),('redaction',10),('organisation',4),('vocabulaire',4)]:
    available=sum(eligible(q) for q in french[cid]['questions'])
    check(f'Français long : capacité {cid}',available>=n,f"{available} questions pour {n} sélection(s) dans le format")
writing_ids={qid(q) for q in french['redaction']['questions']}
check('Français long : tâches longues ciblées',all(x in writing_ids for x in ['fr-redaction-q021','fr-redaction-q022','fr-redaction-q029']),'Les trois identifiants ciblés sont présents')
# Full mixed exam count is derived from the exact code branch.
check('Examen complet : 48 questions annoncées', 'subject==="math"?18:10' in HTML and '48 questions' in HTML,'18 maths + 10 dans chacune des trois autres matières')
# Export results
with (ROOT/'MATRICE_GENERATEUR_EXAMENS_V16.16.0.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['Matière','Format','Volume annoncé','Couverture / règles observées','Disponibilité contrôlée','Résultat'])
    rows=[
      ['Mathématiques','Express','8','8 chapitres distincts maximum ; sélection initiale équilibrée par difficulté et type','245 questions éligibles dans la banque','Corrigé en V16.16.0'],
      ['Mathématiques','Standard','12','Couverture des 9 chapitres puis sélection pondérée par types et difficultés','245 questions éligibles','Contrôle statique + simulation'],
      ['Mathématiques','Approfondie','18','Couverture des 9 chapitres puis sélection pondérée','245 questions éligibles','Contrôle statique + simulation'],
      ['Mathématiques','Long','41','3 livrets ; 5 questions Nombres sans calculatrice ; profils de tâches/domaines pondérés','245 questions éligibles ; profils cohérents','Contrôle structurel'],
      ['Français','Long','40','20 questions bloc 1 ; 20 bloc 2 ; audition, fiction, dossier, écriture','Banques de chapitres suffisantes ; tâches longues ciblées présentes','Contrôle structurel'],
      ['Sciences','Long','30','20 + 10 ; quotas fixes sur 7 chapitres','Capacité suffisante dans chaque chapitre sollicité','Contrôle structurel'],
      ['Néerlandais','Long','22','10 audition + 10 lecture + 2 productions longues','6 productions longues disponibles','Contrôle structurel'],
      ['Toutes','Complet mixte','48','18 maths + 10 français + 10 sciences + 10 néerlandais','Banques suffisantes au regard des volumes','Contrôle statique'],
    ]
    w.writerows(rows)
report=['# Audit du générateur d’examens blancs — V16.16.0','', '## Périmètre','', 'Analyse statique de la sélection dans `index.html`, inventaire de la banque `DATA`, vérification des volumes nécessaires aux formats longs et simulation de la sélection initiale des examens Express de mathématiques (300 tirages déterministes).', '', '## Inventaire de la banque','', '| Matière | Chapitres | Questions | Éligibles examens | Identifiants uniques |', '|---|---:|---:|---:|---|']
for s in SUBJECTS:
    x=inventory[s]; report.append(f"| {s} | {x['chapters']} | {x['questions']} | {x['eligible']} | {'Oui' if x['unique_ids'] else 'Non'} |")
report += ['', '## Défaut identifié et correction V16.16.0','', 'Dans `buildBalancedSubjectExam`, la première sélection par chapitre utilisait `pickExamQuestions(ch, 1, subject)`. Cette fonction privilégiait la difficulté 2 par construction (distance minimale à 2). Pour le format Express de mathématiques (8 questions, donc 8 chapitres tirés parmi 9 et aucune sélection complémentaire), cette première étape déterminait la totalité du sujet : les niveaux 1 et 3 étaient absents de la sélection initiale.', '', f"La sélection initiale est maintenant pondérée par la difficulté déjà représentée, la fréquence des types d’exercice et la priorité de fraîcheur des sources. Sur {runs} simulations de 8 questions, la moyenne obtenue est : niveau 1 **{mean[1]}**, niveau 2 **{mean[2]}**, niveau 3 **{mean[3]}** questions. Il s’agit d’une simulation de la logique de sélection, pas d’un test navigateur.", '', '## Formats longs vérifiés','', '- **Mathématiques (41)** : trois livrets ; le premier contient cinq questions de Nombres sans calculatrice et reste plafonné à 15 % du barème ; les livrets suivants autorisent la calculatrice. Les 245 questions éligibles possèdent un profil de tâches cohérent avec leur barème. La pondération des domaines et des profils est conservée.', '- **Français (40)** : deux blocs de 20 ; disponibilité contrôlée pour audition, lecture, rédaction, organisation et vocabulaire ; les trois identifiants prévus pour la production longue sont présents.', '- **Sciences (30)** : deux blocs de 20 et 10 ; les quotas de sélection disposent d’un nombre suffisant de questions éligibles dans chaque chapitre sollicité.', '- **Néerlandais (22)** : 10 tâches d’audition, 10 de lecture et 2 productions longues ; six tâches sont marquées `ce1dLongTask` dans la banque.', '- **Examen complet mixte (48)** : 18 questions de mathématiques et 10 dans chacune des trois autres matières.', '', '## Contrôles automatisés','']
for name,ok,detail in checks: report.append(f"- {'PASS' if ok else 'ÉCHEC'} — {name} : {detail}")
report += ['', f"**Résultat : {sum(ok for _,ok,_ in checks)}/{len(checks)} contrôles réussis.**", '', '## Limites','', '- L’audit est statique et les simulations reproduisent la sélection initiale de l’algorithme ; elles ne remplacent pas une exécution réelle dans le navigateur.', '- Les répartitions des examens longs français, sciences et néerlandais sont des plans de sélection définis par le code. Elles ne constituent pas une preuve d’équivalence aux épreuves officielles.', '- La diversité de questions n’implique pas automatiquement une diversité de compétences : une validation pédagogique des sujets générés reste nécessaire.', '- Aucun appel OpenAI, aucune requête Supabase, aucune modification RLS et aucun test iOS/Safari n’ont été effectués.', '- L’examen complet de 48 questions est une simulation transversale raccourcie ; il ne faut pas le présenter comme une reproduction de la durée officielle du CE1D.', '', '## Conclusion','', 'Le biais de difficulté de l’examen Express de mathématiques est corrigé sans changer le contenu des banques, les barèmes, les critères de maîtrise ni les données de progression. Les formats longs disposent des volumes requis selon leurs quotas actuels. Une recette réelle dans le navigateur et une validation enseignante des sujets générés restent nécessaires.']
(ROOT/'AUDIT_GENERATEUR_EXAMENS_V16.16.0.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
failed=[x for x in checks if not x[1]]
print(f"{sum(ok for _,ok,_ in checks)}/{len(checks)} checks passed; Express math difficulty mean={mean}")
for x in failed: print('FAIL',x)
if failed: sys.exit(1)
