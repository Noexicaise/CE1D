# Audit conservation des badges — V16.60.0

## Règle
L'obtention d'un badge est désormais un événement permanent au niveau du profil. Lors du recalcul des badges, toute condition vraie sans attribution précédente crée une entrée dans `progress.earnedAchievementBadges`, avec date ISO, titre, icône et groupe. Toute entrée existante force ensuite l'affichage du badge comme obtenu, même si sa condition courante devient fausse.

## Périmètre
- Badges intégrés : oui.
- Badges personnalisés : oui.
- Badges masqués : l'attribution est conservée ; le masquage reste une préférence d'affichage.
- Suppression d'un badge personnalisé : l'entrée historique éventuelle reste dans le profil, mais le badge n'est plus rendu puisque sa définition a été supprimée.
- Compétences, moyennes et progression : non figées, toujours recalculées à partir des résultats actuels.

## Compatibilité et limites
Les nouvelles attributions sont enregistrées au premier rendu/recalcul après mise à jour. Pour les anciens profils, seuls les badges dont la condition est encore satisfaite peuvent être enregistrés automatiquement. Un badge obtenu antérieurement puis devenu non éligible avant la V16.60.0 ne peut être restauré sans historique antérieur.

## Données / synchronisation
L'historique est ajouté à l'objet de progression existant, sauvegardé par `saveProgress()` puis synchronisé par `scheduleSync()`. Aucun schéma Supabase modifié. Les tests de fusion cloud/local et de connexion multi-appareils doivent encore être réalisés en environnement réel.

## Vérifications techniques
Syntaxe des trois blocs JavaScript inline ; 50 badges intégrés uniques ; quatre banques et 904 questions conservées ; pied de page unique de l'application et pied de page imprimable en V16.60.0 ; README, CHANGELOG et VERSION synchronisés ; intégrité ZIP vérifiée.
