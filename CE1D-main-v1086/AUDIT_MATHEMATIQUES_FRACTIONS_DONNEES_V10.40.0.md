# Audit ciblé — Fractions, proportionnalité, pourcentages, statistiques et probabilités (V10.40.0)

## Périmètre

Relecture des questions visibles dans les chapitres `fractions`, `proportion`, `donnees` et `probabilites` de la banque mathématique de l’application. Les calculs ont été revérifiés sur les données présentes dans les énoncés. Cette passe est ciblée : elle ne constitue pas une certification complète de toutes les questions de mathématiques ni une validation par un enseignant.

## Anomalies certaines corrigées

1. **`fractions-q008` — division de fractions** : l’énoncé demandait de calculer `1/2 ÷ 3/4`. Les choix `2/3` et `4/6` représentaient la même valeur. Le QCM avait donc deux réponses mathématiquement correctes alors qu’une seule était enregistrée. L’option `4/6` a été remplacée par `3/6` ; `2/3` reste la réponse attendue.
2. **`probabilites-q014` — événements équiprobables** : avec un dé équilibré à six faces, les événements « obtenir un nombre pair » (`2, 4, 6`), « obtenir un nombre supérieur à 3 » (`4, 5, 6`) et « obtenir un nombre inférieur à 4 » (`1, 2, 3`) ont chacun trois issues sur six, donc une probabilité de `1/2`. La troisième réponse correcte avait été omise de la liste enregistrée ; elle a été ajoutée.

## Contrôles de calcul complémentaires

- **Fractions** : vérification ciblée des équivalences, simplifications, additions/soustractions, produits, quotients et fractions d’une quantité. Les réponses et explications consultées concordent, à l’exception de l’ambiguïté QCM signalée ci-dessus.
- **Proportionnalité et pourcentages** : contrôles des conversions d’unités, prix unitaires, échelles, débits, vitesses, réductions et augmentations. Les calculs relus concordent avec les données et les explications. Les évolutions successives de pourcentage sont correctement appliquées au nouveau prix, et non à la valeur initiale.
- **Statistiques** : contrôles de moyennes, modes, étendues, effectifs, fréquences et pourcentages. Les résultats relus concordent avec les séries fournies. Dans `donnees-q014`, la médiane de `4, 6, 6, 7, 9` vaut bien 6 ; l’option proposant 7 est donc fausse et ne figure pas parmi les réponses attendues.
- **Probabilités** : contrôles des cas équiprobables, tirages avec remise, événements complémentaires et conversions fraction/décimal/pourcentage. L’erreur de sélection de `probabilites-q014` est corrigée.

## Points de vigilance non modifiés

- Certaines réponses numériques attendent une saisie décimale ou une valeur exacte. La tolérance de saisie et l’acceptation des virgules/points dépendent du correcteur applicatif ; cette passe n’a pas modifié son moteur sans test interactif complet.
- Les réponses longues et les justifications restent soumises à une auto-évaluation ou à une appréciation humaine selon le type d’exercice.
- Les niveaux de difficulté, les priorités CE1D et l’adéquation exacte aux attendus officiels nécessitent encore une relecture enseignante.

## Compatibilité et documentation

Les modifications portent uniquement sur les choix d’un QCM et la liste des réponses d’un QCM. Aucun barème, historique de tentative, donnée élève, critère de réussite ou schéma Supabase n’est modifié. Aucune migration et aucune réinitialisation. Le README et le CHANGELOG sont complétés en tête, en conservant intégralement les entrées historiques antérieures.
