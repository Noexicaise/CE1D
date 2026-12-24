# Audit des réponses numériques et unités en sciences — V17.94.0

## Périmètre contrôlé
Audit des trois questions de sciences utilisant une réponse `numeric` ou `table`, ainsi que du code de correction correspondant : lecture des décimales avec virgule, unités reconnues, conversions entre unités d’une même dimension, pourcentages, tolérances et arrondis explicitement demandés.

## Exercices examinés
- Calcul de pression : force de 100 N, surface de 0,01 m², réponse attendue 10 000 Pa. La consigne demande explicitement « uniquement la valeur numérique » : l’absence de saisie d’unité est donc conforme à la consigne. Le résultat attendu est cohérent avec P = F / S.
- Variation du pouls : tableau de valeurs 72, 108 et 36. Les trois valeurs attendues sont entières et la soustraction 108 − 72 = 36 est correcte.
- Frise des fossiles : valeurs 300, 180 et 60 millions d’années. L’ordre du plus ancien au plus récent est décroissant et cohérent avec les âges fournis.

## Résultat de l’audit du moteur
- Les réponses numériques acceptent le point ou la virgule comme séparateur décimal.
- Les conversions sont limitées aux unités reconnues d’une même dimension ; une unité inconnue ou d’une autre dimension n’est pas convertie arbitrairement.
- Les pourcentages et fractions sont traités dans les contextes explicitement identifiés comme proportionnels.
- L’arrondi n’est appliqué que lorsqu’une précision est demandée dans la consigne ou déclarée dans les données.
- Les réponses de type tableau vérifient chaque cellule et refusent les valeurs vides ou non numériques.

## Conclusion
Aucune incohérence numérique ni aucun refus injustifié identifiable dans les trois questions numériques/tableaux de sciences examinées. Aucun changement de code, de réponse attendue, d’unité ou de tolérance n’est nécessaire dans cette version.

## Limites
Audit ciblé des questions de sciences actuellement déclarées `numeric` ou `table`. Il ne couvre pas les nombres intégrés dans les réponses rédigées, ni toutes les formulations possibles d’unités saisies par les élèves. Aucun test sur navigateur réel n’est revendiqué.
