import re,json,csv,os,zipfile,subprocess
root='/mnt/data/ce1d_work'; idx=os.path.join(root,'index.html')
s=open(idx,encoding='utf-8').read(); m=re.search(r'const DATA=(.*?);const PROGRESS_KEY=',s,re.S); data=json.loads(m.group(1)); c=next(x for x in data['sci']['chapters'] if x['id']=='corps')
issues=[
('corps-q003','Support visuel absent du libellé','Le texte demande d’observer le schéma d’une villosité intestinale, mais aucun schéma n’est inclus dans le prompt de la question.','Risque de consigne incomplète si la question est affichée indépendamment de la théorie. Ajouter le schéma au prompt ou reformuler la consigne pour être autonome.','Élevé'),
('corps-q014','Schémas du coude non présents dans le prompt','Le dossier demande d’observer deux schémas simplifiés du coude, mais le prompt ne contient pas ces schémas.','La question reste partiellement répondable grâce aux descriptions textuelles, mais la consigne d’observation n’est pas satisfaite. Ajouter les deux schémas ou supprimer la référence.','Élevé'),
('sci-mission-respiration-effort-002','Tableau de données absent du prompt','La mission demande de comparer un tableau et le corrigé cite des valeurs (21 %, 16 %, 0,04 %, 4 %), mais aucun tableau n’est présent dans le prompt.','Défaut bloquant : l’élève ne peut pas relever les données annoncées. Intégrer un tableau lisible avec les quatre valeurs et préciser le contexte de mesure.','Critique'),
('corps-q014','Précision sur le fonctionnement musculaire','Le barème attend flexion : biceps contracté/triceps relâché et extension inverse ; le corrigé précise que les muscles tirent sur les os.','Le modèle est adapté au niveau scolaire. Accepter des formulations équivalentes ; éviter d’exiger des détails anatomiques non enseignés.','Modéré'),
('corps-var07','Interprétation de l’expérience sur l’amylase','Le barème distingue correctement fragmentation mécanique et transformation enzymatique et s’appuie sur le témoin sans amylase.','Conserver la distinction : la mastication augmente la surface de contact, l’enzyme agit chimiquement. Ne pas attribuer à la mastication seule la transformation de l’amidon.','Faible'),
('corps-reproduction-q001 à q003','Vocabulaire de la reproduction','Les trois QCM distinguent cellules reproductrices, organes producteurs, fécondation in vitro et transfert embryonnaire.','Les distinctions scientifiques sont cohérentes. Maintenir une formulation factuelle, sobre et adaptée à l’âge ; ne pas confondre fécondation et développement embryonnaire.','Faible'),
('corps-var05','Complémentarité digestion-circulation','Le barème en trois critères distingue digestion/absorption, transport sanguin et distribution aux cellules.','Total cohérent : 3 points. Accepter les réponses qui décrivent correctement les étapes sans exiger une formulation unique.','Faible'),
('corps-var08','Ventilation pendant l’effort','Les deux critères couvrent le besoin accru en dioxygène et l’élimination accrue du dioxyde de carbone ou l’augmentation de la ventilation.','Total cohérent : 2 points. Accepter une explication physiologique équivalente, sans exiger les deux formulations du second critère.','Faible')]
# calculate rubric arithmetic
rubrics=[]
for q in c['questions']:
 if q.get('rubric'):
  total=sum(float(x.get('points',0)) for x in q['rubric'])
  rubrics.append((q.get('taxonomy',{}).get('id','?'),q.get('points'),total))
assert len(c['questions'])==27 and len(rubrics)==6
assert all(abs(float(p)-t)<1e-9 for _,p,t in rubrics)
os.makedirs(root+'/Audit',exist_ok=True)
md='''# Revue qualitative – Sciences : Corps humain et santé – V17.62.98

## Périmètre
- 27 questions du chapitre `corps` relues.
- 6 questions à barème détaillé contrôlées.
- Les 6 sommes de critères correspondent exactement aux points annoncés : 4/4, 5/5, 3/3, 6/6, 2/2 et 6/6.
- Aucun barème actif, exercice, corrigé, progression ou audio n’a été modifié.

## Points nécessitant une correction de contenu

1. **`corps-q003` – villosité intestinale :** la consigne demande d’observer un schéma qui n’est pas inclus dans le prompt. Ajouter le schéma ou rendre la question autonome.
2. **`corps-q014` – flexion/extension du coude :** la consigne renvoie à deux schémas absents du prompt. Le texte permet néanmoins de répondre ; ajouter les schémas ou retirer cette référence.
3. **`sci-mission-respiration-effort-002` – échanges gazeux :** le prompt demande de comparer un tableau absent, alors que le corrigé utilise 21 %, 16 %, 0,04 % et 4 %. C’est un défaut bloquant : les données doivent être visibles dans l’énoncé.

## Points validés / recommandations
- `corps-q014` : alternance biceps-triceps et rôle de traction des muscles sur les os cohérents au niveau attendu ; accepter les formulations équivalentes.
- `corps-var07` : distinction pertinente entre fragmentation mécanique et action enzymatique ; le témoin sans amylase est correctement exploité.
- `corps-reproduction-q001` à `q003` : distinction correcte entre gamètes, organes producteurs, fécondation in vitro et transfert embryonnaire.
- `corps-var05` et `corps-var08` : critères de correction cohérents et ouverts aux formulations scientifiquement équivalentes.

## Conclusion
Les barèmes vérifiés sont arithmétiquement cohérents. Les trois défauts de supports manquants doivent être traités avant d’utiliser ces questions en évaluation autonome. Cette version consigne l’audit sans modifier les contenus actifs afin de préserver les barèmes existants.

## Limites
Revue du contenu présent dans la banque et de la cohérence interne des rubriques. Pas de validation externe du programme, ni de test navigateur ou de test en production.
'''
open(root+'/Audit/REVUE_QUALITATIVE_CORPS_HUMAIN_V17.62.98.md','w',encoding='utf-8').write(md)
with open(root+'/Audit/REVUE_QUALITATIVE_CORPS_HUMAIN_V17.62.98.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';'); w.writerow(['Référence','Point examiné','Constat','Recommandation','Priorité']); w.writerows(issues)
# version and docs
open(root+'/VERSION.txt','w').write('17.62.98\n')
readme=root+'/README.md'; old=open(readme,encoding='utf-8').read(); old=re.sub(r'^## V17\.62\.97[^\n]*', '## V17.62.98 – Revue qualitative du chapitre Corps humain et santé', old, count=1, flags=re.M)
old=old.replace('`Audit/REVUE_QUALITATIVE_BAREMES_ENERGIE_V17.62.97.md` et `.csv`','`Audit/REVUE_QUALITATIVE_CORPS_HUMAIN_V17.62.98.md` et `.csv`')
old=old.replace('## V17.62.98 – Revue qualitative du chapitre Corps humain et santé','## V17.62.98 – Revue qualitative du chapitre Corps humain et santé\n\n- Relecture des 27 questions du chapitre Sciences « Corps humain et santé » ; contrôle des 6 barèmes détaillés (6/6 cohérents arithmétiquement).\n- Trois supports manquants signalés : schéma de villosité intestinale, schémas du coude et tableau de données sur les échanges gazeux.\n- Aucun contenu actif ni barème modifié. Rapports : `Audit/REVUE_QUALITATIVE_CORPS_HUMAIN_V17.62.98.md` et `.csv`.')
open(readme,'w',encoding='utf-8').write(old)
ch=root+'/CHANGELOG.md'; old=open(ch,encoding='utf-8').read(); entry='## V17.62.98 – Revue qualitative du chapitre Corps humain et santé\n- Relecture des 27 questions ; contrôle arithmétique des 6 barèmes détaillés (6/6 cohérents).\n- Signalement de trois supports absents des énoncés : schéma de villosité, schémas du coude, tableau des échanges gazeux.\n- Aucun barème actif, exercice, corrigé, progression ou audio modifié. Rapports dans `Audit/`.\n\n'
old=entry+old; open(ch,'w',encoding='utf-8').write(old)
# Footer and all visible version references
s=s.replace('Version 17.62.97','Version 17.62.98')
open(idx,'w',encoding='utf-8').write(s)
# service worker cache bump
sw=root+'/service-worker.js'; x=open(sw,encoding='utf-8').read(); x=re.sub(r'cap-ce1d-2027-v17-62-97','cap-ce1d-2027-v17-62-98',x); open(sw,'w',encoding='utf-8').write(x)
print('rubrics',rubrics)
