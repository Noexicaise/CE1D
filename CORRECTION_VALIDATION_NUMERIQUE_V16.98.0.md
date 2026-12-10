# V16.98.0 — Validation numérique indépendante de l’orthographe de l’unité

## Problème constaté
Une réponse numérique correcte pouvait être rejetée parce que l’élève avait ajouté une unité en toutes lettres, alors que le correcteur numérique ne convertissait que certaines unités symboliques (`€`, `%`, `°`).

## Règle désormais appliquée
Pour une question de type numérique :
1. Le système extrait un unique nombre au début de la réponse.
2. Il peut être suivi d’une unité facultative, écrite en toutes lettres ou abrégée.
3. L’unité n’est pas utilisée pour décider si le nombre est correct.
4. La valeur est comparée à la réponse attendue en conservant la tolérance numérique propre à la question.
5. Les réponses contenant plusieurs nombres ou une syntaxe non reconnue sont rejetées.

Exemples pour une réponse attendue de 450 :
- `450` : accepté.
- `450 g` : accepté.
- `450 grammes` : accepté.
- `450 gramme` : accepté.
- `450 grammes` avec faute légère dans l’unité : accepté.
- `451 grammes` : refusé.
- `450 ou 451 grammes` : refusé.

## Périmètre
Cette modification concerne les réponses de type `numeric`. Elle ne change pas les questions de réponse construite où l’unité et la justification peuvent être des éléments de barème.

## Sécurité pédagogique
La règle ne transforme pas une réponse numérique erronée en bonne réponse. Elle neutralise uniquement l’orthographe et la présence de l’unité lorsque le nombre est correct.

## Contrôles
La validation est contrôlée par tests automatisés du parseur et vérification syntaxique JavaScript. Aucun test de navigateur réel ou appel Supabase n’est revendiqué.
