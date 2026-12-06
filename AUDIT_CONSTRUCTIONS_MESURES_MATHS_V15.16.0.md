# Audit ciblé — constructions géométriques et grandeurs — V15.16.0

Date : 6 décembre 2026  
Base : Cap-CE1D V15.15.0  
Références : Socles de compétences – Formation mathématique, troisième étape ; questionnaires et guides de correction CE1D 2024, 2025 et 2026. Pondération de veille conservée : 2026 40 %, 2025 30 %, 2024 15 %, 2023 10 %, 2022 5 %.

## 1. Constat fondé sur les sources officielles

### Constructions géométriques

Le questionnaire 2026 demande notamment de construire un triangle isocèle avec angle au sommet de 80° et base de 5 cm, un losange avec une diagonale de 6 cm et un angle de 60°, puis un trapèze isocèle en vraie grandeur (questions 39 à 41). Le guide de passation précise que les élèves disposent de règle, équerre, rapporteur et compas, ou d'un logiciel de géométrie en version électronique ; pour certaines constructions numériques, un segment étalon de 1 cm est demandé.

Le guide de correction 2026 valorise également des constructions décomposées en étapes : droite parallèle à distance donnée, bissectrice, intersection qui détermine le point recherché (question 34), et cercle/bissectrices/intersections (question 37). Le référentiel des Socles mentionne la description des étapes d'une construction en s'appuyant sur les propriétés des figures et transformations.

Conséquence pour Cap-CE1D : les constructions sur repère sont utiles, mais elles ne remplacent pas les constructions instrumentées à l'échelle. L'application ne doit pas prétendre évaluer automatiquement une figure tracée sur papier à partir d'une simple réponse textuelle.

### Aires, périmètres et volumes

Le guide 2026 classe le périmètre, l'aire et le volume sous G1 « Comparer, mesurer » (item 47). Le questionnaire 2024 comporte une question d'aire à partir de deux figures de même périmètre et une question de volume d'un prisme triangulaire obtenu par découpe d'un prisme droit. Le guide 2025 comporte plusieurs items dans la rubrique « Périmètre, aire et volume » (questions 13 à 15).

Conséquence : l'entraînement doit inclure le choix de la démarche, le calcul de dimensions manquantes, les solides composés ou transformés, et l'écriture des unités, pas seulement la substitution dans une formule.

## 2. Livraison V15.16.0

Création d'un atelier papier autonome accessible depuis les chapitres de mathématiques Géométrie, Solides et Grandeurs : `atelier-constructions-mesures.html`.

### Fiche élève (2 pages A4)
- Construire un triangle isocèle (base 5 cm, angle au sommet 80°) ;
- construire un parallélogramme (côtés 6 cm et 4 cm, angle compris 60°) ;
- construire un trapèze isocèle (bases 8 cm et 4 cm, hauteur 3 cm) ;
- calculer l'aire d'une allée intérieure et les périmètres associés ;
- calculer le volume d'un prisme droit à base triangulaire et convertir cm³ en litres.

### Corrigé adulte (2 pages A4)
- étapes de construction et barèmes critériés ;
- calculs détaillés, résultats et unités ;
- prise en compte des démarches correctes avec erreur numérique reportée.

La fiche comporte un mode d'impression élève séparé du corrigé adulte. Les constructions sont à réaliser avec les instruments ; la correction est manuelle. Aucune note automatique ou analyse IA n'est annoncée pour des tracés papier non transmis à l'application.

## 3. Intégration dans l'application

Un lien vers l'atelier est ajouté dans le bandeau des chapitres Géométrie, Solides et Grandeurs. Le document autonome est inclus dans le cache du service worker. Aucun changement de banque de questions, de progression ou de données Supabase.

## 4. Contrôles

À exécuter lors de la livraison : script qualité, syntaxe JavaScript intégrée, cohérence des versions, présence de l'atelier dans l'archive et validation ZIP. Les dimensions imprimables doivent être vérifiées sur papier à l'échelle 100 % ; le navigateur et l'imprimante peuvent appliquer leurs propres marges ou options d'ajustement.

Limite : les constructions papier nécessitent une observation humaine. L'atelier est un support imprimable, pas un outil de capture ou de correction automatique des figures.
