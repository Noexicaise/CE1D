# Correctif V16.51.1 — initialisation de l’accès élève

## Constat

Dans `index.html`, l’initialisation associait directement `onclick` à `#adaptiveBtn` et `#theoryPdfBtn`. Ces éléments ne sont pas présents dans toutes les vues. Une recherche DOM retournant `null` provoquait une exception JavaScript et interrompait l’exécution du bloc d’initialisation, empêchant l’enregistrement des gestionnaires qui suivent.

La carte `#studentLoginCard` est initialement située dans `#homeView`, puis déplacée dans `#authCards`. Le déplacement est désormais conditionné à la présence des deux éléments, et la classe `hidden` est explicitement retirée.

## Correctifs

- Vérification d’existence avant association des gestionnaires des boutons optionnels.
- Vérification des éléments avant déplacement de la carte de connexion.
- Retrait explicite de `hidden` sur la carte de connexion déplacée.
- Protection équivalente de `#examBtn` et de la cible `#examPanel`.

## Périmètre et précautions

Aucune donnée locale, progression, réussite, profil, banque de questions, barème, configuration Supabase, politique RLS ou fonction serveur n’a été modifiée. Aucune suppression de données ou migration n’est nécessaire.

## Validation

Contrôle statique du bloc modifié, cohérence `VERSION.txt` / pied de page / README / CHANGELOG et intégrité de l’archive. Ce correctif n’a pas été validé par une connexion Supabase réelle, un appel OpenAI réel ni une passation sur appareil mobile. Après publication sur GitHub Pages, tester l’affichage de la carte élève, une connexion avec un code/PIN de test, puis les actions de l’espace parent.
