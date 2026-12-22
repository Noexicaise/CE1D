# Audit – Arrondis et tolérances numériques – V17.62.88

## Objectif
Éviter de confondre une réponse exacte, une approximation acceptable selon la précision explicitement demandée et une réponse trop imprécise.

## Règle implémentée
- La correction numérique ne bénéficie d’une comparaison par arrondi que si la question définit explicitement la précision via `roundingDecimals`, `decimals`, ou une consigne textuelle non ambiguë (à l’unité, au dixième, au centième ou au millième).
- Les deux valeurs sont alors comparées après arrondi à cette précision.
- En l’absence de consigne explicite, la tolérance historique de la question (`tolerance`, sinon 0,0001) reste inchangée.
- Les conversions d’unités déjà prises en charge sont effectuées avant la comparaison d’arrondi.
- Les réponses avec unités incompatibles ou inconnues restent refusées.

## Cas de contrôle
| Consigne | Attendu | Réponse | Résultat |
|---|---:|---:|---|
| Arrondis au centième | 3,14 | 3,141 | Acceptée |
| Arrondis au centième | 3,14 | 3,145 | Refusée selon l’arrondi numérique appliqué |
| Arrondis au dixième | 2,4 | 2,36 | Acceptée |
| Arrondis à l’unité | 12 | 12,4 | Acceptée |
| Sans consigne d’arrondi | 3,14 | 3,141 | Refusée si la tolérance ne le permet pas |
| Au centième, unité compatible | 1,50 m | 150 cm | Acceptée après conversion |
| Au centième, unité incompatible | 1,50 m | 150 g | Refusée |

## Limites
La reconnaissance linguistique s’appuie sur des formulations explicites. Les formulations ambiguës ne déclenchent pas de tolérance d’arrondi automatique. Les arrondis pédagogiquement attendus doivent idéalement être encodés dans la question avec `roundingDecimals`.

## Vérifications
Contrôle de syntaxe des scripts, tests ciblés de la fonction d’arrondi, vérification des métadonnées de version et intégrité de l’archive.
