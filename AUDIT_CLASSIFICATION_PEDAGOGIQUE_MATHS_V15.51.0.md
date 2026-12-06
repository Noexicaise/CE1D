# Audit de classification pédagogique des mathématiques — V15.51.0

## Périmètre et méthode

Examen statique des **281 questions** réparties dans **9 chapitres**. Chaque item a été extrait avec son identifiant, sa consigne, sa réponse attendue, son niveau déclaré, son format, son aide et sa remédiation. La grille appliquée est celle du contrat V15.50.0.

La classification ne doit pas être déduite mécaniquement de la difficulté, du format de réponse, de la présence d'un contexte narratif ou du caractère long d'un calcul. En particulier, une réponse construite n'est pas automatiquement un transfert ; un QCM n'est pas automatiquement une vérification.

## Résultat

| Étape actuelle | Questions |
|---|---:|
| `practice` | 281 |


**Aucun reclassement individuel n'a été appliqué.** Les 281 items restent `practice`.

Ce résultat n'est pas une absence d'audit : il révèle une limite de modélisation. `learningStage` est actuellement porté par la question, alors que les étapes « Découvrir », « Comprendre », « S'entraîner », « Vérifier » et « Transférer » décrivent d'abord le rôle d'une activité dans une progression. Le même item peut être utilisé en entraînement guidé, en vérification sans aide ou en réinvestissement après modification du contexte. Son JSON ne permet pas de savoir dans quel scénario il sera réellement proposé.

## Constats quantitatifs

- Types d'exercices : `choice` 123, `construction` 10, `justification` 5, `multi` 10, `numeric` 44, `table` 17, `text` 30, `written` 42.
- Niveaux déclarés : `1` 66, `2` 153, `3` 62.
- Détail individuel des 281 décisions : `validation/classification-pedagogique-maths-v15.51.0.csv`.

## Décision par étape

- **Découvrir** : aucune question de banque ne peut être retenue comme activité d'introduction sur la seule base de son item. Les apports de découverte sont dans les cours, exemples et explications.
- **Comprendre** : certaines questions vérifient la compréhension d'une règle, mais ne constituent pas nécessairement une activité d'explication ou de construction du sens. À distinguer d'une question d'application.
- **S'entraîner** : étape maintenue pour les items de la banque, car ils sont présentés avec correction, indice ou remédiation dans le parcours d'exercices.
- **Vérifier** : aucune séparation technique fiable entre entraînement et vérification autonome n'est portée par les données des questions. Il faudrait une session/activité de vérification avec conditions explicites (aides désactivées, sélection, bilan).
- **Transférer** : aucun item n'est attribué à cette étape sans preuve que la situation est réellement nouvelle et exige un choix/adaptation de stratégie. Un simple habillage contextualisé ou une succession d'opérations ne suffit pas.

## Recommandations structurantes

1. Porter l'étape pédagogique au niveau de l'**activité ou de la session**, et non uniquement au niveau de la question.
2. Décrire les activités « Découvrir » et « Comprendre » dans les cours (explication, exemple guidé, manipulation, question de compréhension formative).
3. Définir « Vérifier » par un mode de session distinct : consignes, temps, aides, conditions de correction et critères de bilan.
4. Définir « Transférer » par une tâche explicitement nouvelle, avec justification du transfert de stratégie ; ne pas utiliser la difficulté 3 comme substitut.
5. Conserver `taxonomy.learningStage` pour la compatibilité, mais ne pas l'utiliser seul pour prétendre que l'élève a parcouru une étape pédagogique.

## Limites

Audit statique du contenu et des métadonnées. Il ne démontre pas le comportement réel de l'interface ni l'expérience de l'élève. Aucune validation humaine par enseignant, aucun test navigateur et aucun appel au modèle IA n'ont été effectués dans cette étape.
