# Audit des filtres — V17.105.0

## Périmètre
Contrôle statique des filtres de la page des chapitres, des valeurs taxonomiques des 1 504 questions et des listes de valeurs réellement présentes par matière.

## Résultats
- 1 504 questions contrôlées dans 35 chapitres.
- Les 4 matières, les 42 domaines observés, les 4 niveaux observés, les 4 priorités observées et les 12 types d’exercice observés sont présents dans le registre taxonomique.
- Les listes de domaines et de types affichées par l'interface sont générées depuis les chapitres et questions de la matière sélectionnée ; les types oraux néerlandais sont donc bien pris en compte.
- Les domaines non utilisés par les questions et les valeurs de registre inutilisées ne sont pas proposés artificiellement dans les filtres par matière.

## Anomalies corrigées
1. Le filtre de difficulté proposait uniquement les niveaux 1 à 3 alors que 18 questions de français et 126 questions de néerlandais utilisent le niveau 4. Ajout de « Inférence approfondie ».
2. Le filtre de priorité ne proposait pas `low`, alors que 8 questions de mathématiques et 2 questions de sciences utilisent la priorité complémentaire. Ajout de « Priorité complémentaire ».

## Points de conception conservés
- Le filtre « Niveau du chapitre » porte sur le niveau textuel du chapitre (Fondamental, Intermédiaire, A2-, etc.), distinct du niveau pédagogique numérique des questions.
- Les filtres sont construits à partir des données de chaque matière ; le registre global sert de référentiel et n'est pas injecté directement dans les listes locales.
- Les types sont proposés à partir des questions réellement présentes dans les chapitres, afin d'éviter les options sans résultat.

## Vérifications et limites
- Vérification des champs et valeurs sur les 1 504 questions.
- Vérification statique des fonctions `renderChapterFilters` et `renderChapterCards`.
- Syntaxe JavaScript des scripts intégrés et du lecteur audio contrôlée.
- JSON intégré et manifeste audio validés.
- ZIP contrôlé par CRC.
- Aucun test de navigateur réel ni validation UX sur appareil n'est revendiqué.
