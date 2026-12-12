# Audit de calibration des difficultés — Mathématiques V16.7.0

## Périmètre

- 285 exercices répartis dans 9 chapitres.
- Vérification des niveaux déclarés (1 découverte, 2 application, 3 approfondissement), de leur synchronisation avec la taxonomie, du type d’exercice et de la formulation des consignes.
- Création d’une matrice exhaustive de revue humaine : `MATRICE_REVUE_DIFFICULTE_MATHS_V16.7.0.csv`.

## Répartition globale

| Niveau | Libellé | Nombre |
|---:|---|---:|
| 1 | Découverte | 66 |
| 2 | Application | 155 |
| 3 | Approfondissement | 64 |

## Répartition par chapitre

| Chapitre | Questions | Niveau 1 | Niveau 2 | Niveau 3 |
|---|---:|---:|---:|---:|
| Nombres, numération et divisibilité | 24 | 8 | 12 | 4 |
| Calcul numérique et priorités opératoires | 25 | 7 | 14 | 4 |
| Calcul littéral et équations | 28 | 6 | 16 | 6 |
| Géométrie plane et transformations | 51 | 8 | 25 | 18 |
| Solides, vues, patrons et volumes | 34 | 7 | 21 | 6 |
| Grandeurs, mesures et proportionnalité | 38 | 7 | 20 | 11 |
| Fractions et nombres rationnels | 24 | 4 | 15 | 5 |
| Statistiques et traitement de données | 40 | 10 | 22 | 8 |
| Probabilités et expériences aléatoires | 21 | 9 | 10 | 2 |

## Résultats et décision pédagogique

- Les 285 questions ont un niveau valide (1, 2 ou 3).
- Les 285 valeurs `difficulty` correspondent à `taxonomy.level`.
- 6 exercices sont signalés par au moins un indicateur heuristique dans la matrice ; ces signaux servent à prioriser une relecture et ne constituent pas des erreurs avérées.
- Aucun reclassement individuel automatique n’a été appliqué : la longueur d’une consigne, le format QCM/réponse construite ou le nombre d’opérations ne suffisent pas à déterminer la charge cognitive.
- La difficulté pédagogique est distincte de la priorité CE1D : un exercice difficile n’est pas nécessairement plus prioritaire dans le référentiel.
- Le niveau 1 doit principalement mobiliser une reconnaissance ou une procédure simple déjà enseignée ; le niveau 2 une application autonome avec choix de procédure ou plusieurs étapes ; le niveau 3 une combinaison de notions, une justification, une stratégie à choisir ou une situation moins familière. Cette grille est un cadre de relecture, pas un algorithme de notation.

## Ajustement de l’interface

- Ajout d’une précision sous le niveau affiché : « Niveau pédagogique indicatif · distinct de la priorité CE1D ».
- Infobulle expliquant que le niveau décrit la démarche attendue et ne garantit pas une difficulté identique pour tous les élèves.
- Aucune modification des questions, réponses, explications, barèmes, compétences, examens ou données de progression.

## Limites

- Audit statique : aucune observation d’élèves en situation, aucun arbitrage enseignant et aucun test navigateur/E2E.
- Les signaux heuristiques doivent être relus avec le corrigé, les prérequis enseignés et les distracteurs avant tout reclassement.
- Les documents officiels de mathématiques nécessaires à une comparaison item par item ne sont pas présents dans le corpus exploitable de cette passe ; aucune conformité nouvelle à une session précise n’est revendiquée.

## Contrôles automatisés

- 9 chapitres et 285 questions présents.
- 100 % des niveaux valides et synchronisés entre les deux champs.
- Matrice CSV générée pour les 285 exercices.
- Aucun changement de contenu pédagogique individuel.
