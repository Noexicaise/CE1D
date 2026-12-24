# Audit des barèmes et crédits partiels — V17.91.0

## Périmètre
Contrôle des barèmes structurés des exercices écrits de sciences : cohérence entre le nombre de points annoncé, la somme des critères et les sous-critères.

## Contrôles globaux
La vérification automatisée a comparé, pour chaque question de sciences munie d'un barème structuré, la somme des critères au total annoncé. Elle a également comparé chaque somme de sous-points au pointage de son critère.

## Défauts et améliorations
- `sci-dossier-qualite-ruisseau-001` (8 points) : détail des 2 points de comparaison physico-chimique en quatre éléments de 0,5 point et des 2 points d'interprétation biologique en deux éléments de 1 point.
- Classement des six sources d'énergie (5 points) : les 2 points de classement sont répartis à raison d'un tiers de point par source correctement classée.
- Mission déchets de la fête (6 points) : un défaut a été détecté : les critères totalisaient 7 points alors que la question en annonçait 6. Le critère portant sur deux actions de prévention/réduction est ramené de 2 à 1 point, avec 0,5 point par action pertinente et justifiée. Le total du barème est désormais bien de 6 points.

## Préservation
Les énoncés, réponses attendues et totaux de points des exercices sont inchangés. Seule la répartition des crédits de correction a été précisée ou corrigée.

## Validation
Tous les totaux des barèmes structurés des questions de sciences correspondent maintenant aux points annoncés ; tous les sous-totaux correspondent au pointage de leur critère. Le JSON intégré est valide.

## Limites
Audit des barèmes structurés de sciences ; il ne valide pas le fonctionnement réel de tous les modes de correction ni les rendus Safari/iOS sur appareils.
