from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
p=root/'index.html'; s=p.read_text(encoding='utf-8')
marker='const DATA='
st=s.index(marker)+len(marker); depth=0; instr=False; esc=False
for i in range(st,len(s)):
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
    data=json.loads(s[st:i+1]); end=i+1; break
solides=next(ch for ch in data['math']['chapters'] if ch['id']=='solides')
q=next(q for q in solides['questions'] if q.get('taxonomy',{}).get('id')=='solides-q029')
q.update({
 'type':'written',
 'prompt':'Un aquarium en forme de pavé droit a une base rectangulaire de 60 cm sur 30 cm. Il contient 45 L d’eau. Quelle est la hauteur de l’eau ? Présente les conversions et les calculs qui permettent de trouver cette hauteur.',
 'answer':'45 L = 45 000 cm³. Aire de la base : 60 × 30 = 1 800 cm². Hauteur : 45 000 ÷ 1 800 = 25 cm. La hauteur de l’eau est de 25 cm.',
 'explanation':'On cherche une hauteur à partir du volume et de l’aire de la base. Il faut d’abord convertir les litres en cm³ : 45 L = 45 dm³ = 45 000 cm³. L’aire de la base vaut 60 × 30 = 1 800 cm². Pour un pavé droit, V = aire de base × hauteur, donc hauteur = 45 000 ÷ 1 800 = 25 cm.',
 'points':3,
 'difficulty':3,
 'hint':'Convertis d’abord les 45 litres en cm³. Calcule ensuite l’aire de la base et utilise V = aire de base × hauteur.',
 'remediation':'Quand le volume et l’aire de la base sont connus, divise le volume par l’aire de la base pour retrouver la hauteur. Vérifie que les unités sont cohérentes.',
 'rubric':[
  {'criterion':'Conversion correcte : 45 L = 45 000 cm³','points':1},
  {'criterion':'Aire de la base correcte : 60 × 30 = 1 800 cm²','points':1},
  {'criterion':'Hauteur calculée et exprimée avec l’unité : 25 cm','points':1}
 ],
 'inputLabel':'Présente tes conversions et tes calculs :'
})
t=q['taxonomy']; t.update({
 'level':3,'levelLabel':'Approfondissement','priority':'high','exerciseType':'written','exerciseTypeLabel':'Réponse construite avec barème',
 'themes':['volumes','pave-droit','dimension-manquante','conversion-litres-cm3'],
 'themeLabels':['Volumes','Pavé droit','Dimension manquante','Conversion'],
 'sourcePeriod':'Entraînement original · approfondissement du calcul de volume et conversion',
 'ce1dTaskProfile':{'resources':0,'simple':1,'complex':2,'justification':0},
 'ce1dTaskProfileVersion':'2026-guide-audit-2'
})
new=json.dumps(data,ensure_ascii=False,separators=(',',':'))
s=s[:st]+new+s[end:]
p.write_text(s,encoding='utf-8')
# release metadata
(root/'VERSION.txt').write_text('15.17.0\n',encoding='utf-8')
p=root/'index.html'; s=p.read_text(encoding='utf-8').replace('Version <strong>15.16.0</strong>','Version <strong>15.17.0</strong>'); p.write_text(s,encoding='utf-8')
p=root/'manifest.webmanifest'; m=json.loads(p.read_text(encoding='utf-8')); m['version']='15.17.0'; p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=root/'service-worker.js'; s=p.read_text(encoding='utf-8').replace('cap-ce1d-2027-v15-16-0','cap-ce1d-2027-v15-17-0'); p.write_text(s,encoding='utf-8')
report='''# Audit ciblé — géométrie, solides et grandeurs — V15.17.0\n\nDate : 6 décembre 2026  \nBase : Cap-CE1D V15.16.0  \nPérimètre : questions des chapitres Géométrie, Solides et Grandeurs, atelier papier et préparation des examens blancs.\n\n## 1. Constat sur la géométrie plane\n\nLe chapitre Géométrie comporte 48 questions. Plusieurs notions sont travaillées de façon répétée : somme des angles d’un triangle (questions q003, q013, q015, q019, q027 et q041), propriétés des quadrilatères, angles du parallélogramme et symétries. Cette répétition peut être utile pour la progressivité et la variation des formats, mais elle ne doit pas être interprétée comme une couverture équivalente de toutes les compétences.\n\nLes questions de construction interactive (placement de points dans un repère) vérifient le repérage et l’ordre des sommets. Elles ne vérifient pas la maîtrise instrumentale d’une construction à la règle, à l’équerre, au compas ou au rapporteur. L’atelier papier V15.16.0 complète ce manque, avec correction humaine.\n\nLa question `geometrie-q040` sur Pythagore reste explicitement en `practice-only` : elle demeure disponible en entraînement, mais n’est pas sélectionnée dans les examens blancs. Cette distinction doit être conservée tant que la matrice officielle retenue ne confirme pas son évaluation explicite.\n\n## 2. Constat sur les solides et volumes\n\nLe chapitre Solides contient plusieurs exercices de calcul direct du volume d’un pavé droit : `solides-q005`, `solides-q011`, `solides-q013`, `solides-q015`, `solides-q016` et `solides-q021`. Les questions `solides-q029`, `solides-q033-v2` et `math-solides-multi-001` ajoutaient trois contextes d’aquarium avec remplissage partiel et conversion en litres. Les contextes ne sont pas strictement identiques, mais la stratégie reste très proche : calculer ou retrouver un volume d’eau dans un pavé droit puis convertir.\n\n### Correction de diversité\n\n`solides-q029` a été transformée en problème inverse : la base et le volume d’eau sont connus, l’élève doit retrouver la hauteur d’eau. Le barème distingue la conversion 45 L = 45 000 cm³, l’aire de base 1 800 cm² et la hauteur 25 cm. Le format est désormais une réponse construite à 3 points, avec critères explicites et analyse IA obligatoire. L’identifiant est conservé pour ne pas casser les références de progression.\n\nLes deux autres problèmes d’aquarium sont conservés : ils permettent de travailler le remplissage aux trois quarts et la hauteur d’eau obtenue à partir d’une distance au bord.\n\n## 3. Grandeurs : couverture à compléter\n\nLes questions `proportion-q003` et `proportion-q004` vérifient l’application directe des formules d’aire et de périmètre. Les problèmes contextualisés de l’allée intérieure et des offres promotionnelles introduisent davantage de choix de méthode. Le travail restant doit privilégier les dimensions manquantes, les figures composées/décomposées, les changements d’unités et la comparaison de stratégies, plutôt que multiplier les calculs directs.\n\n## 4. Conséquences pour le générateur\n\nAucun changement de structure du générateur n’est introduit dans cette version. Le profil de `solides-q029` est mis à jour pour refléter un point de tâche simple et deux points de tâche complexe. La question reste une réponse construite et doit passer par l’analyse IA obligatoire dans le parcours concerné.\n\nLes contraintes du générateur (41 questions, trois livrets, règles calculatrice et plafond de 15 % du livret 1) sont conservées. Elles devront être re-simulées avec le script de qualité avant chaque évolution du générateur.\n\n## 5. Contrôles et limites\n\nÀ vérifier : total de questions inchangé (841 au total, 264 en mathématiques), identifiant conservé, barème de 3 points, profil de tâche totalisant 3 points, syntaxe JavaScript, cohérence des versions et intégrité ZIP.\n\nLimite : l’audit de couverture est une analyse pédagogique de la banque et non une validation externe item par item. Les constructions papier nécessitent toujours une observation humaine ; aucune reconnaissance automatique des tracés n’est annoncée.\n'''
(root/'AUDIT_GEOMETRIE_SOLIDES_GRANDEURS_V15.17.0.md').write_text(report,encoding='utf-8')
# prepend changelog
p=root/'CHANGELOG.md'; s=p.read_text(encoding='utf-8'); entry='''## V15.17.0 — Audit ciblé géométrie, solides et grandeurs\n\n- Audit des 48 questions de géométrie : repérage des répétitions sur la somme des angles, quadrilatères, symétries et limites des constructions sur repère.\n- Audit des volumes : repérage de plusieurs calculs directs de pavés droits et de contextes d’aquariums proches.\n- Transformation de `solides-q029` en problème inverse : retrouver la hauteur d’eau à partir du volume et de l’aire de base.\n- Réponse construite à 3 points, barème critérié et profil pédagogique actualisé ; identifiant conservé pour préserver les références de progression.\n- La question Pythagore reste disponible en entraînement mais exclue des examens blancs (`practice-only`).\n- Rapport : `AUDIT_GEOMETRIE_SOLIDES_GRANDEURS_V15.17.0.md`.\n\n'''; p.write_text(entry+s,encoding='utf-8')
# README prepend while retaining full historical catalogue
p=root/'README.md'; s=p.read_text(encoding='utf-8'); intro='''# Cap-CE1D 2027 — V15.17.0\n\nLa V15.17.0 poursuit l’audit de la géométrie, des solides et des grandeurs. Elle diversifie le travail sur les volumes en remplaçant un calcul direct de volume d’aquarium par une recherche de dimension manquante. Le reste de la banque, les identifiants et les progressions sont conservés.\n\n## Nouveautés V15.17.0\n- Audit des répétitions en géométrie plane, des constructions sur repère et des calculs de volumes.\n- `solides-q029` devient une réponse construite : retrouver la hauteur d’eau à partir de 45 L et d’une base de 60 × 30 cm.\n- Barème critérié de 3 points et analyse IA obligatoire via le parcours de réponses construites.\n- Rapport : `AUDIT_GEOMETRIE_SOLIDES_GRANDEURS_V15.17.0.md`.\n\n'''; # Replace only first heading and initial intro, preserve remainder starting nouveautés v15.16
idx=s.find('## Nouveautés V15.16.0')
if idx!=-1: s=intro+s[idx:]
else: s=intro+s
p.write_text(s,encoding='utf-8')
