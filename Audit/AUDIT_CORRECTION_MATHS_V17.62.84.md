# Audit ciblé – Correction mathématique V17.62.84

## Objectif
Réduire les faux négatifs lors de la correction d’expressions littérales simples, notamment lorsque l’élève réordonne les termes ou décompose un coefficient.

## Modification
Ajout d’une canonicalisation limitée aux sommes de monômes du premier degré à une variable par terme. Les coefficients sont agrégés par variable avant comparaison. La ponctuation terminale est ignorée.

## Tests ciblés
- `2a+b` = `b+2a` : accepté.
- `2a+b` = `a+a+b` : accepté.
- `3x-2y` = `-2y+3x` : accepté.
- `2a+b` ≠ `2a-b` : refusé.
- `2a+b` ≠ `2a+2b` : refusé.
- `a+b` ≠ `ab` : refusé.
- `2a+b.` = `2a+b` : accepté.

Les 7 cas automatisés passent. Le contrôle de syntaxe du bloc ajouté passe également.

## Limites
Cette canonicalisation ne prétend pas résoudre les expressions avec parenthèses internes, puissances, fractions, produits de plusieurs variables ou équations. Ces cas conservent les mécanismes antérieurs. Aucun assouplissement global des réponses numériques ou des barèmes n’a été introduit.

## Contrôles
- Syntaxe du code ajouté : OK.
- Tests unitaires ciblés : 7/7.
- Version, README, CHANGELOG, footer et cache service worker synchronisés.
- Vérification ZIP réalisée après empaquetage.
- Pas de test navigateur ni de test en production revendiqué.
