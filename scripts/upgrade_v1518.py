import json,re,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
p=ROOT/'index.html'; s=p.read_text(encoding='utf-8')
start=s.index('const DATA=')+len('const DATA='); depth=0; instr=False; esc=False
for i in range(start,len(s)):
    c=s[i]
    if instr:
        if esc: esc=False
        elif c=='\\': esc=True
        elif c=='"': instr=False
    else:
        if c=='"': instr=True
        elif c in '{[': depth+=1
        elif c in '}]':
            depth-=1
            if depth==0:
                end=i+1; data=json.loads(s[start:end]); break
else: raise RuntimeError('DATA JSON introuvable')
chapter=next(ch for ch in data['math']['chapters'] if ch['id']=='geometrie')
existing={q.get('taxonomy',{}).get('id') for q in chapter['questions']}
new=[
 {
  'type':'table','prompt':'On translate le point A(−1 ; 4) selon le vecteur (3 ; −2). Complète les coordonnées du point image A′.','cells':['Abscisse de A′','Ordonnée de A′'],'answer':[2,2],
  'explanation':'Une translation de vecteur (3 ; −2) ajoute 3 à l’abscisse et retranche 2 à l’ordonnée : A′(−1 + 3 ; 4 − 2), donc A′(2 ; 2).','points':2,'difficulty':2,
  'competencyId':'math_geometrie_transformations_reperage','competencyName':'Transformations, symétries et repérage','hint':'Applique séparément les deux composantes du vecteur : déplacement horizontal puis vertical.','remediation':'Pour une translation de vecteur (a ; b), un point (x ; y) devient (x + a ; y + b).',
  'taxonomy':{'id':'geometrie-transform-translation-001','subject':'math','domain':'geometrie','themes':['transformations','translation','coordonnees'],'themeLabels':['Transformations','Translation','Coordonnées'],'level':2,'levelLabel':'Application','priority':'high','exerciseType':'table','exerciseTypeLabel':'Tableau à compléter','competency':'Transformations du plan','sourcePeriod':'Socles de compétences – compétence 38 et 42','learningStage':'practice','socleDomain':'Solides et figures','socleCompetencies':['Construire et décrire des symétries, translations et rotations','Décrire l’effet d’une transformation sur les coordonnées'],'transversalCompetencies':['comprendre','appliquer'],'framework':'socles-competences','ce1dTaskProfile':{'resources':2,'simple':0,'complex':0,'justification':0},'ce1dTaskProfileVersion':'2026-guide-audit-1','examEligibility':'practice-only'},
  'soclesCompetencies':['38','42'],'soclesMappingType':'direct','soclesDomain':'Les solides et figures','soclesSource':'Socles de compétences – Formation mathématique, 3e étape.','soclesDomains':['Les solides et figures'],'soclesDirectCompetencies':['38','42'],'soclesRelatedCompetencies':[],'competencyDescription':'Décrire une translation et son effet sur les coordonnées.','competencySourceId':'math_skill_transformations'
 },
 {
  'type':'table','prompt':'On effectue une rotation de 90° dans le sens antihoraire, de centre O(0 ; 0). Le point A a pour coordonnées (2 ; 1). Complète les coordonnées de son image A′.','cells':['Abscisse de A′','Ordonnée de A′'],'answer':[-1,2],
  'explanation':'Une rotation de 90° dans le sens antihoraire autour de l’origine transforme (x ; y) en (−y ; x). Ainsi A(2 ; 1) devient A′(−1 ; 2).','points':2,'difficulty':3,
  'competencyId':'math_geometrie_transformations_reperage','competencyName':'Transformations, symétries et repérage','hint':'Fais tourner le point d’un quart de tour autour de l’origine, dans le sens inverse des aiguilles d’une montre.','remediation':'Pour un quart de tour antihoraire de centre O, (x ; y) devient (−y ; x). Vérifie le quadrant dans lequel arrive le point.',
  'taxonomy':{'id':'geometrie-transform-rotation-001','subject':'math','domain':'geometrie','themes':['transformations','rotation','coordonnees'],'themeLabels':['Transformations','Rotation','Coordonnées'],'level':3,'levelLabel':'Approfondissement','priority':'high','exerciseType':'table','exerciseTypeLabel':'Tableau à compléter','competency':'Transformations du plan','sourcePeriod':'Socles de compétences – compétence 38 et 42','learningStage':'practice','socleDomain':'Solides et figures','socleCompetencies':['Construire et décrire des symétries, translations et rotations','Décrire l’effet d’une transformation sur les coordonnées'],'transversalCompetencies':['comprendre','raisonner','appliquer'],'framework':'socles-competences','ce1dTaskProfile':{'resources':2,'simple':0,'complex':0,'justification':0},'ce1dTaskProfileVersion':'2026-guide-audit-1','examEligibility':'practice-only'},
  'soclesCompetencies':['38','42'],'soclesMappingType':'direct','soclesDomain':'Les solides et figures','soclesSource':'Socles de compétences – Formation mathématique, 3e étape.','soclesDomains':['Les solides et figures'],'soclesDirectCompetencies':['38','42'],'soclesRelatedCompetencies':[],'competencyDescription':'Décrire une rotation et son effet sur les coordonnées.','competencySourceId':'math_skill_transformations'
 },
 {
  'type':'choice','prompt':'Une figure subit une translation ou une rotation. Quelles propriétés sont conservées dans les deux cas ?','choices':['Les longueurs et les mesures des angles','Les coordonnées de tous les points','L’orientation de la figure dans le plan','La position de chaque point'], 'answer':0,
  'explanation':'Une translation et une rotation sont des isométries : elles conservent les longueurs et les mesures des angles. En revanche, les coordonnées et l’orientation peuvent changer.','points':1,'difficulty':2,
  'competencyId':'math_geometrie_transformations_reperage','competencyName':'Transformations, symétries et repérage','hint':'Distingue les propriétés intrinsèques de la figure de sa position dans le plan.','remediation':'Une isométrie conserve les distances et les angles, mais peut modifier les coordonnées et l’orientation.',
  'taxonomy':{'id':'geometrie-transform-isometries-001','subject':'math','domain':'geometrie','themes':['transformations','proprietes'],'themeLabels':['Transformations','Propriétés'],'level':2,'levelLabel':'Application','priority':'high','exerciseType':'choice','exerciseTypeLabel':'QCM','competency':'Transformations du plan','sourcePeriod':'Socles de compétences – compétence 38','learningStage':'practice','socleDomain':'Solides et figures','socleCompetencies':['Reconnaître, comparer et caractériser translation, symétrie axiale et rotation'],'transversalCompetencies':['comprendre','raisonner'],'framework':'socles-competences','ce1dTaskProfile':{'resources':1,'simple':0,'complex':0,'justification':0},'ce1dTaskProfileVersion':'2026-guide-audit-1','examEligibility':'practice-only'},
  'soclesCompetencies':['38'],'soclesMappingType':'direct','soclesDomain':'Les solides et figures','soclesSource':'Socles de compétences – Formation mathématique, 3e étape.','soclesDomains':['Les solides et figures'],'soclesDirectCompetencies':['38'],'soclesRelatedCompetencies':[],'competencyDescription':'Reconnaître les propriétés conservées par les transformations du plan.','competencySourceId':'math_skill_transformations'
 }
]
for q in new:
    if q['taxonomy']['id'] not in existing: chapter['questions'].append(q)
# Update only DATA literal
s=s[:start]+json.dumps(data,ensure_ascii=False,separators=(',',':'))+s[end:]
# version and service worker
s=s.replace('Version <strong>15.17.0</strong>','Version <strong>15.18.0</strong>')
p.write_text(s,encoding='utf-8')
(ROOT/'VERSION.txt').write_text('15.18.0\n',encoding='utf-8')
# manifest
mp=ROOT/'manifest.webmanifest'; m=json.loads(mp.read_text()); m['version']='15.18.0'; mp.write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
# service worker cache token
sw=ROOT/'service-worker.js'; x=sw.read_text(); x=re.sub(r'cap-ce1d-2027-v[0-9-]+','cap-ce1d-2027-v15-18-0',x); sw.write_text(x)
# README and changelog prepend
readme=ROOT/'README.md'; r=readme.read_text(encoding='utf-8'); r=r.replace('# Cap-CE1D 2027 — V15.17.0','# Cap-CE1D 2027 — V15.18.0',1)
entry='''## Nouveautés V15.18.0\n\n- Audit ciblé des transformations géométriques à partir de la matrice des Socles de compétences.\n- Ajout de trois exercices originaux : translation d’un point par vecteur, rotation de 90° autour de l’origine et propriétés conservées par translation/rotation.\n- Les trois nouveaux exercices sont disponibles en entraînement, mais exclus des examens blancs officiels (`practice-only`) tant que leur présence dans les épreuves récentes n’est pas établie.\n- Compétences directement associées : Socles 38 et 42.\n- Rapport : `AUDIT_TRANSFORMATIONS_GEOMETRIQUES_V15.18.0.md`.\n\n'''
marker='## Nouveautés V15.17.0'
r=r.replace(marker,entry+marker,1); readme.write_text(r,encoding='utf-8')
ch=ROOT/'CHANGELOG.md'; c=ch.read_text(encoding='utf-8'); c='''## V15.18.0 — Transformations géométriques\n\n- Audit des transformations à partir de la matrice des Socles : translation et rotation peu représentées, effets sur les coordonnées à renforcer.\n- Ajout de trois exercices originaux sur translation vectorielle, rotation de 90° et propriétés invariantes des isométries.\n- Les nouveaux items sont marqués `practice-only` : ils enrichissent l’entraînement aux Socles sans modifier la sélection des examens blancs.\n- Profils de tâches, réponses et explications intégrés ; aucun changement Supabase.\n- Rapport : `AUDIT_TRANSFORMATIONS_GEOMETRIQUES_V15.18.0.md`.\n\n'''+c
ch.write_text(c,encoding='utf-8')
# report
report='''# Audit des transformations géométriques — V15.18.0\n\nDate : 6 décembre 2026  \nBase : Cap-CE1D V15.17.0  \nPérimètre : transformations géométriques du chapitre Géométrie.\n\n## 1. Constat à partir de la matrice des Socles\n\nLa matrice `MATRICE_SOCLES_MATHEMATIQUES_V10.61.0.md` identifie la compétence 38 comme « Reconnaître et caractériser translation, symétrie axiale et rotation » et la compétence 42 comme « Décrire l’effet d’une transformation sur les coordonnées ». Elle signale une couverture limitée (3 rattachements pour la compétence 38) et recommande de renforcer la variété des transformations et leurs effets sur les coordonnées.\n\nLa banque travaillait surtout la symétrie axiale, avec des changements de signe dans les coordonnées. La translation et la rotation n’étaient pas illustrées par des exercices dédiés dans le chapitre Géométrie.\n\n## 2. Ajouts V15.18.0\n\nTrois exercices originaux ont été ajoutés :\n\n| Identifiant | Compétence | Barème | Objectif |\n|---|---|---:|---|\n| `geometrie-transform-translation-001` | 38, 42 | 2 | Appliquer un vecteur de translation aux coordonnées. |\n| `geometrie-transform-rotation-001` | 38, 42 | 2 | Déterminer l’image d’un point par un quart de tour antihoraire de centre O. |\n| `geometrie-transform-isometries-001` | 38 | 1 | Identifier les propriétés conservées par translation et rotation. |\n\nLes réponses et explications détaillent les règles de transformation. Les deux exercices de coordonnées utilisent un tableau à compléter ; le troisième est un QCM.\n\n## 3. Périmètre des examens blancs\n\nLes trois items portent sur des compétences explicitement présentes dans les Socles. Toutefois, leur présence n’a pas été établie dans les questionnaires CE1D récents consultés dans le cadre de cet audit. Ils sont donc marqués `examEligibility: practice-only` : ils enrichissent la préparation et la consolidation, mais ne sont pas injectés dans le générateur d’examens blancs calibré sur les épreuves récentes. Cette distinction évite de confondre couverture des Socles et fréquence observée dans les épreuves officielles.\n\n## 4. Contrôles\n\nÀ vérifier par le script de qualité : présence unique des trois identifiants, cohérence des réponses et profils de tâches, conservation de l’exclusion `practice-only`, décompte global et cohérence des versions. La validation visuelle des tableaux de réponse doit encore être réalisée dans un navigateur. Aucun appel Supabase/OpenAI n’est requis par ces ajouts.\n\n## 5. Limites\n\nCette évolution ne prétend pas démontrer que translation et rotation seront évaluées dans le prochain CE1D. Elle répond à la couverture des Socles et reste distincte de la sélection des examens blancs fondée sur les formats officiels récents.\n'''
(ROOT/'AUDIT_TRANSFORMATIONS_GEOMETRIQUES_V15.18.0.md').write_text(report,encoding='utf-8')
print('Added',sum(q['taxonomy']['id'] not in existing for q in new),'questions; chapter total',len(chapter['questions']))
