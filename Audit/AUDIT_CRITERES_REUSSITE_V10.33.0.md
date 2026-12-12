# Audit des critères de réussite — V10.33.0

## Correction apportée

Le calcul de la moyenne pondérée utilisait les trois derniers éléments dans l’ordre où ils étaient stockés. Cet ordre est habituellement chronologique, mais il n’était pas garanti après une synchronisation ou une fusion de progressions. Les tentatives d’un chapitre sont désormais triées explicitement par date croissante avant de retenir les trois plus récentes. Les poids restent 1, 2 et 3, le poids le plus élevé étant attribué à la tentative la plus récente.

Le libellé de vérification humaine est désormais configurable par chapitre avec `humanReviewLabel`. Sans libellé spécifique, l’interface utilise « À vérifier par un adulte ». Cela évite d’afficher « À vérifier à l’oral » pour une compétence nécessitant une autre forme de validation. Les chapitres oraux existants gardent leur mention orale lorsqu’elle est fournie.

## Critères conservés

- Seuil réglable : 75 % ou 85 %.
- Nombre minimal de tentatives : 2 ou 3.
- Calcul sur les trois dernières tentatives d’entraînement au maximum.
- Tentatives d’examens blancs exclues de la maîtrise de chapitre.
- Les compétences nécessitant une appréciation humaine ne sont pas marquées automatiquement comme maîtrisées.

## Limites pédagogiques à garder visibles

- Les pourcentages sont des indicateurs de progression, pas des notes officielles ni une prédiction de réussite CE1D.
- Une moyenne de chapitre peut agréger des formats d’activités et des difficultés différentes.
- Une production écrite évaluée automatiquement par IA peut recevoir un retour utile, mais ne remplace pas toujours l’appréciation humaine de la cohérence, de l’adéquation à la consigne et de la qualité rédactionnelle.
- Les compétences orales ne peuvent pas être certifiées par des exercices écrits ou une préparation de script seulement.
- La validation humaine reste un statut à examiner : cette version n’ajoute pas encore de workflow de validation parent/professeur.

## Contrôles

- Aucun changement de seuil ou de réglage utilisateur.
- Aucun changement Supabase, aucune migration, aucune remise à zéro et aucune suppression de résultats.
- Les filtres, tris, priorités et banques d’activités sont conservés.
