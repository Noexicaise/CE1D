# Audit ciblé — Géométrie et problèmes multi-étapes (V10.39.0)

## Périmètre

Relecture ciblée de questions de mathématiques dont l’interface de réponse, la consigne et le corrigé doivent être cohérents. Cette passe ne constitue pas une validation complète des 255 activités.

## Anomalies corrigées

1. **`geometrie-q031` — diagonales du losange** : l’ancienne consigne indiquait déjà que les quatre côtés du quadrilatère avaient la même longueur, ce qui suffisait à le reconnaître comme losange, puis demandait une propriété « supplémentaire ». La consigne demande désormais la propriété des diagonales dans le cadre d’un parallélogramme : elles sont perpendiculaires et se coupent en leur milieu.
2. **`math-geo-construct-003` — construction du triangle DEF** : l’ancienne consigne demandait aussi de calculer deux longueurs et de conclure sur le caractère isocèle, alors que le widget ne recueille que trois placements de points. Ces tâches non saisies ont été retirées de la consigne. Les calculs restent dans l’explication comme approfondissement facultatif.
3. **`calcul-q022-v2` — partage en groupes** : la division 127 ÷ 5 donne 25 reste 2. La consigne et la réponse de référence indiquent maintenant explicitement le nombre par groupe et le reste. Le barème continue d’attribuer un point à l’interprétation du reste.

## Contrôles de construction

Les questions de construction vérifiées utilisent une grille dont les coordonnées attendues sont accessibles. Les consignes qui précisent un ordre de placement sont compatibles avec le fait que l’application relie les points dans l’ordre de sélection. Le contrôle automatique de ces constructions reste strict sur les coordonnées et leur ordre ; il ne remplace pas une appréciation de la qualité d’un tracé géométrique libre.

## Limites

- Les autres exercices de géométrie et de problèmes n’ont pas tous fait l’objet d’une relecture experte exhaustive.
- Les constructions sont des placements sur repère, et non des constructions libres à la règle/au compas.
- Les questions à réponse rédigée avec grille restent partiellement auto-évaluées par l’élève ; le score correspondant demeure indicatif.

## Données et compatibilité

Aucun changement des barèmes des questions concernées, des progressions enregistrées ou du schéma Supabase. Aucune migration et aucune réinitialisation des données. README et CHANGELOG complétés sans suppression de l’historique antérieur.
