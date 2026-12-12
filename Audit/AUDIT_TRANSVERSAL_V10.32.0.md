# Audit transversal — V10.32.0

## Changements

- Le tri avancé est combinable avec les filtres déjà disponibles : recherche, état, domaine, type d’activité, difficulté, priorité CE1D, taille de banque et niveau de chapitre.
- Quatre tris sont proposés : ordre du programme, priorité CE1D, compétences à renforcer d’abord (scores récents les plus faibles ou non commencés), et nombre d’activités décroissant.
- Le tri est appliqué à l’intérieur de chaque domaine afin de conserver la structure pédagogique du programme.
- L’audit parent affiche la distribution des niveaux de priorité par matière et mesure la couverture à partir des tables de correspondance explicites. Une valeur de secours ne peut plus faire croire qu’une priorité a été définie.

## Vérifications structurelles

- Les tables explicites couvrent les 35 chapitres : 8 français, 9 mathématiques, 8 sciences et 10 néerlandais.
- Les niveaux restent des repères pédagogiques internes et non un classement officiel de la Fédération Wallonie-Bruxelles.
- Les filtres et tris n’écrivent rien dans les résultats élève et ne modifient pas les tentatives.
- Aucun changement de schéma Supabase, aucune migration, aucune remise à zéro et aucune suppression de données.

## Limites

Le tri « à renforcer d’abord » repose sur les scores disponibles et place les chapitres sans tentative en premier. Il s’agit d’un ordre de révision pratique, pas d’un diagnostic pédagogique complet. Les priorités CE1D sont indicatives et doivent être confrontées aux épreuves et consignes officielles.
