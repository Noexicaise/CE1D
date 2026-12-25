# Gestion des barèmes à niveaux alternatifs — V17.114.0

## Problème traité

Deux grilles officielles du CE1D Mathématiques 2023 comportent des niveaux alternatifs dont la somme dépasse le maximum de la question :
- Livret 1, Q19 : justification complète (2 points) ou justification partielle/mal exprimée (1 point).
- Livret 2, Q35 : identification précise du double produit manquant (2 points) ou indication plus vague (1 point).

Jusqu'ici, ces grilles étaient refusées par le validateur car les deux niveaux étaient additionnés (3 points pour une question sur 2).

## Modifications du moteur

- Ajout de la propriété `exclusiveGroup` aux critères concernés.
- Le validateur calcule désormais la capacité d'une grille en additionnant les critères ordinaires et, pour chaque groupe exclusif, le niveau de points le plus élevé.
- L'interface affiche les niveaux d'un même groupe sous forme de boutons radio : l'élève ne peut en sélectionner qu'un.
- Le calcul de l'estimation ne retient qu'un niveau par groupe, même si des sélections incohérentes sont restaurées depuis un ancien état.
- La validation du retour IA applique la même règle : elle compare le score global à la somme des critères ordinaires et du niveau alternatif le plus élevé suggéré. Chaque critère reste individuellement plafonné à son barème.
- Les grilles cumulatives existantes conservent leur calcul par cases à cocher.

## Tests ciblés

Les tests automatisés couvrent :
- Q19 : aucun niveau = 0 ; niveau partiel = 1 ; niveau complet = 2 ; sélection simultanée des deux niveaux = 2 au maximum.
- Q35 : mêmes quatre cas.
- Une grille cumulative ordinaire continue d'additionner ses critères.
- Le calcul de capacité des deux grilles alternatives vaut exactement 2 points.

## Limites

Il s'agit toujours d'une auto-évaluation guidée, et non d'une correction mathématique objective de la rédaction. Le commentaire IA demeure indicatif et soumis à la validation du barème. Aucun changement de points officiels ou d'énoncés.

Aucun test navigateur ou mobile n'est revendiqué.
