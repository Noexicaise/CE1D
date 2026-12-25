# Audit des réponses numériques — V17.108.0

## Constats
Le parseur numérique gérait déjà les virgules décimales, les fractions simples, les signes moins typographiques et plusieurs unités métriques. En revanche, les espaces utilisés comme séparateurs de milliers empêchaient l'analyse de valeurs telles que `1 200`, `1 200` ou `1 200`. Les unités de volume cubiques n'étaient pas reliées aux litres.

## Correctifs
- Suppression du seul espace situé entre deux chiffres, en conservant l'espace qui sépare la valeur de l'unité.
- Ajout des équivalences : cm³ ↔ L, dm³ ↔ L et m³ ↔ L.
- La comparaison conserve le contrôle de dimension et la tolérance définie par la question.

## Tests statiques de la règle
Cas attendus :
- `1 200` = `1200`
- `1 200` = `1200`
- `1 200` = `1200`
- `1 200 m` reste une valeur avec unité `m`
- `1 dm³` = `1 L`
- `1 000 cm³` = `1 L`
- `1 m³` = `1 000 L`
- `1 m` n'est pas comparable à `1 L`

## Limites
Ces modifications portent sur les réponses de type `numeric`. Elles ne modifient pas le correcteur des réponses rédigées, ni les barèmes. Aucun test de navigateur réel revendiqué.
