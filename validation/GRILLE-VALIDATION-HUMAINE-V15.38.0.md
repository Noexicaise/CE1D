# Validation humaine — corpus de correction IA V15.38.0

## Utilisation
Le fichier `grille-validation-humaine-correction-IA-v15.38.0.csv` présente chaque critère avec les points proposés. Le fichier `audit-pedagogique-cas-reference-v15.38.0.csv` synthétise l'examen de cohérence des 14 cas.

Les points sont des propositions de travail. Aucun cas n'est déclaré validé par un enseignant.

## Règles appliquées pendant le pré-audit
- Appliquer le libellé exact du critère, pas seulement la réponse modèle.
- Accepter les méthodes et formulations alternatives qui démontrent la même compétence.
- Ne pas attribuer une démarche absente de la réponse.
- Ne pas inventer de demi-points lorsqu'un critère composite n'a pas de sous-critères ou de règle de fractionnement.
- Lorsque le libellé peut recevoir plusieurs interprétations raisonnables, laisser l'arbitrage à l'enseignant.

## Cas explicitement à arbitrer
1. `math-pgcd-partiel-une-quantite` : le dernier critère regroupe les deux quantités. La proposition stricte est désormais 0/1 plutôt qu'un demi-point non prévu.
2. `math-pgcd-result-only` : les résultats sont exacts, mais les critères demandent d'identifier, calculer et vérifier. La proposition stricte est désormais 0/3 ; la politique d'acceptation de résultats seuls doit être décidée.
3. `fr-lecture-indices-partiels` : un seul indice est relié à l'interprétation, alors que le dernier critère parle des indices au pluriel. La proposition stricte est 0 à ce critère ; l'arbitrage humain reste souhaitable.

## Statuts
- **Conforme** : la proposition suit clairement le barème.
- **Conforme sous réserve** : l'interprétation est raisonnable, mais mérite une vérification métier.
- **À arbitrer** : le barème est composite ou admet plusieurs lectures ; ne pas considérer la proposition comme définitive.

Aucun appel à l'API OpenAI ou à Supabase n'a été effectué.
