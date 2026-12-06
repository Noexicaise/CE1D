from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'index.html'; html=p.read_text(encoding='utf-8')
start=html.index('const DATA=')+len('const DATA='); depth=0; ins=False; esc=False
for i in range(start,len(html)):
 c=html[i]
 if ins:
  if esc: esc=False
  elif c=='\\': esc=True
  elif c=='"': ins=False
 else:
  if c=='"': ins=True
  elif c in '{[': depth+=1
  elif c in '}]':
   depth-=1
   if depth==0:
    end=i+1; data=json.loads(html[start:end]); break
else: raise SystemExit('DATA introuvable')
chapters={c['id']:c for c in data['math']['chapters']}
# Retain the Pythagoras item as optional enrichment, but keep it out of the CE1D mock-exam pool:
# it is not an explicit competency in the supplied 2026 Socles/correction matrix.
q40=next(q for q in chapters['geometrie']['questions'] if q.get('taxonomy',{}).get('id')=='geometrie-q040')
q40['taxonomy']['priority']='low'
q40['taxonomy']['examEligibility']='practice-only'
q40['taxonomy']['sourcePeriod']='Approfondissement complémentaire — non repris parmi les compétences explicitement évaluées dans le guide CE1D 2026'

geometry={
 'id':'math-geometrie-paralleles-001',
 'prompt':('Deux droites parallèles d et e sont coupées par une sécante t qui descend de gauche à droite. '
           'À l’intersection de t avec d, l’angle situé sous d et à droite de t mesure 68°. '
           '1) Détermine l’angle situé au-dessus de e et à gauche de t. '
           '2) Détermine l’angle adjacent situé au-dessus de e et à droite de t. '
           '3) Explique les propriétés utilisées.'),
 'type':'written',
 'answer':('1) L’angle situé au-dessus de e et à gauche de t mesure 68° : ce sont des angles alternes-internes formés par deux droites parallèles. '
           '2) L’angle adjacent situé au-dessus de e et à droite de t mesure 112°, car deux angles adjacents qui forment un angle plat ont une somme de 180° : 180° − 68° = 112°. '),
 'explanation':('Les droites d et e sont parallèles. La sécante t forme des angles alternes-internes égaux : le premier angle demandé vaut donc 68°. '
                'Les deux angles situés au-dessus de e, de part et d’autre de t, sont adjacents et forment un angle plat. Leur somme vaut 180°. '
                'Le second angle vaut donc 180° − 68° = 112°. Il faut nommer les propriétés, pas seulement donner les mesures.'),
 'points':5,'difficulty':3,'competencyId':'math_geometrie_angles','competencyName':'Utiliser les propriétés des angles et des droites parallèles',
 'hint':'Repère d’abord la position des deux angles par rapport aux droites parallèles et à la sécante. Ensuite, observe les deux angles adjacents.',
 'remediation':'Revois les angles alternes-internes formés par deux parallèles et une sécante, puis la somme de deux angles adjacents qui forment un angle plat.',
 'rubric':[
  {'criterion':'Identifie les angles alternes-internes et leur égalité','points':1},
  {'criterion':'Calcule correctement le premier angle : 68°','points':1},
  {'criterion':'Identifie que les deux angles adjacents forment un angle plat','points':1},
  {'criterion':'Calcule correctement le second angle : 112°','points':1},
  {'criterion':'Explique les deux propriétés géométriques avec un raisonnement cohérent','points':1}],
 'taxonomy':{'id':'math-geometrie-paralleles-001','subject':'math','domain':'geometrie','themes':['Angles','Droites parallèles','Angles alternes-internes','Argumentation'],'themeLabels':['Angles et droites parallèles','Justifier une démarche'],'level':3,'levelLabel':'Approfondissement','priority':'very-high','exerciseType':'written','exerciseTypeLabel':'Réponse rédigée avec barème','competency':'math_m41','sourcePeriod':'Entraînement original · inspiré des compétences CE1D 2026 (FS3-41)','learningStage':'practice','socleDomain':'Solides et figures','ce1dTaskProfile':{'resources':0,'simple':0,'complex':3,'justification':2},'ce1dTaskProfileVersion':'2026-guide-audit-2'},
 'soclesCompetencies':['41'],'soclesMappingType':'direct','soclesDomain':'Les solides et figures','soclesSource':'Socles de compétences – Formation mathématique, 3e étape ; compétence 41, angles, distances et droites remarquables, recoupée avec le guide de correction CE1D 2026.','soclesDomains':['Les solides et figures'],'soclesDirectCompetencies':['41'],'soclesRelatedCompetencies':[],'competencyDescription':'Utiliser les propriétés des angles et des droites parallèles pour déterminer des amplitudes et justifier une démarche.','competencySourceId':'math_skill_angles_droites'
}

measure={
 'id':'math-grandeurs-offres-001',
 'prompt':('Un casque coûte 300 €. Deux magasins proposent des promotions différentes.\n'
           '• Offre A : une réduction de 20 % sur le prix initial.\n'
           '• Offre B : une réduction immédiate de 50 €, puis une réduction supplémentaire de 10 % sur le prix déjà réduit.\n'
           'Calcule le prix final dans chaque magasin. Quelle offre est la plus avantageuse ? Justifie ton choix en présentant les étapes de calcul.'),
 'type':'written',
 'answer':('Offre A : 20 % de 300 € = 60 €. Prix final : 300 − 60 = 240 €.\n'
           'Offre B : 300 − 50 = 250 €. 10 % de 250 € = 25 €. Prix final : 250 − 25 = 225 €.\n'
           'L’offre B est la plus avantageuse : elle coûte 225 €, soit 15 € de moins que l’offre A.'),
 'explanation':('Pour comparer les offres, il faut calculer le prix réellement payé et appliquer chaque réduction dans le bon ordre.\n'
                'Offre A : 300 × 0,20 = 60 €, puis 300 − 60 = 240 €.\n'
                'Offre B : 300 − 50 = 250 €, puis 250 × 0,10 = 25 €, et enfin 250 − 25 = 225 €.\n'
                'La différence est 240 − 225 = 15 €. L’offre B est donc la plus avantageuse. La deuxième réduction de l’offre B porte sur 250 €, pas sur 300 €.'),
 'points':5,'difficulty':3,'competencyId':'math_grandeurs_pourcentages','competencyName':'Calculer des pourcentages et comparer des offres',
 'hint':'Calcule séparément le prix final de chaque offre. Attention : dans l’offre B, la deuxième réduction s’applique après la première.',
 'remediation':'Pour une réduction en pourcentage, calcule d’abord le montant de la réduction sur la base indiquée, puis soustrais-le. Compare ensuite les prix finaux.',
 'rubric':[
  {'criterion':'Offre A : montant de la réduction correct (60 €)','points':1},
  {'criterion':'Offre A : prix final correct (240 €)','points':1},
  {'criterion':'Offre B : prix après la réduction fixe correct (250 €)','points':1},
  {'criterion':'Offre B : deuxième réduction et prix final corrects (25 € puis 225 €)','points':1},
  {'criterion':'Compare les prix finaux et justifie le choix de l’offre B (15 € moins chère)','points':1}],
 'taxonomy':{'id':'math-grandeurs-offres-001','subject':'math','domain':'grandeurs','themes':['Pourcentages','Réductions successives','Comparaison de prix','Problème contextualisé'],'themeLabels':['Pourcentages','Comparer des offres'],'level':3,'levelLabel':'Approfondissement','priority':'very-high','exerciseType':'written','exerciseTypeLabel':'Réponse rédigée avec barème','competency':'math_m55','sourcePeriod':'Entraînement original · inspiré des tâches de comparaison d’offres du CE1D 2026 (G2-55)','learningStage':'practice','socleDomain':'Grandeurs','ce1dTaskProfile':{'resources':0,'simple':0,'complex':3,'justification':2},'ce1dTaskProfileVersion':'2026-guide-audit-2'},
 'soclesCompetencies':['55'],'soclesMappingType':'direct','soclesDomain':'Les grandeurs','soclesSource':'Socles de compétences – Formation mathématique, 3e étape ; compétence 55, calculer des pourcentages, recoupée avec le guide de correction CE1D 2026.','soclesDomains':['Les grandeurs'],'soclesDirectCompetencies':['55'],'soclesRelatedCompetencies':[],'competencyDescription':'Calculer des réductions successives, comparer des prix finaux et justifier une décision.','competencySourceId':'math_skill_pourcentages'
}
for q in (geometry,measure):
 if any(x.get('taxonomy',{}).get('id')==q['id'] for c in data['math']['chapters'] for x in c['questions']): raise SystemExit('ID déjà présent '+q['id'])
chapters['geometrie']['questions'].append(geometry)
chapters['proportion']['questions'].append(measure)
# Add explicit practice-only exclusion to long mock-exam candidate pool.
old="const MATH_OFFICIAL_TASK_WEIGHTS={resources:75/130,simple:27/130,complex:14/130,justification:14/130};"
new="const MATH_OFFICIAL_TASK_WEIGHTS={resources:75/130,simple:27/130,complex:14/130,justification:14/130};\n// Les contenus d'approfondissement non explicitement attendus dans les Socles/guide CE1D restent accessibles en entraînement, mais sont exclus des examens blancs officiels."
assert old in html
html=html.replace(old,new,1)
old2="const excluded=new Set(excludedIds||[]),all=DATA.math.chapters.flatMap(ch=>(ch.questions||[]).map((q,index)=>mathExamCandidate(q,ch,index)));"
new2="const excluded=new Set(excludedIds||[]),all=DATA.math.chapters.flatMap(ch=>(ch.questions||[]).filter(q=>q?.taxonomy?.examEligibility!=='practice-only').map((q,index)=>mathExamCandidate(q,ch,index)));"
assert old2 in html
html=html.replace(old2,new2,1)
serialized=json.dumps(data,ensure_ascii=False,separators=(',',':'))
html=html[:start]+serialized+html[end:]
html=html.replace('Version <strong>15.14.0</strong>','Version <strong>15.15.0</strong>')
p.write_text(html,encoding='utf-8')
# Update scripts and release metadata.
qc=ROOT/'scripts/quality-check.py'; s=qc.read_text(encoding='utf-8').replace("'math':262","'math':264")
needle="    step_item=[q for ch in data.get('math',{}).get('chapters',[]) for q in ch.get('questions',[]) if q.get('taxonomy',{}).get('id')=='math-nombres-livret1-steps-001']"
insert="""    for qid, domain, competency in [('math-geometrie-paralleles-001','Solides et figures','41'),('math-grandeurs-offres-001','Grandeurs','55')]:
        found=[q for q in all_math_questions if q.get('taxonomy',{}).get('id')==qid]
        if len(found)!=1: errors.append(f'{qid}: exercice ciblé absent ou dupliqué'); continue
        q=found[0]; profile=q.get('taxonomy',{}).get('ce1dTaskProfile',{}); rubric=q.get('rubric',[])
        if q.get('type')!='written' or q.get('points')!=5: errors.append(f'{qid}: type ou barème incorrect')
        if sum(float(x.get('points',0)) for x in rubric)!=5: errors.append(f'{qid}: barème critérié incorrect')
        if profile.get('complex')!=3 or profile.get('justification')!=2: errors.append(f'{qid}: profil de tâche incorrect')
        if q.get('taxonomy',{}).get('socleDomain')!=domain or competency not in q.get('soclesCompetencies',[]): errors.append(f'{qid}: rattachement Socles incorrect')
    pythagoras=[q for q in all_math_questions if q.get('taxonomy',{}).get('id')=='geometrie-q040']
    if len(pythagoras)!=1 or pythagoras[0].get('taxonomy',{}).get('examEligibility')!='practice-only': errors.append('Pythagore doit rester en approfondissement et être exclu des examens blancs')
"""
assert needle in s
s=s.replace(needle,insert+needle,1)
qc.write_text(s,encoding='utf-8')
# Version metadata
(ROOT/'VERSION.txt').write_text('15.15.0\n',encoding='utf-8')
manifest=json.loads((ROOT/'manifest.webmanifest').read_text(encoding='utf-8')); manifest['version']='15.15.0'; (ROOT/'manifest.webmanifest').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sw=(ROOT/'service-worker.js').read_text(encoding='utf-8').replace('v15-14-0','v15-15-0'); (ROOT/'service-worker.js').write_text(sw,encoding='utf-8')
# Changelog full history retained
cl=ROOT/'CHANGELOG.md'; c=cl.read_text(encoding='utf-8')
entry='''## V15.15.0 — Renforcement géométrie et grandeurs\n\n- Ajout de deux tâches rédigées originales de 5 points : angles formés par deux parallèles et une sécante ; comparaison de deux offres avec réductions successives.\n- Chaque tâche possède un barème critérié, une ventilation 3 points de tâche complexe + 2 points de justification et utilise l’analyse IA obligatoire.\n- Audit du périmètre : la question Pythagore `geometrie-q040` est conservée comme approfondissement facultatif, mais exclue des examens blancs car le théorème n’apparaît pas comme compétence explicite dans la matrice des Socles/guide CE1D 2026 consultée.\n- Le générateur ignore désormais explicitement les questions marquées `examEligibility: practice-only`, sans les supprimer de l’entraînement.\n- Banque : 841 exercices, dont 264 en mathématiques. Rapport : `AUDIT_GEOMETRIE_GRANDEURS_MATHS_V15.15.0.md`.\n\n'''
cl.write_text(entry+c,encoding='utf-8')
# README top section
rd=ROOT/'README.md'; r=rd.read_text(encoding='utf-8')
startline=r.find('\n\n')
newtop='''# Cap-CE1D 2027 — V15.15.0\n\nLa V15.15.0 renforce les exercices de géométrie et de grandeurs à partir des tâches observées dans le guide officiel 2026. Deux réponses construites originales sont ajoutées : un raisonnement sur les angles formés par deux parallèles et une sécante, et une comparaison de deux offres à réductions successives. La question sur le théorème de Pythagore reste disponible comme approfondissement, mais n’entre plus dans les examens blancs, car cette notion n’est pas explicitement reprise dans la matrice des compétences CE1D 2026 consultée. La banque compte 841 exercices, dont 264 en mathématiques.\n\n## Nouveautés V15.15.0\n- Deux exercices originaux de 5 points avec critères explicites et analyse IA obligatoire.\n- Renforcement du raisonnement géométrique et de la comparaison de prix après réductions.\n- Exclusion des examens blancs du seul exercice Pythagore identifié comme approfondissement non explicite dans la matrice 2026, tout en le conservant en entraînement.\n- Rapport : `AUDIT_GEOMETRIE_GRANDEURS_MATHS_V15.15.0.md`.\n'''
if startline!=-1: r=newtop+r[startline:]
rd.write_text(r,encoding='utf-8')
