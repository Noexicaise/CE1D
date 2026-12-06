# Audit des critères de réussite globaux — V10.20.0

## Constats sur la V10.19.2

L'audit parental des 35 compétences utilisait déjà un seuil configurable de 75 % ou 85 %, un minimum de 2 ou 3 tentatives et une moyenne pondérée des trois dernières tentatives (poids croissants 1, 2 et 3). Cette règle était cependant en concurrence avec plusieurs anciens indicateurs :

- la liste des matières pouvait afficher un chapitre comme maîtrisé après un seul exercice à 80 % ;
- le bilan de fin d'exercice annonçait une maîtrise après deux tentatives et une moyenne simple de 80 %, indépendamment des réglages parentaux ;
- certains compteurs de chapitres s'appuyaient sur l'ancien cache `progress.chapters` plutôt que sur les critères configurés ;
- les moyennes globales et par matière mélangeaient exercices et examens blancs, alors que ces deux activités n'ont pas la même fonction pédagogique ;
- le badge « Polyvalent » pouvait être obtenu avec une seule tentative dans chaque matière ;
- les badges d'examen consultaient `examHistory`/`exams`, alors que la version actuelle enregistre les examens dans `progress.attempts` avec `exam: true`.

## Décisions appliquées en V10.20.0

### 1. Une règle unique de maîtrise par chapitre

Toutes les vues de maîtrise s'appuient maintenant sur `chapterCompetency()` et donc sur les critères définis par le parent :

- seules les tentatives d'exercices du chapitre sont prises en compte ;
- les trois dernières tentatives au maximum sont pondérées 1, 2 et 3 ;
- le nombre minimum d'essais et le seuil du chapitre doivent être atteints ;
- une compétence exclue de l'audit n'est pas comptée comme réussite reconnue.

Le bilan de fin d'exercice affiche le seuil, le nombre minimal d'essais et la moyenne pondérée réellement utilisés.

### 2. Séparer entraînement et examens blancs

Les moyennes générales et par matière, les badges de moyenne et les bilans de progression portent sur les exercices d'entraînement uniquement. Les examens blancs restent enregistrés et visibles dans l'historique, et leurs badges sont calculés séparément à partir des tentatives marquées `exam: true`.

Cette séparation évite qu'un examen blanc fasse artificiellement monter ou baisser la moyenne d'entraînement d'un chapitre ou d'une matière.

### 3. Critère du badge « Polyvalent »

Le badge nécessite désormais au moins cinq exercices dans chacune des quatre matières, puis une moyenne d'au moins 75 % dans chacune. Il s'agit d'un objectif de motivation transversal, pas d'un seuil officiel CE1D.

### 4. Seuils pédagogiques conservés

Les valeurs 75 % et 85 % restent des seuils de suivi paramétrables, et non des seuils officiels de réussite au CE1D. Le choix de 85 % par défaut reste volontairement exigeant pour la reconnaissance d'une compétence ; 75 % indique une acquisition suffisante selon le réglage choisi par le parent. Les badges de motivation gardent leurs propres objectifs et ne remplacent pas la reconnaissance des compétences.

## Points qui restent à valider pédagogiquement

- Vérifier que le seuil par défaut de 85 % et le minimum de deux tentatives conviennent pour toutes les compétences, notamment les productions écrites et les tâches de langue.
- Vérifier si les chapitres de langues liés à l'oral doivent conserver le même seuil alors que l'application ne mesure ni la prononciation ni la performance orale réelle.
- Confirmer que cinq exercices par matière est un minimum raisonnable pour le badge « Polyvalent » ; ce nombre est un seuil de motivation, pas une validation certificative.
- Les moyennes restent des indicateurs descriptifs : les exercices n'ont pas tous la même difficulté ni le même nombre de points. Elles ne constituent pas une note officielle ni une prédiction de réussite à l'épreuve externe.

## Contrôles techniques

- Aucune migration SQL et aucune modification du schéma Supabase.
- Aucun effacement ni recalcul destructif de l'historique ; les anciens indicateurs sont simplement recalculés à l'affichage à partir des tentatives existantes.
- Les tentatives d'examen restent dans l'historique, mais sont exclues des moyennes d'entraînement et de la maîtrise par chapitre.

## Revue complémentaire V10.23.0

- Les réglages parentaux restent communs aux 35 compétences : seuil de 75 % ou 85 %, minimum de 2 ou 3 tentatives et moyenne pondérée des trois derniers essais.
- Les chapitres d’expression orale néerlandaise `spreken` et `interactie` ne sont plus présentés comme une maîtrise pleinement confirmée sur la seule base des exercices écrits de préparation. Lorsque les critères chiffrés sont atteints, l’état devient **« À vérifier à l’oral »**. Une validation humaine reste nécessaire, car l’application ne mesure pas la prononciation ni la spontanéité réelle de l’échange.
- Les compétences orales restent dans l’audit et dans les filtres ; elles ne sont ni supprimées ni exclues du programme. Elles ne déclenchent simplement pas une réussite certifiée automatiquement.
- Les seuils configurables restent des indicateurs de suivi et non des seuils officiels du CE1D.
