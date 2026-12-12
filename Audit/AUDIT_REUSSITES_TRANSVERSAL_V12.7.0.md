# Audit transversal des réussites et badges – V12.7.0

## Périmètre et méthode

Analyse de la version applicative V12.6.0, à partir de la banque `DATA`, du calcul `chapterCompetency()`, des fonctions `getExerciseAttempts()` / `getExamAttempts()`, de l’interface d’audit parental et de `renderStudentFeatures()`.

Cette version est une livraison d’audit : **aucune règle applicative, aucun seuil, aucun badge et aucune donnée de progression ne sont modifiés**.

## 1. Inventaire vérifié

La banque contient 35 chapitres suivis dans les quatre matières :
- Français : 8
- Mathématiques : 9
- Sciences : 8
- Néerlandais : 10

Les réussites pédagogiques et les badges de motivation sont deux mécanismes distincts.

- Réussite pédagogique : calculée par chapitre, à partir des tentatives d’entraînement.
- Badge de motivation : calculé à partir d’objectifs de volume, de résultats, de régularité, de compétences ou d’examens.
- Badges personnalisés : ajoutés par le parent et conservés dans `progress.achievementBadgeSettings`.

Le code contient **41 badges prédéfinis** et permet d’en ajouter des personnalisés.

## 2. Règle réelle de validation d’une compétence

La fonction `chapterCompetency()` applique les règles suivantes :

1. Les examens blancs (`exam: true`) sont exclus.
2. Les tentatives du chapitre sont triées par date croissante.
3. Les trois tentatives les plus récentes au maximum sont retenues.
4. Elles reçoivent des poids 1, 2 et 3, la tentative la plus récente ayant le poids le plus élevé.
5. Le parent configure un seuil de 75 % ou 85 % et un minimum de 2 ou 3 tentatives.
6. Si le chapitre porte `requiresHumanReview: true`, la réussite n’est confirmée qu’après validation par un adulte.
7. Une validation humaine devient caduque si une tentative plus récente intervient après sa date de validation.

### Appréciation

La règle est cohérente pour suivre une progression récente et éviter qu’un ancien résultat masque les progrès ou les difficultés actuels. La séparation entre entraînement et examens blancs est également pertinente.

**Limite importante :** une moyenne pondérée de chapitre ne garantit pas la maîtrise de toutes les composantes de ce chapitre. Une série de résultats élevés sur des exercices courts ou familiers peut compenser une faiblesse sur une tâche complexe. Le seuil ne remplace donc pas une analyse de la variété et de la difficulté des exercices.

## 3. Audit de l’adéquation des seuils 75 % / 85 %

Les deux seuils sont des paramètres pédagogiques de suivi, pas des seuils officiels CE1D.

- **85 %** : choix par défaut exigeant, adapté à une reconnaissance forte, à condition que les exercices couvrent plusieurs facettes de la compétence.
- **75 %** : seuil de progression plus accessible. Il peut être pertinent pour maintenir la motivation ou pour une compétence dont les exercices sont difficiles, mais ne doit pas être interprété comme une certification officielle.
- **Deux tentatives** : signal initial, mais fragile si les deux séries d’exercices sont proches ou si le chapitre comporte de nombreuses facettes.
- **Trois tentatives** : signal plus stable, sans être une garantie de maîtrise si les exercices sont répétitifs.

### Recommandation

Ne pas remplacer globalement 85 % par 75 %, ni imposer 3 essais partout. Conserver la configuration parentale, mais expliciter dans l’interface que la réussite signifie « résultats réguliers dans les exercices proposés », et non « maîtrise exhaustive certifiée ».

Pour les chapitres larges ou hétérogènes, privilégier 3 tentatives et vérifier que les séries couvrent des formats et niveaux différents. Ce choix doit être fait compétence par compétence, pas automatiquement.

## 4. Contrôle de la validation humaine

Quatre chapitres portent actuellement `requiresHumanReview: true` :

| Matière | Chapitre | Constat |
|---|---|---|
| Français | `redaction` | 14 activités `written` et une finalité de production écrite. La validation humaine est justifiée. |
| Néerlandais | `schrijven-a2` | 20 activités `written`. La validation humaine est justifiée pour la qualité réelle du texte. |
| Néerlandais | `spreken` | 20 activités `written` proposant une production orale à préparer et prononcer. La validation humaine est nécessaire : l’application ne mesure pas à elle seule la prononciation et l’aisance. |
| Néerlandais | `interactie` | 13 activités `written` sous forme de jeux de rôle. Une validation humaine est nécessaire pour apprécier la réaction et l’interaction effectives. |

### Incohérence identifiée : néerlandais `schrijven`

Le chapitre `schrijven` a pour objectif « Écrire et présenter des informations simples », mais il ne porte pas `requiresHumanReview`. Ses 15 activités comprennent 12 QCM et 3 réponses de type `text`, sans activité `written`. Elles testent principalement la connaissance de phrases et de stratégies de présentation, pas une production orale effectivement observée.

**Décision recommandée :** ne pas lui attribuer artificiellement une validation humaine sur la base de son intitulé actuel. En revanche, clarifier son objectif pour qu’il ne laisse pas croire que la compétence orale est acquise. Soit le limiter à l’écriture de phrases simples et à la préparation d’une présentation, soit créer ultérieurement une vraie activité orale avec validation humaine.

## 5. Contrôle des badges de motivation

Les 41 badges prédéfinis se répartissent autour de la progression, des résultats, des compétences, de la régularité et des examens.

### Points solides

- Les badges de volume (10, 25, 50, 100, 150, 200, 300 exercices) valorisent l’engagement, sans être présentés comme une maîtrise scolaire.
- Les badges d’examens utilisent les tentatives explicitement marquées `exam: true`.
- Les badges « Connaisseur » et « Maîtrise confirmée » s’appuient sur les compétences effectivement reconnues selon les réglages parentaux.
- Le badge « Polyvalent » exige au moins cinq exercices et 75 % de moyenne dans chacune des quatre matières, ce qui évite qu’une seule matière domine le résultat.
- Les badges peuvent être masqués sans supprimer les résultats historiques, et des objectifs personnalisés peuvent être créés.

### Points à revoir

1. **« Prêt pour le CE1D »** est débloqué par un seul examen blanc à 80 %. Le libellé est trop affirmatif : un résultat isolé ne démontre pas une préparation complète. Renommer en « Bon résultat à un examen blanc » ou exiger plusieurs examens représentatifs avant d’employer « Prêt pour le CE1D ».
2. **« Belle moyenne »** repose sur cinq exercices au total, toutes matières et tous chapitres confondus. Cette moyenne peut être dominée par une matière ou un chapitre. Renommer en « 80 % de moyenne sur 5 exercices » ou équilibrer les tentatives par matière.
3. **« Toujours mieux »** compare le premier et le dernier examen selon l’ordre de stockage. Il serait plus robuste de trier les examens par date avant comparaison.
4. **« Solide comme un roc »** utilise `attempts.slice(-10)` : la notion de « dix derniers » dépend donc de l’ordre de stockage. Il faut trier explicitement par date, comme le fait déjà `chapterCompetency()`.
5. **« La régularité paie »** compte cinq exercices réalisés le même jour. C’est un objectif de motivation, mais il peut encourager une séance intensive plutôt qu’une pratique espacée. À garder comme badge facultatif, sans le présenter comme un indicateur de maîtrise.
6. Les badges « Diamant », « Éclatant », « Sans faute » et « Précision » récompensent des scores ponctuels ou cumulés. Ils ne doivent pas être interprétés comme des compétences maîtrisées.

## 6. Recommandations hiérarchisées

### Priorité 1 – Corriger les libellés trompeurs
- Renommer « Prêt pour le CE1D » si le critère reste un seul examen blanc à 80 %.
- Clarifier « Belle moyenne » pour rappeler qu’il s’agit de cinq exercices globaux, non d’une moyenne équilibrée des quatre matières.

### Priorité 2 – Fiabiliser l’ordre temporel des badges
- Trier les tentatives par date avant de calculer les dix dernières pour « Solide comme un roc ».
- Trier les examens par date avant de calculer « Toujours mieux ».

### Priorité 3 – Clarifier la compétence néerlandaise `schrijven`
- Ajuster l’objectif pour distinguer l’écriture de phrases, la préparation d’une présentation et la prise de parole réelle.
- Ne pas déclarer la compétence orale acquise sans production orale évaluée.

### Priorité 4 – Renforcer la signification des réussites pédagogiques
- Garder les seuils 75/85 et les minima 2/3 configurables.
- Ajouter une explication visible : la réussite reflète les résultats récents des exercices du chapitre, pas une certification officielle.
- Pour les chapitres larges, s’assurer que les tentatives couvrent plusieurs formats et niveaux avant d’en tirer une conclusion de maîtrise.

## 7. Décision de cette version

**Audit terminé – recommandations documentées, aucun changement de code appliqué.**

Il serait prématuré de modifier les seuils par défaut ou de retirer des compétences du suivi sans validation pédagogique chapitre par chapitre. Les deux corrections techniques les plus nettes concernent le tri chronologique des badges « Solide comme un roc » et « Toujours mieux ». Les deux corrections de libellé les plus importantes concernent « Prêt pour le CE1D » et « Belle moyenne ».

## 8. Intégrité

- 35 chapitres analysés.
- 41 badges prédéfinis recensés.
- Aucun seuil utilisateur modifié.
- Aucun badge supprimé ou masqué.
- Aucun résultat ou historique de progression recalculé ou effacé.
- Aucune modification Supabase.
- Archive de départ : Cap-CE1D V12.6.0.
