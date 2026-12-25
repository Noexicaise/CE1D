# Audit des réponses rédigées en mathématiques — V17.109.0

## Constat
Le contrôle des réponses `text` et `justification` comportait un repli qui pouvait valider une réponse complète si elle reprenait au moins 68 % des mots-clés du corrigé, sous réserve d'une vérification sommaire de négation. Cette méthode ne vérifiait ni la présence de toutes les étapes attendues, ni la validité mathématique de la conclusion. Elle pouvait donc accorder tous les points à une réponse incomplète ou incorrecte.

## Correction
Le repli par recouvrement lexical a été retiré. La reconnaissance des réponses exactes, des variantes `accepted`, des tolérances typographiques et des équivalences algébriques existantes est conservée.

Les questions `written` munies d'un barème restent évaluées par critères dans le parcours prévu. Le commentaire IA demeure facultatif et indicatif.

## Périmètre préservé
- Aucun énoncé, corrigé, barème ou pointage modifié.
- Aucun contenu non mathématique modifié.
- Aucun fichier audio ou média modifié.
- Aucun ajout d'IA ni transfert de données supplémentaire.

## Limites
Cette version corrige la validation lexicale trop permissive ; elle n'ajoute pas de correction sémantique automatique des raisonnements. Une réponse correcte mais formulée hors des variantes prévues peut encore nécessiter une évaluation par critères ou un commentaire pédagogique. Aucun test navigateur réel n'est revendiqué.
