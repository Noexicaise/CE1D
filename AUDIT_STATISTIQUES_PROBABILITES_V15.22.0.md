# Audit pédagogique — Statistiques et probabilités — V15.22.0

## 1. Périmètre et méthode

Audit des deux chapitres de mathématiques de la banque V15.21.0 :
- « Statistiques et traitement de données » : 38 questions avant cette version.
- « Probabilités et expériences aléatoires » : 20 questions avant cette version.

L'audit porte sur la couverture de la banque, les méthodes explicitées, la variété des tâches et les confusions possibles. Les ajouts sont des exercices originaux d'entraînement ; ils ne sont pas présentés comme des questions officielles du CE1D.

## 2. Couverture existante

### Statistiques et traitement de données

La banque couvre déjà :
- population, effectifs, fréquences et pourcentages ;
- mode, moyenne, minimum, maximum et étendue ;
- tableaux, diagrammes en barres et circulaires ;
- lecture et construction d'un graphique ;
- interprétation d'effectifs et justification d'une conclusion.

**Lacune identifiée :** la médiane n'était pas expliquée dans le cours et n'était pas évaluée dans la banque recensée. Il fallait donc la traiter explicitement, en distinguant séries de cardinal impair et pair.

### Probabilités

La banque couvre déjà :
- expérience aléatoire, issues et équiprobabilité ;
- événement impossible, certain et contraire ;
- calcul d'une probabilité simple sous forme de fraction, décimale ou pourcentage ;
- tirages simples et situation de deux tirages avec remise.

**Point de vigilance :** la différence entre probabilité théorique et fréquence observée mérite un exercice de raisonnement. Une fréquence obtenue sur un nombre limité d'essais ne doit pas être présentée comme la probabilité théorique.

## 3. Ajouts V15.22.0

1. `math-stats-mediane-001` — série de 7 valeurs : classement et détermination de la médiane centrale.
2. `math-stats-mediane-pair-001` — série de 6 valeurs : médiane comme moyenne des deux valeurs centrales, calcul de la moyenne et interprétation de l'influence d'une valeur élevée.
3. `math-probabilites-frequence-001` — distinction entre fréquence observée (14/20) et probabilité théorique (1/2) pour une pièce équilibrée.

Les trois exercices sont des réponses rédigées avec critères de correction. La somme des critères correspond au total de points de chaque exercice et le profil de tâches est cohérent avec ce total.

## 4. Correction et sélection des examens

Les trois ajouts sont balisés `practice-only` et ne doivent pas entrer dans la sélection automatique des examens blancs. Pour ces réponses rédigées, l'évaluation par IA reste le mécanisme de correction déterminant ; l'auto-évaluation de l'élève est informative et ne lui attribue pas de points.

## 5. Limites et prudence

Cet audit de banque ne prétend pas établir le poids officiel de ces notions dans le CE1D 2027. Les nouveaux exercices sont originaux et ne sont pas attribués à une session officielle. Aucun nouveau numéro de compétence des Socles n'est inventé.

## 6. Vérifications

À contrôler dans cette livraison :
- cohérence des identifiants et des totaux de points ;
- cohérence des barèmes et profils de tâches ;
- syntaxe JavaScript embarquée ;
- cohérence de la version dans le pied de page, `VERSION.txt`, manifeste et cache service worker ;
- intégrité de l'archive ZIP.

Les vérifications statiques ne remplacent pas un test complet dans un navigateur ni un test réel de l'appel à l'API OpenAI ou de Supabase.
