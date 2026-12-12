# Audit transversal des réussites et compétences — V15.66.0

## Périmètre
Analyse statique des calculs de progression, des badges, des tableaux de bord élève/parent et des critères de maîtrise dans les quatre matières. Aucun jeu de données élève réel n’a été modifié. Aucun appel OpenAI/Supabase et aucun test navigateur n’ont été exécutés.

## Constat principal
La logique des badges avait déjà été convertie en unités-question en V15.43.0. Un ancien bloc de rendu redondant coexistait encore avec la version active. Par ailleurs, deux affichages de synthèse (accueil élève et tableau de bord parent) comptaient encore les tentatives et calculaient une moyenne simple par tentative. Cela créait une incohérence visible : les badges comptaient les réponses individuelles et pondéraient les points, alors que les indicateurs principaux pouvaient compter une session entière comme un exercice.

## Corrections V15.66.0
- Le bloc historique redondant de `renderStudentFeatures()` a été supprimé ; une seule implémentation demeure.
- Le compteur d’exercices sur l’accueil élève repose désormais sur `getExerciseResultUnits()` : une réponse enregistrée constitue une unité, comme dans les badges.
- La moyenne générale de l’accueil est calculée par `points obtenus / points possibles`, en conservant les points partiels.
- Le tableau de bord parent utilise le même dénominateur et la même moyenne pondérée. Les tableaux par matière indiquent explicitement le nombre de questions, et leurs moyennes sont également pondérées.
- Le badge de progression compare désormais les deux moitiés chronologiques des réponses individuelles, et non des tentatives qui peuvent contenir un nombre variable de questions.
- Les fenêtres récentes de dix questions, les seuils de badges, les examens blancs et les règles de validation des compétences restent distincts et cohérents.

## Règles de maîtrise maintenues
- Seuil interne configurable à 75 % ou 85 %, avec un minimum de 2 ou 3 tentatives.
- Pour les chapitres suivis par compétence : au moins deux questions distinctes dans les trois tentatives récentes et seuil atteint pour chaque compétence suivie.
- Une validation humaine requise doit être postérieure ou égale à la dernière tentative ; une nouvelle tentative invalide donc l’ancienne validation.
- Les autoévaluations de l’élève ne génèrent aucun point ; les réponses rédigées utilisent la correction IA selon le contrat existant.
- Les examens blancs ne sont pas mélangés aux exercices d’entraînement.

## Limites et données historiques
- Les anciennes tentatives sans tableau `answers` sont conservées comme une unité historique de substitution ; il est impossible de reconstituer le nombre exact de questions ou leurs points individuels.
- Les moyennes des tableaux de bord sont donc plus précises pour les tentatives récentes qui contiennent les réponses détaillées.
- Les seuils de maîtrise et les badges sont des indicateurs internes de progression, pas une certification CE1D.
- L’audit ne valide pas à lui seul la qualité pédagogique de chaque question ni les données réelles d’un compte.

## Contrôles automatisés
- [ ] **version metadata** — Pied de page, VERSION.txt et manifeste synchronisés
- [x] **single badge renderer** — Une seule définition active, suppression du bloc historique redondant
- [x] **badge volume based on question units** — Les seuils de volume utilisent les réponses individuelles
- [x] **badge scores based on earned/possible** — Moyenne pondérée par les points réellement obtenus
- [x] **badge recent 10 question units** — Fenêtre des dix dernières réponses, et non des dix tentatives
- [x] **progress trend based on question units** — Comparaison des deux moitiés de la progression au niveau question
- [x] **custom average weighted** — Objectifs personnalisés pondérés par points
- [x] **self-assessment non-scoring** — Autoévaluation écrite non notante
- [x] **student dashboard count** — Nombre affiché = questions/réponses enregistrées
- [x] **student dashboard weighted mean** — Moyenne élève pondérée par les points
- [x] **parent dashboard count** — Nombre affiché = unités-question
- [x] **parent dashboard weighted mean** — Moyenne parent pondérée par les points
- [x] **parent subject reports question count** — Libellé explicite : questions et non tentatives
- [x] **mastery minimum attempts** — Seuil 2 ou 3 tentatives conservé
- [x] **mastery question diversity** — Deux questions distinctes exigées dans la fenêtre récente
- [x] **mastery thresholds** — Seuils internes 75 % / 85 % conservés
- [x] **human review freshness** — Validation adulte invalidée par une tentative postérieure
- [x] **exam attempts separated** — Examens blancs isolés des exercices d’entraînement
- [ ] **service worker cache version** — Cache applicatif mis à jour

## Conclusion
La cohérence de comptage et de pondération est rétablie entre badges, accueil élève et tableau de bord parent. La maîtrise par compétence reste une mesure distincte des badges de motivation et conserve ses garde-fous de diversité et de validation humaine.
