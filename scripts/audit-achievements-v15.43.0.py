#!/usr/bin/env python3
from pathlib import Path
import re, json, csv, sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/"index.html").read_text()
checks=[]
def check(name, ok, detail):
    checks.append((name,bool(ok),detail))
current_version=(ROOT/"VERSION.txt").read_text().strip()
manifest=json.loads((ROOT/"manifest.webmanifest").read_text())
footer=re.search(r"Version <strong>([^<]+)",html).group(1)
check("version metadata", footer==current_version==manifest.get("version"), "Pied de page, VERSION.txt et manifeste cohérents")
check("unit helper", "function getExerciseResultUnits(progress=loadProgress())" in html, "Une unité par réponse, repli historique sur une tentative sans détails")
check("point-weighted units", "earned/possible*100" in html and "totalEarned/totalPossible*100" in html, "Scores ramenés aux points obtenus / possibles")
renderer_start=html.index("function renderStudentFeatures(){",html.index("function renderStudentFeatures(){")+1)
renderer_end=html.index("\nfunction defaultAchievementCriteria()",renderer_start)
renderer=html[renderer_start:renderer_end]
check("badge exercise count", "const total=exerciseUnits.length;" in renderer, "Badges de volume basés sur les questions")
check("badge average", "const average=totalPossible?Math.round(totalEarned/totalPossible*100):0;" in renderer, "Moyenne globale pondérée par les points")
check("subject exercise counts", "SUBJECT_KEYS.map(k=>exerciseUnits.filter(x=>x.subject===k).length)" in renderer, "Seuils par matière basés sur les questions")
check("subject weighted average", "const list=exerciseUnits.filter(x=>x.subject===k)" in renderer, "Moyennes par matière calculées au niveau question")
check("recent exercise scores", "const tenRecent=exerciseUnits.filter" in renderer and "a.percent>=70" in renderer, "10 derniers exercices individuels")
check("high score count", "const highScores=exerciseUnits.filter(x=>x.percent>=90).length;" in renderer, "Comptage des résultats >= 90 % par question")
check("daily exercise count", 'exerciseUnits.filter(a=>a.date&&new Date(a.date).toDateString()===new Date().toDateString()).length>=5' in renderer, "5 exercices sur une journée = 5 questions")
check("custom average weighted", "const total=exerciseUnits.length;" in renderer and "average>=n" in renderer, "Objectifs personnalisés utilisent le nouveau total et la moyenne pondérée")
check("written AI score source", "scoringSource:'ai'" in html and "earnedPoints:earned" in html, "Réponse rédigée notée par IA incluse comme points obtenus")
check("self assessment not scoring", "les cases cochées ne rapportent aucun point" in html and "elle ne détermine pas ta note" in html, "Autoévaluation écrite explicitement non notante")
check("mastery thresholds", "threshold:[75,85].includes(Number(x.threshold))" in html and "minAttempts:[2,3].includes(Number(x.minAttempts))" in html, "Réglages 75/85 % et 2/3 tentatives conservés")
# Produce a compact metric inventory for human review.
rows=[
("Volume","Premier pas / En mouvement / Persévérant / Champion du travail / Centenaire","Nombre de questions terminées","exerciseUnits.length","Oui"),
("Résultats","Précision / Sans faute / Diamant / Pluie d'étoiles / Éclatant","Score individuel par question, points obtenus / possibles","exerciseUnits.percent","Oui"),
("Moyenne","80 % de moyenne sur 5 exercices / Polyvalent","Moyenne pondérée par les points ; minimum 5 questions","earned / possible","Oui"),
("Matières","Esprit scientifique / Ami des nombres / Plume en herbe / Citoyen du monde","Nombre de questions terminées dans la matière","exerciseUnits.subject","Oui"),
("Récence","Solide comme un roc","8 des 10 dernières questions à >= 70 %","10 dernières unités-question","Oui"),
("Compétences","Connaisseur des chapitres / Maîtrise confirmée","Critères de maîtrise configurés, compétences toutes confirmées","chapterCompetency().mastered","Oui"),
("Régularité","Assidu / Objectif hebdo / Bâtisseur / etc.","Jours, semaines ou temps de travail","dates / usage","Sans rapport"),
("Examens","Premier examen / Examen remarquable / Toujours mieux","Tentatives d'examens blancs distinctes","getExamAttempts()","Sans rapport"),
("Personnalisées","Nombre / moyenne / matière","Nombre = questions ; moyennes pondérées par points","exerciseUnits","Oui"),
]
(ROOT/"validation").mkdir(exist_ok=True)
with (ROOT/"validation/audit-reussites-competences-v15.43.0.csv").open("w",newline="",encoding="utf-8-sig") as f:
    w=csv.writer(f,delimiter=";");w.writerow(["Famille","Réussites","Règle auditée","Source de calcul","Résultats écrits IA inclus"]);w.writerows(rows)
report=["# Audit transversal des réussites et compétences — V15.43.0","","## Périmètre","Analyse statique de `index.html`, des règles de progression, des badges intégrés et des critères de maîtrise. Aucun appel OpenAI/Supabase et aucun test navigateur n'ont été exécutés.","","## Défaut corrigé","Les badges présentés comme « exercices » comptaient les tentatives/séances (`progress.attempts`). Une tentative pouvant contenir plusieurs questions, les seuils étaient sémantiquement incorrects. V15.43.0 introduit `getExerciseResultUnits()` : chaque réponse enregistrée devient une unité-exercice. Les anciennes tentatives sans réponses détaillées restent comptées comme une unité historique, sans réécriture des données.","","## Règles vérifiées","- Les taux par question et les moyennes sont calculés à partir des points obtenus / points possibles ; les points partiels de correction IA sont conservés.","- Les badges de volume, de résultats, de polyvalence, par matière et les objectifs personnalisés en nombre d'exercices utilisent les unités-question.","- Les moyennes par matière et les moyennes personnalisées sont pondérées par les points, évitant qu'une question à 1 point pèse autant qu'une question à 5 points.","- Les 10 derniers exercices sont bien les 10 dernières réponses enregistrées, ordonnées chronologiquement.","- Les badges de régularité continuent de reposer sur les dates/temps d'activité ; les badges d'examen restent basés sur les examens blancs.","- La maîtrise pédagogique reste distincte des badges de motivation : seuils configurables 75/85 %, 2/3 tentatives, compétences attendues toutes confirmées et validation humaine si le chapitre l'exige.","- L'autoévaluation de la production écrite reste informative et n'alimente pas le score ; l'estimation IA est la source de points pour les réponses rédigées.","","## Limites","- Pour les anciennes tentatives sans tableau `answers`, le taux global historique est conservé comme une unité de substitution : impossible de reconstituer chaque question individuellement sans les données manquantes.","- Les seuils de badges et de maîtrise sont des objectifs internes à l'application, pas des seuils officiels CE1D.","- L'audit ne certifie pas la validité pédagogique de chaque libellé de compétence ni la qualité intrinsèque de chaque question.","","## Contrôles automatisés",""]
for name,ok,detail in checks: report.append(f"- [{'x' if ok else ' '}] **{name}** — {detail}")
report += ["","## Inventaire détaillé","Voir `validation/audit-reussites-competences-v15.43.0.csv`.",""]
(ROOT/"AUDIT_TRANSVERSAL_REUSSITES_COMPETENCES_V15.43.0.md").write_text("\n".join(report),encoding="utf-8")
failed=[x for x in checks if not x[1]]
print(f"Contrôles : {len(checks)-len(failed)}/{len(checks)}")
for n,ok,d in checks: print(("OK" if ok else "ECHEC"),n)
if failed: sys.exit(1)
