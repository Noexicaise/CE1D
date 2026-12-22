# Audit ciblé – conversions d’unités V17.62.86

## Périmètre
Correcteur des réponses de type `numeric` dans `index.html`.

## Règle
Une conversion n’est appliquée que si l’unité saisie et l’unité attendue sont reconnues et appartiennent à la même dimension physique. Les facteurs sont ramenés à une unité de référence. La tolérance configurée sur la question reste appliquée après conversion.

## Cas de référence
- `150 cm` pour `1,5 m` : accepté.
- `1,5 m` pour `150 cm` : accepté.
- `150 mm` pour `1,5 m` : refusé.
- `150 g` pour `1,5 m` : refusé (dimensions incompatibles).
- `150 cm` pour `1,5 m` avec une tolérance numérique configurée : comparaison après conversion et application de cette tolérance.
- Une réponse sans unité garde la comparaison numérique historique ; aucune conversion implicite n’est supposée.

## Limites explicites
Pas de conversion automatique pour les températures, vitesses, monnaies, pourcentages, unités composées ou unités inconnues. Ce périmètre volontairement limité évite les validations abusives.
