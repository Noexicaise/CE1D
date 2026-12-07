# Audit transversal — Fractions et nombres rationnels — V15.61.0

## 1. Périmètre et méthode

Analyse du chapitre « Fractions et nombres rationnels » dans la banque V15.60.0 : 24 questions. Les constats distinguent la couverture du chapitre, les exercices écrits complémentaires et les activités de transfert. L’audit ne prétend pas établir une conformité à un item officiel précis sans recoupement avec les sujets sources.

## 2. Couverture observée

Le chapitre couvre :
- représentation d’une fraction et fractions équivalentes ;
- simplification et comparaison ;
- addition, soustraction, multiplication et division ;
- fraction d’une quantité et complément à l’unité ;
- liens entre fractions, nombres décimaux et pourcentages ;
- situations à plusieurs étapes, y compris une fraction d’une quantité restante.

Les questions de base sont principalement des QCM courts. Les réponses construites existantes renforcent les démarches : `fractions-q019`, `fractions-q021`, `fractions-q021-v2`, `math-fractions-multi-001`, `math-fractions-participants-001` et `math-fractions-pourcentage-001`.

## 3. Points de vigilance

- `fractions-q013` et `fractions-q016` demandent tous deux de calculer les trois quarts de 28. Cette répétition est exacte sur l’opération et la quantité ; elle n’est pas comptée comme une lacune de couverture. Elle est signalée pour un futur remplacement éventuel, sans supprimer ni modifier les identifiants dans cette version.
- `fractions-q009`, `fractions-q012`, `fractions-q013` et `fractions-q016` se concentrent sur une fraction d’une quantité. Les deux questions écrites contextualisées ajoutent une justification et un complément, mais la diversité des contextes peut encore être développée.
- Le passage entre « fraction de la quantité initiale » et « fraction de la quantité restante » est une difficulté conceptuelle importante. `math-fractions-multi-001` l’aborde déjà ; le nouvel atelier la travaille explicitement et contraste les deux référents.
- Les conversions en pourcentages sont présentes, mais il est utile de les relier à un effectif et à une vérification inverse.

## 4. Ajout V15.61.0

Nouvel atelier autonome `atelier-fractions-nombres-rationnels.html`, accessible depuis le chapitre Fractions. Quatre problèmes à réponses rédigées, corrigés adultes repliés et barème indicatif total de 16 points :
1. Comparer 5/12 et 3/8 sur une droite graduée et calculer l’écart.
2. Additionner 2/7 et 1/3, calculer le complément et comparer à 1/3.
3. Calculer une fraction du contenu initial puis la moitié du contenu restant dans une bonbonne de 2,4 L.
4. Convertir 7/20 en décimal et pourcentage, calculer un effectif sur 240 puis le complément.

Calculatrice non nécessaire ; l’atelier ne produit aucun score, aucune réussite et aucun appel au module IA. Il ne modifie ni la banque, ni les examens blancs, ni les pondérations.

## 5. Décision sur la banque et l’évaluation

Aucune question n’a été ajoutée à la banque : les exercices existants couvrent déjà les compétences de base. L’atelier apporte des variantes de transfert et de justification sans augmenter artificiellement le nombre de questions ni changer la sélection des examens. L’auto-évaluation éventuelle reste sans effet sur les points.

## 6. Limites

L’audit est une analyse interne du contenu de la banque et des ateliers existants. Il ne remplace pas une validation par un enseignant ni une confrontation exhaustive aux documents officiels 2022–2026. Aucun test navigateur réel ni test d’intégration Supabase/OpenAI n’a été effectué. Aucun appel API n’a été réalisé.
