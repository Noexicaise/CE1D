# Audit – V17.62.83 – Conseils méthodologiques contextualisés

## Problème
La rétroaction des questions utilisait systématiquement `currentChapter.methodTip`. Un conseil valable pour le chapitre pouvait être inadapté à une question précise, comme le rappel sur les deux membres d’une équation après une réduction d’expression littérale.

## Correction
- Ajout de `questionMethodTip(q)`.
- Utilisation prioritaire d’un conseil `q.methodTip` ou `q.taxonomy.methodTip` lorsqu’il existe.
- À défaut, conseil neutre adapté au type de réponse : numérique, rédigée, texte, tableau/construction, classement/association ou autre.
- Le conseil global du chapitre reste utilisé dans la leçon, mais plus comme rétroaction automatique de chaque question.

## Périmètre et prudence
Aucun calcul de note, barème, réponse attendue, audio, manifeste ou question n’a été modifié. Cette évolution réduit les rétroactions hors sujet sans prétendre fournir une correction IA ou une validation sémantique complète des réponses.

## Contrôles
À effectuer : syntaxe JavaScript, cohérence des versions, cache et intégrité ZIP. Aucun test navigateur n’est revendiqué.
