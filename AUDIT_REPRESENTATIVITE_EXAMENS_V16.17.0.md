# Audit de représentativité des examens blancs — V16.17.0

## Périmètre
Analyse statique de la banque de questions et des fonctions de sélection des examens courts, mixtes et longs. Cet audit porte sur la représentativité de la sélection, la disponibilité des questions et le respect des exclusions. Il ne constitue pas une validation officielle de l’alignement CE1D.

## Défaut corrigé : questions réservées à l’entraînement
La taxonomie permet de marquer une question `examEligibility: "practice-only"`. Dans le générateur équilibré, le premier choix par chapitre respectait déjà cette exclusion, mais le pool de complément pouvait réintroduire ces questions. Le calcul des proportions de difficulté les comptait également. Cela créait une incohérence entre sélection initiale et complément, particulièrement pertinente en mathématiques où **40 questions** portent actuellement ce marqueur.

Correction V16.17.0 : exclusion appliquée en amont du générateur équilibré, au calcul des distributions de difficulté et au pool de complément. Les sélections dédiées aux formats longs français, sciences et néerlandais appliquent aussi explicitement le garde-fou, y compris au recours de secours des sciences. Le format long mathématiques possédait déjà ce filtre.

## État de la banque

| Matière | Questions totales | Éligibles aux examens | Entraînement uniquement | Compétences distinctes | Compétences avec moins de 3 questions |
|---|---:|---:|---:|---:|---:|
| fr | 204 | 204 | 0 | 27 | 2 |
| math | 285 | 245 | 40 | 23 | 1 |
| sci | 152 | 152 | 0 | 18 | 0 |
| nl | 226 | 226 | 0 | 11 | 0 |

## Lecture pédagogique de la représentativité
- Un examen court de 8 questions ne peut pas représenter simultanément les 9 chapitres de mathématiques : la couverture d’un examen isolé est nécessairement partielle.
- L’examen complet de 48 questions attribue 18 questions aux mathématiques et 10 à chacune des autres matières. Il s’agit d’un échantillon de préparation, pas d’une reproduction complète des épreuves officielles.
- Les formats longs suivent des quotas par domaines ou types de tâches codés dans le générateur. Ces quotas assurent une structure stable, mais ne garantissent pas à eux seuls que chaque sous-compétence soit évaluée à chaque passation.
- Les compétences disposant de peu de questions restent exposées à une couverture intermittente. La matrice CSV indique, chapitre par chapitre, le nombre de questions éligibles, la distribution de difficulté et les compétences sous-dotées.
- La sélection évite les deux examens récents lorsque des alternatives existent, mais le générateur peut réutiliser des questions si le vivier disponible ne suffit pas.

## Contrôles de sélection
- `practice-only` exclu du générateur équilibré, de ses proportions de difficulté et de son pool complémentaire.
- `practice-only` exclu des sélections longues françaises et néerlandaises.
- `practice-only` exclu du pool principal et du fallback du format long sciences.
- Filtre du format long mathématiques confirmé.
- Identifiants, quotas annoncés et volumes de questions inchangés par cette correction.

## Limites
Audit statique et tests de cohérence des filtres. Pas de test E2E navigateur, pas de test de charge, pas d’appel OpenAI/Supabase. Les corpus officiels mathématiques complets ne sont pas présents dans les fichiers de travail inspectés ; aucune prétention de comparaison exhaustive avec les sujets officiels n’est faite. Les quotas de sélection doivent encore être confrontés à une matrice officielle détaillée de compétences par année.

## Fichiers
- `MATRICE_REPRESENTATIVITE_EXAMENS_V16.17.0.csv` : inventaire par chapitre.
- `scripts/audit-representativite-examens-v16.17.0.py` : contrôles reproductibles.
