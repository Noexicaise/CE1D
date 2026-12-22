# Audit du correcteur – V17.62.87

## Périmètre
Reconnaissance des équivalences entre pourcentage, fraction et nombre décimal dans les questions numériques dont la consigne mentionne explicitement pourcentage, fraction, proportion ou nombre décimal. Le comportement peut aussi être activé explicitement par `acceptEquivalentPercent`.

## Tests ciblés
- 25 % attendu / 0,25 saisi : accepté dans une consigne de conversion en nombre décimal.
- 25 % attendu / 1/4 saisi : accepté dans une consigne sur les proportions.
- 25 % attendu / 0,25 saisi dans une question de longueur : refusé.
- 25 % attendu / 20 % saisi : refusé.
- 25 % attendu / 1/0 saisi : refusé.

Les cinq tests automatisés passent. La tolérance de la question reste appliquée. Cette amélioration ne remplace pas la vérification des formats explicitement exigés dans chaque consigne.
