# Correctif de validation des résultats mathématiques — V17.62.28

## Cas reproduit

Épreuve officielle CE1D Mathématiques 2025, livret 1, question 4 (`official-math-2025-q04`). La question attend deux résultats dans l'ordre : `23/12` et `2`. Le champ de réponse autorise plusieurs lignes d'étapes. La validation précédente comparait la réponse développée à la chaîne attendue avec une comparaison textuelle stricte ; les calculs intermédiaires ajoutés par l'élève empêchaient donc la reconnaissance des résultats finaux pourtant présents.

## Correction

Pour une réponse construite mathématique dont la réponse de référence contient plusieurs résultats séparés par un point-virgule, la validation examine désormais les lignes de réponse et recherche chaque résultat attendu comme valeur terminale de ligne, dans l'ordre. Elle ne valide pas une simple occurrence d'un résultat au milieu d'un calcul.

## Limites pédagogiques

Ce correctif concerne la reconnaissance des résultats finaux, pas l'évaluation automatique de chaque étape. Dans la capture analysée, l'élève a écrit `+ 5/12` au début de la première ligne alors que l'énoncé comporte `− 5/12` ; cette étape reste incorrecte et devra être signalée dans le corrigé explicatif. Le résultat final `23/12` et le second résultat `2` sont bien ceux attendus. La validation des résultats ne doit donc pas être présentée comme une validation de toutes les étapes.

## Tests ciblés

- Deux résultats finaux corrects sur deux lignes avec étapes : accepté.
- Deux résultats finaux seuls sur deux lignes : accepté.
- Résultat manquant : refusé.
- Deuxième résultat erroné : refusé.
- Réponse testée à partir du cas de la capture : acceptée sur les deux résultats finaux.

Les tests sont des tests unitaires locaux de la fonction de comparaison ; aucun test navigateur, appel Supabase/OpenAI ni déploiement GitHub Pages n'a été effectué.
