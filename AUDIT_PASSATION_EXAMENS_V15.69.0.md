# Audit de la passation des examens — V15.69.0

## Périmètre

Audit statique du cycle de vie des examens blancs dans `index.html` : démarrage, navigation, réponses, chronomètre, brouillon local, reprise, pause entre blocs, sortie volontaire et validation finale. Le correcteur IA et la banque de questions ont été vérifiés uniquement pour confirmer que leurs garde-fous restent présents.

## Défauts corrigés

1. **Sauvegarde lors du passage en arrière-plan** : le brouillon est désormais enregistré lors de `visibilitychange` lorsque la page devient masquée. Cela limite la perte de la dernière réponse et conserve le temps restant le plus récent lorsque l'application mobile est mise en arrière-plan.
2. **Sauvegarde à la fermeture de page** : `pagehide` enregistre explicitement le brouillon avant la clôture de la session d'étude. Le gestionnaire `beforeunload` reste également en place.
3. **Validation du brouillon avant reprise** : le lecteur contrôle maintenant la version, la matière, la taille des trois tableaux (réponses, rubriques, scores IA) et les bornes de l'index. Un brouillon incohérent n'est plus proposé à la reprise.
4. **Pause entre blocs** : un brouillon en pause conserve explicitement un temps restant nul ; la reprise affiche l'écran de pause et le bouton de démarrage du bloc suivant initialise son chronomètre.
5. **Transitions automatiques au terme d'un bloc** : le brouillon est réenregistré après le passage forcé au bloc suivant ou à l'écran de pause.

## Garde-fous conservés

- Brouillon isolé par profil local.
- Confirmation avant remplacement d'un brouillon existant par un nouvel examen.
- Confirmation avant sortie volontaire ; le chronomètre est arrêté et les réponses sont conservées.
- Suppression du brouillon après remise normale de l'examen.
- Les réponses construites nécessitent toujours une analyse IA réussie pour être validées ; l'auto-évaluation reste informative et ne rapporte aucun point.
- Aucun appel OpenAI ou Supabase effectué pendant cet audit.

## Résultats des contrôles

- Audit statique ciblé : **22/22 contrôles réussis** (`scripts/audit-exam-session-v15.69.0.py`).
- Les contrôles confirment les contrats de sauvegarde et de reprise présents dans le code ; ils ne constituent pas une preuve d'exécution dans Safari/iOS, Chrome ou Firefox.
- Pas de test réel multi-onglet, fermeture forcée du navigateur, quota `localStorage`, synchronisation Supabase ou session parent/élève.
- Aucun test de navigateur automatisé n'a été exécuté dans cette livraison.

## Limites connues

`localStorage` reste un stockage local à l'appareil et au profil de navigateur. La sauvegarde à `visibilitychange` et `pagehide` améliore la robustesse, mais une fermeture brutale du processus avant l'événement de sauvegarde peut encore faire perdre les toutes dernières modifications. Le temps de passation continue de s'écouler selon l'horloge réelle si l'application est simplement mise en arrière-plan ; la pause explicite est l'écran de pause entre blocs ou la sortie volontaire de l'examen.

## Conclusion

Deux améliorations de persistance et une validation structurelle de reprise sont livrées. Le parcours est plus résistant aux interruptions ordinaires, mais une recette sur appareils réels reste nécessaire avant de qualifier la reprise de totalement fiable.
