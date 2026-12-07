#!/usr/bin/env python3
"""Audit transversal des réussites, scores et compétences — V15.66.0."""
from pathlib import Path
import re, json, sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding='utf-8')
checks=[]
def ck(name,ok,detail): checks.append((name,bool(ok),detail))
# Metadata coherence
version=(ROOT/'VERSION.txt').read_text().strip()
manifest=json.loads((ROOT/'manifest.webmanifest').read_text())
footer=re.search(r'Version <strong>([^<]+)',html)
ck('version metadata',bool(footer and footer.group(1)==version==manifest.get('version')=='15.66.0'),'Pied de page, VERSION.txt et manifeste synchronisés')
# The last definition wins in JavaScript: explicitly inspect the effective implementation.
positions=[m.start() for m in re.finditer(r'function renderStudentFeatures\(\)\s*\{',html)]
ck('single badge renderer',len(positions)==1,'Une seule définition active, suppression du bloc historique redondant')
renderer=html[positions[-1]:html.find('\nfunction defaultAchievementCriteria()',positions[-1])]
ck('badge volume based on question units','const total=exerciseUnits.length;' in renderer,'Les seuils de volume utilisent les réponses individuelles')
ck('badge scores based on earned/possible','totalPossible=exerciseUnits.reduce' in renderer and 'totalEarned=exerciseUnits.reduce' in renderer,'Moyenne pondérée par les points réellement obtenus')
ck('badge recent 10 question units','const tenRecent=exerciseUnits.filter' in renderer and 'slice(-10)' in renderer,'Fenêtre des dix dernières réponses, et non des dix tentatives')
ck('progress trend based on question units','const sortedUnits=exerciseUnits.filter' in renderer and 'const progressGain=recentHalf.length>=2' in renderer,'Comparaison des deux moitiés de la progression au niveau question')
ck('custom average weighted','possible=list.reduce' in renderer and 'earned=list.reduce' in renderer,'Objectifs personnalisés pondérés par points')
ck('self-assessment non-scoring','les cases cochées ne rapportent aucun point' in html and 'elle ne détermine pas ta note' in html,'Autoévaluation écrite non notante')
# Student and parent dashboard must use same unit denominator and weighted score.
stats=html[html.index('function renderStats(){'):html.index('\nfunction renderHomeSubjectStats()',html.index('function renderStats(){'))]
ck('student dashboard count','units=getExerciseResultUnits(p)' in stats and 'textContent=units.length' in stats,'Nombre affiché = questions/réponses enregistrées')
ck('student dashboard weighted mean','possible=units.reduce' in stats and 'earned=units.reduce' in stats and 'earned/possible*100' in stats,'Moyenne élève pondérée par les points')
admin=html[html.index('function renderAdmin(){'):html.index('\nconst competencyRows=',html.index('function renderAdmin(){'))]
ck('parent dashboard count','units=getExerciseResultUnits(p)' in admin and 'textContent=units.length' in admin,'Nombre affiché = unités-question')
ck('parent dashboard weighted mean','earned/possible*100' in admin,'Moyenne parent pondérée par les points')
ck('parent subject reports question count','${list.length} questions' in admin,'Libellé explicite : questions et non tentatives')
# Mastery logic invariants
ck('mastery minimum attempts','recentRows.length>=criteria.minAttempts' in html,'Seuil 2 ou 3 tentatives conservé')
ck('mastery question diversity','distinctQuestionCount>=2' in html,'Deux questions distinctes exigées dans la fenêtre récente')
ck('mastery thresholds','[75,85].includes(Number(x.threshold))' in html,'Seuils internes 75 % / 85 % conservés')
ck('human review freshness','validationDate>=latestAttemptDate' in html,'Validation adulte invalidée par une tentative postérieure')
ck('exam attempts separated','function getExamAttempts(progress=loadProgress()){return (progress.attempts||[]).filter(a=>a.exam===true);}' in html,'Examens blancs isolés des exercices d’entraînement')
# No accidental bank / rubric changes implied by this audit.
ck('service worker cache version','cap-ce1d-2027-v15-66-0' in (ROOT/'service-worker.js').read_text(),'Cache applicatif mis à jour')
report=['# Audit transversal des réussites et compétences — V15.66.0','',
'## Périmètre','Analyse statique des calculs de progression, des badges, des tableaux de bord élève/parent et des critères de maîtrise dans les quatre matières. Aucun jeu de données élève réel n’a été modifié. Aucun appel OpenAI/Supabase et aucun test navigateur n’ont été exécutés.','',
'## Constat principal','La logique des badges avait déjà été convertie en unités-question en V15.43.0. Un ancien bloc de rendu redondant coexistait encore avec la version active. Par ailleurs, deux affichages de synthèse (accueil élève et tableau de bord parent) comptaient encore les tentatives et calculaient une moyenne simple par tentative. Cela créait une incohérence visible : les badges comptaient les réponses individuelles et pondéraient les points, alors que les indicateurs principaux pouvaient compter une session entière comme un exercice.','',
'## Corrections V15.66.0','- Le bloc historique redondant de `renderStudentFeatures()` a été supprimé ; une seule implémentation demeure.','- Le compteur d’exercices sur l’accueil élève repose désormais sur `getExerciseResultUnits()` : une réponse enregistrée constitue une unité, comme dans les badges.','- La moyenne générale de l’accueil est calculée par `points obtenus / points possibles`, en conservant les points partiels.','- Le tableau de bord parent utilise le même dénominateur et la même moyenne pondérée. Les tableaux par matière indiquent explicitement le nombre de questions, et leurs moyennes sont également pondérées.','- Le badge de progression compare désormais les deux moitiés chronologiques des réponses individuelles, et non des tentatives qui peuvent contenir un nombre variable de questions.','- Les fenêtres récentes de dix questions, les seuils de badges, les examens blancs et les règles de validation des compétences restent distincts et cohérents.','',
'## Règles de maîtrise maintenues','- Seuil interne configurable à 75 % ou 85 %, avec un minimum de 2 ou 3 tentatives.','- Pour les chapitres suivis par compétence : au moins deux questions distinctes dans les trois tentatives récentes et seuil atteint pour chaque compétence suivie.','- Une validation humaine requise doit être postérieure ou égale à la dernière tentative ; une nouvelle tentative invalide donc l’ancienne validation.','- Les autoévaluations de l’élève ne génèrent aucun point ; les réponses rédigées utilisent la correction IA selon le contrat existant.','- Les examens blancs ne sont pas mélangés aux exercices d’entraînement.','',
'## Limites et données historiques','- Les anciennes tentatives sans tableau `answers` sont conservées comme une unité historique de substitution ; il est impossible de reconstituer le nombre exact de questions ou leurs points individuels.','- Les moyennes des tableaux de bord sont donc plus précises pour les tentatives récentes qui contiennent les réponses détaillées.','- Les seuils de maîtrise et les badges sont des indicateurs internes de progression, pas une certification CE1D.','- L’audit ne valide pas à lui seul la qualité pédagogique de chaque question ni les données réelles d’un compte.','',
'## Contrôles automatisés']
for name,ok,detail in checks: report.append(f"- [{'x' if ok else ' '}] **{name}** — {detail}")
report += ['', '## Conclusion','La cohérence de comptage et de pondération est rétablie entre badges, accueil élève et tableau de bord parent. La maîtrise par compétence reste une mesure distincte des badges de motivation et conserve ses garde-fous de diversité et de validation humaine.','']
(ROOT/'AUDIT_TRANSVERSAL_REUSSITES_COMPETENCES_V15.66.0.md').write_text('\n'.join(report),encoding='utf-8')
failed=[x for x in checks if not x[1]]
print(f'Contrôles : {len(checks)-len(failed)}/{len(checks)}')
for name,ok,detail in checks: print(('PASS' if ok else 'FAIL'),name,'—',detail)
if failed: sys.exit(1)
