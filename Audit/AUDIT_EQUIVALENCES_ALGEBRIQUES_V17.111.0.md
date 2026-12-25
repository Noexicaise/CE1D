# Audit des équivalences algébriques — V17.111.0

## Objectif
Reconnaître des écritures algébriques différentes d'une même expression, notamment après distributivité et réduction des termes semblables.

## Règles
Le nouvel évaluateur convertit les expressions admissibles en polynômes canoniques. Il prend en charge les parenthèses, +, −, multiplication explicite ou implicite, division par une constante non nulle et puissances entières de 0 à 6. Les variables sont des lettres simples.

## Limites
- Pas d'appel de fonction ni d'exécution de code.
- Pas de variable au dénominateur.
- Degré total limité à 8, longueur source limitée et nombre de monômes limité.
- Expressions hors grammaire refusées par ce mécanisme ; les comparaisons existantes restent disponibles.
- Aucun crédit partiel nouveau n'est attribué : il s'agit uniquement de reconnaître une équivalence complète.

## Tests
16 cas exécutés : distributivité, parenthèses, réduction, permutations, produits de binômes, puissances, division scalaire et cas négatifs. Résultat : 16/16.

Aucun test navigateur réel n'est revendiqué.
