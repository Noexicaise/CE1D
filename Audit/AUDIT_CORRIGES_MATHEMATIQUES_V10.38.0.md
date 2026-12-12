# Audit pédagogique ciblé des corrigés mathématiques — V10.38.0

## Périmètre

Relecture ciblée de la banque de mathématiques (9 chapitres, 255 activités) à partir des énoncés, réponses de référence et explications intégrés dans `index.html`. Cette passe confronte les réponses indiquées aux calculs explicitement détaillés dans les explications. Elle ne constitue pas une certification complète de chaque exercice par un enseignant.

## Anomalie certaine corrigée

- **`nombres-q018` — divisibilité par 3** : les choix proposés étaient 4 125, 4 126, 4 128 et 4 129. L’explication calculait correctement la somme des chiffres de 4 128 (4 + 1 + 2 + 8 = 15), mais l’index de réponse pointait sur le deuxième choix, 4 126. L’index est corrigé pour pointer sur le troisième choix, 4 128.

## Contrôles de cohérence

- La banque reste composée de 255 activités dans 9 chapitres.
- Les identifiants de questions et les énoncés ne sont pas modifiés.
- Aucun barème, contenu de cours, seuil de réussite ou critère de progression n’est modifié.
- Le seul changement de contenu de cette version est la correction du corrigé de `nombres-q018`.

## Limites et suite de la relecture

Cette vérification ciblée ne permet pas de déclarer les 255 corrigés pédagogiquement certifiés. Les exercices de géométrie nécessitant une construction, les réponses longues avec démarche et les tableaux à compléter demandent notamment une validation spécifique de leurs critères et de leurs points partiels. Ils restent à relire avec un regard enseignant avant toute utilisation comme simulation certificative.

## Documentation et données

Le README conserve l’historique cumulatif et reçoit une entrée V10.38.0. Le CHANGELOG conserve ses entrées historiques antérieures ; les copies redondantes des versions 10.34.0 à 10.37.0 ont été retirées. Aucun changement du schéma Supabase, aucune migration et aucune réinitialisation des progressions.
