# Audit de robustesse de la correction IA — V15.32.0

## Périmètre

Audit statique du prompt système de `supabase/functions/correct-writing/index.ts` et de ses garde-fous de notation. **Aucun appel à OpenAI, aucune requête Supabase et aucune consommation de crédit API n'ont été effectués.**

## Constat et amélioration

Le prompt acceptait déjà les méthodes alternatives et les formulations équivalentes, mais ne décrivait pas assez précisément la manière de traiter les réponses partiellement correctes, les erreurs en cascade, les unités et la distinction entre résultat et démarche. Cette imprécision pouvait conduire à des évaluations trop globales ou à une double pénalisation.

Le mode `rubric` précise désormais les règles suivantes :

- attribuer les points partiels uniquement aux éléments démontrés ;
- accepter les méthodes alternatives mathématiques et scientifiques valides ;
- reconnaître les équivalences mathématiques pertinentes ;
- éviter de pénaliser deux fois une même erreur initiale, tout en ne validant pas un résultat final erroné ;
- distinguer résultat, démarche et justification ;
- n'exiger une unité ou une précision que lorsque la consigne ou le critère le demande ;
- évaluer le sens scientifique, pas la simple présence de mots-clés ;
- exiger une preuve observable pour chaque attribution de points.

Les consignes néerlandaises A2- ajoutées en V15.31.0 restent intégrées au prompt.

## Garde-fous techniques conservés

Le backend conserve le plafonnement de chaque critère à son maximum, ignore les critères inconnus ou dupliqués, réintroduit les critères omis à zéro et recalcule le score global à partir de la somme des critères. Le score global reste plafonné au maximum de la question.

## Vérifications et limites

Le nouveau script `scripts/partial-credit-prompt-audit.py` vérifie la présence des consignes et des garde-fous dans le code. Il s'agit d'un contrôle statique : il ne mesure pas la qualité réelle des notes produites par le modèle. Aucun jeu de réponses n'a été soumis au modèle afin de préserver le quota API. Une validation empirique pourra être réalisée ultérieurement avec un petit jeu de cas contrôlés, uniquement si le propriétaire accepte explicitement la consommation de crédits.
