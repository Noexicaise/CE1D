# Audit — Objectif CE1D V17.31.0

## Périmètre
Ajout dans « Mes progrès » d'un programme hebdomadaire de préparation au CE1D 2027, avec choix du temps de travail hebdomadaire et répartition indicative entre les quatre matières.

## Fonctionnement
- Affiche le nombre de jours restant avant la première épreuve écrite du calendrier retenu (18 juin 2027).
- Affiche les dates de préparation retenues : néerlandais écrit 18 juin, mathématiques 21 juin, français 22 juin et sciences 23 juin 2027.
- Calcule un indicateur descriptif par matière à partir des résultats d'exercices et, lorsqu'ils sont disponibles, des résultats par matière des examens blancs.
- Propose quatre séances hebdomadaires, en accordant une séance supplémentaire/plus longue à la matière présentant le résultat le plus faible ou sans résultat.
- Permet de choisir un objectif de 60, 90, 120, 150 ou 180 minutes par semaine.
- Enregistre le réglage `ce1dGoal` dans l'objet de progression existant, sans nouvelle table ni migration Supabase.
- Le seuil de 60 % est présenté comme repère de préparation, pas comme prédiction.

## Limites
- Le planning est une proposition générique et ne tient pas encore compte de l'emploi du temps scolaire, des vacances, des devoirs ou des disponibilités par jour.
- Le score matière est descriptif et combine les points disponibles dans les historiques d'exercices et d'examens lorsque ceux-ci sont présents ; les formats d'évaluation ne sont pas nécessairement strictement comparables.
- Les dates affichées doivent être confirmées avec le calendrier officiel de l'année scolaire concernée avant utilisation comme échéances administratives.
- L'oral de néerlandais est explicitement laissé hors de cette échéance écrite.

## Contrôles effectués
- Contrôle de syntaxe des scripts JavaScript intégrés.
- Contrôle de l'archive ZIP.

## À tester avant déploiement
- Affichage mobile et desktop.
- Enregistrement et rechargement du temps hebdomadaire.
- Persistance et fusion multi-appareils/profils via Supabase.
- Cas sans résultat, résultats partiels et examens mixtes.
- Vérification du calendrier officiel.

Aucun test navigateur/Supabase ni déploiement GitHub Pages n'est déclaré dans cet audit.
