# Audit – Fractions numériques et équivalences décimales (V17.62.85)

## Objectif
Éviter de pénaliser une réponse mathématiquement correcte lorsqu'une fraction simple est donnée à la place de son écriture décimale, sans élargir abusivement les équivalences.

## Règles ajoutées
- Reconnaissance des fractions signées de la forme `a/b` avec entiers au numérateur et au dénominateur.
- Refus du dénominateur nul.
- Comparaison numérique avec la tolérance déjà définie par la question.
- Dans les réponses mathématiques courtes, équivalence entre fractions simples et nombres décimaux.
- Aucune conversion automatique entre fraction, pourcentage et unité ; `1/2` n'est donc pas assimilé à `50 %` par cette règle.

## Tests ciblés
- `1/2` = `0,5` : accepté.
- `2/4` = `0.5` : accepté.
- `-3/4` = `-0,75` : accepté.
- `1/3` = `0,333333` : accepté uniquement si la tolérance de la question le permet.
- `1/0` : refusé.
- `1/2` ≠ `2/1` : refusé.
- `50 %` ≠ `0,5` par conversion implicite : non converti.

## Limites
Les fractions algébriques, les expressions avec parenthèses, les fractions mixtes et les opérations complexes ne sont pas interprétées. Les unités et les conversions de mesure nécessitent une règle dédiée liée à l'unité attendue.

## Contrôles
Tests ciblés exécutés sur le parseur et le comparateur ; syntaxe JavaScript contrôlée. Pas de test navigateur ni de test en production revendiqué.
