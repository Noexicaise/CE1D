# Audit V17.28.0 — Révisions espacées Sciences

## Fonctionnalité intégrée
- Le tableau parent « Révisions espacées · Sciences » exploite le dernier résultat par compétence dans les tentatives d’entraînement Sciences (hors examens).
- Intervalle indicatif calculé depuis le dernier score : moins de 60 % = 1 jour ; 60–74 % = 3 jours ; 75–84 % = 7 jours ; 85 % ou plus = 14 jours.
- Les révisions arrivées à échéance sont activables ; elles lancent jusqu’à cinq questions de la compétence ciblée dans son chapitre.
- Les nouvelles réponses sont enregistrées par le flux normal des tentatives. Le calendrier se recalcule automatiquement à partir du résultat le plus récent.

## Conservation et limites
- Aucune migration Supabase ni nouvelle table n’est requise : le calendrier est dérivé de l’historique déjà sauvegardé.
- Les examens officiels et les banques de questions ne sont pas modifiés.
- Le délai est une heuristique pédagogique explicite, non une mesure scientifique de la mémorisation.
- Le tableau est visible dans l’espace parent ; les boutons ne sont actifs qu’à l’échéance.
- Si une compétence n’a pas de question associée, le lancement affiche un message et ne crée pas de tentative vide.

## Vérifications
- Syntaxe JavaScript intégrée : vérifiée avec Node.js.
- Archive ZIP : intégrité testée.
- Non effectué : test réel navigateur, synchronisation Supabase, profils multiples, correcteur IA et déploiement GitHub Pages.
