# Audit ciblé — classement, circuits et cycles de vie — V17.91.0

## Correction appliquée : cycle de vie d’une plante à fleurs
L’exercice d’association `sci_life_cycle` présentait quatre repères A à D reliés par des flèches, mais sans dessin permettant d’identifier les étapes. En outre, l’association proposée plaçait la pollinisation avant la croissance de la jeune plante, ce qui ne respectait pas l’ordre biologique attendu.

Le support montre maintenant quatre étapes reconnaissables et ordonnées :
- A : germination de la graine ;
- B : croissance de la jeune plante ;
- C : pollinisation de la fleur ;
- D : formation du fruit et des graines.

La clé de correction est alignée sur cet ordre : `[0, 3, 1, 2]`, selon la liste des options conservée dans l’exercice. L’indice, la remédiation et l’explication ont été précisés.

## Contrôles effectués
- Classification animale : présence/absence de colonne vertébrale, revêtement, coquille et clés de détermination ; les catégories et les réponses modèles examinées sont cohérentes.
- Cycles de vie : papillon (œuf, larve/chenille, chrysalide/nymphe, adulte) ; sauterelle (œuf, jeune nymphe ressemblant à l’adulte, mues, adulte). Les explications et critères comparatifs examinés sont cohérents.
- Réseau alimentaire : sens des flèches de l’organisme consommé vers le consommateur ; les exemples de chaînes sont conformes aux relations décrites.
- Circuit électrique : le schéma repéré A–D correspond à pile, interrupteur, lampe et fil conducteur ; la clé de correction `[0, 1, 2, 3]` est cohérente avec les positions dessinées. Les exercices sur circuit ouvert, contact défectueux et matériaux conducteurs/isolants sont cohérents.
- Cycle de l’eau : les associations examinées correspondent aux définitions de l’évaporation, condensation, précipitation, ruissellement et infiltration.

## Limites
Audit ciblé des contenus et supports listés ci-dessus. Il ne constitue pas un test fonctionnel complet de l'application ni une validation sur Safari/iOS. Aucun autre barème ou contenu d'exercice n'a été modifié.

## Fichiers modifiés
- `index.html` : support SVG, clé de correction, indice, remédiation et explication de l'exercice `sci_life_cycle`.
- `VERSION.txt`, `README.md`, `CHANGELOG.md`.
- `service-worker.js` : cache `cap-ce1d-2027-v17-91-0`.
- `assets/audio/audio-manifest.json` : version synchronisée ; fichiers audio inchangés.
- `supports-visuels-officiels.html` : pied de page synchronisé.
