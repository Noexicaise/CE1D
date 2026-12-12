# Audit ciblé de la banque de mathématiques — V10.37.0

## Périmètre et méthode

Contrôle automatisé de la banque `math` intégrée dans `index.html` : 9 chapitres et 255 activités. Les contrôles portent sur les identifiants, les énoncés, les explications, les points, les index de réponses QCM, les réponses numériques et les étiquettes de formats. Il s'agit d'un audit de cohérence des données et du paramétrage, pas d'une certification de l'exactitude mathématique de chaque corrigé.

## Résultats

- 255 questions réparties dans 9 chapitres.
- 255 identifiants taxonomiques présents et uniques.
- Les 255 questions possèdent un énoncé, une explication et un barème positif.
- Les index de réponses des QCM contrôlés sont valides.
- Les réponses numériques contrôlées disposent d'une réponse de référence.
- Aucun doublon exact d'énoncé n'a été confirmé. Deux questions de calcul des priorités opératoires ont des formulations proches mais distinctes : `3 + 4 × 5` et `(3 + 4) × 5` ; elles évaluent précisément l'effet des parenthèses et ne sont donc pas des doublons.

## Anomalies corrigées

Quatre questions à réponse courte étaient étiquetées `written` dans leur taxonomie alors que leur configuration effective utilise `type: text`, une réponse de référence et une correction automatique par comparaison textuelle :

- `nombres-q019` — décomposition en facteurs premiers de 84 ;
- `algebre-q021` — expression littérale du prix d'un taxi ;
- `solides-q023` — propriété d'un patron de cube ;
- `fractions-q019` — addition de fractions.

Leur taxonomie est maintenant alignée sur le fonctionnement réel : `text` / « Réponse construite ». Cela évite de les présenter à tort comme des productions longues évaluées par grille critériée. Le contenu des questions, les réponses attendues, les explications et les points n'ont pas été modifiés.

## Limites restantes

- Un contrôle automatisé de structure ne prouve pas qu'un raisonnement ou un corrigé est pédagogiquement exact dans tous les cas.
- Les niveaux de difficulté et les priorités CE1D restent des choix éditoriaux à faire relire par un enseignant.
- Les réponses libres complexes et les constructions géométriques demandent une vérification spécifique de leur barème et de leurs critères ; cet audit ne les valide pas comme le ferait une correction humaine.
- Les 255 activités ne constituent pas une reproduction des livrets officiels ni de leur barème global.

## Documentation historique

Le README et le CHANGELOG ont été reconstruits à partir de la documentation cumulative présente dans l'archive V10.33.0, puis complétés avec les entrées V10.34.0 à V10.37.0. Les entrées antérieures ont été conservées plutôt que remplacées par un résumé récent.

Aucun changement du schéma Supabase, aucune migration et aucune réinitialisation de progression.
