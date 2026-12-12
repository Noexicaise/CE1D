# Audit V17.58.0 – Déblocage après échec de correction IA

## Problème identifié
Dans le parcours d'entraînement, le premier clic sur « Vérifier » pour une réponse rédigée désactivait `#freeAnswer` et masquait `#check`. Si `requestWritingFeedback()` renvoyait `null` (réponse refusée, annulation de la confirmation, erreur réseau/service ou retour invalide), le gestionnaire quittait simplement la fonction. Le champ restait donc désactivé et le bouton de vérification caché.

## Correction
- Si l'analyse ne retourne pas de résultat exploitable, `writtenRubricStage` est réinitialisé.
- Le champ `#freeAnswer` est réactivé et reçoit le focus.
- Le bouton `#check` est réaffiché.
- Le bouton IA est remis en état et son libellé indique qu'une nouvelle tentative est possible.
- Le chemin de réussite reste inchangé : les points ne sont comptabilisés qu'après une réponse IA valide.

## Périmètre et préservation
- Aucun contenu de question, réponse attendue ou barème modifié.
- Aucun changement des comptes, données élèves, progression ou backend Supabase.
- Le correcteur IA reste obligatoire pour attribuer les points aux réponses rédigées concernées.

## Limites des vérifications
- Correction vérifiée statiquement dans le gestionnaire de correction du parcours d'entraînement.
- Aucun test navigateur automatisé, aucun appel réel à Supabase/OpenAI et aucun test avec compte élève exécutés dans cet environnement.
- La correction couvre les retours `null` du service (dont refus de réponse trop courte), l'annulation de la confirmation et les erreurs interceptées par le service.
