# Audit V17.27.0 — Deuxième chance ciblée

## Fonctionnalité
Après une réponse incorrecte à une question corrigée automatiquement, un bouton propose une autre question associée au même identifiant de compétence dans le même chapitre. La question déjà posée est exclue. La session complémentaire contient une question et utilise le moteur adaptatif existant.

## Limites
- La fonctionnalité ne s’affiche pas pour les réponses écrites qui nécessitent une correction IA, car leur flux de validation est distinct.
- Elle dépend de l’existence d’au moins une autre question portant le même identifiant de compétence dans le chapitre.
- La consolidation différée à plusieurs jours n’est pas encore mise en place.

## Préservation
Aucune question de la banque ni aucun examen officiel n’est modifié. Les résultats sont enregistrés via le flux normal des tentatives.

## Vérifications
Syntaxe JavaScript intégrée vérifiée avec Node.js. Archive ZIP contrôlée. Non effectué : test réel navigateur, persistance Supabase, profils multiples, correcteur IA et déploiement GitHub Pages.
