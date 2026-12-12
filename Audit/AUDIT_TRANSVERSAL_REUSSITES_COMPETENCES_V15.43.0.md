# Audit transversal des réussites et compétences — V15.43.0

## Périmètre
Analyse statique de `index.html`, des règles de progression, des badges intégrés et des critères de maîtrise. Aucun appel OpenAI/Supabase et aucun test navigateur n'ont été exécutés.

## Défaut corrigé
Les badges présentés comme « exercices » comptaient les tentatives/séances (`progress.attempts`). Une tentative pouvant contenir plusieurs questions, les seuils étaient sémantiquement incorrects. V15.43.0 introduit `getExerciseResultUnits()` : chaque réponse enregistrée devient une unité-exercice. Les anciennes tentatives sans réponses détaillées restent comptées comme une unité historique, sans réécriture des données.

## Règles vérifiées
- Les taux par question et les moyennes sont calculés à partir des points obtenus / points possibles ; les points partiels de correction IA sont conservés.
- Les badges de volume, de résultats, de polyvalence, par matière et les objectifs personnalisés en nombre d'exercices utilisent les unités-question.
- Les moyennes par matière et les moyennes personnalisées sont pondérées par les points, évitant qu'une question à 1 point pèse autant qu'une question à 5 points.
- Les 10 derniers exercices sont bien les 10 dernières réponses enregistrées, ordonnées chronologiquement.
- Les badges de régularité continuent de reposer sur les dates/temps d'activité ; les badges d'examen restent basés sur les examens blancs.
- La maîtrise pédagogique reste distincte des badges de motivation : seuils configurables 75/85 %, 2/3 tentatives, compétences attendues toutes confirmées et validation humaine si le chapitre l'exige.
- L'autoévaluation de la production écrite reste informative et n'alimente pas le score ; l'estimation IA est la source de points pour les réponses rédigées.

## Limites
- Pour les anciennes tentatives sans tableau `answers`, le taux global historique est conservé comme une unité de substitution : impossible de reconstituer chaque question individuellement sans les données manquantes.
- Les seuils de badges et de maîtrise sont des objectifs internes à l'application, pas des seuils officiels CE1D.
- L'audit ne certifie pas la validité pédagogique de chaque libellé de compétence ni la qualité intrinsèque de chaque question.

## Contrôles automatisés

- [x] **version metadata** — Pied de page, VERSION.txt et manifeste cohérents
- [x] **unit helper** — Une unité par réponse, repli historique sur une tentative sans détails
- [x] **point-weighted units** — Scores ramenés aux points obtenus / possibles
- [x] **badge exercise count** — Badges de volume basés sur les questions
- [x] **badge average** — Moyenne globale pondérée par les points
- [x] **subject exercise counts** — Seuils par matière basés sur les questions
- [x] **subject weighted average** — Moyennes par matière calculées au niveau question
- [x] **recent exercise scores** — 10 derniers exercices individuels
- [x] **high score count** — Comptage des résultats >= 90 % par question
- [x] **daily exercise count** — 5 exercices sur une journée = 5 questions
- [x] **custom average weighted** — Objectifs personnalisés utilisent le nouveau total et la moyenne pondérée
- [x] **written AI score source** — Réponse rédigée notée par IA incluse comme points obtenus
- [x] **self assessment not scoring** — Autoévaluation écrite explicitement non notante
- [x] **mastery thresholds** — Réglages 75/85 % et 2/3 tentatives conservés

## Inventaire détaillé
Voir `validation/audit-reussites-competences-v15.43.0.csv`.
